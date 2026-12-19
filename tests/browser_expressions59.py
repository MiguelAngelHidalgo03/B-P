"""V60: real roaming renderer, action routing, pose expiry and regression."""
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
   hook="""window.__exprTest={setup:(kind)=>{closePetPopup();let c=data.pet.extraCompanions.find(x=>x.id==='expr-test');if(!c){c={id:'expr-test',kind,hat:'signature'};data.pet.extraCompanions.push(c);}c.kind=kind;sync9();const p=pets9.get('expr-test');p.motion=null;p.drag=null;p.meet=null;wake9(p);set9(p,Math.round(innerWidth*.7),limits9().y);pose9(p,'idle');p.next=Date.now()+60000;return p.c.kind;},react:(kind,ms=1000)=>reaction9(pets9.get('expr-test'),kind,ms),pose:(pose,ms=0)=>{const p=pets9.get('expr-test');p.motion=null;pose9(p,pose,ms);},ground:(yes)=>{const p=pets9.get('expr-test');set9(p,p.x,limits9().y-(yes?0:100));},state:()=>pets9.get('expr-test').pose,open:()=>gardenAction('rat-popup','expr-test'),mimo:()=>gardenAction('pet-mimo'),close:()=>closePetPopup(),roomCount:()=>document.querySelectorAll('.bp24-room-actor').length};"""
   pos=code.rfind('})();');assert pos>=0;code=code[:pos]+hook+code[pos:]
  return '<script>'+code.replace('</script','<\\/script')+'</script>'
 html=re.sub(r'<script src="([^"]+)"></script>',script,html)
 html=html.replace('<head>','<head><base href="http://bp28.local/"><script>const _store=new Map; Object.defineProperty(window,"localStorage",{value:{getItem:k=>_store.get(k)??null,setItem:(k,v)=>_store.set(k,String(v)),removeItem:k=>_store.delete(k)}});</script>')
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(900)
 assert page.evaluate('BP.art.version')=='60'
 kinds=page.evaluate('BP.art.expressionKinds');assert len(kinds)==20
 for k in kinds:
  assert page.evaluate('k=>__exprTest.setup(k)',k)==k
  w=page.locator('[data-pet-id="expr-test"] .v9-walker');a=w.locator('.animal-animated')
  assert a.get_attribute('data-expression')=='true'
  for pose,position in [('happy','33.3333% 0px'),('curious','66.6667% 0px'),('surprised','100% 0px')]:
   assert page.evaluate('p=>__exprTest.react(p,1500)',pose)
   style=a.evaluate('(e)=>{const s=getComputedStyle(e);return [s.backgroundImage,s.backgroundPosition,s.animationName]}')
   assert f'/{k}/poses/expression.png?v=60' in style[0],style
   assert style[1]==position and style[2]=='none',style
  page.evaluate('()=>__exprTest.react("happy",120)');page.wait_for_function('__exprTest.state()==="idle"',timeout=4000)
  assert 'blink.png' in a.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  page.emulate_media(reduced_motion='reduce')
  assert page.evaluate('()=>__exprTest.react("curious",500)')
  assert a.evaluate('(e)=>getComputedStyle(e).backgroundPosition')=='66.6667% 0px'
  assert a.evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  page.emulate_media(reduced_motion='no-preference')
  for pose in ['walk','sleep','drag']+(['fly'] if k in ['bird','pigeon','cockatiel','lovebird','owl','bat'] else []):
   page.evaluate('p=>__exprTest.pose(p,1500)',pose)
   expected='flight' if pose=='fly' else pose
   assert f'/{k}/poses/{expected}.png?v=60' in a.evaluate('(e)=>getComputedStyle(e).backgroundImage')
  page.evaluate('()=>__exprTest.ground(false)');assert not page.evaluate('()=>__exprTest.react("happy")')
  page.evaluate('()=>__exprTest.ground(true)')
  print('OK',k,'3 facial poses, expiry, reduced motion, other actions',flush=True)
 # Fresh test document for the real popup path, avoiding resource contention from 20 sequential atlases.
 page.close();page=ctx.new_page();page.on('pageerror',lambda e: errors.append(str(e)));page.route('**/*',route)
 page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(900)
 # Actual popup action path: surprise expires even while panel remains open.
 page.evaluate('()=>{__exprTest.setup("rat");__exprTest.open()}')
 assert page.evaluate('__exprTest.state()')=='surprised'
 page.wait_for_function('__exprTest.state()==="idle"',timeout=4000)
 assert page.evaluate('()=>{__exprTest.mimo();return __exprTest.state()}')=='love'
 page.wait_for_function('__exprTest.state()==="happy"',timeout=4500)
 page.wait_for_function('__exprTest.state()==="idle"',timeout=2500)
 assert page.evaluate('()=>__exprTest.setup("fox")')=='fox'
 assert page.evaluate('()=>__exprTest.react("happy")')
 assert page.locator('[data-pet-id="expr-test"] .animal-animated').get_attribute('data-expression') == "true"
 assert page.evaluate('__exprTest.roomCount()')==8
 assert not errors,errors
 assert not missing,missing
 print('OK popup, mimos + happy, fox reaction, 8 room actors; no errors or missing resources',flush=True)
 browser.close()
