#!/usr/bin/env python3
"""Where the channel's big files live: "Animation Channel" on the laptop's secondary drive (user, 2026-12-25).

    <drive>/Videos/Animation Channel/
        001 Black Hole Fall/ ...        one folder per video (layout: tools/outputs/layout.py)
        Working files/
            scratch/                    = .tmp      render temp files, check copies, stills
            checks/                     = .qa       reports of the transition checks
            media/                      = public    music, sound effects, pictures, current narration
            voice-recordings/NNN-slug/  = videos/NNN-slug/narration/script.narration

The git folder on the main disk keeps code and text only. The old paths stay valid: they are links to the drive.
When the drive is not connected everything stops with a clear message. Nothing is ever written to the main disk instead.

    storage.py path                 print the Animation Channel folder (error when the drive is missing)
    storage.py ensure [--lenient]   the same, and make missing links (new videos). --lenient: fine without the drive
                                    on a computer that has no links at all (cloud checks)
    storage.py adopt PATH ...       move a folder that is still on the main disk to the drive: copy, compare checksums,
                                    swap in the link, and only then remove the original
"""
import getpass, glob, os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAME, WORK, MARK = 'Animation Channel', 'Working files', '.edge-of-why-storage'
MISSING = ('STOPPED: the secondary drive with the "Animation Channel" folder is not connected. '
           'Open the drive "shared" once in the Files app, then start this again. Nothing was written to the main disk.')


class StorageMissing(RuntimeError): pass


def root():
    """The Animation Channel folder, only if it really is on another drive than the main disk."""
    if os.environ.get('EDGE_STORAGE'): places = [os.environ['EDGE_STORAGE']]
    else: places = [f'/run/media/{getpass.getuser()}/shared/Videos/{NAME}', *sorted(glob.glob(f'/run/media/*/shared/Videos/{NAME}')),
                    f'/shared/Videos/{NAME}', *sorted(glob.glob(f'/media/*/shared/Videos/{NAME}'))]
    for p in map(Path, places):
        try:
            if (p / WORK / MARK).is_file() and p.stat().st_dev != os.stat('/').st_dev and os.access(p / WORK, os.W_OK): return p
        except OSError: pass
    raise StorageMissing(MISSING)


def links(base=None):
    """path in the git folder -> its place on the drive"""
    w = (base or Path('/')) / WORK
    d = {ROOT / '.tmp': w / 'scratch', ROOT / '.qa': w / 'checks', ROOT / 'public': w / 'media'}
    for v in sorted((ROOT / 'videos').glob('[0-9][0-9][0-9]-*')):
        if (v / 'narration').is_dir(): d[v / 'narration' / 'script.narration'] = w / 'voice-recordings' / v.name
    return d


def ensure(lenient=False):
    try: base = root()
    except StorageMissing:
        if lenient and not any(p.is_symlink() for p in links()): return None
        raise
    if ROOT.stat().st_dev == base.stat().st_dev: return base       # a working copy that already lives on the drive
    for p, t in links(base).items():
        if p.is_symlink():
            if Path(os.readlink(p)) != t: p.unlink(); t.mkdir(parents=True, exist_ok=True); p.symlink_to(t)
            elif not t.is_dir(): t.mkdir(parents=True, exist_ok=True)
        elif p.exists():
            raise StorageMissing(f'STOPPED: {p} is still a folder on the main disk. Move it with: python3 tools/storage/storage.py adopt "{p.relative_to(ROOT)}"')
        else: t.mkdir(parents=True, exist_ok=True); p.symlink_to(t)
    return base


def users_of(d):
    """Programs that have a file open in this folder or work in it."""
    d, out = str(d), set()
    for pid in filter(str.isdigit, os.listdir('/proc')):
        if int(pid) == os.getpid(): continue
        for l in [f'/proc/{pid}/cwd', *glob.glob(f'/proc/{pid}/fd/*')]:
            try: x = os.readlink(l)
            except OSError: continue
            if x == d or x.startswith(d + '/'): out.add(pid)
    return sorted(out)


def differences(src, dst):
    """Everything in src that is missing or different in dst (compared by content, links and times included)."""
    r = subprocess.run(['rsync', '-aHnc', '--itemize-changes', f'{src}/', f'{dst}/'], capture_output=True, text=True, check=True)
    return [l for l in r.stdout.splitlines() if l.strip()]


def adopt(rel):
    base = root(); p = (ROOT / rel) if not os.path.isabs(rel) else Path(rel)
    t = links(base).get(p)
    if t is None: sys.exit(f'{p} is not one of the working folders')
    if p.is_symlink(): print(f'{rel}: already on the drive'); return
    t.mkdir(parents=True, exist_ok=True)
    copy = ['rsync', '-aH', f'{p}/', f'{t}/']
    subprocess.run(copy, check=True)                                  # the long copy, while the folder may still be read
    if (u := users_of(p)): sys.exit(f'{p} is in use by process {", ".join(u)}; copied but not switched')
    old = p.with_name(p.name + '.moving'); p.rename(old); p.symlink_to(t)
    subprocess.run(['rsync', '-aH', f'{old}/', f'{t}/'], check=True)   # anything written meanwhile
    if (bad := differences(old, t)): sys.exit(f'{rel}: {len(bad)} differences, original kept in {old}: {bad[:3]}')
    n = sum(1 for x in old.rglob('*') if x.is_file() and not x.is_symlink())
    shutil.rmtree(old); print(f'{rel}: {n} files moved to {t} and verified')


def main():
    a = sys.argv[1:]
    try:
        if a[:1] == ['path']: print(root())
        elif a[:1] == ['ensure']: print(ensure('--lenient' in a) or '')
        elif a[:1] == ['adopt'] and a[1:]:
            for x in a[1:]: adopt(x.rstrip('/'))
        else: sys.exit(__doc__)
    except StorageMissing as e: sys.exit(str(e))


if __name__ == '__main__': main()
