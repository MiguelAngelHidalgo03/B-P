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
 # Verify navigation portraits and controls on the real renderers.
 assert page.locator('#pageContent [data-action="bp-widgets"]').count()==0
 assert page.locator('.bp24-house-tools').count()==0
 assert page.locator('.bp24-room-actor').count()==8
 def verify_nav():
  sel='#sideNav .bp58-nav-animal' if page.evaluate('innerWidth')>900 else '#mobileNav .bp58-nav-animal'
  for loc in [page.locator(sel),page.locator('.profile-toggle .bp58-nav-animal')]:
   assert loc.count()>0
   assert loc.evaluate_all('(xs)=>xs.every(x=>x.complete&&x.naturalWidth>0&&x.getBoundingClientRect().width>0&&x.getBoundingClientRect().height>0)')
 for w,h in [(1440,1000),(1920,1080),(390,844),(320,640),(768,1024)]:
  page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(250)
  verify_nav();assert page.evaluate('document.documentElement.scrollWidth===innerWidth'),w
  if w in (1440,390):page.screenshot(path=str(out/f'v58-inicio-{w}.png'))
  print('OK navigation',w,h,flush=True)
 page.set_viewport_size({'width':1440,'height':1000})
 page.locator('[data-nav=settings23]').first.click()
 widget=page.locator('input[name=homeWidget][value=calendar]');assert widget.is_visible()
 widget.uncheck();page.locator('#settings24 button[type=submit]').click()
 page.locator('#sideNav [data-group=home]').click();assert page.locator('.home-calendar').count()==0
 page.locator('[data-nav=settings23]').first.click();widget.check()
 page.locator('[data-avatar-open=maria]').click();page.locator('[data-avatar-profile=maria][data-avatar-choice=cat]').click()
 page.locator('#settings24 button[type=submit]').click()
 page.locator('[data-profile=maria]').click()
 assert page.locator('[data-profile=maria] .bp58-nav-animal').get_attribute('data-nav-animal')=='cat'
 assert page.locator('.brand-icon .bp58-nav-animal').get_attribute('data-nav-animal')=='cat'
 page.locator('#sideNav [data-group=home]').click();assert page.locator('.home-calendar').count()==1
 assert page.locator('.bp24-room-actor').count()==8
 page.locator('#sideNav [data-group=virtual23]').click()
 assert page.locator('.bp24-editor-layout').count()==1
 assert page.locator('.bp24-room-controls').is_visible()
 assert not errors,errors
 assert not missing,missing
 print('OK widget persistence, avatar selection and house editor',flush=True)
 browser.close()
