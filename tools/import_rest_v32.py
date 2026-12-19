"""Import four original sleeping poses without replacing the approved portraits.
Requires Pillow, numpy, scipy. Run only on a V31-compatible art pack.
The four frames are subtle breathing from one independently illustrated pose.
"""
from pathlib import Path
from PIL import Image, ImageChops
import numpy as np
from scipy import ndimage

ROOT=Path(__file__).resolve().parents[1]
SRC=Image.open(ROOT/'documentacion/referencias/poses-descanso-v32.png').convert('RGBA')
ART=ROOT/'assets/art/chibi/animals'
N=512
ANCHOR=478
BOXES={'rat':(0,0,627,627),'bird':(627,0,1254,627),'cat':(0,627,627,1254),'dog':(627,627,1254,1254)}

def clean(cell):
    arr=np.array(cell)
    alpha=arr[:,:,3]
    labels,_=ndimage.label(alpha>170,structure=np.ones((3,3)))
    counts=np.bincount(labels.ravel());counts[0]=0
    if counts.max()==0:raise ValueError('Empty pose')
    # Preserve the thin antialiased edge/whiskers next to the main silhouette.
    mask=ndimage.binary_dilation(labels==counts.argmax(),iterations=3)
    arr[:,:,3]=np.where(mask,alpha,0)
    arr[arr[:,:,3]==0,:3]=0
    im=Image.fromarray(arr,'RGBA');return im.crop(im.getbbox())

def render_pose(im,breath):
    # Keep paws and lower contour fixed; only change height subtly during respiration.
    # Fit the long resting silhouette to the same 448px visual envelope as the portrait.
    scale=448/max(im.size)
    w=round(im.width*scale*(1+0.006*breath))
    h=round(im.height*scale*(1+0.025*breath))
    im=im.resize((w,h),Image.Resampling.LANCZOS)
    out=Image.new('RGBA',(N,N));out.alpha_composite(im,((N-w)//2,ANCHOR-h));return out

def export(kind,box):
    im=clean(SRC.crop(box))
    atlas=Image.new('RGBA',(N*4,N))
    for i,phase in enumerate((0,.5,1,.5)):
        atlas.alpha_composite(render_pose(im,phase),(i*N,0))
    target=ART/kind/'poses'
    atlas.save(target/'sleep.png',compress_level=6)
    if kind=='cat':
        # The existing special action is "Tumbarse". Reuse the new resting illustration.
        atlas.save(target/'special.png',compress_level=6)
    print(kind,im.size,'->',atlas.size)

if __name__=='__main__':
    for k,b in BOXES.items():export(k,b)
