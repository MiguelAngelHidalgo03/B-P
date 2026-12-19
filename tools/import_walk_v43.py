"""Import the four original V43 golden puppy walking frames (Pillow, NumPy, SciPy).
Preserve scale and a common ground line; remove stray alpha islands by component.
"""
from pathlib import Path
from PIL import Image
from scipy import ndimage
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
SIZE = 512
SCALE = .75
EYE_X = 380
FLOOR = 478
EYES = [(486,214),(1108,214),(485,803),(1130,801)]

def build():
    source=Image.open(ROOT/'documentacion/referencias/poses-marcha-v43-perro.png').convert('RGBA')
    assert source.size==(1254,1254)
    arr=np.array(source); alpha=arr[:,:,3]
    labels,_=ndimage.label(alpha>100,structure=np.ones((3,3)))
    atlas=Image.new('RGBA',(4*SIZE,SIZE)); frames=[]; used=set()
    for i,(ex,ey) in enumerate(EYES):
        component=labels[ey,ex]
        assert component>0 and component not in used
        used.add(component)
        mask=ndimage.binary_dilation(labels==component,iterations=3)
        layer=arr.copy(); layer[:,:,3]=np.where(mask,alpha,0); layer[layer[:,:,3]==0,:3]=0
        cell=Image.fromarray(layer,'RGBA'); box=cell.getbbox(); assert box
        cell=cell.crop(box)
        resized=cell.resize((round(cell.width*SCALE),round(cell.height*SCALE)),Image.Resampling.LANCZOS)
        x=round(EYE_X-(ex-box[0])*SCALE); y=FLOOR-resized.height
        assert min(x,y)>0 and x+resized.width<SIZE and y+resized.height<SIZE,(i,x,y,resized.size)
        frame=Image.new('RGBA',(SIZE,SIZE));frame.alpha_composite(resized,(x,y));atlas.alpha_composite(frame,(SIZE*i,0));frames.append(frame)
        print(i,cell.size,frame.getbbox())
    atlas.save(ROOT/'assets/art/chibi/animals/dog/poses/walk.png',compress_level=6)
    return frames

if __name__=='__main__': build()
