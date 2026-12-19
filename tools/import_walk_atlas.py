"""Prepare a four-frame atlas from an independently drawn transparent PNG sheet.

Usage: python tools/import_walk_atlas.py source.png preview_dir --eyes 460,308 1090,259 499,811 1095,951 --scale .78 --eye-x 375 --lift 0 20 54 0 --duration-ms 620
Only writes a NEW preview directory; never modifies the active art pack.
Dependencies (authoring only): Pillow, NumPy, SciPy.
"""
from pathlib import Path
import argparse
import json
from PIL import Image
import numpy as np
from scipy import ndimage

SIZE = 512


def build_atlas(source, eyes, scale, eye_x, floor=478, lift=(0, 0, 0, 0)):
    if len(eyes) != 4 or len(lift) != 4:
        raise ValueError('Se necesitan exactamente cuatro poses y cuatro elevaciones.')
    if not 0 < scale <= 1:
        raise ValueError('La escala debe ser mayor que 0 y no puede ampliar el original.')
    if not 0 < eye_x < SIZE or not 0 < floor < SIZE or any(n < 0 for n in lift):
        raise ValueError('Anclaje, suelo o elevación fuera del lienzo.')
    with Image.open(source) as image:
        if image.format != 'PNG' or 'A' not in image.getbands():
            raise ValueError('La lámina debe ser PNG con canal alfa real.')
        arr = np.array(image.convert('RGBA'))
    alpha = arr[:, :, 3]
    h, w = alpha.shape
    if not (np.any(alpha == 0) and np.any(alpha > 100)):
        raise ValueError('No hay fondo transparente o dibujos opacos aprovechables.')
    labels, _ = ndimage.label(alpha > 100, structure=np.ones((3, 3)))
    used = set()
    frames, report = [], []
    for i, (ex, ey) in enumerate(eyes):
        if not (0 <= ex < w and 0 <= ey < h):
            raise ValueError(f'Pose {i+1}: coordenada del ojo fuera de la lámina.')
        component = labels[ey, ex]
        if component == 0 or component in used:
            raise ValueError(f'Pose {i+1}: el ojo no identifica un dibujo opaco distinto.')
        used.add(component)
        core = labels == component
        # Keep anti-aliased edges without retaining another opaque component.
        mask = ndimage.binary_dilation(core, iterations=3) & ((labels == 0) | core)
        layer = arr.copy()
        layer[:, :, 3] = np.where(mask, alpha, 0)
        layer[layer[:, :, 3] == 0, :3] = 0
        cell = Image.fromarray(layer, 'RGBA')
        box = cell.getbbox()
        if not box or box[0] == 0 or box[1] == 0 or box[2] == w or box[3] == h:
            raise ValueError(f'Pose {i+1}: dibujo vacío o pegado al borde de la fuente.')
        cell = cell.crop(box)
        rw, rh = round(cell.width * scale), round(cell.height * scale)
        if min(rw, rh) < 1:
            raise ValueError(f'Pose {i+1}: escala demasiado pequeña.')
        resized = cell.resize((rw, rh), Image.Resampling.LANCZOS)
        x = round(eye_x - (ex - box[0]) * scale)
        y = floor - rh - lift[i]
        if not (0 < x and 0 < y and x + rw < SIZE and y + rh < SIZE):
            raise ValueError(f'Pose {i+1}: el dibujo no cabe sin recorte. Ajusta la escala o el anclaje.')
        frame = Image.new('RGBA', (SIZE, SIZE))
        frame.alpha_composite(resized, (x, y))
        frames.append(frame)
        report.append({'pose': i+1, 'source_box': list(box), 'frame_box': list(frame.getbbox()), 'lift_px': lift[i]})
    atlas = Image.new('RGBA', (SIZE*4, SIZE))
    for i, frame in enumerate(frames):
        atlas.alpha_composite(frame, (i*SIZE, 0))
    return atlas, frames, report


def previews(directory, atlas, frames, report, duration_ms):
    if duration_ms < 40:
        raise ValueError('Duración del ciclo demasiado corta.')
    # No overwrite, even when called with a path inside the project.
    directory.mkdir(parents=True, exist_ok=False)
    atlas.save(directory/'walk.png')
    # Two real backgrounds to assess halos and alignment; never used as sprites.
    contact = Image.new('RGB', (SIZE*4, SIZE*2))
    for row, color in enumerate(('#e7eddf', '#302938')):
        for i, frame in enumerate(frames):
            contact.paste(Image.new('RGB', (SIZE, SIZE), color), (i*SIZE, row*SIZE))
            contact.paste(frame, (i*SIZE, row*SIZE), frame)
    contact.save(directory/'contact.png')
    gif = []
    for frame in frames:
        bg = Image.new('RGBA', (SIZE, SIZE), '#e7eddf')
        bg.alpha_composite(frame)
        gif.append(bg.convert('RGB'))
    # GIF stores delays in 10 ms ticks. Distribute rounded ticks across the cycle.
    ticks = round(duration_ms/10)
    delays = [(round((i+1)*ticks/4)-round(i*ticks/4))*10 for i in range(4)]
    gif[0].save(directory/'preview.gif', save_all=True, append_images=gif[1:], duration=delays, loop=0, disposal=2)
    (directory/'report.json').write_text(json.dumps({'cycle_ms':sum(delays),'frames':report,'visual_review_required':True}, indent=2)+'\n', encoding='utf-8')


def point(value):
    try:
        x, y = value.split(',')
        return int(x), int(y)
    except ValueError:
        raise argparse.ArgumentTypeError('Usa x,y (coordenadas en píxeles).')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('source', type=Path)
    parser.add_argument('preview_dir', type=Path)
    parser.add_argument('--eyes', type=point, nargs=4, required=True)
    parser.add_argument('--scale', type=float, required=True)
    parser.add_argument('--eye-x', type=int, required=True)
    parser.add_argument('--floor', type=int, default=478)
    parser.add_argument('--lift', type=int, nargs=4, default=(0,0,0,0))
    parser.add_argument('--duration-ms', type=int, default=700)
    args = parser.parse_args()
    atlas, frames, report = build_atlas(args.source, args.eyes, args.scale, args.eye_x, args.floor, args.lift)
    previews(args.preview_dir, atlas, frames, report, args.duration_ms)
    print('Vista previa creada. Revisar identidad, patas, anatomía, bordes y secuencia antes de integrar.')
