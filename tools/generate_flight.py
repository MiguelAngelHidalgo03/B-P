from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import math,shutil
root=Path(__file__).resolve().parents[1]
asset=root/'assets/art/chibi/animals'
# Retain the approved V26 illustrations; separate the feathered wing from the same artwork.
# Coordinates are on the 512px source canvas, not CSS display pixels.
def mask_layer(im, points):
 mask=Image.new('L',im.size);ImageDraw.Draw(mask).polygon(points,fill=255);mask=mask.filter(ImageFilter.GaussianBlur(1.3));out=im.copy();out.putalpha(ImageChops.multiply(im.getchannel('A'),mask));return out

def affine_rotate(im,angle,pivot):
 return im.rotate(angle,resample=Image.Resampling.BICUBIC,center=pivot)

def fly_sheet(kind):
 im=Image.open(asset/kind/'portrait'/'idle.png').convert('RGBA');sheet=Image.new('RGBA',(2048,512))
 if kind=='bird':
  wing=mask_layer(im,[(95,310),(133,269),(185,246),(235,242),(280,250),(319,276),(324,303),(307,324),(268,345),(213,367),(148,390),(79,390),(52,401),(58,384),(84,365),(81,345)])
  pivot=(282,277); phases=[-64,-27,34,-27]
 elif kind=='lovebird':
  wing=mask_layer(im,[(102,293),(140,258),(181,241),(226,233),(268,237),(295,256),(305,286),(295,315),(272,340),(230,354),(174,372),(114,390),(66,408),(41,403),(67,379),(89,350),(81,344)])
  pivot=(268,272); phases=[-68,-29,36,-29]
 else:
  # The bat has two independently hinged membranes and a stationary head.
  left=mask_layer(im,[(35,150),(220,150),(223,246),(199,302),(153,363),(105,346),(62,307),(20,230)])
  right=mask_layer(im,[(283,152),(480,148),(493,270),(419,325),(363,357),(324,306),(284,256)])
  body=mask_layer(im,[(200,225),(225,248),(255,269),(278,262),(307,230),(331,252),(357,312),(376,365),(347,433),(300,466),(208,466),(147,409),(141,363),(174,310)])
  for i,a in enumerate([20,1,-29,1]):
   frame=Image.new('RGBA',(512,512));frame.alpha_composite(affine_rotate(left,a,(194,300)));frame.alpha_composite(affine_rotate(right,-a,(327,300)));frame.alpha_composite(body);sheet.alpha_composite(frame,(i*512,0))
  return sheet
 # The stationary folded wing remains behind the lifted near wing, like the far wing.
 for i,a in enumerate(phases):
  frame=im.copy();layer=affine_rotate(wing,a,pivot);frame.alpha_composite(layer);sheet.alpha_composite(frame,(i*512,0))
 return sheet
for k in ['bird','pigeon','cockatiel','lovebird','owl','bat']:
 p=asset/k/'poses'/'flight.png';p.parent.mkdir(parents=True,exist_ok=True)
 if k in ['bird','lovebird','bat']:fly_sheet(k).save(p,optimize=True)
 else:
  if not p.exists(): raise FileNotFoundError(f'Conservar hoja de vuelo aprobada para {k}: {p}')
# contact sheet with 4 frames at a practical size
from PIL import ImageFont
preview=Image.new('RGB',(960,6*150),'#292337');draw=ImageDraw.Draw(preview)
for i,k in enumerate(['bird','pigeon','cockatiel','lovebird','owl','bat']):
 im=Image.open(asset/k/'poses'/'flight.png');w,h=im.size
 draw.text((12,i*150+12),k,fill='#eee5d9')
 for j in range(4):
  p=im.crop((j*w//4,0,(j+1)*w//4,h));p.thumbnail((132,132));preview.paste(p,(155+j*187,i*150+9),p)
preview.save(root/'documentacion'/'referencias'/'vuelo_prueba.png')
