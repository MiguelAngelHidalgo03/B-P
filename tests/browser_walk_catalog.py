"""Exercise all integrated illustrated walks; does not modify production code.
Run after adding an approved atlas, its cadence and registry entry.
"""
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
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(1200)
 # Baseline plus any newly integrated species with a declared test cadence.
 cadences={'rat':.60,'cat':.64,'dog':.68,'bunny':.62,'guinea':.70,'frog':.72,'crab':.60,'penguin':.76,'croc':.80,'salamander':.74,'bear':.84,'sloth':1.20,'fox':.64,'chick':.52,'bird':.56,'pigeon':.66,'cockatiel':.68,'lovebird':.62,'owl':.80,'bat':.76}
 version,kinds=page.evaluate('()=>[BP.art.version,BP.art.illustratedWalkKinds]')
 assert {'rat','cat','dog','bunny','guinea','frog','crab','penguin','croc','salamander','bear','sloth','fox','chick'}<=set(kinds)
 assert int(version)>=54
 assert len(kinds)==20
 assert len(kinds)==len(set(kinds))
 assert all(k in cadences for k in kinds), 'Add expected cadence for new species'
 assert page.locator('.bp24-room-actor .bp26-actor-sheet').count()==8
 def frames_for(locator, prop, duration):
  import time
  end=time.monotonic()+duration*3
  # Allow up to three cycles for loaded browsers; stop once all four steps are observed.
  frames=set()
  while time.monotonic()<end and len(frames)<4:
   frames.add(locator.evaluate('(e,p)=>getComputedStyle(e)[p]',prop))
   page.wait_for_timeout(32)
  return frames
 requested=set(os.environ.get("BP_WALK_ONLY", "").split(","))-{ "" }
 assert requested<=set(kinds),requested
 tested=[k for k in kinds if not requested or k in requested]
 for kind in tested:
  page.emulate_media(reduced_motion='no-preference')
  duration=f'{cadences[kind]:g}s'
  for direction in [-1,1]:
   page.evaluate('([k,d])=>__walkTest.start(k,d)',[kind,direction])
   walker=page.locator('[data-walk-test=true]')
   visual=walker.locator('.v9-visual')
   anim=visual.locator('.animal-animated')
   assert visual.get_attribute('data-kind')==kind
   assert walker.get_attribute('data-pose')=='walk'
   assert f'/{kind}/poses/walk.png?v={version}' in anim.evaluate('(e)=>getComputedStyle(e).backgroundImage')
   assert visual.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
   assert visual.evaluate('(e)=>getComputedStyle(e).transform').startswith(f'matrix({direction},')
   assert anim.evaluate('(e)=>getComputedStyle(e).animationDuration')==duration
   assert visual.locator('.v9-hat').evaluate('(e)=>getComputedStyle(e).visibility')=='hidden'
   x=walker.evaluate('(e)=>e.getBoundingClientRect().x')
   positions=frames_for(anim,'backgroundPosition',cadences[kind])
   assert len(positions)==4,(kind,direction,positions)
   assert (walker.evaluate('(e)=>e.getBoundingClientRect().x')-x)*direction>0
   page.evaluate('()=>__walkTest.stop()')
   assert walker.get_attribute('data-pose')=='idle'
   assert visual.locator('.v9-hat').evaluate('(e)=>getComputedStyle(e).visibility')=='visible'
  # Render a deterministic room actor with the real production renderer and CSS.
  page.evaluate("""(k)=>{document.querySelector('#walk-room-test')?.remove();const host=document.createElement('div');host.id='walk-room-test';host.className='bp24-room editor';host.style.cssText='position:fixed;left:100px;top:100px;width:400px;height:300px;pointer-events:none;z-index:9999';host.innerHTML='<span class="bp24-room-actor walk">'+BP.nature.roomActor(k,'walk','attic')+'</span>';document.body.append(host);} """,kind)
  room=page.locator('#walk-room-test .bp26-actor-sheet')
  assert f'/{kind}/poses/walk.png?v={version}' in room.get_attribute('src')
  assert room.evaluate('(e)=>getComputedStyle(e).animationDuration')==duration
  room_frames=frames_for(room,'transform',cadences[kind])
  assert len(room_frames)==4,(kind,room_frames)
  page.evaluate('k=>__walkTest.start(k,1)',kind)
  page.emulate_media(reduced_motion='reduce')
  assert anim.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  assert room.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  page.evaluate('()=>__walkTest.sleep()')
  assert f'/{kind}/poses/sleep.png?v={version}' in anim.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  if kind in ['bird','pigeon','cockatiel','lovebird','owl','bat']:
   page.emulate_media(reduced_motion='no-preference')
   page.evaluate("()=>__walkTest.move(__walkTest.floor()-100,'fly',900)")
   assert walker.get_attribute('data-pose')=='fly'
   assert f'/{kind}/poses/flight.png?v={version}' in anim.evaluate('(e)=>getComputedStyle(e).backgroundImage')
   page.wait_for_timeout(1050)
   page.evaluate("()=>__walkTest.move(__walkTest.floor(),'fly',800)")
   page.wait_for_timeout(950)
   assert walker.get_attribute('data-pose')=='idle'
   page.evaluate('k=>__walkTest.start(k,1)',kind)
   assert f'/{kind}/poses/walk.png?v={version}' in anim.evaluate('(e)=>getComputedStyle(e).backgroundImage')
   page.evaluate('()=>__walkTest.stop()')
  page.evaluate("document.querySelector('#walk-room-test').remove()")
  print('OK',kind,duration,'4 frames in both directions and room, idle, sleep, reduced motion')
 # V53: actual autonomous planning uses the ground gait only on the floor.
 for kind in ['bird','pigeon','cockatiel','lovebird','owl','bat']:
  assert page.evaluate('k=>__walkTest.plan(k,__walkTest.floor(),.1,.1)',kind)['pose']=='walk'
  assert page.evaluate('k=>__walkTest.plan(k,__walkTest.floor(),.9,.1)',kind)['pose']=='fly'
  landing=page.evaluate('k=>[__walkTest.plan(k,__walkTest.floor()-100,.1,.1),__walkTest.floor()]',kind)
  assert landing[0]=={'pose':'fly','y':landing[1]}
  assert page.evaluate('k=>__walkTest.plan(k,__walkTest.floor()-100,.9,.1)',kind)['pose']=='fly'
 assert page.evaluate('()=>__walkTest.plan("rat",__walkTest.floor(),.1,.1)')['pose']=='walk'
 print('OK ground/flight planning and landing for all six flyers')
 assert page.evaluate('BP.art.illustratedFlightKinds.length')==6
 assert page.evaluate('BP.art.restingKinds.length')==20
 assert not errors,errors
 assert not missing,missing
 print('OK',len(tested),'tested illustrated locomotions; no JS errors or missing resources')
 browser.close()
