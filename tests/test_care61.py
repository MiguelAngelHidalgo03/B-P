"""Validate the V61 action atlases from the retained native-size sheet."""
import sys,unittest
from pathlib import Path
from PIL import Image
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from import_care_v61 import KINDS,ACTIONS,build
class CareArt(unittest.TestCase):
 def test_atlases(self):
  source=Image.open(ROOT/'documentacion/referencias/acciones_v61_lamina.png')
  for k in KINDS:
   for action in ACTIONS:
    with self.subTest(k=k,action=action):
     actual=Image.open(ROOT/f'assets/art/chibi/animals/{k}/poses/{action}.png'); self.assertEqual((actual.mode,actual.size),('RGBA',(2048,512)))
     expected,frames=build(source,k,action);self.assertEqual(actual.tobytes(),expected.tobytes());self.assertEqual(len({f.tobytes() for f in frames}),4)
     a=np.asarray(frames[0]);self.assertEqual(np.max(a[[0,-1],:,3]),0);self.assertEqual(np.max(a[:,[0,-1],3]),0)
     for f in frames[1:]:
      b=np.asarray(f);changed=np.any(a!=b,axis=2).sum();self.assertGreater(changed,100);self.assertLess(changed,512*512*.06);self.assertTrue(np.array_equal(a[480:],b[480:]))
if __name__=='__main__':unittest.main()
