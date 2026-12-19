"""Import four distinct illustrated sparrow flight poses, aligned on the eye.
Source V37 has a baked neutral checkerboard. Requires Pillow, NumPy, SciPy.
Only replaces bird/poses/flight.png. Does not change the standing portrait.
"""
from pathlib import Path
from PIL import Image
import numpy as np
from scipy import ndimage
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'documentacion/referencias/poses-vuelo-v37.png'
TARGET=ROOT/'assets/art/chibi/animals/bird/poses/flight.png'
# Coordinates in original 1254x1254 source. A common anatomical anchor prevents jitter.
FRAMES=[((0,0,627,627),(468,311)),((627,0,1254,627),(1024,311)),((0,627,627,1254),(429,854)),((627,627,1254,1254),(1041,858))]
N=512
ANCHOR=(334,231)
SCALE=.73

def clean(cell):
    rgb=np.asarray(cell.convert('RGB')).astype(np.float32)
    chroma=np.ptp(rgb,axis=2)
    labels,_=ndimage.label(chroma>16,structure=np.ones((3,3)))
    counts=np.bincount(labels.ravel());counts[0]=0
    assert counts.max()>0
    mask=ndimage.binary_fill_holes(ndimage.binary_closing(labels==counts.argmax(),iterations=1))
    edge=ndimage.binary_dilation(mask,iterations=1)&~mask
    a=np.where(mask,1.,np.where(edge,np.clip((chroma-5)/18,0,1),0.))
    core=ndimage.binary_erosion(mask,iterations=2)
    nearest=ndimage.distance_transform_edt(~core,return_distances=False,return_indices=True)
    soft=(a>0)&(~core)&(chroma<35)
    rgb[soft]=rgb[nearest[0][soft],nearest[1][soft]]
    rgba=np.dstack((rgb,np.round(a*255))).astype(np.uint8)
    rgba[rgba[:,:,3]==0,:3]=0
    return Image.fromarray(rgba,'RGBA')

def main():
    source=Image.open(SOURCE)
    assert source.size==(1254,1254)
    atlas=Image.new('RGBA',(4*N,N))
    for i,(box,eye) in enumerate(FRAMES):
        cell=clean(source.crop(box));bounds=cell.getbbox();assert bounds
        cell=cell.crop(bounds)
        resized=cell.resize((round(cell.width*SCALE),round(cell.height*SCALE)),Image.Resampling.LANCZOS)
        x=round(ANCHOR[0]-(eye[0]-box[0]-bounds[0])*SCALE)
        y=round(ANCHOR[1]-(eye[1]-box[1]-bounds[1])*SCALE)
        assert 0<=x and 0<=y and x+resized.width<=N and y+resized.height<=N,(i,x,y,resized.size)
        frame=Image.new('RGBA',(N,N));frame.alpha_composite(resized,(x,y));atlas.alpha_composite(frame,(N*i,0))
        print(i,cell.size,frame.getbbox())
    atlas.save(TARGET,compress_level=6)
if __name__=='__main__':main()
