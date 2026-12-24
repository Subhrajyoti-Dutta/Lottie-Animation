#!/usr/bin/env python3
"""Laptop job queue: one job at a time, never stops.

Jobs are JSON files dropped into .queue/inbox/ (by any thread, through the
laptop folder). Each names a job script in tools/queue/jobs/ and a video:

    {"job": "final", "video": "002", "by": "002 thread"}

Rules (user, 2026-12-21): one memory-heavy job at a time, at most 12 of the
16 cores, the run must never stop halfway. So:
  - exactly one job runs at a time, pinned to cores 0-11 and niced;
  - light jobs (narration drafts, word tests, thumbnails) go before heavy
    ones (renders), oldest first inside each group;
  - a failed job is retried once, then marked failed, and the queue moves on;
  - a job killed by a crash or restart goes back to the inbox (job scripts
    are resumable: renders keep finished chapter parts);
  - before a heavy job the runner waits for enough free memory.

State: .queue/heartbeat.json (now), .queue/done/*.json (results),
.queue/logs/*.log (full output). Run under systemd (see install.sh).
"""
import json, os, re, shutil, signal, subprocess, sys, threading, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
Q = ROOT / '.queue'
INBOX, RUNNING, DONE, LOGS, RESULTS = (Q / d for d in ('inbox', 'running', 'done', 'logs', 'results'))
JOBS = ROOT / 'tools' / 'queue' / 'jobs'

LIGHT = {'selftest', 'narrate-draft', 'pron-test', 'thumbs', 'fetch-images', 'commit', 'setup-enhance', 'stills'}
HEAVY = {'draft', 'final', 'render8k', 'narrate-release', 'speedtest8k'}
TIMEOUT_H = {'draft': 6, 'selftest': 0.3, 'narrate-draft': 1.5, 'pron-test': 0.5, 'thumbs': 0.5, 'fetch-images': 0.5, 'commit': 0.2,
             'setup-enhance': 1.5, 'stills': 0.5, 'final': 12, 'narrate-release': 6, 'render8k': 20, 'speedtest8k': 1}
CORES = os.environ.get('QUEUE_CORES', '0-11')
MIN_FREE_GB_HEAVY = 5.0
VIDEO_RE = re.compile(r'^\d{3}$')
NO_VIDEO = {'selftest', 'fetch-images', 'commit', 'setup-enhance'}  # jobs that need no video number

_state = {'job': None, 'started': None}
_stop = False


def now(): return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def mem_avail_gb():
    try:
        for line in open('/proc/meminfo'):
            if line.startswith('MemAvailable:'): return int(line.split()[1]) / 1048576
    except OSError: pass
    return -1.0


def disk_free_gb(): return shutil.disk_usage(ROOT).free / 1e9


def heartbeat_loop():
    while not _stop:
        try:
            hb = {'time': now(), 'pid': os.getpid(), 'job': _state['job'], 'job_started': _state['started'],
                  'mem_available_gb': round(mem_avail_gb(), 2), 'disk_free_gb': round(disk_free_gb(), 1),
                  'load': os.getloadavg(), 'blocked': _state.get('waiting'), 'waiting': sorted(p.name for p in INBOX.glob('*.json'))}
            tmp = Q / 'heartbeat.json.tmp'
            tmp.write_text(json.dumps(hb, indent=1))
            tmp.replace(Q / 'heartbeat.json')
        except Exception as e:  # never let the heartbeat kill the runner
            print('heartbeat error', e, flush=True)
        time.sleep(15)


def load(p: Path):
    try:
        d = json.loads(p.read_text())
        if not isinstance(d, dict): raise ValueError('not an object')
        return d
    except Exception as e:
        return {'_bad': str(e)}


def finish(p: Path, d: dict, status: str, **extra):
    d.update(status=status, finished=now(), **extra)
    res = RESULTS / (p.stem + '.json')
    if res.exists():
        try: d['result'] = json.loads(res.read_text())
        except Exception as e: d['result_error'] = str(e)
    (DONE / p.name).write_text(json.dumps(d, indent=1))
    p.unlink(missing_ok=True)
    print(now(), status, p.name, flush=True)


def pick():
    cands = []
    for p in sorted(INBOX.glob('*.json')):
        d = load(p)
        if '_bad' in d:
            finish(p, d, 'rejected', reason='unreadable JSON: ' + d['_bad']); continue
        job, vid = d.get('job'), str(d.get('video', ''))
        if job not in LIGHT | HEAVY or not (JOBS / f'{job}.sh').exists():
            finish(p, d, 'rejected', reason=f'unknown job {job!r}'); continue
        if job not in NO_VIDEO and not VIDEO_RE.match(vid):
            finish(p, d, 'rejected', reason=f'bad video {vid!r}'); continue
        cands.append((p, d))
    # a newer request for the same job+video replaces an older waiting one
    seen = {}
    for p, d in cands:
        key = (d['job'], str(d.get('video')), json.dumps(d.get('words', '')), d.get('version', ''))
        if key in seen:
            op, od = seen[key]
            finish(op, od, 'superseded', by_file=p.name)
        seen[key] = (p, d)
    live = list(seen.values())
    if not live: return None
    # light first, then by priority field (lower first), then oldest file
    live.sort(key=lambda pd: (pd[1]['job'] in HEAVY, pd[1].get('priority', 5), pd[0].name))
    return live[0]


FOREIGN = r'remotion.*render|chrome-headless-shell|resemble|narrate .*--release|enhance_chunks'
PAUSE = ROOT / '.queue' / 'pause'


def foreign_busy():
    """True while someone else (for example another session's render) is using the laptop,
    or while .queue/pause exists. The runner only checks this between its own jobs,
    so anything it finds is not ours."""
    if PAUSE.exists(): return 'pause file'
    try:
        out = subprocess.run(['pgrep', '-af', FOREIGN], capture_output=True, text=True).stdout
    except OSError:
        return None
    lines = [l for l in out.splitlines() if 'pgrep' not in l]
    return lines[0][:120] if lines else None


def run(p: Path, d: dict):
    job, vid = d['job'], str(d.get('video', ''))
    if job != 'commit':
        n = 0
        while (why := foreign_busy()):
            if n % 20 == 0: print(now(), 'waiting, laptop busy:', why, flush=True)
            _state.update(waiting=f'laptop busy: {why}')
            n += 1; time.sleep(30)
        _state.update(waiting=None)
    if job in HEAVY:
        t0 = time.time()
        while mem_avail_gb() < MIN_FREE_GB_HEAVY and time.time() - t0 < 900:
            print(now(), f'waiting for memory ({mem_avail_gb():.1f} GB free)', flush=True); time.sleep(30)
    rp = RUNNING / p.name
    d['attempts'] = d.get('attempts', 0) + 1
    d['started'] = now()
    rp.write_text(json.dumps(d, indent=1)); p.unlink(missing_ok=True)
    _state.update(job=p.name, started=d['started'])
    log = LOGS / (p.stem + f'.try{d["attempts"]}.log')
    env = dict(os.environ, JOB_FILE=str(rp), JOB_NAME=p.stem, JOB_RESULT=str(RESULTS / (p.stem + '.json')),
               REPO=str(ROOT), QUEUE_CORES=CORES)
    cmd = ['nice', '-n', '5', 'taskset', '-c', CORES, 'bash', str(JOBS / f'{job}.sh'), vid]
    print(now(), 'start', p.name, 'attempt', d['attempts'], flush=True)
    with open(log, 'w') as lf:
        lf.write(f'# {now()} {" ".join(cmd)}\n# job: {json.dumps(d)}\n'); lf.flush()
        try:
            pr = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True)
            rc = pr.wait(timeout=TIMEOUT_H.get(job, 2) * 3600)
        except subprocess.TimeoutExpired:
            os.killpg(pr.pid, signal.SIGTERM); time.sleep(20)
            try: os.killpg(pr.pid, signal.SIGKILL)
            except ProcessLookupError: pass
            rc = 124
            lf.write(f'\n# TIMEOUT after {TIMEOUT_H.get(job, 2)} h\n')
    _state.update(job=None, started=None)
    d['log'] = str(log)
    if rc == 0:
        finish(rp, d, 'ok')
    elif rc == 3:  # job script says: skipped on purpose (for example not enough disk for 8K)
        finish(rp, d, 'skipped', exit_code=rc)
    elif d['attempts'] < 2:
        d['last_exit_code'] = rc
        rp.rename(INBOX / p.name)
        print(now(), 'retry later', p.name, 'exit', rc, flush=True)
    else:
        finish(rp, d, 'failed', exit_code=rc)


def main():
    global _stop
    for d in (INBOX, RUNNING, DONE, LOGS, RESULTS): d.mkdir(parents=True, exist_ok=True)
    # crash recovery: anything that was running goes back to the inbox
    for p in RUNNING.glob('*.json'):
        print(now(), 'requeue after restart', p.name, flush=True)
        p.rename(INBOX / p.name)
    threading.Thread(target=heartbeat_loop, daemon=True).start()
    def bye(*_):
        global _stop
        _stop = True
        sys.exit(0)
    signal.signal(signal.SIGTERM, bye)
    print(now(), 'queue runner up, cores', CORES, flush=True)
    while True:
        try:
            nxt = pick()
            if nxt: run(*nxt)
            else: time.sleep(20)
        except Exception as e:  # never stop
            print(now(), 'runner error', repr(e), flush=True)
            time.sleep(30)


if __name__ == '__main__':
    main()
