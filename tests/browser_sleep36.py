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
   hook="window.__restTest={shuffle:()=>{const old=Math.random;try{Math.random=()=>.99;bp24.shufflePets();}finally{Math.random=old;}render();},add:()=>{closePetPopup();data.pet.extraCompanions=['salamander','crab','bat','chick'].map(kind=>({id:'test-'+kind,kind,hat:'signature'}));sync9();}};"
   pos=code.rfind('})();');assert pos>=0;code=code[:pos]+hook+code[pos:]
  return '<script>'+code.replace('</script','<\\/script')+'</script>'
 html=re.sub(r'<script src="([^"]+)"></script>',script,html)
 html=html.replace('<head>','<head><base href="http://bp28.local/"><script>const _store=new Map; Object.defineProperty(window,"localStorage",{value:{getItem:k=>_store.get(k)??null,setItem:(k,v)=>_store.set(k,String(v)),removeItem:k=>_store.delete(k)}});</script>')
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(1200)
 # Verify the completed sleeping art is actually used in the two resting rooms.
 sleepers=page.locator('.bp24-room:is([data-room=living],[data-room=bed]) .bp24-room-actor.sleep')
 # Force the room lottery to exercise new species, not only the V32 group.
 page.evaluate('() => __restTest.shuffle()');page.wait_for_timeout(450)
 sleepers=page.locator('.bp24-room:is([data-room=living],[data-room=bed]) .bp24-room-actor.sleep')
 assert sleepers.count()==2
 kinds=sleepers.locator('[data-animal]').evaluate_all('(xs)=>xs.map(x=>x.dataset.animal)')
 assert set(kinds)<=set(['salamander','crab','bat','chick']),kinds
 assert len(set(kinds))==2 and set(kinds)<=set(['rat','bird','cat','dog','pigeon','cockatiel','lovebird','guinea','bear','sloth','bunny','fox','owl','penguin','croc','frog','salamander','crab','bat','chick']),kinds
 assert sleepers.locator('img').evaluate_all('(xs)=>xs.every(x=>x.complete && x.naturalWidth===2048 && x.src.includes("/poses/sleep.png?v=36"))')
 assert sleepers.evaluate_all('(xs)=>xs.every(x=>getComputedStyle(x).animationName==="none")')
 actor=sleepers.locator('img').first
 frames=set()
 for _ in range(5):
  frames.add(actor.evaluate('(e)=>getComputedStyle(e).transform'));page.wait_for_timeout(920)
 assert len(frames)>=3,frames
 # Night theme: the roaming animals load the new atlas, not the awake portrait.
 if page.locator('body').get_attribute('data-theme')!='night':page.locator('#themeButton').click()
 page.locator('#ratWalker[data-pose=sleep]').wait_for(timeout=10000)
 rat=page.locator('#ratWalker .animal-animated')
 assert '/rat/poses/sleep.png?v=36' in rat.evaluate('(e)=>getComputedStyle(e).backgroundImage')
 page.screenshot(path=str(out/'sleep36.png'))
 # Add cat through the actual management interface and select the "Tumbarse" action.
 page.locator('#sideNav [data-action="pet-manage25"]').first.click()
 page.locator('#modalOverlay [data-action="pet-add25"][data-id="cat"]').click()
 page.locator('#activeForm [type=submit]').click()
 cat=page.locator('.v9-companion button:has(.v9-visual[data-kind="cat"])')
 cat.click();page.locator('#ratPopup [data-action="pet-special9"]').click()
 assert cat.get_attribute('data-pose')=='special'
 assert '/cat/poses/special.png?v=36' in cat.locator('.animal-animated').evaluate('(e)=>getComputedStyle(e).backgroundImage')
 # Exercise all four newly illustrated species in the same roaming runtime.
 page.evaluate('() => __restTest.add()')
 for kind in ['salamander','crab','bat','chick']:
  walker=page.locator(f'.v9-companion button:has(.v9-visual[data-kind="{kind}"])')
  page.wait_for_function("kind=>document.querySelector('[data-pet-id=test-'+kind+'] button')?.dataset.pose==='sleep'",arg=kind,timeout=10000)
  vis=walker.locator('.v9-visual');anim=walker.locator('.animal-animated')
  assert f'/{kind}/poses/sleep.png?v=36' in anim.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  assert vis.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  assert anim.evaluate('(e)=>getComputedStyle(e).animationDuration')=='3.6s'
  assert walker.locator('.v9-hat').evaluate('(e)=>getComputedStyle(e).visibility')=='hidden'
  pos=walker.evaluate('(e)=>[e.getBoundingClientRect().x,e.getBoundingClientRect().y]')
  page.wait_for_timeout(300)
  assert pos==walker.evaluate('(e)=>[e.getBoundingClientRect().x,e.getBoundingClientRect().y]')
 page.screenshot(path=str(out/'sleep36-all.png'))
 page.emulate_media(reduced_motion='reduce')
 assert page.locator('[data-pet-id=test-chick] .animal-animated').evaluate('(e)=>getComputedStyle(e).animationName')=='none'
 assert not errors,errors
 assert not missing,missing
 print('OK: new resting actors, 4-frame breathing, all 4 new roaming sleepers, fixed positions, hidden hats, reduced motion, cat lying action',kinds,frames)
 browser.close()
