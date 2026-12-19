"""Prepare several independent walking sheets in a single authoring run.
Usage: python tools/import_walk_batch.py tools/walk_batch_v48.json /tmp/bp-walk-batch
Outputs previews only, never installs art or changes the application registry.
A rejected species does not block the rest. Exit 1 if any species is rejected.
"""
import argparse
import json
from pathlib import Path
from import_walk_atlas import build_atlas, previews

KINDS = set('rat bird pigeon cat dog cockatiel lovebird guinea bear sloth owl penguin croc frog salamander crab bat bunny fox chick'.split())


def run_batch(manifest, directory):
    manifest, directory = Path(manifest), Path(directory)
    entries = json.loads(manifest.read_text(encoding='utf-8'))
    if not isinstance(entries, list) or not entries:
        raise ValueError('El manifiesto debe ser una lista no vacía.')
    directory.mkdir(parents=True, exist_ok=False)
    results, seen = [], set()
    for index, item in enumerate(entries, 1):
        kind = None
        try:
            if not isinstance(item, dict):
                raise ValueError('Entrada inválida: se esperaba un objeto.')
            kind = item['kind']
            if not isinstance(kind, str) or kind not in KINDS or kind in seen:
                raise ValueError('ID de especie desconocido o duplicado.')
            seen.add(kind)
            source = manifest.parent / item['source']
            duration = item['duration_ms']
            atlas, frames, report = build_atlas(source, item['eyes'], item['scale'], item['eye_x'], item.get('floor', 478), item.get('lift', [0]*4))
            if len({f.tobytes() for f in frames}) != 4:
                raise ValueError('La lámina no produce cuatro fotogramas distintos.')
            previews(directory/kind, atlas, frames, report, duration)
            results.append({'index': index, 'kind': kind, 'status': 'review', 'preview': f'{kind}/preview.gif'})
        except (ValueError, KeyError, TypeError, OSError, IndexError, OverflowError) as exc:
            results.append({'index': index, 'kind': kind, 'status': 'rejected', 'reason': str(exc)})
    (directory/'batch-report.json').write_text(json.dumps({'visual_review_required': True, 'installed': False, 'results': results}, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    report = run_batch(args.manifest, args.directory)
    for result in report:
        print(result['kind'], result['status'], result.get('reason', 'revisar visualmente'))
    raise SystemExit(any(r['status'] == 'rejected' for r in report))
