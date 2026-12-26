#!/usr/bin/env python3
"""Frame-by-frame check of a video on the laptop, without disturbing anything else.

  python3 tools/qa/laptop.py 003            all chapters
  python3 tools/qa/laptop.py 003 3 4        chapters 3 and 4 only

Renders tiny (240p), silent chapters at low priority from a private copy of the project (.tmp/qa/NNN), one at a time,
and waits while any other render is running. Then tools/qa/analyze.py looks at every frame (pops, snaps, frozen
moments) and makes strips of every scene change. Output: .qa/NNN/rK/report.md, sheets/, strips/.
"""
import os, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'storage'))
import storage
sys.path.insert(0, str(ROOT / 'tools' / 'queue'))
import idle                                            # the same memory rules as the idle drafts
os.environ['PATH'] = f"{Path.home()}/.local/node/bin:{os.environ['PATH']}"
OTHER = re.compile(r'remotion.* render |\bmanim\b')


def other_render():
    for p in Path('/proc').glob('[0-9]*'):
        try: cmd = (p / 'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
        except OSError: continue
        if OTHER.search(cmd) and not re.match(r'\S*(bash|sh) -c', cmd): return cmd[:90]


def on_battery():
    """No mains power: a render would empty the battery under the user's own work."""
    P = [p for p in Path('/sys/class/power_supply').glob('*') if (p / 'type').read_text().strip() == 'Mains']
    return bool(P) and all((p / 'online').read_text().strip() == '0' for p in P)


def render(cmd, cwd):
    """True when it finished, False when it was stopped because memory got low."""
    pr = subprocess.Popen([str(ROOT / 'tools/queue/capped.sh'), idle.MEM_MAX, *cmd], cwd=cwd, start_new_session=True)
    try:
        while pr.poll() is None:
            time.sleep(1)
            if (low := idle.memory_low(pr.pid)): print('stopped:', low, flush=True); idle.stop(pr); return False
    except BaseException:
        idle.stop(pr); raise
    if pr.returncode: raise SystemExit(f'render failed (exit {pr.returncode})')
    return True


def main(vid, *chapters):
    try: storage.ensure()                              # copies, temp files and reports go to the secondary drive
    except storage.StorageMissing as e: raise SystemExit(str(e))
    tmp = ROOT / '.tmp' / 'qa-tmp'; tmp.mkdir(parents=True, exist_ok=True); os.environ['TMPDIR'] = str(tmp)
    d = ROOT / '.tmp' / 'qa' / vid; d.mkdir(parents=True, exist_ok=True)
    ex = ['/.git', '/.tmp', '/.queue', '/node_modules', '/local-files', '/docs', '/src/active.generated.ts', '__pycache__', '.qa', 'script.narration/.cache', 'script.narration/word-tests']
    ex += [f'/videos/{p.name}/narration/script.narration' for p in (ROOT / 'videos').glob('[0-9]*') if not p.name.startswith(vid)]      # recordings of the other videos: gigabytes nobody reads here
    r = subprocess.run(['rsync', '-a', '--delete', *[f'--exclude={e}' for e in ex], f'{ROOT}/', f'{d}/'])
    if r.returncode not in (0, 24): raise SystemExit(f'rsync failed: {r.returncode}')      # 24: a scratch file vanished meanwhile, harmless
    if not (d / 'node_modules').exists(): (d / 'node_modules').symlink_to(ROOT / 'node_modules')
    subprocess.run(['bash', 'tools/video/select.sh', vid], cwd=d, check=True, stdout=subprocess.DEVNULL)
    while (low := idle.memory_low()): print('waiting:', low, flush=True); time.sleep(30)      # before the bundler too
    k = 1
    while (ROOT / '.qa' / vid / f'r{k}').exists(): k += 1
    run = ROOT / '.qa' / vid / f'r{k}'; run.mkdir(parents=True)
    out = subprocess.run(['npx', 'remotion', 'compositions', 'src/index.ts', '--quiet'], cwd=d, capture_output=True, text=True, check=True).stdout
    ids = sorted({c for c in out.split() if re.fullmatch(rf'V{vid}-ch\d+', c)})
    if chapters: ids = [c for c in ids if int(c[-2:]) in map(int, chapters)]
    for c in ids:
        while (o := other_render()): print('waiting for', o, flush=True); time.sleep(20)
        while on_battery(): print('waiting: the laptop runs on battery', flush=True); time.sleep(60)
        while True:                                    # stops cleanly when memory gets low, and starts the chapter again later
            while (low := idle.memory_low()): print('waiting:', low, flush=True); time.sleep(30)
            t = time.time()
            if render(['nice', '-n', '15', 'npx', 'remotion', 'render', 'src/index.ts', c, str(run / f'{c[-4:]}.mp4'), '--muted', '--scale=0.5',
                        f"--concurrency={os.environ.get('QA_CONC', '3')}", '--jpeg-quality=75', '--log=error'], d): break
        print(c, f'{time.time() - t:.0f} s', flush=True)
    lib = ROOT / '.tmp' / 'pylib'                      # numpy comes from the narration tool's environment, Pillow from the system
    if not lib.exists():
        lib.mkdir(parents=True)
        for q in Path.home().glob('.venvs/narrate/lib/python3*/site-packages/numpy*'):
            if not q.name.endswith('.dist-info'): (lib / q.name).symlink_to(q)
    subprocess.run(['nice', '-n', '15', '/usr/bin/python3', 'tools/qa/analyze.py', vid, str(run)], cwd=ROOT, check=True, env={**os.environ, 'PYTHONPATH': str(lib)})
    print('report', run / 'report.md', flush=True)


main(*sys.argv[1:])
