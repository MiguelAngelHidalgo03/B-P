"""Import the three-species V64 sheet, preserving native resolution and transparent margins."""
from pathlib import Path
import argparse
import cv2
import numpy as np
from PIL import Image, ImageDraw
from import_care_v61 import ACTIONS,CYCLE
KINDS=('frog','croc','salamander')
COLS=(0,510,995,1536)
ROWS=(0,350,695,1024)
# Absolute source coordinates; motion centered on muzzle, not the bowl.
FACE={
 'frog':((356,193,44,31),(838,233,38,21),(1382,285,38,26)),
 'croc':((408,512,42,27),(880,579,38,19),(1435,611,35,23)),
 'salamander':((414,858,41,27),(864,904,35,20),(1414,935,35,22)),
}

def build(sheet,kind,action):
 i,j=KINDS.index(kind),ACTIONS.index(action)
 left,top=COLS[j],ROWS[i]
 crop=sheet.crop((left,top,COLS[j+1],ROWS[i+1])).convert('RGBA')
 arr=np.array(crop); arr[arr[:,:,3]<=3]=0
 crop=Image.fromarray(arr);bbox=crop.getbbox()
 if bbox is None or min(bbox[0],bbox[1],crop.width-bbox[2],crop.height-bbox[3])<1:raise ValueError(f'empty or clipped {kind}/{action}: {bbox}')
 obj=crop.crop(bbox);scale=min(1.,456/obj.width,420/obj.height)
 obj=obj.resize((round(obj.width*scale),round(obj.height*scale)),Image.Resampling.LANCZOS)
 x=(512-obj.width)//2;y=476-obj.height
 base=Image.new('RGBA',(512,512));base.alpha_composite(obj,(x,y))
 cx,cy,rx,ry=FACE[kind][j];cx=x+(cx-left-bbox[0])*scale;cy=y+(cy-top-bbox[1])*scale;rx*=scale;ry*=scale
 Y,X=np.mgrid[:512,:512].astype('float32');mask=np.clip(1-((X-cx)/rx)**2-((Y-cy)/ry)**2,0,1)**2
 a=np.array(base,dtype=np.float32)/255;a[:,:,:3]*=a[:,:,3:4]
 frames=[base]
 for dx,dy in [(0,2.0),(1.2,4.0),(-0.7,1.3)]:
  if action=='sniff':dx*=1.6;dy*=.55
  if action=='drink':dx*=.4;dy*=.8
  b=cv2.remap(a,X-dx*mask,Y-dy*mask,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
  b[:,:,:3]=np.divide(b[:,:,:3],b[:,:,3:4],out=np.zeros_like(b[:,:,:3]),where=b[:,:,3:4]>0)
  frames.append(Image.fromarray(np.rint(np.clip(b,0,1)*255).astype('uint8'),'RGBA'))
 atlas=Image.new('RGBA',(2048,512))
 for n,fr in enumerate(frames):atlas.paste(fr,(512*n,0))
 return atlas,frames

def main(source,out):
 sheet=Image.open(source);assert sheet.mode=='RGBA' and sheet.size==(1536,1024)
 out.mkdir(parents=True,exist_ok=True)
 contact=Image.new('RGB',(960,570),'#f1ecde');d=ImageDraw.Draw(contact)
 all_frames={}
 for i,k in enumerate(KINDS):
  for j,act in enumerate(ACTIONS):
   atlas,frames=build(sheet,k,act);dest=out/k;dest.mkdir(exist_ok=True);atlas.save(dest/(act+'.png'),optimize=True);all_frames[k,act]=frames
   x=j*320;y=i*190;d.text((x+12,y+5),k+' / '+act,fill='#493e34')
   for n,bg in enumerate(('#e8ead9','#35303d')):
    tile=Image.new('RGBA',(156,156),bg);tile.alpha_composite(frames[0].resize((156,156),Image.Resampling.LANCZOS));contact.paste(tile.convert('RGB'),(x+2+158*n,y+25))
   gifs=[]
   for fr in frames:
    tile=Image.new('RGBA',(256,256),'#e8ead9');tile.alpha_composite(fr.resize((256,256),Image.Resampling.LANCZOS));gifs.append(tile.convert('RGB'))
   gifs[0].save(dest/(act+'.gif'),save_all=True,append_images=gifs[1:],duration=CYCLE[act]//4,loop=0,disposal=2)
 contact.save(out/'contact.png')
 # 40ms samples, per-action cadence, 4.8 second preview.
 preview=[]
 for t in range(0,4800,80):
  canvas=Image.new('RGB',(768,600),'#e8ead9');draw=ImageDraw.Draw(canvas)
  for i,k in enumerate(KINDS):
   for j,act in enumerate(ACTIONS):
    fr=all_frames[k,act][(t*4//CYCLE[act])%4].resize((182,182),Image.Resampling.LANCZOS)
    x=j*256;y=i*200;draw.text((x+12,y+5),k+' / '+act,fill='#493e34');canvas.paste(fr,(x+37,y+16),fr)
  preview.append(canvas)
 preview[0].save(out/'preview.gif',save_all=True,append_images=preview[1:],duration=80,loop=0,disposal=2)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.source,a.out)
