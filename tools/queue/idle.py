#!/usr/bin/env python3
"""Low-priority 480p drafts while the laptop is idle (user, 2026-12-25).

    python3 tools/queue/idle.py run            the background runner (one draft at a time)
    python3 tools/queue/idle.py add 003 [...]  queue a video for a draft (its narration must be made first)
    python3 tools/queue/idle.py drop 003       take a video out of the queue
    python3 tools/queue/idle.py pause|resume   hold everything until resumed (.queue/idle/pause)
    python3 tools/queue/idle.py status

A draft starts only when ALL of these are true, and stops cleanly as soon as one is false:
  - nobody has touched the laptop for IDLE_START_S (to start) / it is still untouched (to go on);
  - no video or call is keeping the screen awake;
  - it runs on mains power;
  - no other render or heavy job is running (Apophis, Goedel, anything that uses several cores);
  - enough free memory: MEM_START_GB to start, and never below MEM_STOP_GB while running, and the system is not
    already struggling for memory (the kernel's own pressure figure);
  - its own memory stays under MEM_MAX: past that the kernel ends the draft alone (tools/queue/capped.sh);
  - the secondary drive with "Animation Channel" is connected (nothing is ever written to the main disk instead);
  - the draft is not paused.
Stopping ends the render's processes, so its memory is given back at once (a frozen render would keep it).
The draft starts again later from the first chapter that is not finished yet.

Every draft renders from its own snapshot of the project (.tmp/idle/NNN), so work on other videos in this
folder, tools/video/select.sh and half-finished edits can never disturb it, and it never disturbs them.
"""
import json, os, re, shutil, signal, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'storage'))
import storage
Q = ROOT / '.queue' / 'idle'
LIST, STATE, PAUSE, LOGS = Q / 'videos.json', Q / 'state.json', Q / 'pause', Q / 'logs'
SNAP = ROOT / '.tmp' / 'idle'

IDLE_START_S = 5 * 60      # untouched this long before a draft starts
IDLE_LOST_S = 4            # the laptop was used in the last few seconds: stop
MEM_START_GB = 6.0         # the laptop ran out of memory on 2026-12-25 (15 GB, with a virtual machine and other renders)
MEM_STOP_GB = 3.0
MEM_MAX = '5G'             # hard limit for the whole draft
PRESSURE_MAX = 10.0        # percent of the last 10 s in which some program had to wait for memory
FOREIGN_CORES = 2.5        # other programs using more cores than this ...
FOREIGN_FOR_S = 20         # ... for this long count as another heavy job
MAX_TRIES = 2              # real failures (not stops) before a video is set aside
CORES = os.environ.get('IDLE_CORES', '0-11')
CONC = os.environ.get('IDLE_CONCURRENCY', '4')
HZ = os.sysconf('SC_CLK_TCK')
RENDERERS = re.compile(r'remotion.* render |tools/queue/jobs/(draft|final|render8k|narrate-release)|resemble|\bmanim\b|narrate .*--release')


def now(): return time.strftime('%Y-%m-%d %H:%M:%S')
def say(*a): print(now(), *a, flush=True)


def read(p, default):
    try: return json.loads(p.read_text())
    except (OSError, ValueError): return default


def write(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_suffix('.tmp'); t.write_text(json.dumps(d, indent=1)); t.replace(p)


# ---------- is the laptop free? ----------
def gdbus(dest, path, method, *args):
    try:
        r = subprocess.run(['gdbus', 'call', '--session', '--dest', dest, '--object-path', path, '--method', method, *args],
                           capture_output=True, text=True, timeout=10)
        return r.stdout if r.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def idle_seconds():
    """Seconds since the last key press or pointer move; None when unknown (then nothing is started)."""
    out = gdbus('org.gnome.Mutter.IdleMonitor', '/org/gnome/Mutter/IdleMonitor/Core', 'org.gnome.Mutter.IdleMonitor.GetIdletime')
    m = re.search(r'uint64 (\d+)', out or '')
    return int(m.group(1)) / 1000 if m else None


def watching():
    """True while a player or browser keeps the screen awake (a film, a call)."""
    out = gdbus('org.gnome.SessionManager', '/org/gnome/SessionManager', 'org.gnome.SessionManager.IsInhibited', '8')
    return 'true' in (out or '')


def on_mains():
    for p in Path('/sys/class/power_supply').glob('*'):
        try:
            if (p / 'type').read_text().strip() == 'Mains' and (p / 'online').read_text().strip() == '1': return True
        except OSError: pass
    return False


def mem_gb():
    for line in open('/proc/meminfo'):
        if line.startswith('MemAvailable:'): return int(line.split()[1]) / 1048576
    return 0.0


def pressure():
    try: return float(re.search(r'some avg10=([\d.]+)', open('/proc/pressure/memory').read()).group(1))
    except (OSError, AttributeError): return 0.0


def memory_low(running=None):
    """Why there is not enough memory; None when there is. Used by tools/qa/laptop.py as well."""
    m, q = mem_gb(), pressure()
    if m < (MEM_STOP_GB if running else MEM_START_GB): return f'only {m:.1f} GB memory free'
    if q > PRESSURE_MAX: return f'programs are waiting for memory ({q:.0f}%)'
    return None


def procs():
    """pid -> (parent, session, cpu seconds)"""
    d = {}
    for p in os.listdir('/proc'):
        if not p.isdigit(): continue
        try: f = open(f'/proc/{p}/stat').read().rsplit(')', 1)[1].split()
        except (OSError, IndexError): continue
        d[int(p)] = (int(f[1]), int(f[3]), (int(f[11]) + int(f[12])) / HZ)
    return d


def ours(P, root):
    """The draft's own processes: everything below it, and everything in its session."""
    if not root: return set()
    kids = {}
    for pid, (pp, _, _) in P.items(): kids.setdefault(pp, []).append(pid)
    out, todo = set(), [root] + [p for p, (_, s, _) in P.items() if s == root]
    while todo:
        p = todo.pop()
        if p in out: continue
        out.add(p); todo += kids.get(p, [])
    return out


class Watch:
    """Finds other heavy work: a known render command, or programs that use several cores for a while."""
    def __init__(self): self.last, self.t, self.since = None, 0, None

    def foreign(self, root=None):
        P, t = procs(), time.time(); mine = ours(P, root) | {os.getpid()}
        for pid in P:
            if pid in mine: continue
            try: cmd = open(f'/proc/{pid}/cmdline').read().replace('\0', ' ')
            except OSError: continue
            if RENDERERS.search(cmd) and not cmd.startswith(('grep', 'pgrep', 'tail')) and '/claude ' not in cmd[:200]:
                if re.match(r'\S*(bash|sh) -c', cmd): continue      # a shell line that only mentions a render
                return 'another render is running: ' + cmd[:90]
        cur = {p: v[2] for p, v in P.items() if p not in mine}
        if self.last is not None and t > self.t:
            cores = sum(max(0, c - self.last[p]) for p, c in cur.items() if p in self.last) / (t - self.t)
            if cores < FOREIGN_CORES: self.since = None
            elif self.since is None: self.since = t
        self.last, self.t = cur, t
        if self.since and t - self.since >= FOREIGN_FOR_S: return 'other programs are using the processor'
        return None


def blocked(w, running=None):
    """Why a draft may not start (or go on); None when the laptop is free."""
    if PAUSE.exists(): return 'paused'
    if running and (low := memory_low(running)): return low
    try: storage.root()
    except storage.StorageMissing: return 'the secondary drive with "Animation Channel" is not connected'
    f = w.foreign(running)
    if f: return f
    if not on_mains(): return 'on battery'
    i = idle_seconds()
    if i is None: return 'cannot tell if the laptop is in use'
    if i < (IDLE_LOST_S if running else IDLE_START_S): return 'the laptop is in use'
    if watching(): return 'something is playing on the laptop'
    return memory_low(running)


# ---------- the work ----------
def snapshot(vid):
    """Fresh copy of the project's code for this draft. Media, recordings and node_modules are shared by links."""
    storage.ensure()
    d = SNAP / vid; d.mkdir(parents=True, exist_ok=True)
    ex = ['/.git', '/.tmp', '/.queue', '/node_modules', '/local-files', '/docs', '/src/active.generated.ts', '__pycache__', '.qa', 'script.narration/.cache', 'script.narration/word-tests']
    ex += [f'/videos/{p.name}/narration/script.narration' for p in (ROOT / 'videos').glob('[0-9]*') if not p.name.startswith(vid)]      # recordings of the other videos: gigabytes nobody reads here
    subprocess.run(['rsync', '-a', '--delete', *[f'--exclude={e}' for e in ex], f'{ROOT}/', f'{d}/'], check=True)
    if not (d / 'node_modules').exists(): (d / 'node_modules').symlink_to(ROOT / 'node_modules')
    (d / '.queue' / 'inbox').mkdir(parents=True, exist_ok=True)
    return d


def stop(pr):
    P = procs(); mine = ours(P, pr.pid)
    for sig, wait in ((signal.SIGTERM, 6), (signal.SIGKILL, 5)):
        for p in mine:
            try: os.kill(p, sig)
            except OSError: pass
        t = time.time()
        while time.time() - t < wait and any(Path(f'/proc/{p}').exists() for p in mine):
            pr.poll(); time.sleep(0.3)
        mine = {p for p in mine if Path(f'/proc/{p}').exists()}
        if not mine: break
    pr.wait()


def draft(vid, w):
    """'done', 'stopped' (try again later) or 'failed'."""
    d = snapshot(vid)
    LOGS.mkdir(parents=True, exist_ok=True); log = LOGS / f'{vid}.log'
    res = Q / f'{vid}.result.json'; res.unlink(missing_ok=True)
    env = dict(os.environ, REPO=str(d), JOB_RESULT=str(res), RENDER_CONCURRENCY=CONC, IDLE_DRAFT='1')
    cmd = [str(ROOT / 'tools/queue/capped.sh'), MEM_MAX, 'nice', '-n', '19', 'ionice', '-c', '3', 'taskset', '-c', CORES, 'bash', '-c',
           'bash tools/queue/jobs/draft.sh "$1" && if [ -f "$(ls -d videos/"$1"-*)/thumbs.json" ]; then bash tools/queue/jobs/thumbs.sh "$1"; fi', 'idle-draft', vid]
    say('start', vid)
    with open(log, 'a') as lf:
        lf.write(f'\n# {now()} start\n'); lf.flush()
        pr = subprocess.Popen(cmd, cwd=d, env=env, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            while pr.poll() is None:
                time.sleep(1)
                why = blocked(w, pr.pid)
                if why:
                    stop(pr); lf.write(f'\n# {now()} stopped: {why}\n'); say('stopped', vid, '-', why); state(None, why)
                    return 'stopped'
        except BaseException:
            stop(pr); raise
    say('finished' if pr.returncode == 0 else f'FAILED (exit {pr.returncode}, see {log})', vid)
    return 'done' if pr.returncode == 0 else 'failed'


def state(vid, why=None):
    write(STATE, {'time': now(), 'pid': os.getpid(), 'rendering': vid, 'waiting_because': why, 'memory_free_gb': round(mem_gb(), 1)})


def run():
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    w, shown = Watch(), None
    say('idle drafts: runner up')
    while True:
        jobs = read(LIST, [])
        todo = [j for j in jobs if j['status'] == 'waiting']
        why = 'nothing to render' if not todo else blocked(w)
        state(None, why)
        if why != shown: say('waiting:' if why else 'free', why or ''); shown = why
        if why: time.sleep(15); continue
        vid = todo[0]['video']; state(vid)
        r = draft(vid, w); shown = None
        jobs = read(LIST, [])
        for j in jobs:
            if j['video'] != vid: continue
            if r == 'done':
                j.update(status='done', finished=now(), result=read(Q / f'{vid}.result.json', {}))
                shutil.rmtree(SNAP / vid, ignore_errors=True)
            elif r == 'failed':
                j['tries'] = j.get('tries', 0) + 1
                if j['tries'] >= MAX_TRIES: j['status'] = 'failed'
        write(LIST, jobs)


def main():
    a = sys.argv[1:] or ['status']
    Q.mkdir(parents=True, exist_ok=True)
    if a[0] == 'run': run()
    elif a[0] in ('add', 'drop'):
        jobs = [j for j in read(LIST, []) if j['video'] not in a[1:]]
        if a[0] == 'add': jobs += [{'video': v, 'status': 'waiting', 'added': now()} for v in a[1:]]
        write(LIST, jobs)
    elif a[0] == 'pause': PAUSE.touch()
    elif a[0] == 'resume': PAUSE.unlink(missing_ok=True)
    if a[0] != 'run':
        print(json.dumps({'state': read(STATE, None), 'paused': PAUSE.exists(), 'videos': read(LIST, [])}, indent=1))


if __name__ == '__main__':
    main()
