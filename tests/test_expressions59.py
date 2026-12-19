"""Check local facial variants and reproduction, keeping source pixels/alpha intact."""
import sys,unittest
from pathlib import Path
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from create_expressions_v59 import KINDS,build
class Expressions(unittest.TestCase):
 def test_assets(self):
  for kind in KINDS:
   with self.subTest(kind=kind):
    d=ROOT/'assets/art/chibi/animals'/kind
    original=Image.open(d/'portrait/idle.png').convert('RGBA'); a=Image.open(d/'poses/expression.png')
    self.assertEqual((a.mode,a.size),('RGBA',(2048,512)))
    fs=[a.crop((i*512,0,(i+1)*512,512)) for i in range(4)]
    self.assertEqual(fs[0].tobytes(),original.tobytes())
    self.assertEqual(len({f.tobytes() for f in fs}),4)
    for f in fs[1:]:
     self.assertEqual(f.getchannel('A').tobytes(),original.getchannel('A').tobytes())
     changed=np.any(np.array(f)!=np.array(original),axis=2).sum()
     self.assertGreater(changed,100);self.assertLess(changed,512*512*.06)
    self.assertEqual(a.tobytes(),build(kind)[0].tobytes())
if __name__=='__main__':unittest.main()
