"""Build the V39 four-frame flight atlases from original illustrations.
Requires Pillow, numpy, scipy. No modifications to portraits or other poses.
Select the alpha component containing the eye (not a rectangular quadrant),
so neighboring illustrations and stray pixels are excluded.
"""
from pathlib import Path
from PIL import Image
import numpy as np
from scipy import ndimage
ROOT=Path(__file__).resolve().parents[1]
N=512
SPECS={
 'cockatiel':('poses-vuelo-v39-ninfa.png', .65, (310,200), [(465,290),(1035,291),(440,815),(1060,825)]),
 'lovebird':('poses-vuelo-v39-agapornis.png', .87, (310,205), [(442,798),(942,775),(423,1005),(955,1012)]),
}

def build(kind):
    filename,scale,anchor,eyes=SPECS[kind]
    source=Image.open(ROOT/'documentacion/referencias'/filename).convert('RGBA')
    assert source.size==(1254,1254)
    arr=np.array(source); alpha=arr[:,:,3]
    labels,_=ndimage.label(alpha>100,structure=np.ones((3,3)))
    atlas=Image.new('RGBA',(4*N,N)); frames=[]
    used=set()
    for i,(ex,ey) in enumerate(eyes):
        component=labels[ey,ex]
        assert component>0 and component not in used, (kind,i,component)
        used.add(component)
        mask=ndimage.binary_dilation(labels==component,iterations=3)
        a=np.where(mask,alpha,0).astype(np.uint8)
        layer=arr.copy(); layer[:,:,3]=a;layer[a==0,:3]=0
        cell=Image.fromarray(layer,'RGBA'); box=cell.getbbox(); assert box
        cell=cell.crop(box)
        resized=cell.resize((round(cell.width*scale),round(cell.height*scale)),Image.Resampling.LANCZOS)
        x=round(anchor[0]-(ex-box[0])*scale);y=round(anchor[1]-(ey-box[1])*scale)
        assert min(x,y)>0 and x+resized.width<N and y+resized.height<N,(kind,i,x,y,resized.size)
        frame=Image.new('RGBA',(N,N));frame.alpha_composite(resized,(x,y));atlas.alpha_composite(frame,(N*i,0));frames.append(frame)
        print(kind,i,cell.size,frame.getbbox())
    target=ROOT/'assets/art/chibi/animals'/kind/'poses/flight.png'
    atlas.save(target,compress_level=6)
    return frames

if __name__=='__main__':
    for kind in SPECS: build(kind)
