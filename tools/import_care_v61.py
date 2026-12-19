"""Import the 4x3 V61 action sheet (one drawn pose per action).
Generate subtle raster motion around the face; bowls and food stay stationary.
Usage: python tools/import_care_v61.py SOURCE.png OUTPUT_DIRECTORY
"""
from pathlib import Path
import argparse
import numpy as np
import cv2
from PIL import Image, ImageDraw

KINDS=('rat','bird','cat','dog')
ACTIONS=('eat','drink','sniff')
ROWS=(0,280,510,760,1024)
# Per-cell face centers in native sheet coordinates; radius limits motion above the food.
FACE={
 'rat':((350,174,55,45),(339,184,54,34),(379,207,54,39)),
 'bird':((354,100,48,46),(333,123,54,34),(350,143,54,36)),
 'cat':((333,150,62,43),(347,154,60,37),(360,164,58,43)),
 'dog':((319,175,60,38),(322,170,59,35),(354,180,61,44)),
}
CYCLE={'eat':640,'drink':840,'sniff':720}

def build(sheet,kind,action):
 i,j=KINDS.index(kind),ACTIONS.index(action)
 crop=sheet.crop((j*512,ROWS[i],(j+1)*512,ROWS[i+1])).convert('RGBA')
 arr=np.array(crop); arr[arr[:,:,3]<=3]=0
 crop=Image.fromarray(arr); bbox=crop.getbbox()
 if bbox is None or min(bbox[0],bbox[1],512-bbox[2],crop.height-bbox[3])<1: raise ValueError(f'empty or clipped {kind}/{action}: {bbox}')
 obj=crop.crop(bbox); scale=min(1.,456/obj.width,420/obj.height)
 obj=obj.resize((round(obj.width*scale),round(obj.height*scale)),Image.Resampling.LANCZOS)
 x=(512-obj.width)//2; y=476-obj.height
 base=Image.new('RGBA',(512,512));base.alpha_composite(obj,(x,y))
 # Local remap, with a compact smooth mask. Premultiplied RGBA avoids colored fringes.
 cx,cy,rx,ry=FACE[kind][j];cx=x+(cx-bbox[0])*scale;cy=y+(cy-bbox[1])*scale;rx*=scale;ry*=scale
 Y,X=np.mgrid[:512,:512].astype('float32'); mask=np.clip(1-((X-cx)/rx)**2-((Y-cy)/ry)**2,0,1)**2
 a=np.array(base,dtype=np.float32)/255; a[:,:,:3]*=a[:,:,3:4]
 frames=[base]
 for dx,dy in [(0,2.0),(1.2,4.0),(-0.7,1.3)]:
  if action=='sniff':dx*=1.6;dy*=.55
  if action=='drink':dx*=.4;dy*=.8
  b=cv2.remap(a,X-dx*mask,Y-dy*mask,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
  b[:,:,:3]=np.divide(b[:,:,:3],b[:,:,3:4],out=np.zeros_like(b[:,:,:3]),where=b[:,:,3:4]>0)
  frames.append(Image.fromarray(np.rint(np.clip(b,0,1)*255).astype('uint8'),'RGBA'))
 atlas=Image.new('RGBA',(2048,512));
 for n,fr in enumerate(frames):atlas.paste(fr,(512*n,0))
 return atlas,frames

def main(source,out):
 sheet=Image.open(source);assert sheet.mode=='RGBA' and sheet.size==(1536,1024)
 out.mkdir(parents=True,exist_ok=True)
 contact=Image.new('RGB',(960,760),'#f1ecde');d=ImageDraw.Draw(contact)
 for i,k in enumerate(KINDS):
  for j,act in enumerate(ACTIONS):
   atlas,frames=build(sheet,k,act); dest=out/k;dest.mkdir(exist_ok=True);atlas.save(dest/(act+'.png'),optimize=True)
   x=j*320;y=i*190;d.text((x+12,y+5),k+' · '+act,fill='#493e34')
   for n,bg in enumerate(('#e8ead9','#35303d')):
    tile=Image.new('RGBA',(156,156),bg);tile.alpha_composite(frames[0].resize((156,156),Image.Resampling.LANCZOS));contact.paste(tile.convert('RGB'),(x+2+158*n,y+25))
   gifs=[]
   for fr in frames:
    tile=Image.new('RGBA',(256,256),'#e8ead9');tile.alpha_composite(fr.resize((256,256),Image.Resampling.LANCZOS));gifs.append(tile.convert('RGB'))
   gifs[0].save(dest/(act+'.gif'),save_all=True,append_images=gifs[1:],duration=CYCLE[act]//4,loop=0,disposal=2)
 contact.save(out/'contact.png')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.source,a.out)
