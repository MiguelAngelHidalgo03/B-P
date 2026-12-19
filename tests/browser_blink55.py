"""Verify V55–V57 blink rendering in the production companion and room renderers."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import mimetypes,os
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
   hook="window.__walkTest={plan:(kind,y,roll,vertical)=>roamPlan9({c:{kind},y},limits9(),roll,vertical),floor:()=>limits9().y,move:(y,pose,ms)=>{const p=pets9.get('walk-test');glide9(p,p.x,y,ms,pose);},start:(kind,direction)=>{closePetPopup();let c=data.pet.extraCompanions.find(x=>x.id==='walk-test');if(!c){c={id:'walk-test',kind,hat:'signature'};data.pet.extraCompanions.push(c);}c.kind=kind;sync9();const p=pets9.get('walk-test');if(!p)throw Error('Missing test companion');p.c.hat='signature';p.button.dataset.walkTest='true';updateVisual9(p);wake9(p);set9(p,innerWidth*.5,limits9().y);glide9(p,innerWidth*(direction<0?.2:.8),limits9().y,5000,'walk');},stop:()=>{const p=pets9.get('walk-test');p.motion=null;pose9(p,'idle',3000);},sleep:()=>{const p=pets9.get('walk-test');p.motion=null;pose9(p,'sleep',3000);}};"
   pos=code.rfind('})();');assert pos>=0;code=code[:pos]+hook+code[pos:]
  return '<script>'+code.replace('</script','<\\/script')+'</script>'
 html=re.sub(r'<script src="([^"]+)"></script>',script,html)
 html=html.replace('<head>','<head><base href="http://bp28.local/"><script>const _store=new Map; Object.defineProperty(window,"localStorage",{value:{getItem:k=>_store.get(k)??null,setItem:(k,v)=>_store.set(k,String(v)),removeItem:k=>_store.delete(k)}});</script>')
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(900)
 assert int(page.evaluate('BP.art.version'))>=57
 assert page.evaluate('BP.art.blinkKinds')==['rat', 'bird', 'cat', 'dog', 'guinea', 'bunny', 'bear', 'sloth', 'chick', 'penguin', 'frog', 'croc', 'salamander', 'crab', 'pigeon', 'cockatiel', 'lovebird', 'owl', 'bat', 'fox']
 version=page.evaluate('BP.art.version')
 assert page.locator('.bp24-room-actor .bp26-actor-sheet').count()==8
 def phases(locator,name):
  return locator.evaluate("""(e,name)=>{e.style.setProperty('--blink-delay','0s');const a=e.getAnimations().find(x=>x.animationName===name);if(!a)throw Error('Missing '+name);a.pause();const d=a.effect.getTiming().duration;return [0,.635,.65,.67,.68].map(t=>{a.currentTime=d*t;const s=getComputedStyle(e);return name==='bp55-blink'?s.backgroundPosition:s.transform;});}""",name)
 for kind in os.environ.get('BP_BLINK_ONLY',','.join(page.evaluate('BP.art.blinkKinds'))).split(','):
  page.emulate_media(reduced_motion='no-preference')
  page.evaluate('k=>{__walkTest.start(k,1);__walkTest.stop()}',kind)
  w=page.locator('[data-walk-test=true]');a=w.locator('.animal-animated');v=w.locator('.v9-visual')
  assert a.get_attribute('data-blink')=='true'
  assert f'/{kind}/poses/blink.png?v={version}' in a.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  assert phases(a,'bp55-blink')==['0px 0px','33.3333% 0px','66.6667% 0px','33.3333% 0px','0px 0px'], (kind,phases(a,'bp55-blink'))
  assert v.locator('.v9-hat').evaluate('(e)=>getComputedStyle(e).visibility')=='visible'
  page.evaluate("""k=>{document.querySelector('#blink-test-room')?.remove();const host=document.createElement('div');host.id='blink-test-room';host.className='bp24-room editor';host.style.cssText='position:fixed;left:100px;top:100px;width:400px;height:300px;pointer-events:none;z-index:9999';host.innerHTML='<span class="bp24-room-actor idle">'+BP.nature.roomActor(k,'idle','attic')+'</span>';document.body.append(host);}""",kind)
  room=page.locator('#blink-test-room .bp26-actor-sheet')
  assert f'/{kind}/poses/blink.png?v={version}' in room.get_attribute('src')
  pos=phases(room,'bp55-blink-room');assert pos[0]==pos[4] and pos[1]==pos[3] and len(set(pos))==3,pos
  page.emulate_media(reduced_motion='reduce')
  assert a.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  assert a.evaluate('(e)=>getComputedStyle(e).backgroundPosition') in ['0% 0px','0px 0px']
  assert room.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  page.emulate_media(reduced_motion='no-preference')
  page.evaluate('k=>__walkTest.start(k,-1)',kind)
  assert f'/{kind}/poses/walk.png?v={version}' in a.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  page.evaluate('()=>__walkTest.sleep()')
  assert f'/{kind}/poses/sleep.png?v={version}' in a.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  if kind in page.evaluate('BP.art.illustratedFlightKinds'):
   page.evaluate("()=>__walkTest.move(__walkTest.floor()-100,'fly',900)")
   assert f'/{kind}/poses/flight.png?v={version}' in a.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  print('OK',kind,'blink phases, idle room, reduced motion, gait, sleep',flush=True)
 assert not errors,errors
 assert not missing,missing
 print('OK no JS errors or local missing resources',flush=True)
 browser.close()
