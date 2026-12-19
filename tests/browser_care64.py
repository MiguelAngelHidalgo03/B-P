"""V64: real popup, species-specific action atlases, landing, expiry and reduced motion."""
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
   hook="""window.__careTest={setup:(kind)=>{closePetPopup();let c=data.pet.extraCompanions.find(x=>x.id==='care-test');if(!c){c={id:'care-test',kind,hat:'signature'};data.pet.extraCompanions.push(c);}c.kind=kind;sync9();const p=pets9.get('care-test');p.motion=null;p.drag=null;p.meet=null;wake9(p);set9(p,Math.round(innerWidth*.65),limits9().y);pose9(p,'idle');p.next=Date.now()+60000;return p.c.kind;},state:()=>{const p=pets9.get('care-test');return {pose:p.pose,y:p.y,floor:limits9().y,pending:p.pendingCare||null,care:bpPets.pref(p.c).care,snacks:data.pet.snacks}},open:()=>gardenAction('rat-popup','care-test'),ground:(yes)=>{const p=pets9.get('care-test');set9(p,p.x,limits9().y-(yes?0:100));},flip:(n)=>direction9(pets9.get('care-test'),n),act:(a)=>gardenAction(a,'care-test'),close:()=>closePetPopup(),pose:(pose)=>{const p=pets9.get('care-test');p.motion=null;pose9(p,pose,1500);},request:(pose)=>requestCare9(pets9.get('care-test'),pose),expire:()=>{const p=pets9.get('care-test');p.until=Date.now()-1;p.next=Date.now()+60000;},view:()=>{state.view='pets22';render();}};"""
   pos=code.rfind('})();');assert pos>=0;code=code[:pos]+hook+code[pos:]
  return '<script>'+code.replace('</script','<\\/script')+'</script>'
 html=re.sub(r'<script src="([^"]+)"></script>',script,html)
 html=html.replace('<head>','<head><base href="http://bp28.local/"><script>const _store=new Map; Object.defineProperty(window,"localStorage",{value:{getItem:k=>_store.get(k)??null,setItem:(k,v)=>_store.set(k,String(v)),removeItem:k=>_store.delete(k)}});</script>')
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(900)
 assert page.evaluate('BP.art.version')=='64'
 kinds=page.evaluate('BP.art.careKinds');assert kinds==['rat', 'bird', 'cat', 'dog', 'guinea', 'bunny', 'bear', 'sloth', 'fox', 'chick', 'frog', 'croc', 'salamander']
 for k in os.environ.get('BP_CARE_ONLY',','.join(kinds[10:])).split(','):
  assert page.evaluate('k=>__careTest.setup(k)',k)==k
  w=page.locator('[data-pet-id="care-test"] .v9-walker');a=w.locator('.animal-animated');hat=w.locator('.v9-hat')
  assert a.get_attribute('data-care-art')=='true'
  for action,pose,dur in [('pet-snack','eat','0.64s'),('pet-drink61','drink','0.84s'),('pet-sniff61','sniff','0.72s')]:
   page.evaluate('__careTest.open()');before=page.evaluate('__careTest.state()')
   assert page.locator('#ratPopup [data-action="'+action+'"]').count()==1
   page.locator('#ratPopup [data-action="'+action+'"]').click()
   after=page.evaluate('__careTest.state()');assert after['pose']==pose,(k,pose,after)
   assert after['snacks']==before['snacks']+(action=='pet-snack'),(before,after)
   assert after['care']==min(50,before['care']+3*(action=='pet-snack')),(before,after)
   style=a.evaluate('(e)=>{const s=getComputedStyle(e);return [s.backgroundImage,s.animationDuration,s.animationName]}');assert f'/{k}/poses/{pose}.png?v=64' in style[0] and style[1]==dur and style[2]=='companion-frames',style
   assert hat.evaluate('(e)=>getComputedStyle(e).visibility')=='hidden'
   positions=set()
   for _ in range(5):
    positions.add(a.evaluate('(e)=>getComputedStyle(e).backgroundPosition'));page.wait_for_timeout(145)
   assert len(positions)>=3,(k,pose,positions)
   page.emulate_media(reduced_motion='reduce');assert a.evaluate('(e)=>getComputedStyle(e).animationName')=='none';assert a.evaluate('(e)=>getComputedStyle(e).backgroundPosition')=='0px 0px'
   page.emulate_media(reduced_motion='no-preference')
   page.evaluate('()=>__careTest.flip(-20)');assert w.locator('.v9-visual').evaluate('(e)=>getComputedStyle(e).transform').startswith('matrix(-1,')
   page.evaluate('()=>__careTest.flip(20)')
   page.evaluate('__careTest.expire()');page.wait_for_function('["idle","happy"].includes(__careTest.state().pose)',timeout=3000);
   if page.evaluate('__careTest.state().pose')=='happy':page.evaluate('__careTest.expire()');page.wait_for_function('__careTest.state().pose==="idle"',timeout=3000)
   assert hat.evaluate('(e)=>getComputedStyle(e).visibility')=='visible'
  print('OK',k,'3 acciones, fotogramas, contadores, ambos sentidos, reposo, accesorios, movimiento reducido',flush=True)
 page.evaluate('()=>{__careTest.setup("crab");__careTest.open()}')
 assert page.locator('#ratPopup [data-action="pet-drink61"]').count()==0
 assert not page.evaluate('()=>__careTest.request("drink")')
 page.locator('#ratPopup [data-action="pet-snack"]').click()
 assert page.evaluate('__careTest.state().pose')=='eat'
 for a,pose in [('pet-snack','eat'),('pet-drink61','drink'),('pet-sniff61','sniff')]:
  # Set altitude, dispatch the actual popup button and read the queued state in one task.
  # Playwright's click auto-wait can otherwise sample after the 500ms landing.
  st=page.evaluate('(action)=>{__careTest.setup("bird");__careTest.ground(false);__careTest.open();document.querySelector(`#ratPopup [data-action="${action}"]`).click();return __careTest.state()}',a)
  assert st['pose']=='fly' and st['pending']==pose and st['y']<st['floor'],st
  page.wait_for_function('(p)=>__careTest.state().pose===p',arg=pose,timeout=4000)
  st=page.evaluate('__careTest.state()');assert st['y']==st['floor'] and st['pending'] is None,st
  print('OK aterrizaje antes de',pose,flush=True)
 page.emulate_media(reduced_motion='reduce');page.evaluate('()=>{__careTest.setup("bird");__careTest.ground(false);__careTest.open()}')
 page.locator('#ratPopup [data-action="pet-drink61"]').click();st=page.evaluate('__careTest.state()');assert st['pose']=='drink' and st['y']==st['floor'],st
 page.emulate_media(reduced_motion='no-preference');page.evaluate('()=>{__careTest.setup("bird");__careTest.ground(false);__careTest.open()}');page.locator('#ratPopup [data-action="pet-drink61"]').click()
 page.evaluate('()=>__careTest.pose("drag")');assert page.evaluate('__careTest.state().pending') is None
 # Real action via the dedicated pet-management modal, then natural (not forced) expiry.
 page.evaluate('()=>{__careTest.setup("rat");__careTest.view()}')
 page.locator('[data-action="pet-interact25"][data-id="care-test"]').click()
 assert page.locator('[data-action="pet-do25"][data-id="care-test:pet-drink61"]').count()==1
 page.locator('[data-action="pet-do25"][data-id="care-test:pet-sniff61"]').click()
 assert page.evaluate('__careTest.state().pose')=='sniff'
 page.wait_for_function('__careTest.state().pose==="idle"',timeout=4500)
 assert not errors,errors;assert not missing,missing
 print('OK fallback, aterrizaje, cancelación, sin errores ni recursos ausentes',flush=True)
 browser.close()
