"""Import the four original pigeon wingbeat poses from the V38 source.
Requires Pillow, NumPy and SciPy. Keeps the standing portrait and other poses.
"""
from pathlib import Path
from PIL import Image
import numpy as np
from scipy import ndimage
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'documentacion/referencias/poses-vuelo-v38.png'
TARGET = ROOT / 'assets/art/chibi/animals/pigeon/poses/flight.png'
N = 512
# Asymmetric boxes preserve the wings of the extended pose. Absolute eye coordinates.
FRAMES = [((0,0,560,625),(465,280)), ((560,0,1254,625),(1014,280)),
          ((0,625,610,1254),(451,748)), ((610,625,1254,1254),(1065,755))]
ANCHOR = (310,195)
SCALE = .63

def clean(cell):
    arr = np.array(cell.convert('RGBA'))
    alpha = arr[:,:,3]
    labels, _ = ndimage.label(alpha > 100, structure=np.ones((3,3)))
    counts = np.bincount(labels.ravel()); counts[0] = 0
    assert counts.max() > 0
    mask = ndimage.binary_dilation(labels == counts.argmax(), iterations=3)
    arr[:,:,3] = np.where(mask, alpha, 0)
    arr[arr[:,:,3] == 0,:3] = 0
    return Image.fromarray(arr,'RGBA')

def main():
    source = Image.open(SOURCE).convert('RGBA')
    assert source.size == (1254,1254)
    atlas = Image.new('RGBA',(4*N,N))
    for i,(box,eye) in enumerate(FRAMES):
        cell = clean(source.crop(box)); bounds = cell.getbbox(); assert bounds
        cell = cell.crop(bounds)
        resized = cell.resize((round(cell.width*SCALE),round(cell.height*SCALE)),Image.Resampling.LANCZOS)
        x = round(ANCHOR[0]-(eye[0]-box[0]-bounds[0])*SCALE)
        y = round(ANCHOR[1]-(eye[1]-box[1]-bounds[1])*SCALE)
        assert 0 < x and 0 < y and x+resized.width < N and y+resized.height < N, (i,x,y,resized.size)
        frame = Image.new('RGBA',(N,N)); frame.alpha_composite(resized,(x,y)); atlas.alpha_composite(frame,(N*i,0))
        print(i,cell.size,frame.getbbox())
    atlas.save(TARGET,compress_level=6)

if __name__ == '__main__': main()
