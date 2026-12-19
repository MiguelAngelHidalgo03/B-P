"""Verify blink atlases, identical silhouettes and unchanged open-eye source art."""
import sys, unittest
from pathlib import Path
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from create_blinks_v55 import EYES, build

class BlinkAtlas(unittest.TestCase):
    def test_assets_and_authoring(self):
        for k in EYES:
            with self.subTest(kind=k):
                d=ROOT/'assets/art/chibi/animals'/k
                source=Image.open(d/'portrait/idle.png').convert('RGBA')
                idle=Image.open(d/'poses/idle.png').convert('RGBA')
                active=Image.open(d/'poses/blink.png')
                self.assertEqual(active.mode,'RGBA')
                self.assertEqual(active.size,(2048,512))
                frames=[active.crop((512*i,0,512*(i+1),512)) for i in range(4)]
                self.assertEqual(source.tobytes(),idle.crop((0,0,512,512)).tobytes())
                for i in (0,3): self.assertEqual(frames[i].tobytes(),source.tobytes())
                for i in (1,2):
                    self.assertEqual(frames[i].getchannel('A').tobytes(),source.getchannel('A').tobytes())
                    changed=np.any(np.array(frames[i])!=np.array(source),axis=2).sum()
                    self.assertGreater(changed,100)
                    self.assertLess(changed,512*512*(.06 if k=='frog' else .035 if k=='owl' else .025))
                self.assertNotEqual(frames[1].tobytes(),frames[2].tobytes())
                self.assertEqual(active.tobytes(),build(k)[0].tobytes())

    def test_fox_open_eye_variant(self):
        d=ROOT/'assets/art/chibi/animals/fox'
        source=Image.open(d/'portrait/idle.png').convert('RGBA')
        active=Image.open(d/'poses/blink.png')
        self.assertEqual(active.size,(2048,512)); self.assertEqual(active.mode,'RGBA')
        fs=[active.crop((512*i,0,512*(i+1),512)) for i in range(4)]
        self.assertEqual(fs[2].tobytes(),source.tobytes())
        self.assertEqual(fs[0].tobytes(),fs[3].tobytes())
        for f in fs:
            self.assertEqual(f.getchannel('A').tobytes(),source.getchannel('A').tobytes())
        for f in fs[:2]:
            changed=np.any(np.array(f)!=np.array(source),axis=2).sum()
            self.assertGreater(changed,100); self.assertLess(changed,512*512*.025)
        self.assertNotEqual(fs[0].tobytes(),fs[1].tobytes())
        self.assertEqual(active.tobytes(),build('fox')[0].tobytes())

if __name__=='__main__': unittest.main()
