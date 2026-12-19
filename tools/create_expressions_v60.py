"""V60: extend the V59 local facial variants to the remaining 14 species.
Use approved portraits; fox uses its approved V58 open-eye resting frame.
Authoring dependencies only: Pillow, NumPy, OpenCV.
"""
from pathlib import Path
import argparse
from PIL import Image
from create_expressions_v59 import ROOT, KINDS as FIRST, happy, gaze
from create_blinks_v55 import EYES

NEW = ('bear','sloth','fox','chick','penguin','frog','croc','salamander','crab','pigeon','cockatiel','lovebird','owl','bat')
KINDS = FIRST + NEW
FOX_EYES = [(305,226,28,23,0,(113,65,41)),(423,216,16,17,-20,(113,65,41))]

def build(kind):
    if kind not in NEW:
        from create_expressions_v59 import build as first_build
        return first_build(kind)
    d=ROOT/'assets/art/chibi/animals'/kind
    portrait=Image.open(d/'portrait/idle.png').convert('RGBA')
    if kind=='fox':
        neutral=Image.open(d/'poses/blink.png').convert('RGBA').crop((0,0,512,512))
        frames=[neutral,portrait,gaze(neutral,FOX_EYES),gaze(neutral,FOX_EYES,True)]
    else:
        eyes=EYES[kind]
        frames=[portrait,happy(portrait,eyes),gaze(portrait,eyes),gaze(portrait,eyes,True)]
    atlas=Image.new('RGBA',(2048,512))
    for i,f in enumerate(frames): atlas.paste(f,(512*i,0))
    return atlas,frames

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    for k in NEW: build(k)[0].save(a.output/(k+'.png'))
