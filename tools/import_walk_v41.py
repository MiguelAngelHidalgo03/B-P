"""Import original walking illustrations. Preserve alpha, scale and floor contact.
Requires Pillow, numpy, scipy; uses the neutral checkerboard cleanup from V37.
Run from any directory. Only changes the rat walking atlas.
"""
from pathlib import Path
from PIL import Image
from import_flight_v37 import clean
ROOT = Path(__file__).resolve().parents[1]
SIZE = 512
SCALE = .74
EYE_X = 374
FLOOR = 478
EYES = [(485,345),(1112,342),(489,923),(1117,924)]

def build():
    source = Image.open(ROOT/'documentacion/referencias/poses-marcha-v41-raton.png')
    assert source.size == (1254,1254)
    atlas = Image.new('RGBA',(4*SIZE,SIZE))
    frames = []
    for i,(ex,ey) in enumerate(EYES):
        left = i%2*627; top = i//2*627
        cell = clean(source.crop((left,top,left+627,top+627)))
        bounds = cell.getbbox(); assert bounds
        assert cell.getpixel((0,0))[3] == 0
        cell = cell.crop(bounds)
        resized = cell.resize((round(cell.width*SCALE),round(cell.height*SCALE)),Image.Resampling.LANCZOS)
        x = round(EYE_X-(ex-left-bounds[0])*SCALE)
        y = FLOOR-resized.height
        assert 0 <= x and 0 <= y and x+resized.width <= SIZE and y+resized.height <= SIZE
        frame = Image.new('RGBA',(SIZE,SIZE)); frame.alpha_composite(resized,(x,y))
        atlas.alpha_composite(frame,(i*SIZE,0)); frames.append(frame)
        print(i,cell.size,frame.getbbox())
    atlas.save(ROOT/'assets/art/chibi/animals/rat/poses/walk.png',compress_level=6)
    return frames

if __name__ == '__main__': build()
