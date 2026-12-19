"""Import the original illustrated V29 character sheet, and assemble interim motion atlases.
No vectorization or generative upscaling. The source sheet is retained for reproducibility.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np
from scipy import ndimage
root = Path(__file__).resolve().parents[1]
source = Image.open(root/'documentacion/referencias/animales-lote-a-v29.png').convert('RGBA')
animals = root/'assets/art/chibi/animals'
N=512
species=['rat','pigeon','dog','cockatiel']

def clean(cell):
    arr=np.array(cell); a=arr[:,:,3]
    labels,count=ndimage.label(a>40,structure=np.ones((3,3)))
    sizes=np.bincount(labels.ravel());sizes[0]=0
    largest=labels==sizes.argmax()
    mask=ndimage.binary_dilation(largest,iterations=3)
    arr[:,:,3]=np.where(mask,a,0)
    im=Image.fromarray(arr,'RGBA');return im.crop(im.getbbox())

def portrait(cell):
    im=clean(cell)
    im.thumbnail((448,448),Image.Resampling.LANCZOS)
    out=Image.new('RGBA',(N,N));out.alpha_composite(im,((N-im.width)//2,478-im.height));return out

def transform(im, sx=1,sy=1,angle=0,dx=0,dy=0):
    # scale around ground anchor, with small rotations, preserving full canvas.
    piece=im.resize((round(N*sx),round(N*sy)),Image.Resampling.LANCZOS)
    out=Image.new('RGBA',(N,N));out.alpha_composite(piece,(round((N-piece.width)/2+dx),round(478-478*sy+dy)))
    if angle:out=out.rotate(angle,Image.Resampling.BICUBIC,center=(256,410))
    return out

def layer(im,poly):
    mask=Image.new('L',im.size);ImageDraw.Draw(mask).polygon(poly,fill=255);mask=mask.filter(ImageFilter.GaussianBlur(1.0));p=im.copy();p.putalpha(ImageChops.multiply(im.getchannel('A'),mask));return p

def sheet(frames):
    atlas=Image.new('RGBA',(N*4,N))
    for i,frame in enumerate(frames):atlas.alpha_composite(frame,(N*i,0))
    return atlas

# Intermediate motion. Drawn pose sheets will replace these without changing paths.
# Small motion offsets are designed for ~64 CSS px display, not an enlarged portrait.
motion={
'idle':[(1,1,0,0,0),(1.005,.985,0,0,0),(1,1,0,0,0),(1,1.008,0,0,0)],
'walk':[(1.015,.97,-3,-5,0),(.98,1.01,2,0,-13),(1.02,.97,3,5,0),(.99,1.015,-2,0,-9)],
'love':[(1,1,0,0,0),(1.01,.98,-5,0,-8),(1.01,.99,4,0,-14),(1,1,0,0,0)],
'eat':[(1,1,0,0,0),(1.015,.985,-7,0,0),(1.01,.97,-10,0,3),(1.01,.99,-5,0,0)],
'play':[(1.04,.94,-4,0,0),(.97,1.02,6,0,-24),(1,1,-6,0,-18),(1.03,.96,2,0,0)],
'sleep':[(1.025,.91,0,0,0),(1.02,.93,0,0,0),(1.025,.91,0,0,0),(1.02,.92,0,0,0)],
'special':[(1,1,0,0,0),(1.02,.98,-6,0,0),(1,1,4,0,-8),(1.02,.99,-2,0,0)],
'drag':[(1,1,0,0,0),(.99,1.02,4,0,-5),(1,1,-3,0,0),(1,1.01,2,0,-4)],
'fly':[(1,1,-3,0,-14),(1,1,1,0,-20),(1,1,4,0,-10),(1,1,-1,0,-16)],
}
# Approximate attached feather layer and shoulder joint on the normalized 512 canvas.
flight={
'pigeon': ([(112,300),(151,257),(192,222),(232,210),(276,207),(319,222),(354,250),(368,284),(365,319),(343,346),(312,367),(274,385),(233,393),(180,390),(134,378),(100,361),(72,347)], (319,253)),
'cockatiel': ([(91,393),(130,357),(172,313),(213,279),(256,256),(293,255),(333,264),(361,290),(374,321),(364,350),(340,371),(307,390),(256,411),(208,428),(151,436),(105,438),(66,431)], (328,289)),
}
for i,k in enumerate(species):
    w,h=source.size
    p=portrait(source.crop((i%2*w//2,i//2*h//2,(i%2+1)*w//2,(i//2+1)*h//2)))
    p.save(animals/k/'portrait/idle.png',optimize=True)
    for pose,params in motion.items():
        name='flight' if pose=='fly' and k in flight else pose
        frames=[transform(p,*v) for v in params]
        if name=='flight':
            poly,pivot=flight[k];wing=layer(p,poly);frames=[]
            for i,angle in enumerate([-66,-25,32,-22]):
                f=p.copy();f.alpha_composite(wing.rotate(angle,Image.Resampling.BICUBIC,center=pivot));frames.append(f)
        sheet(frames).save(animals/k/'poses'/f'{name}.png',optimize=True)
    print(k,'ok')
