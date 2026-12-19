from pathlib import Path
import tempfile,zipfile,re,mimetypes,json,sys,os
from urllib.parse import unquote,urlparse
from playwright.sync_api import sync_playwright
new=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2: raise SystemExit('Uso: python tests/migration_v26_v28.py ruta/ByP.zip')
with tempfile.TemporaryDirectory() as td:
 old=Path(td)
 with zipfile.ZipFile(sys.argv[1]) as z:
  for i in z.infolist():
   p=Path(i.filename).parts[1:]
   if not p or '.git' in p or i.is_dir():continue
   d=old.joinpath(*p);d.parent.mkdir(parents=True,exist_ok=True);d.write_bytes(z.read(i))
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']); errors=[]
  def openapp(root,initial=None):
   page=b.new_page(viewport={'width':1440,'height':1000});page.on('pageerror',lambda e:errors.append(str(e)))
   host='old.local' if root==old else 'new.local'
   def route(req):
    u=urlparse(req.request.url);f=root/unquote(u.path.lstrip('/'))
    if u.hostname==host and f.is_file():req.fulfill(path=f,content_type=mimetypes.guess_type(f.name)[0] or 'application/octet-stream')
    else:req.abort()
   page.route('**/*',route)
   h=(root/'app.html').read_text()
   def css(m):
    f=root/m.group(1).split('?')[0];code=f.read_text()
    code=re.sub(r'url\(\s*["\']?([^\)"\']+)["\']?\s*\)',lambda n:'url("'+('http://'+host+'/'+str((f.parent/n.group(1).split('?')[0]).resolve().relative_to(root)) if not n.group(1).startswith(('data:','http','#')) else n.group(1))+'")',code)
    return '<style>'+code+'</style>'
   h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',css,h)
   h=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+(root/m.group(1).split('?')[0]).read_text().replace('</script','<\\/script')+'</script>',h)
   h=h.replace('<head>',f'<head><base href="http://{host}/"><script>const _store=new Map({json.dumps(list(initial.items()) if initial else [])}); Object.defineProperty(window,"localStorage",{{value:{{getItem:k=>_store.get(k)??null,setItem:(k,v)=>_store.set(k,String(v)),removeItem:k=>_store.delete(k)}}}});</script>')
   page.set_content(h,wait_until='domcontentloaded');page.wait_for_timeout(500);return page
  page=openapp(old);data=page.evaluate("JSON.parse(localStorage.getItem('nuestro-rincon-v3'))");page.close()
  # Insert representative saved records into the actual V26-generated schema, not private user data.
  data['groceries'].append({'id':'migration-grocery','title':'Conservar yogur','quantity':'8','done':False,'frequency':'weekly'})
  data['finance']['miguel']['rows'].append({'id':'migration-money','title':'Conservar gasto','date':'2026-12-10','category':'Otros','type':'Gastos','amount':7.45,'method':'Tarjeta'})
  data['bp22']['prefs23']['names']['maria']='María prueba'
  data['bp22']['prefs23']['avatars']['miguel']='pigeon'
  data['bp22']['prefs23']['scenery25']['miguel']='beach'
  data['bp22'].setdefault('boards23',{})['maria']={'selected':'notes','items':[{'id':'notes','name':'Ideas prueba','board':{'notes':[],'zoom':0.8}}]}
  data['study']['sessions'].append({'id':'migration-study','date':'2026-12-10','title':'Estudio prueba','minutes':60})
  data['pet']['name']='Mochi prueba'
  page=openapp(new,{'nuestro-rincon-v3':json.dumps(data,ensure_ascii=False)})
  out=page.evaluate("JSON.parse(localStorage.getItem('nuestro-rincon-v3'))")
  assert any(x['id']=='migration-grocery' for x in out['groceries'])
  assert any(x['id']=='migration-money' and x['amount']==7.45 for x in out['finance']['miguel']['rows'])
  assert out['bp22']['prefs23']['names']['maria']=='María prueba'
  assert out['bp22']['prefs23']['avatars']['miguel']=='pigeon'
  assert out['bp22']['prefs23']['scenery25']['miguel']=='beach'
  assert out['bp22']['boards23']['maria']['items'][0]['name']=='Ideas prueba'
  assert any(x['id']=='migration-study' for x in out['study']['sessions'])
  assert out['pet']['name']=='Mochi prueba'
  assert not errors,errors
  print('Migración V26 → V28: OK (compra, dinero, nombres, avatar, paisaje, pizarra, estudio, mascota; esquema V26 generado con almacenamiento simulado).')
  b.close()
