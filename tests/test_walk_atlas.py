"""Authoring checks; independent of the runtime and saved data."""
from pathlib import Path
import sys
import tempfile
import unittest
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
from import_walk_atlas import build_atlas, previews

SOURCE = ROOT/'documentacion/referencias/poses-marcha-v44-conejo.png'
EYES = [(460,308),(1090,259),(499,811),(1095,951)]
LIFT = (0,20,54,0)


class WalkAtlasTests(unittest.TestCase):
    def test_existing_approved_rabbit(self):
        atlas, frames, report = build_atlas(SOURCE, EYES, .78, 375, lift=LIFT)
        self.assertEqual(atlas.size, (2048,512))
        self.assertEqual(atlas.mode, 'RGBA')
        self.assertEqual(len({f.tobytes() for f in frames}), 4)
        self.assertEqual([f.getbbox()[3] for f in frames], [478-n for n in LIFT])
        approved = Image.open(ROOT/'assets/art/chibi/animals/bunny/poses/walk.png').convert('RGBA')
        self.assertIsNone(ImageChops.difference(atlas,approved).getbbox(alpha_only=False))
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/'preview'
            previews(dest, atlas, frames, report, 620)
            with Image.open(dest/'preview.gif') as gif:
                self.assertEqual(gif.n_frames,4)
                total=0
                for i in range(gif.n_frames):
                    gif.seek(i); total+=gif.info['duration']
                self.assertEqual(total,620)
            with self.assertRaises(FileExistsError):
                previews(dest, atlas, frames, report, 620)

    def test_illustrated_guinea_v45(self):
        source = ROOT/'documentacion/referencias/poses-marcha-v45-cobaya.png'
        atlas, frames, report = build_atlas(source, [(570,180),(1353,180),(590,699),(1358,698)], .65, 380, floor=466)
        self.assertEqual(atlas.size, (2048,512))
        self.assertEqual(atlas.mode, 'RGBA')
        self.assertEqual(len({f.tobytes() for f in frames}), 4)
        self.assertEqual([f.getbbox()[3] for f in frames], [466]*4)
        for f in frames:
            x0,y0,x1,y1=f.getbbox()
            self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
            self.assertEqual(f.getpixel((0,0))[3], 0)
        with Image.open(ROOT/'assets/art/chibi/animals/guinea/poses/walk.png') as active:
            self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'preview'
            previews(dest, atlas, frames, report, 700)
            with Image.open(dest/'preview.gif') as gif:
                self.assertEqual(gif.n_frames,4)
                total=0
                for i in range(gif.n_frames):
                    gif.seek(i); total+=gif.info['duration']
                self.assertEqual(total,700)

    def test_illustrated_frog_v46(self):
        source = ROOT/'documentacion/referencias/poses-marcha-v46-rana.png'
        lift = (0,24,72,0)
        atlas, frames, report = build_atlas(source, [(475,185),(1214,128),(493,595),(1210,704)], .82, 322, floor=478, lift=lift)
        self.assertEqual(atlas.size, (2048,512))
        self.assertEqual(atlas.mode, 'RGBA')
        self.assertEqual(len({f.tobytes() for f in frames}), 4)
        self.assertEqual([f.getbbox()[3] for f in frames], [478-n for n in lift])
        for f in frames:
            x0,y0,x1,y1=f.getbbox()
            self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
            self.assertEqual(f.getpixel((0,0))[3], 0)
        with Image.open(ROOT/'assets/art/chibi/animals/frog/poses/walk.png') as active:
            self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'preview'
            previews(dest, atlas, frames, report, 720)
            with Image.open(dest/'preview.gif') as gif:
                self.assertEqual(gif.n_frames,4)
                total=0
                for i in range(gif.n_frames):
                    gif.seek(i); total+=gif.info['duration']
                self.assertEqual(total,720)

    def test_illustrated_crab_v47(self):
        source = ROOT/'documentacion/referencias/poses-marcha-v47-cangrejo.png'
        lift = (0,0,0,0)
        atlas, frames, report = build_atlas(source, [(322,241),(1074,226),(330,744),(1071,749)], .76, 199, floor=478, lift=lift)
        self.assertEqual(atlas.size, (2048,512))
        self.assertEqual(atlas.mode, 'RGBA')
        self.assertEqual(len({f.tobytes() for f in frames}), 4)
        self.assertEqual([f.getbbox()[3] for f in frames], [478-n for n in lift])
        for f in frames:
            x0,y0,x1,y1=f.getbbox()
            self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
            self.assertEqual(f.getpixel((0,0))[3], 0)
        with Image.open(ROOT/'assets/art/chibi/animals/crab/poses/walk.png') as active:
            self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'preview'
            previews(dest, atlas, frames, report, 600)
            with Image.open(dest/'preview.gif') as gif:
                self.assertEqual(gif.n_frames,4)
                total=0
                for i in range(gif.n_frames):
                    gif.seek(i); total+=gif.info['duration']
                self.assertEqual(total,600)

    def test_illustrated_penguin_v48(self):
        source = ROOT/'documentacion/referencias/poses-marcha-v48-pinguino.png'
        lift = (0,0,0,0)
        atlas, frames, report = build_atlas(source, [(450,161),(1115,162),(470,676),(1137,676)], .94, 269, floor=478, lift=lift)
        self.assertEqual(atlas.size, (2048,512))
        self.assertEqual(atlas.mode, 'RGBA')
        self.assertEqual(len({f.tobytes() for f in frames}), 4)
        self.assertEqual([f.getbbox()[3] for f in frames], [478-n for n in lift])
        for f in frames:
            x0,y0,x1,y1=f.getbbox()
            self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
            self.assertEqual(f.getpixel((0,0))[3], 0)
        with Image.open(ROOT/'assets/art/chibi/animals/penguin/poses/walk.png') as active:
            self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'preview'
            previews(dest, atlas, frames, report, 760)
            with Image.open(dest/'preview.gif') as gif:
                self.assertEqual(gif.n_frames,4)
                total=0
                for i in range(gif.n_frames):
                    gif.seek(i); total+=gif.info['duration']
                self.assertEqual(total,760)

    def test_illustrated_croc_v49(self):
        source = ROOT/'documentacion/referencias/poses-marcha-v49-cocodrilo.png'
        lift = (0,0,0,0)
        atlas, frames, report = build_atlas(source, [(545,205),(1299,200),(550,689),(1300,687)], .63, 350, floor=478, lift=lift)
        self.assertEqual(atlas.size, (2048,512))
        self.assertEqual(atlas.mode, 'RGBA')
        self.assertEqual(len({f.tobytes() for f in frames}), 4)
        self.assertEqual([f.getbbox()[3] for f in frames], [478-n for n in lift])
        for f in frames:
            x0,y0,x1,y1=f.getbbox()
            self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
            self.assertEqual(f.getpixel((0,0))[3], 0)
        with Image.open(ROOT/'assets/art/chibi/animals/croc/poses/walk.png') as active:
            self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'preview'
            previews(dest, atlas, frames, report, 800)
            with Image.open(dest/'preview.gif') as gif:
                self.assertEqual(gif.n_frames,4)
                total=0
                for i in range(gif.n_frames):
                    gif.seek(i); total+=gif.info['duration']
                self.assertEqual(total,800)

    def test_illustrated_salamander_v50(self):
        source = ROOT/'documentacion/referencias/poses-marcha-v50-salamandra.png'
        lift = (0,0,0,0)
        atlas, frames, report = build_atlas(source, [(687,171),(1585,172),(703,617),(1604,624)], .57, 390, floor=478, lift=lift)
        self.assertEqual(atlas.size, (2048,512))
        self.assertEqual(atlas.mode, 'RGBA')
        self.assertEqual(len({f.tobytes() for f in frames}), 4)
        self.assertEqual([f.getbbox()[3] for f in frames], [478-n for n in lift])
        for f in frames:
            x0,y0,x1,y1=f.getbbox()
            self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
            self.assertEqual(f.getpixel((0,0))[3], 0)
        with Image.open(ROOT/'assets/art/chibi/animals/salamander/poses/walk.png') as active:
            self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'preview'
            previews(dest, atlas, frames, report, 740)
            with Image.open(dest/'preview.gif') as gif:
                self.assertEqual(gif.n_frames,4)
                total=0
                for i in range(gif.n_frames):
                    gif.seek(i); total+=gif.info['duration']
                self.assertEqual(total,740)

    def test_illustrated_bear_v51(self):
        source = ROOT/'documentacion/referencias/poses-marcha-v51-oso.png'
        lift = (0,0,0,0)
        atlas, frames, report = build_atlas(source, [(675,165),(1580,160),(685,603),(1583,604)], .65, 380, floor=478, lift=lift)
        self.assertEqual(atlas.size, (2048,512))
        self.assertEqual(atlas.mode, 'RGBA')
        self.assertEqual(len({f.tobytes() for f in frames}), 4)
        self.assertEqual([f.getbbox()[3] for f in frames], [478-n for n in lift])
        for f in frames:
            x0,y0,x1,y1=f.getbbox()
            self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
            self.assertEqual(f.getpixel((0,0))[3], 0)
        with Image.open(ROOT/'assets/art/chibi/animals/bear/poses/walk.png') as active:
            self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'preview'
            previews(dest, atlas, frames, report, 840)
            with Image.open(dest/'preview.gif') as gif:
                self.assertEqual(gif.n_frames,4)
                total=0
                for i in range(gif.n_frames):
                    gif.seek(i); total+=gif.info['duration']
                self.assertEqual(total,840)

    def test_illustrated_land_batch_v52(self):
        import json
        specs = json.loads((ROOT/'tools/walk_batch_v52.json').read_text())[-3:]
        self.assertEqual([x['kind'] for x in specs], ['sloth','fox','chick'])
        for spec in specs:
            with self.subTest(kind=spec['kind']):
                atlas, frames, report = build_atlas(ROOT/'tools'/spec['source'],spec['eyes'],spec['scale'],spec['eye_x'],spec['floor'],spec['lift'])
                self.assertEqual(atlas.size,(2048,512))
                self.assertEqual(atlas.mode,'RGBA')
                self.assertEqual(len({f.tobytes() for f in frames}),4)
                for f in frames:
                    x0,y0,x1,y1=f.getbbox()
                    self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
                    self.assertEqual(y1,478)
                    self.assertEqual(f.getpixel((0,0))[3],0)
                with Image.open(ROOT/f"assets/art/chibi/animals/{spec['kind']}/poses/walk.png") as active:
                    self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
                with tempfile.TemporaryDirectory() as tmp:
                    dest=Path(tmp)/'preview'
                    previews(dest,atlas,frames,report,spec['duration_ms'])
                    with Image.open(dest/'preview.gif') as gif:
                        self.assertEqual(gif.n_frames,4)
                        total=0
                        for i in range(gif.n_frames):
                            gif.seek(i); total+=gif.info['duration']
                        self.assertEqual(total,spec['duration_ms'])

    def test_illustrated_bird_batch_v53(self):
        import json
        specs = json.loads((ROOT/'tools/walk_batch_v53.json').read_text())[-3:]
        self.assertEqual([x['kind'] for x in specs], ['bird','pigeon','cockatiel'])
        for spec in specs:
            with self.subTest(kind=spec['kind']):
                atlas, frames, report = build_atlas(ROOT/'tools'/spec['source'],spec['eyes'],spec['scale'],spec['eye_x'],spec['floor'],spec['lift'])
                self.assertEqual(atlas.size,(2048,512))
                self.assertEqual(atlas.mode,'RGBA')
                self.assertEqual(len({f.tobytes() for f in frames}),4)
                for f in frames:
                    x0,y0,x1,y1=f.getbbox()
                    self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
                    self.assertEqual(y1,478)
                    self.assertEqual(f.getpixel((0,0))[3],0)
                with Image.open(ROOT/f"assets/art/chibi/animals/{spec['kind']}/poses/walk.png") as active:
                    self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
                with tempfile.TemporaryDirectory() as tmp:
                    dest=Path(tmp)/'preview'
                    previews(dest,atlas,frames,report,spec['duration_ms'])
                    with Image.open(dest/'preview.gif') as gif:
                        self.assertEqual(gif.n_frames,4)
                        total=0
                        for i in range(gif.n_frames):
                            gif.seek(i); total+=gif.info['duration']
                        self.assertEqual(total,spec['duration_ms'])

    def test_illustrated_bird_batch_v54(self):
        import json
        specs = json.loads((ROOT/'tools/walk_batch_v54.json').read_text())[-3:]
        self.assertEqual([x['kind'] for x in specs], ['lovebird','owl','bat'])
        for spec in specs:
            with self.subTest(kind=spec['kind']):
                atlas, frames, report = build_atlas(ROOT/'tools'/spec['source'],spec['eyes'],spec['scale'],spec['eye_x'],spec['floor'],spec['lift'])
                self.assertEqual(atlas.size,(2048,512))
                self.assertEqual(atlas.mode,'RGBA')
                self.assertEqual(len({f.tobytes() for f in frames}),4)
                for f in frames:
                    x0,y0,x1,y1=f.getbbox()
                    self.assertTrue(0<x0<x1<512 and 0<y0<y1<512)
                    self.assertEqual(y1,478)
                    self.assertEqual(f.getpixel((0,0))[3],0)
                with Image.open(ROOT/f"assets/art/chibi/animals/{spec['kind']}/poses/walk.png") as active:
                    self.assertIsNone(ImageChops.difference(atlas,active.convert('RGBA')).getbbox(alpha_only=False))
                with tempfile.TemporaryDirectory() as tmp:
                    dest=Path(tmp)/'preview'
                    previews(dest,atlas,frames,report,spec['duration_ms'])
                    with Image.open(dest/'preview.gif') as gif:
                        self.assertEqual(gif.n_frames,4)
                        total=0
                        for i in range(gif.n_frames):
                            gif.seek(i); total+=gif.info['duration']
                        self.assertEqual(total,spec['duration_ms'])

    def test_reject_duplicate_and_upscale(self):
        with self.assertRaises(ValueError):
            build_atlas(SOURCE,[EYES[0]]*4,.78,375)
        with self.assertRaises(ValueError):
            build_atlas(SOURCE,EYES,1.1,375)
        with self.assertRaises(ValueError):
            build_atlas(SOURCE,EYES,.78,5)

    def test_reject_opaque_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'opaque.png'
            Image.new('RGBA',(100,100),'white').save(p)
            with self.assertRaises(ValueError):
                build_atlas(p,[(1,1)]*4,.5,200)


if __name__=='__main__': unittest.main()
