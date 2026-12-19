from pathlib import Path
import sys
import tempfile
import unittest
import json
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
from import_walk_batch import run_batch


class WalkBatchTests(unittest.TestCase):
    def test_batch_reproduces_active_atlases(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/'batch'
            results = run_batch(ROOT/'tools/walk_batch_v54.json', out)
            self.assertEqual(len(results), 17)
            for result in results:
                self.assertEqual(result['status'], 'review')
                kind = result['kind']
                with Image.open(out/kind/'walk.png') as a, Image.open(ROOT/f'assets/art/chibi/animals/{kind}/poses/walk.png') as b:
                    self.assertIsNone(ImageChops.difference(a.convert('RGBA'), b.convert('RGBA')).getbbox(alpha_only=False))
            self.assertFalse(json.loads((out/'batch-report.json').read_text())['installed'])
            with self.assertRaises(FileExistsError):
                run_batch(ROOT/'tools/walk_batch_v54.json', out)

    def test_reject_one_without_blocking_others(self):
        specs = json.loads((ROOT/'tools/walk_batch_v54.json').read_text())
        item = next(spec for spec in specs if spec['kind'] == 'penguin')
        item['source'] = str((ROOT/'tools'/item['source']).resolve())
        bad = dict(item, kind='croc', source='missing.png')
        with tempfile.TemporaryDirectory() as tmp:
            temp = Path(tmp)
            manifest = temp/'batch.json'
            manifest.write_text(json.dumps([bad, item, item]))
            report = run_batch(manifest, temp/'out')
            self.assertEqual([r['status'] for r in report], ['rejected','review','rejected'])
            self.assertTrue((temp/'out/penguin/walk.png').exists())
            self.assertFalse((temp/'out/croc').exists())


if __name__ == '__main__': unittest.main()
