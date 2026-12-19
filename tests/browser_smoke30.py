from pathlib import Path
from playwright.sync_api import sync_playwright
import mimetypes,json,os
r=Path(__file__).resolve().parents[1]
out=r/'tests'/'output';out.mkdir(exist_ok=True)
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 ctx=browser.new_context(viewport={'width':1440,'height':1000},device_scale_factor=1)
 page=ctx.new_page();errors=[];missing=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 def route(req):
  from urllib.parse import urlparse,unquote
  u=urlparse(req.request.url)
  if u.hostname!='bp28.local':return req.abort()
  f=r/unquote(u.path.lstrip('/'))
  if f.is_file():req.fulfill(path=f,content_type=mimetypes.guess_type(f.name)[0] or 'application/octet-stream')
  else:missing.append(u.path);req.fulfill(status=404,body='not found')
 page.route('**/*',route)
 import re
 html=(r/'app.html').read_text()
 def css(m):
  path=m.group(1).split('?')[0];f=r/path
  code=f.read_text();code=re.sub(r'url\(\s*[\"\']?([^\)\"\']+)[\"\']?\s*\)',lambda n: 'url(\"'+('http://bp28.local/'+str((f.parent/n.group(1).split('?')[0]).resolve().relative_to(r)) if not n.group(1).startswith(('data:','http','#')) else n.group(1))+'\")',code)
  return '<style>'+code+'</style>'
 html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',css,html)
 html=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+ (r/m.group(1).split('?')[0]).read_text().replace('</script','<\\/script')+'</script>',html)
 html=html.replace('<head>','<head><base href="http://bp28.local/"><script>const _store=new Map; Object.defineProperty(window,"localStorage",{value:{getItem:k=>_store.get(k)??null,setItem:(k,v)=>_store.set(k,String(v)),removeItem:k=>_store.delete(k)}});</script>')
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(1200)
 print('errors',errors,'missing',missing[:15]);print('actors',page.locator('.bp24-room-actor .bp26-actor-sheet').count())
 print('bg',page.locator('.living-world').evaluate('(e)=>[getComputedStyle(e).backgroundImage,e.getBoundingClientRect().width,e.getBoundingClientRect().height]'))
 assert page.locator('.bp24-room-actor .bp26-actor-sheet').count()==8
 page.screenshot(path=str(out/'inicio.png'))
 flyer=page.locator('.bp25-flight').first
 positions=set()
 for _ in range(6):
  positions.add(flyer.evaluate('(e)=>getComputedStyle(e).backgroundPosition'));page.wait_for_timeout(65)
 print('flight frames',positions);assert len(positions)>=2
 page.locator('#themeButton').click();page.wait_for_timeout(180)
 assert '/night.png' in page.locator('.living-world').evaluate('(e)=>getComputedStyle(e).backgroundImage')
 page.screenshot(path=str(out/'noche.png'))
 page.locator('#themeButton').click();page.wait_for_timeout(150)
 # Settings and live landscape updates
 page.locator('[data-nav="settings23"]').first.click();page.wait_for_timeout(200)
 page.locator('label.bp25-scene-choice:has(input[value="beach"])').click();page.wait_for_timeout(250)
 print('beach',page.locator('.living-world').evaluate('(e)=>getComputedStyle(e).backgroundImage'));assert '/beach/' in page.locator('.living-world').evaluate('(e)=>getComputedStyle(e).backgroundImage')
 page.locator('label.bp25-scene-choice:has(input[value="forest"])').click();page.wait_for_timeout(200)
 page.locator('[data-group="home"]').first.click();page.wait_for_timeout(200)
 for w,h in [(1920,1080),(390,844),(320,640),(768,1024)]:
  page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(200)
  info=page.evaluate('''() => ({vw:innerWidth,scroll:document.documentElement.scrollWidth,bg:getComputedStyle(document.querySelector('.living-world')).backgroundImage, box: [document.querySelector('.living-world').offsetWidth,document.querySelector('.living-world').offsetHeight], rooms:document.querySelectorAll('.bp24-room-actor').length})''');print(w,h,info)
  assert info['scroll']==w and info['box']==[w,h] and info['rooms']==8
  assert ('-portrait.png' in info['bg'])==(w/h<=.8)
  if w==390: page.screenshot(path=str(out/'movil.png'))
 # Visit every visible local module through the original navigation. The external map is excluded.
 page.set_viewport_size({'width':1440,'height':1000})
 tested=set()
 groups=page.locator('#sideNav [data-group]').evaluate_all('(xs)=>xs.map(x=>x.dataset.group)')
 for group in groups:
  if group=='home':continue
  page.locator('#sideNav [data-group="home"]').click()
  page.locator(f'#sideNav [data-group="{group}"]').click()
  views=page.locator('#sideNav .side-sub [data-nav]').evaluate_all('(xs)=>xs.map(x=>x.dataset.nav)')
  for view in views:
   if view=='memorymap':continue
   page.locator(f'#sideNav .side-sub [data-nav="{view}"]').click()
   page.wait_for_timeout(60)
   assert page.locator('#pageContent').inner_text().strip(),view
   tested.add(view)
 print('views',sorted(tested))
 assert {'money','invest','calendar','board11','pet','garden22','pets22','acorns','shopping','menu','foods','media','books'}<=tested
 # Profile switch, separate study/work views, and adding a grocery through its real form.
 page.locator('[data-profile="maria"]').click()
 page.locator('#sideNav [data-group="home"]').click()
 page.locator('#sideNav [data-group="personal"]').click()
 page.locator('#sideNav .side-sub [data-nav="personal"]').click()
 assert 'estudio' in page.locator('#pageContent').inner_text().lower()
 page.locator('#sideNav [data-group="home"]').click()
 page.locator('#sideNav [data-group="house"]').click()
 page.locator('#sideNav .side-sub [data-nav="shopping"]').click()
 page.locator('#quickShopping24 input[name="title"]').fill('Prueba V28 yogur')
 page.locator('#quickShopping24 button[type="submit"]').click()
 assert 'Prueba V28 yogur' in page.locator('#pageContent').inner_text()
 saved=page.evaluate("JSON.parse(localStorage.getItem('nuestro-rincon-v3'))")
 assert any(x['title']=='Prueba V28 yogur' for x in saved['groceries'])
 print('saved grocery OK')
 assert not errors, errors
 assert not missing, missing
 print('final errors',errors,'missing',missing[:30]);browser.close()
