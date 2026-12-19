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
 def script(m):
  path=m.group(1).split('?')[0]; code=(r/path).read_text()
  if path=='src/core/runtime.js':
   # Expose only test hooks inside the existing closure; no production changes.
   hook="window.__flightTest={start:(kind)=>{closePetPopup();if(!data.pet.extraCompanions.some(x=>x.kind===kind)){data.pet.extraCompanions.push({id:'test-'+kind,kind,hat:'signature'});sync9();}const bird=[...pets9.values()].find(x=>x.c.kind===kind);if(!bird)throw Error('Missing '+kind);wake9(bird);set9(bird,innerWidth*.7,250);glide9(bird,innerWidth*.25,180,5000,'fly');},stop:(kind)=>{const bird=[...pets9.values()].find(x=>x.c.kind===kind);bird.motion=null;pose9(bird,'idle',3000);}};";
   pos=code.rfind('})();');assert pos>=0;code=code[:pos]+hook+code[pos:]
  return '<script>'+code.replace('</script','<\\/script')+'</script>'
 html=re.sub(r'<script src="([^"]+)"></script>',script,html)
 html=html.replace('<head>','<head><base href="http://bp28.local/"><script>const _store=new Map; Object.defineProperty(window,"localStorage",{value:{getItem:k=>_store.get(k)??null,setItem:(k,v)=>_store.set(k,String(v)),removeItem:k=>_store.delete(k)}});</script>')
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(1200)
 # Verify both new species in their night-time scenery and as roaming pets.
 if page.locator('body').get_attribute('data-theme')!='night':page.locator('#themeButton').click()
 def positions(loc,n=16):
  found=set()
  for _ in range(n):
   found.add(loc.evaluate('(e)=>getComputedStyle(e).backgroundPosition'));page.wait_for_timeout(47)
  return found
 for kind,scene,duration in [('owl','forest','0.6s'),('bat','forest','0.38s')]:
  page.emulate_media(reduced_motion='no-preference')
  page.locator('[data-nav="settings23"]').first.click()
  page.locator(f'label.bp25-scene-choice:has(input[value="{scene}"])').click()
  page.locator('#sideNav [data-group="home"]').click()
  wild=page.locator(f'.bp25-flight[style*="/{kind}/poses/flight.png"]').first
  wild.wait_for(state='attached')
  assert f'/{kind}/poses/flight.png?v=40' in wild.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  assert len(positions(wild,24))==4
  assert wild.evaluate('(e)=>getComputedStyle(e).animationDuration')==duration
  page.evaluate('(kind) => __flightTest.start(kind)',kind)
  visual=page.locator(f'.v9-companion .v9-visual[data-kind="{kind}"]');walker=visual.locator('..');anim=visual.locator('.animal-animated')
  assert walker.get_attribute('data-pose')=='fly'
  assert f'/{kind}/poses/flight.png?v=40' in anim.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  assert visual.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  assert visual.evaluate('(e)=>getComputedStyle(e).transform').startswith('matrix(-1,')
  assert anim.evaluate('(e)=>getComputedStyle(e).animationDuration')==duration
  assert visual.locator('.v9-hat').evaluate('(e)=>getComputedStyle(e).visibility')=='hidden'
  x=walker.evaluate('(e)=>e.getBoundingClientRect().x');frames=positions(anim,24)
  assert len(frames)==4,frames
  assert walker.evaluate('(e)=>e.getBoundingClientRect().x')<x
  page.emulate_media(reduced_motion='reduce')
  assert anim.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  assert wild.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  page.evaluate('(kind) => __flightTest.stop(kind)',kind)
  assert walker.get_attribute('data-pose')=='idle'
  assert visual.locator('.v9-hat').evaluate('(e)=>getComputedStyle(e).visibility')=='visible'
  print('OK:',kind,scene,duration,frames)
 assert page.locator('.bp24-room-actor .bp26-actor-sheet').count()==8
 assert page.evaluate('BP.art.illustratedFlightKinds.length')==6
 assert not errors,errors
 assert not missing,missing
 browser.close()
