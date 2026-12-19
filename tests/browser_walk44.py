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
   hook="window.__walkTest={start:(direction)=>{closePetPopup();if(![...pets9.values()].some(x=>x.c.kind==='bunny')){data.pet.extraCompanions.push({id:'test-bunny',kind:'bunny',hat:'signature'});sync9();}const p=[...pets9.values()].find(x=>x.c.kind==='bunny');if(!p)throw Error('Missing bunny');p.c.hat='signature';updateVisual9(p);wake9(p);set9(p,innerWidth*.5,limits9().y);glide9(p,innerWidth*(direction<0?.2:.8),limits9().y,5000,'walk');},stop:()=>{const p=[...pets9.values()].find(x=>x.c.kind==='bunny');p.motion=null;pose9(p,'idle',3000);},pose:()=>{const p=[...pets9.values()].find(x=>x.c.kind==='bunny');pose9(p,'sleep',3000);}};"
   pos=code.rfind('})();');assert pos>=0;code=code[:pos]+hook+code[pos:]
  return '<script>'+code.replace('</script','<\\/script')+'</script>'
 html=re.sub(r'<script src="([^"]+)"></script>',script,html)
 html=html.replace('<head>','<head><base href="http://bp28.local/"><script>const _store=new Map; Object.defineProperty(window,"localStorage",{value:{getItem:k=>_store.get(k)??null,setItem:(k,v)=>_store.set(k,String(v)),removeItem:k=>_store.delete(k)}});</script>')
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(1200)
 # Confirm actual CSS sprite frames, mirroring, movement, idle/sleep and reduced motion.
 page.emulate_media(reduced_motion='no-preference')
 for direction in [-1,1]:
  page.evaluate('(d)=>__walkTest.start(d)',direction)
  visual=page.locator('.v9-companion .v9-visual[data-kind="bunny"]').first
  walker=visual.locator('..');anim=visual.locator('.animal-animated')
  assert walker.get_attribute('data-pose')=='walk'
  assert '/bunny/poses/walk.png?v=44' in anim.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  assert visual.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  assert visual.evaluate('(e)=>getComputedStyle(e).transform').startswith(f'matrix({direction},')
  assert anim.evaluate('(e)=>getComputedStyle(e).animationDuration')=='0.62s'
  assert visual.locator('.v9-hat').evaluate('(e)=>getComputedStyle(e).visibility')=='hidden'
  x=walker.evaluate('(e)=>e.getBoundingClientRect().x');frames=set()
  for _ in range(20):
   frames.add(anim.evaluate('(e)=>getComputedStyle(e).backgroundPosition'));page.wait_for_timeout(49)
  assert len(frames)==4,frames
  assert (walker.evaluate('(e)=>e.getBoundingClientRect().x')-x)*direction>0
  print('OK marcha',direction,frames)
  page.evaluate('()=>__walkTest.stop()')
  assert walker.get_attribute('data-pose')=='idle'
  assert visual.locator('.v9-hat').evaluate('(e)=>getComputedStyle(e).visibility')=='visible'
 page.evaluate('()=>__walkTest.start(1)')
 page.emulate_media(reduced_motion='reduce')
 assert anim.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
 page.evaluate('()=>__walkTest.pose()')
 assert '/bunny/poses/sleep.png?v=44' in anim.evaluate('(e)=>getComputedStyle(e).backgroundImage')
 assert page.locator('.bp24-room-actor .bp26-actor-sheet').count()==8
 assert page.evaluate('BP.art.illustratedWalkKinds.join()')=='rat,cat,dog,bunny'
 assert page.evaluate('BP.art.illustratedFlightKinds.length')==6
 assert page.evaluate('BP.art.restingKinds.length')==20
 assert not errors,errors
 assert not missing,missing
 print('OK: movimiento reducido, reposo, sueño, ocho habitaciones, sin errores ni recursos ausentes')
 browser.close()
