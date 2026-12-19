"""Import four independent resting illustrations from the V34 source sheet.
The source has a baked neutral checkerboard, not alpha. Remove it by chroma
segmentation with connected-component filtering and a soft edge. Requires
Pillow, NumPy and SciPy. Only replaces the four sleep atlases below.
"""
from pathlib import Path
from PIL import Image
import numpy as np
from scipy import ndimage
ROOT=Path(__file__).resolve().parents[1]
SRC=Image.open(ROOT/'documentacion/referencias/poses-descanso-v34.png').convert('RGB')
ART=ROOT/'assets/art/chibi/animals'
N=512; ANCHOR=478
BOXES={'bear':(0,0,627,627),'sloth':(627,0,1254,627),'bunny':(0,627,627,1254),'fox':(627,627,1254,1254)}
def clean(cell):
    rgb=np.array(cell).astype(np.float32)
    chroma=rgb.max(2)-rgb.min(2)
    # All four characters have warm hues, including the cream fur. Neutral grid is background.
    raw=chroma>15
    labels,_=ndimage.label(raw,structure=np.ones((3,3)))
    counts=np.bincount(labels.ravel()); counts[0]=0
    if counts.max()==0:raise ValueError('Empty pose')
    mask=ndimage.binary_fill_holes(ndimage.binary_closing(labels==counts.argmax(),iterations=1))
    edge=ndimage.binary_dilation(mask,iterations=1)&~mask
    a=np.where(mask,1.,np.where(edge,np.clip((chroma-5)/18,0,1),0.))
    # Remove neutral fringe from semi-transparent boundary pixels by borrowing nearby fur color.
    core=ndimage.binary_erosion(mask,iterations=2)
    nearest=ndimage.distance_transform_edt(~core,return_distances=False,return_indices=True)
    soft=(a>0)&(~core)&(chroma<35)
    rgb[soft]=rgb[nearest[0][soft],nearest[1][soft]]
    rgba=np.dstack((rgb,np.round(a*255))).astype(np.uint8)
    rgba[rgba[:,:,3]==0,:3]=0
    im=Image.fromarray(rgba,'RGBA');return im.crop(im.getbbox())
def render_pose(im,breath):
    scale=448/max(im.size)
    w=round(im.width*scale*(1+0.006*breath)); h=round(im.height*scale*(1+0.025*breath))
    resized=im.resize((w,h),Image.Resampling.LANCZOS)
    out=Image.new('RGBA',(N,N));out.alpha_composite(resized,((N-w)//2,ANCHOR-h));return out
if __name__=='__main__':
    for kind,box in BOXES.items():
        im=clean(SRC.crop(box));atlas=Image.new('RGBA',(N*4,N))
        for i,phase in enumerate((0,.5,1,.5)):atlas.alpha_composite(render_pose(im,phase),(i*N,0))
        atlas.save(ART/kind/'poses/sleep.png',compress_level=6);print(kind,im.size,atlas.size)
