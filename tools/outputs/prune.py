#!/usr/bin/env python3
"""Keep only the newest two versions of each video's outputs; list (default) or delete (--yes) the rest.

Folders are out/NNN/vK (renders) and out/NNN/thumbs/vK (thumbnails). In each of those places the two
highest K stay. On top of that, the newest folder holding a finished 1080p60 or 8k60 file always stays,
so a newer draft can never remove the finished final. A folder the queue is still writing stays too.
Usage: python3 tools/outputs/prune.py [--yes] [NNN ...]
"""
import re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'out'
KEEP = 2
V = re.compile(r'^v(\d+)$')


def versions(d: Path):
    vs = [(int(m.group(1)), p) for p in d.iterdir() if p.is_dir() and (m := V.match(p.name))]
    return [p for _, p in sorted(vs)]


def finished(p: Path):
    return any(f.suffix == '.mp4' and ('1080p60' in f.name or '8k60' in f.name) and '.part' not in f.name
               for f in p.iterdir())


def busy(p: Path):
    return (p / '.queue-made').exists() and not (p / '.complete').exists()


def size(p: Path):
    r = subprocess.run(['du', '-sh', str(p)], capture_output=True, text=True)
    return r.stdout.split()[0] if r.stdout else '?'


def plan(vid_dirs):
    drop = []
    for vd in vid_dirs:
        for place in (vd, vd / 'thumbs'):
            if not place.is_dir():
                continue
            vs = versions(place)
            keep = set(vs[-KEEP:])
            fin = [p for p in vs if finished(p)]
            if fin:
                keep.add(fin[-1])
            drop += [p for p in vs if p not in keep and not busy(p)]
    return drop


def main():
    args = [a for a in sys.argv[1:] if a != '--yes']
    vid_dirs = [OUT / a for a in args] if args else sorted(p for p in OUT.iterdir() if p.is_dir() and re.match(r'^\d{3}$', p.name))
    drop = plan(vid_dirs)
    if not drop:
        print('nothing to delete'); return
    for p in drop:
        print(f'{size(p):>6}  {p}')
    if '--yes' in sys.argv:
        for p in drop:
            shutil.rmtree(p)
        print(f'deleted {len(drop)} folders')
    else:
        print(f'{len(drop)} folders would be deleted (dry run; add --yes to delete)')


if __name__ == '__main__':
    main()
