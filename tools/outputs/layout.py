#!/usr/bin/env python3
"""Output layout for every video, on the secondary drive (user rule, 2026-12-25; tools/storage/storage.py).

    <drive>/Videos/Animation Channel/<NNN Title>/
        chapter 1/v1.mp4, v2.mp4      each chapter's own versions (1080p60, newest two kept)
        chapter 2/...
        full/v1.mp4 (+ v1.srt, v1-chapters.txt)   the latest version of every chapter stitched together
        voice/v1.flac (+ v1.srt, v1-whisper-check.md)   release narration versions
        thumbnails/v1/thumb1.png ...
        final/                        only when the user asks for the 8K: <slug>-8k60-vN.mp4,
                                      <slug>-1080p60-vN.mp4, <slug>-vN.srt, youtube-upload/
        PROGRESS.txt                  one page: how far along it is

A chapter gets a new version only when something it shows or plays changed (see chapter_hash), so a fix
in chapter 3 renders chapter 3 again and then a new full stitch. Old versions: only the newest two of
each folder stay (the user approved automatic deletion, 2026-12-24 "both a and b").

Usage: layout.py dir NNN | hash NNN K | latest DIR [ext] | next DIR [ext] | prune NNN | progress NNN [line ...]
"""
import hashlib, json, os, re, shutil, sys, time, wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'storage'))
import storage


def videos_root() -> Path:
    """The Animation Channel folder. Stops with a clear message when the drive is not connected."""
    if os.environ.get('VIDEOS_ROOT'):
        return Path(os.environ['VIDEOS_ROOT']).expanduser()
    try:
        return storage.root()
    except storage.StorageMissing as e:
        sys.exit(str(e))


KEEP = 2
VN = re.compile(r'^v(\d+)(\..+)?$')


def vdir(vid: str) -> Path:
    m = sorted(ROOT.glob(f'videos/{vid}-*'))
    if not m:
        sys.exit(f'no folder for video {vid}')
    return m[0]


def title(vid: str) -> str:
    slug = vdir(vid).name[len(vid) + 1:]
    small = {'a', 'an', 'and', 'or', 'the', 'of', 'to', 'in', 'on', 'at', 'for'}
    words = slug.split('-')
    return ' '.join(w if w.isupper() else (w if i and w in small else w.capitalize()) for i, w in enumerate(words))


def outdir(vid: str) -> Path:
    d = videos_root() / f'{vid} {title(vid)}'
    d.mkdir(parents=True, exist_ok=True)
    return d


def versions(d: Path, ext: str | None = None):
    """vN entries of a folder (files with ext, or folders when ext is None), oldest first."""
    if not d.is_dir():
        return []
    out = []
    for p in d.iterdir():
        m = VN.match(p.name)
        if not m:
            continue
        if ext is None and p.is_dir() or ext is not None and p.is_file() and p.name == f'v{m.group(1)}{ext}':
            out.append((int(m.group(1)), p))
    return [p for _, p in sorted(out)]


def number(p: Path) -> int:
    return int(VN.match(p.name).group(1))


def nxt(d: Path, ext: str | None) -> int:
    v = versions(d, ext)
    return number(v[-1]) + 1 if v else 1


# ---------- what a chapter depends on ----------
CODE_DIRS = ['src', 'shared', 'public/music', 'public/sfx']
SKIP_NAMES = {'scenes.json', 'timing.json', 'narration.wav'}


def _files(base: Path):
    for p in sorted(base.rglob('*')):
        if p.is_file() and p.name not in SKIP_NAMES and 'node_modules' not in p.parts and 'script.narration' not in p.parts \
                and p.suffix not in {'.md', '.pyc'}:
            yield p


def code_hash(vid: str) -> str:
    h = hashlib.sha256()
    bases = [ROOT / d for d in CODE_DIRS] + [vdir(vid), ROOT / 'public' / vid]
    for b in bases:
        if b.exists():
            for p in _files(b):
                h.update(str(p.relative_to(ROOT)).encode()); h.update(p.read_bytes())
    for f in ['package.json', 'remotion.config.ts', 'tsconfig.json']:
        if (ROOT / f).exists():
            h.update((ROOT / f).read_bytes())
    return h.hexdigest()


def chapter_hash(vid: str, k: int, code: str | None = None) -> str:
    """Engine code + this chapter's scenes, narration timing, voice audio and start time (the background
    and music run on the whole video's clock, so a chapter that starts at a new time is rendered again)."""
    V = vdir(vid)
    T = json.load(open(V / 'narration' / 'timing.json'))
    scenes = json.load(open(V / 'scenes.json'))
    P = T['paragraphs']
    mine = [p for p in P if p['chapter'] == k - 1]
    if not mine:
        sys.exit(f'chapter {k} has no paragraphs')
    before = [p for p in P if p['chapter'] < k - 1]
    after = [p for p in P if p['chapter'] > k - 1]
    t0 = before[-1]['end'] if before else 0.0
    t1 = after[0]['start'] if after else T['duration']
    ids = [p['scene'] for p in mine]
    h = hashlib.sha256()
    h.update((code or code_hash(vid)).encode())
    h.update(json.dumps({'chapter': T['chapters'][k - 1] if k - 1 < len(T['chapters']) else None,
                         'paragraphs': mine, 't0': t0, 't1': t1,
                         'scenes': [s for s in scenes if s.get('id') in ids]}, sort_keys=True).encode())
    wav = ROOT / 'public' / vid / 'narration.wav'
    if wav.exists():
        with wave.open(str(wav)) as w:
            r = w.getframerate(); w.setpos(min(int(t0 * r), w.getnframes()))
            h.update(w.readframes(max(0, int((t1 - t0) * r))))
    return h.hexdigest()


# ---------- clean-up and progress ----------
def prune(vid: str):
    o = outdir(vid)
    gone = []
    places = [(d, '.mp4') for d in o.glob('chapter *')] + [(o / 'full', '.mp4'), (o / 'voice', '.flac'), (o / 'thumbnails', None)]
    for d, ext in places:
        v = versions(d, ext)
        for p in v[:-KEEP]:
            n = number(p)
            for q in list(d.iterdir()):  # the version and its side files (v3.srt, v3-chapters.txt, .v3.hash ...)
                if re.match(rf'^\.?v{n}([.\-].*)?$', q.name):
                    shutil.rmtree(q) if q.is_dir() else q.unlink()
                    gone.append(str(q))
    fin = o / 'final'
    if fin.is_dir():  # final files carry -vN in the name: keep the newest two N
        ns = sorted({int(m.group(1)) for q in fin.iterdir() if (m := re.search(r'-v(\d+)', q.name))})
        for q in list(fin.iterdir()):
            m = re.search(r'-v(\d+)', q.name)
            if m and int(m.group(1)) in ns[:-KEEP]:
                shutil.rmtree(q) if q.is_dir() else q.unlink()
                gone.append(str(q))
    for g in gone:
        print('deleted', g)


def progress(vid: str, lines: list[str]):
    o = outdir(vid)
    pf = o / 'PROGRESS.txt'
    out = [f'Updated {time.strftime("%Y-%m-%d %H:%M")}  ({vid} {title(vid)})', '']
    out += lines + [''] if lines else []
    chs = sorted(o.glob('chapter *'), key=lambda p: int(p.name.split()[-1]))
    for c in chs:
        v = versions(c, '.mp4')
        out.append(f'{c.name}: ' + (f'{v[-1].name} ({time.strftime("%d %b %H:%M", time.localtime(v[-1].stat().st_mtime))})' if v else 'not rendered yet'))
    for name, ext in [('full', '.mp4'), ('voice', '.flac'), ('thumbnails', None)]:
        v = versions(o / name, ext)
        out.append(f'{name}: ' + (v[-1].name if v else 'none yet'))
    fin = o / 'final'
    out.append('final: ' + (', '.join(sorted(q.name for q in fin.iterdir() if q.suffix == '.mp4')) if fin.is_dir() else 'not made (only when you ask for the 8K)'))
    pf.write_text('\n'.join(out) + '\n')


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    c = a[0]
    if c == 'dir':
        print(outdir(a[1]))
    elif c == 'title':
        print(title(a[1]))
    elif c == 'hash':
        print(chapter_hash(a[1], int(a[2])))
    elif c == 'latest':
        v = versions(Path(a[1]), a[2] if len(a) > 2 else None); print(v[-1] if v else '')
    elif c == 'next':
        print(nxt(Path(a[1]), a[2] if len(a) > 2 else None))
    elif c == 'prune':
        prune(a[1])
    elif c == 'progress':
        progress(a[1], a[2:])
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
