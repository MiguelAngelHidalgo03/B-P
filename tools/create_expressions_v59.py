"""Author V59 local facial variants from approved PNGs (no browser dependency)."""
from pathlib import Path
import argparse
import cv2
import numpy as np
from PIL import Image, ImageDraw
from create_blinks_v55 import EYES
ROOT=Path(__file__).resolve().parents[1]
KINDS=('rat','bird','cat','dog','guinea','bunny')
NAMES=('neutral','happy','curious','surprised')

def happy(src,eyes):
    rgb=np.array(src.convert('RGB')); alpha=np.array(src.getchannel('A'))
    mask=np.zeros(alpha.shape,np.uint8)
    for x,y,rx,ry,angle,_ in eyes: cv2.ellipse(mask,(x,y),(rx,ry),angle,0,360,255,-1)
    mask[alpha<250]=0
    fill=cv2.inpaint(rgb,mask,5,cv2.INPAINT_TELEA)
    noise=rgb.astype(np.float32)-cv2.GaussianBlur(rgb,(0,0),1.2).astype(np.float32)
    fill=np.clip(fill.astype(np.float32)+np.roll(noise,31,axis=0)*.55,0,255).astype(np.uint8)
    rgb[mask>0]=fill[mask>0]
    result=Image.fromarray(np.dstack((rgb,alpha)),'RGBA')
    s=4; overlay=Image.new('RGBA',(512*s,512*s)); draw=ImageDraw.Draw(overlay)
    for x,y,rx,ry,angle,color in eyes:
        t=np.linspace(-1,1,29); lx=t*rx*.76; ly=ry*.10-ry*.37*(1-t*t); a=np.deg2rad(angle)
        pts=[(round((x+u*np.cos(a)-v*np.sin(a))*s),round((y+u*np.sin(a)+v*np.cos(a))*s)) for u,v in zip(lx,ly)]
        draw.line(pts,fill=(*color,245),width=max(2,round(rx*.20))*s,joint='curve')
    result=Image.alpha_composite(result,overlay.resize((512,512),Image.Resampling.LANCZOS));result.putalpha(src.getchannel('A'))
    return result

def gaze(src,eyes,surprise=False):
    # Smooth bounded inverse warp: no cut-out eyes, seams, or silhouette shifts.
    rgb=np.array(src.convert('RGB')); alpha=np.array(src.getchannel('A'))
    yy,xx=np.mgrid[:512,:512].astype(np.float32); mx=xx.copy();my=yy.copy()
    for x,y,rx,ry,angle,_ in eyes:
        a=np.deg2rad(angle); dx=xx-x;dy=yy-y
        u=dx*np.cos(a)+dy*np.sin(a);v=-dx*np.sin(a)+dy*np.cos(a)
        r=np.sqrt((u/(rx*1.65))**2+(v/(ry*1.65))**2)
        weight=np.clip((1-r)/.42,0,1);weight=weight*weight*(3-2*weight)
        # Avoid pulling pixels across the original outline.
        edge=cv2.distanceTransform((alpha>250).astype(np.uint8),cv2.DIST_L2,3)
        weight*=np.clip((edge-2)/8,0,1)
        if surprise:
            mx-=dx*.18*weight;my-=dy*.25*weight
        else:
            mx-=rx*.20*weight;my+=ry*.21*weight
    out=cv2.remap(rgb,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    out[alpha==0]=rgb[alpha==0]
    return Image.fromarray(np.dstack((out,alpha)),'RGBA')

def build(kind):
    src=Image.open(ROOT/'assets/art/chibi/animals'/kind/'portrait/idle.png').convert('RGBA')
    eyes=EYES[kind]; frames=[src,happy(src,eyes),gaze(src,eyes),gaze(src,eyes,True)]
    atlas=Image.new('RGBA',(2048,512))
    for i,f in enumerate(frames):atlas.paste(f,(512*i,0))
    return atlas,frames

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);args=p.parse_args();args.output.mkdir(parents=True,exist_ok=True)
    for k in KINDS:build(k)[0].save(args.output/(k+'.png'))
