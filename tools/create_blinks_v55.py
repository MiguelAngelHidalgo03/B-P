"""Local raster eyelid retouch, without changing any approved portrait or idle atlas.
Requires Pillow, numpy, opencv-python (authoring only). Output: four-cell PNG.
"""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
# Center, ellipse radii, tilt in degrees, eyelid color. All measured on the original 512px portrait.
EYES={
 'rat':[(308,228,19,23,0,(104,59,45)),(402,208,8,15,-26,(117,70,53))],
 'bird':[(363,184,23,20,-7,(77,46,34))],
 'cat':[(301,189,23,23,-12,(104,62,47)),(386,166,11,18,-20,(101,59,48))],
 'dog':[(315,149,21,24,0,(111,66,42)),(405,122,10,13,-30,(105,61,40))],
 # V56: measured against the unchanged approved portraits.
 'guinea':[(319,270,20,23,0,(105,53,27))],
 'bunny':[(292,253,23,23,0,(127,73,53)),(403,243,15,21,-20,(127,73,53))],
 'bear':[(242,189,22,23,0,(106,57,38)),(339,164,13,19,-18,(106,57,38))],
 'sloth':[(248,153,22,22,0,(92,52,36)),(360,130,16,20,-28,(92,52,36))],
 'chick':[(323,189,21,24,0,(132,75,29))],
 'penguin':[(258,163,24,25,-5,(96,58,50)),(366,144,14,22,-24,(96,58,50))],
 # V57: nine more species, measured against original portraits.
 'frog':[(210, 121, 51, 53, -8, (103, 68, 31)), (401, 91, 29, 43, -30, (103, 68, 31))],
 'croc':[(303, 279, 26, 25, -5, (100, 72, 37)), (366, 247, 9, 14, -30, (100, 72, 37))],
 'salamander':[(384, 261, 29, 25, -6, (102, 65, 41))],
 'crab':[(218, 306, 22, 23, 0, (125, 61, 40)), (328, 304, 23, 24, 0, (125, 61, 40))],
 'pigeon':[(351, 123, 23, 25, 0, (90, 57, 51))],
 'cockatiel':[(389, 189, 19, 21, 0, (112, 68, 39))],
 'lovebird':[(341, 155, 25, 29, 0, (111, 62, 36))],
 'owl':[(255, 160, 39, 40, 0, (111, 66, 34)), (366, 142, 23, 36, -17, (111, 66, 34))],
 'bat':[(264, 358, 15, 16, 0, (100, 58, 56)), (327, 356, 12, 15, -8, (100, 58, 56))],
}

def retouch(src, eyes, closed):
    rgb=np.array(src.convert('RGB')); alpha=np.array(src.getchannel('A'))
    mask=np.zeros(alpha.shape,np.uint8)
    for x,y,rx,ry,angle,color in eyes:
        cv2.ellipse(mask,(x,y),(rx,ry),angle,0,360,255,-1)
    mask[alpha<250]=0
    fill=cv2.inpaint(rgb,mask,5,cv2.INPAINT_TELEA)
    # Small texture residual from adjacent original pixels, to avoid a flat patch.
    noise=rgb.astype(np.float32)-cv2.GaussianBlur(rgb,(0,0),1.2).astype(np.float32)
    texture=np.roll(noise,31,axis=0)*.55
    fill=np.clip(fill.astype(np.float32)+texture,0,255).astype(np.uint8)
    result=rgb.copy(); result[mask>0]=fill[mask>0]
    result=Image.fromarray(np.dstack((result,alpha)),'RGBA')
    # For the half-blink, preserve the original eye's color and highlight, compressed vertically.
    for x,y,rx,ry,angle,color in eyes:
        if not closed:
            x0,y0,x1,y1=x-rx-3,y-ry-3,x+rx+4,y+ry+4
            box=(x0,y0,x1,y1)
            eye=src.crop(box)
            m=Image.fromarray(mask).crop(box)
            eye.putalpha(m)
            height=max(5,round(eye.height*.43))
            eye=eye.resize((eye.width,height),Image.Resampling.LANCZOS)
            # Keep lower lid fixed, so the top lid actually descends.
            result.alpha_composite(eye,(x0,y+round(ry*.58)-height//2))
        else:
            # A small hand-positioned curved eyelid, rasterized at 4x for antialiasing.
            s=4; overlay=Image.new('RGBA',(512*s,512*s)); draw=ImageDraw.Draw(overlay)
            t=np.linspace(-1,1,29); width=rx*.77; radians=np.deg2rad(angle)
            local_x=t*width; local_y=ry*.16+ry*.16*(1-t*t)
            points=[(round((x+a*np.cos(radians)-b*np.sin(radians))*s),round((y+a*np.sin(radians)+b*np.cos(radians))*s)) for a,b in zip(local_x,local_y)]
            draw.line(points,fill=(*color,240),width=max(2,round(rx*.18))*s,joint='curve')
            overlay=overlay.resize((512,512),Image.Resampling.LANCZOS)
            result=Image.alpha_composite(result,overlay)
    # Exact original alpha, including hairs and whiskers; no silhouette shifts.
    result.putalpha(src.getchannel('A'))
    return result

def fox_frames():
    """V58: use the same fox's illustrated walk eye, preserving its closed-eye portrait."""
    from PIL import ImageFilter
    d=ROOT/'assets/art/chibi/animals/fox'
    portrait=Image.open(d/'portrait/idle.png').convert('RGBA')
    walk=Image.open(d/'poses/walk.png').convert('RGBA').crop((0,0,512,512))
    rgb=np.array(portrait.convert('RGB')); alpha=np.array(portrait.getchannel('A'))
    mask=np.zeros((512,512),np.uint8)
    for center,r in [((305,233),(33,12)),((422,221),(19,12))]:
        cv2.ellipse(mask,center,r,0,0,360,255,-1)
    clean=cv2.inpaint(rgb,mask,5,cv2.INPAINT_TELEA)
    base=Image.fromarray(np.dstack((clean,alpha)))
    eye=walk.crop((320,252,370,299)); s=4
    m=Image.new('L',(50*s,47*s)); d=ImageDraw.Draw(m)
    poly=[(2,27),(2,20),(6,13),(13,6),(22,1),(31,1),(38,4),(43,10),(47,18),(49,26),(47,35),(42,41),(35,45),(25,45),(16,43),(8,39),(3,33)]
    d.polygon([(x*s,y*s) for x,y in poly],fill=255)
    eye.putalpha(m.resize(eye.size,Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(.6)))
    opened=base.copy(); half=base.copy()
    for pos,size in [((278,205),(54,42)),((408,200),(30,31))]:
        opened.alpha_composite(eye.resize(size,Image.Resampling.LANCZOS),pos)
        half.alpha_composite(eye.resize((size[0],round(size[1]*.45)),Image.Resampling.LANCZOS),(pos[0],pos[1]+round(size[1]*.55)))
    for f in (opened,half): f.putalpha(portrait.getchannel('A'))
    return [opened,half,portrait,opened.copy()]

def frames(kind):
    if kind=='fox': return fox_frames()
    src=Image.open(ROOT/'assets/art/chibi/animals'/kind/'portrait/idle.png').convert('RGBA')
    return [src,retouch(src,EYES[kind],False),retouch(src,EYES[kind],True),src.copy()]

def build(kind):
    fs=frames(kind); atlas=Image.new('RGBA',(2048,512))
    for i,f in enumerate(fs):atlas.paste(f,(512*i,0))
    return atlas,fs

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    for k in [*EYES,'fox']:
        atlas,_=build(k); atlas.save(a.output/(k+'.png'))
