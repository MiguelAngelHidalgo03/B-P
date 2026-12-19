"""Import the original illustrated V31 character sheet, and assemble interim motion atlases.
No vectorization or generative upscaling; smaller catalogue crops are resampled to the existing atlas canvas. The source sheet is retained for reproducibility.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np
import sys
from scipy import ndimage
root = Path(__file__).resolve().parents[1]
sources = [Image.open(root/'documentacion/referencias'/f'animales-lote-{x}-v31.png').convert('RGBA') for x in ('c','d')]
animals = root/'assets/art/chibi/animals'
N=512
species=['penguin','croc','frog','salamander','crab','bat','bunny','fox']
# Source boxes are deliberately not equal cells: long tails and spread wings cross grid lines.
boxes=[(0,(50,65,546,615)),(0,(575,160,1245,553)),(0,(48,694,519,1162)),(0,(552,752,1229,1164)),(1,(8,254,314,480)),(1,(309,259,667,455)),(1,(667,232,902,488)),(1,(938,226,1238,488))]

def clean(cell):
    arr=np.array(cell); a=arr[:,:,3]
    labels,count=ndimage.label(a>170,structure=np.ones((3,3)))
    sizes=np.bincount(labels.ravel());sizes[0]=0
    largest=labels==sizes.argmax()
    mask=ndimage.binary_dilation(largest,iterations=2)
    arr[:,:,3]=np.where(mask,a,0)
    im=Image.fromarray(arr,'RGBA');return im.crop(im.getbbox())

def portrait(cell):
    im=clean(cell)
    scale=448/max(im.size)
    im=im.resize(tuple(max(1,round(v*scale)) for v in im.size),Image.Resampling.LANCZOS)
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
# Wings in the bat illustration are separated from the body and articulated.
# New independent painted poses remain a later phase.
def bat_flight(p):
    left=layer(p,[(0,225),(185,225),(182,299),(190,333),(218,365),(215,420),(0,420)])
    right=layer(p,[(350,225),(512,225),(512,420),(340,420),(343,370),(353,330),(350,295)])
    body=p.copy()
    body.putalpha(ImageChops.subtract(ImageChops.subtract(p.getchannel('A'),left.getchannel('A')),right.getchannel('A')))
    frames=[]
    for angle in (-18,0,18,0):
        frame=Image.new('RGBA',(N,N));frame.alpha_composite(left.rotate(-angle,Image.Resampling.BICUBIC,center=(205,363)));frame.alpha_composite(right.rotate(angle,Image.Resampling.BICUBIC,center=(350,363)));frame.alpha_composite(body);frames.append(frame)
    return frames
for i,k in enumerate(species):
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    src,box=boxes[i]
    p=portrait(sources[src].crop(box))
    p.save(animals/k/'portrait/idle.png',compress_level=3)
    for pose,params in motion.items():
        name='flight' if pose=='fly' and k=='bat' else pose
        frames=bat_flight(p) if name=='flight' else [transform(p,*v) for v in params]
        sheet(frames).save(animals/k/'poses'/f'{name}.png',compress_level=3)
    print(k,'ok')
