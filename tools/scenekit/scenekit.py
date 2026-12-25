"""Scene kit: the helpers video 001's make_scenes.py used, shared by every video.

A video's make_scenes.py looks like this:

    import os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
    from scenekit import *
    init(__file__)

    c = cue('S01')                      # c(sec) = scene fraction at `sec` s into the narration
    scene('S01', [
        ch('ollie', 960, 900, 320, [[0, 'happy'], [c(2.0), 'amazed']]),
        tx('A Rock the Size of a Stadium', 960, 140, 76, 'lemon', at=c(1.2)),
    ], bg='space')
    ...
    finish()                            # motion director, motivated entrances, no empty stage, writes scenes.json

Times inside a scene are fractions (0..1) of the scene, so a re-recorded
narration only changes narration/timing.json. Always time actions with
cue(): an action lands on the narrator's word.

What finish() adds automatically (lessons from 001, docs/production/LESSONS-FROM-001.md):
  - motion director: gestures on every expression change, matching motions for
    poses, small nods/leans on sentence starts, so nobody stands frozen;
  - motivated cast entrances: a cast member who is not already on stage from
    the previous scene walks in from the nearer side (floats in when wearing a
    helmet or with motion 'float'), arriving exactly at its `at` moment.
    Per element: entrance='walk' | 'float' | 'peek' (rises from the bottom
    edge, as if popping up) | 'none' (appears where it is: only for a real
    reason, for example revealed by a prop). Hand-made x keyframes are kept;
  - cast members are never the morph anchor (nokey);
  - no empty stage: the first prop or heading is there when the words begin.
"""
import json, math, os, sys

FPS = 30
W, H = 1920, 1080
LN = math.log

# ---------------------------------------------------------------- text helpers
SMALL = {'a', 'an', 'and', 'the', 'of', 'to', 'in', 'on', 'or', 'not', 'for', 'at', 'by', 'is', 'vs', 'as', 'but', 'from', 'into'}
KEEP = {'TB': 'TB', 'AI': 'AI', 'NASA': 'NASA', 'ESA': 'ESA', 'DNA': 'DNA', 'USGS': 'USGS', 'WHO': 'WHO', 'SETI': 'SETI', 'AD': 'AD', 'BC': 'BC',
        'UK': 'UK', 'US': 'US', 'USA': 'USA', 'CO2': 'CO2', 'REM': 'REM', 'HSAM': 'HSAM', 'MRSA': 'MRSA', 'GPS': 'GPS', 'TV': 'TV',
        'DART': 'DART', 'NEO': 'NEO', 'JPL': 'JPL', 'MIT': 'MIT', 'UN': 'UN', 'EU': 'EU', 'CDC': 'CDC', 'NIH': 'NIH',
        'LIGO': 'LIGO', 'GW': 'GW', 'UV': 'UV', 'ICU': 'ICU', 'AMR': 'AMR', 'NPS': 'NPS', 'VEI': 'VEI', 'ESO': 'ESO'}


def title_case(s, keep=None):
    """Standing rule: Title Case headings. Turns ALL-CAPS words into Title Case (acronyms in KEEP stay)."""
    keep = {**KEEP, **(keep or {})}
    out = []
    words = s.split(' ')
    for i, w in enumerate(words):
        core = w.strip('.,?!:;"\'()')
        # a word right after a full stop, question mark, exclamation or colon starts a new sentence
        start = i == 0 or words[i - 1].rstrip('"\')').endswith(('.', '?', '!', ':'))
        if w in keep or core in keep: out.append(w if w in keep else w); continue
        if w == 'A' and not start: out.append('a'); continue
        if len(core) > 1 and core.isupper() and core.isalpha():
            lw = w.lower()
            w = lw if (not start and core.lower() in SMALL) else lw[:1].upper() + lw[1:]
        elif len(core) > 1 and core.endswith("'S") and core[:-2].isupper():
            w = w[:1] + w[1:].lower()
        out.append(w)
    return ' '.join(out)


def ch(who, x, y, h=320, expr='neutral', **k):
    """A cast member. who: stella, bo, reggie, ollie, kiki, tess. expr/pose/motion may be keyframe lists."""
    return dict(t='char', who=who, x=x, y=y, h=h, expr=expr, **k)


def tx(s, x=960, y=160, size=72, color='paper', **k):
    """Heading or label (Fredoka, word by word). Title Case is applied line by line."""
    return dict(t='text', s='\n'.join(title_case(l) for l in s.split('\n')), x=x, y=y, size=size, color=color, **k)


def name_tag(s, x, y, at=0, **k):
    """Name tag for a cast member playing a real person (Inter on a lemon pill)."""
    return dict(t='text', s=s, x=x, y=y, size=34, color='ink', bg='lemon', font='body', at=at, w=700, **k)


def cap(s, at=0.1, until=None):
    """Source caption, bottom left."""
    return dict(t='cap', s='Source: ' + s, x=60, y=1000, at=at, until=until if until is not None else min(1.0, at + 0.6))


def badge(x, y, at=0, s='estimate'): return dict(t='badge', s=s, x=x, y=y, at=at)
def bh(x=960, y=480, r=120, **k): return dict(t='bh', x=x, y=y, r=r, **k)
def icon(k, x, y, s=120, **kw): return dict(t='icon', k=k, x=x, y=y, s=s, **kw)


def counter(fr, to, x=960, y=200, suffix='', prefix='', dec=0, size=110, at=0, secs=2, color='lemon'):
    return dict(t='counter', **{'from': fr}, to=to, x=x, y=y, suffix=suffix, prefix=prefix, dec=dec, size=size, at=at, secs=secs, color=color)


def stamp(s, x=960, y=420, at=0.3, color='red', size=120):
    return dict(t='text', s=title_case(s), x=x, y=y, size=size, color=color, enter='stamp', at=at, rot=-8)


# ---------------------------------------------------------------- state
TIMING = None
WIN = {}
S = []
VDIR = None
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
IMAGES = {}


CHAPTER_TAIL_SEC = 1.2


def chapter_tail(P, i):
    """Seconds the last scene of a chapter stays after its last word, before the next heading appears.
    Same number as chapterTail in shared/engine/VideoTemplate.tsx: keep the two the same."""
    if i < 0 or i >= len(P) - 1 or P[i + 1]['chapter'] == P[i]['chapter']: return 0.0
    return max(0.0, min(CHAPTER_TAIL_SEC, P[i + 1]['start'] - P[i]['end'] - 2.5))


def orbit(bodies, **sats):
    """[*orbit([rock(...)], x=.., y=.., r=110, flat=0.3, n=4)]: satellites circling the bodies. The far half of the
    orbit is drawn before (behind) the bodies, the near half after (in front of) them."""
    return [dict(t='sats', half='back', **sats), *bodies, dict(t='sats', half='front', **sats)]


def scene_windows(timing):
    P = timing['paragraphs']; out = {}
    for i, p in enumerate(P):
        frm = 0 if i == 0 else round((P[i - 1]['end'] + chapter_tail(P, i - 1)) * FPS)
        to = round((timing['duration'] if i == len(P) - 1 else p['end'] + chapter_tail(P, i)) * FPS)
        first = i == 0 or P[i - 1]['chapter'] != p['chapter']
        speech = round(p['start'] * FPS) - frm
        start_at = max(45, speech) + 4 if first and p['chapter'] > 0 else 0
        out[p['scene']] = dict(frm=frm, len=to - frm, start_at=start_at, speech=speech, chapter=p['chapter'], first=first,
                               sents=[s['start'] for s in p.get('sentences', [])], text=p.get('text', ''))
    return out


def init(make_scenes_file):
    """Load the video's narration/timing.json. Call once at the top of make_scenes.py."""
    global TIMING, WIN, VDIR, IMAGES
    VDIR = os.path.dirname(os.path.abspath(make_scenes_file))
    TIMING = json.load(open(os.path.join(VDIR, 'narration', 'timing.json')))
    WIN = scene_windows(TIMING)
    p = os.path.join(ROOT, 'shared', 'images', 'images.json')
    IMAGES = {i['id']: i for i in json.load(open(p))} if os.path.exists(p) else {}
    S.clear()


def secs(sid):
    """Length of scene `sid` in seconds after its chapter card (the time cue() spreads over)."""
    w = WIN[sid]; return max(1, w['len'] - w['start_at']) / FPS


def cue(sid):
    """c(sec): the fraction of scene `sid` at which the narration is `sec` seconds in (negative = in the pause before it).
    Word times: narration/timing.json has every sentence's start; a word inside a sentence is about 0.4 s per word
    at the channel's pace (check against the draft audio)."""
    if sid not in WIN:
        raise KeyError(f'{sid} is not in narration/timing.json (scene ids must match narration/script.md)')
    w = WIN[sid]; n = max(1, w['len'] - w['start_at'])
    return lambda sec: round(min(1.0, max(0.0, (w['speech'] + sec * FPS - w['start_at']) / n)), 4)


def sent(sid, k):
    """Seconds (relative to the scene's speech start) at which sentence k (from 0) of scene `sid` starts."""
    w = WIN[sid]; P = w['sents']
    return round(P[k] - (w['frm'] + w['speech']) / FPS, 3) if k < len(P) else None


def real(id):
    """Photo fields for a real picture from shared/images/images.json (with its on-screen credit).
    If the file has not been downloaded yet (tools/images/fetch_images.py), the drawn version is used."""
    it = IMAGES[id]
    if not os.path.exists(os.path.join(ROOT, 'public', 'img', it['file'])):
        print('WARNING: public/img/' + it['file'] + ' is missing; run tools/images/fetch_images.py. Using the drawn version.')
        return {}
    return dict(img='img/' + it['file'], credit='Image: ' + it.get('screen_credit', it['credit']))


def scene(id, els, bg='grid', **k):
    """bg: 'grid' (navy studio) or 'space'. Extra keys: morph=True, lensAt=(x, y)."""
    els = [e for e in els if e]
    for e in els:
        if e.get('t') == 'sats' and e.get('flat', 0.32) < 0.9 and not e.get('half'):
            print(f'WARNING {id}: satellites drawn on one side of their planet; use orbit([...bodies], ...)')
    S.append(dict(id=id, bg=bg, els=els, **k))


# ---------------------------------------------------------------- motion director
GESTURE = {  # expression -> (motion, seconds)
    'excited': ('celebrate', 1.8), 'happy': ('bounce', 1.2), 'amazed': ('jump', 0.9),
    'shocked': ('shake', 1.0), 'worried': ('shake', 0.8), 'scared': ('shake', 1.0),
    'confused': ('shrug', 1.6), 'thinking': ('think', 2.5), 'sad': ('still', 0.1),
    'love': ('bounce', 1.2), 'proud': ('nod', 1.0), 'neutral': ('nod', 0.8),
    'tired': ('still', 0.1), 'asleep': ('still', 0.1),
}
SLEEPY = ('tired', 'asleep')  # no lively sentence-start gestures while sleepy
QUIET = ['nod', 'bounce', 'lean', 'excite', 'hop', 'nod', 'think', 'bounce']


def keys(v):
    if isinstance(v, list): return [(a, b) for a, b in v]
    return [(0, v)]


def at_of(e):
    a = e.get('at', 0)
    return a[0][0] if isinstance(a, list) else a


def direct(scene, win):
    sec = max(1, (win['len'] - win['start_at']) / FPS)
    frac = lambda s: s / sec
    sent_p = [((s * FPS - win['frm'] - win['start_at']) / max(1, win['len'] - win['start_at'])) for s in win['sents']]
    mids = [(a + b) / 2 for a, b in zip(sent_p, sent_p[1:] + [1.0]) if b - a > 0.3]
    sent_p = sorted(p for p in sent_p + mids if 0.03 < p < 0.95)
    for n, el in enumerate(scene['els']):
        if el.get('t') != 'char': continue
        if isinstance(el.get('motion'), list): continue  # hand-made, keep
        rest = el.get('motion') or ('float' if el.get('helmet') else 'idle')
        at = at_of(el)
        ev = []  # (p, motion, seconds or None = until next)
        xs = keys(el['x'])
        for (a0, x0), (a1, x1) in zip(xs, xs[1:]):
            if abs(x1 - x0) > 60 and rest != 'float':
                ev.append((max(a0, at), 'walk', (a1 - max(a0, at)) * sec))
        ys = keys(el['y'])
        if el.get('_entrance') == 'peek':
            ev.append((at, 'hop', 0.8))
        elif at > 0 and rest != 'float' and not any(e[1] == 'walk' for e in ev) and len(ys) < 2:
            ev.append((at, 'hop', 0.6))
        for a, e in keys(el.get('expr', 'neutral')):
            if a <= 0 or e not in GESTURE: continue
            m, s = GESTURE[e]
            if rest == 'float' and m in ('jump', 'celebrate', 'bounce', 'hop'): m = 'swim'
            ev.append((a, m, s))
        for a, po in keys(el.get('pose')):
            if po == 'point': ev.append((max(a, at) + 0.01, 'point', 2.0))
            if po in ('wave', 'waveL'): ev.append((max(a, at) + 0.01, 'wave', 2.2))
            if po == 'chin': ev.append((max(a, at) + 0.01, 'think', 3.0))
            if po == 'armsUp' and rest != 'float': ev.append((max(a, at) + 0.01, 'cheer', 1.8))
        ev.sort(key=lambda e: e[0])
        busy = [(p, p + frac(s or 1)) for p, _, s in ev]
        k = n
        ex_keys = keys(el.get('expr', 'neutral'))
        def expr_at(q):
            cur = 'neutral'
            for a, e in ex_keys:
                if a <= q: cur = e
            return cur
        for p in sent_p:
            if p < at + 0.02: continue
            if expr_at(p) in SLEEPY: continue
            if any(b0 - frac(0.2) < p < b1 + frac(0.2) for b0, b1 in busy): continue
            m = 'swim' if rest == 'float' else QUIET[k % len(QUIET)]; k += 1
            if m == rest: continue
            ev.append((p, m, 1.8)); busy.append((p, p + frac(1.8)))
        ev.sort(key=lambda e: e[0])
        kf = [[0, rest]]
        for p, m, s in ev:
            p = round(min(0.99, max(0, p)), 4)
            if kf and kf[-1][0] >= p: p = round(kf[-1][0] + 0.005, 4)
            kf.append([p, m])
            if s is not None:
                end = round(p + frac(s), 4)
                kf.append([min(0.995, end), rest])
        clean = []
        for a, m in kf:
            while clean and clean[-1][0] >= a: clean.pop()
            if clean and clean[-1][1] == m: continue
            clean.append([a, m])
        el['motion'] = clean
        el.pop('_entrance', None)


# ---------------------------------------------------------------- motivated entrances
WALK_PX_PER_S = 520


def entrances(prev, cur, win):
    """A cast member who was not on stage in the previous scene of the same chapter arrives by walking (or floating,
    or peeking up from the bottom edge) so that it is in place exactly at its `at` moment."""
    on_stage = {e.get('who') for e in (prev['els'] if prev else []) if e.get('t') == 'char'}
    sec = max(1, (win['len'] - win['start_at']) / FPS)
    for el in cur['els']:
        if el.get('t') != 'char': continue
        how = el.pop('entrance', None)
        if how == 'none': continue
        if el.get('who') in on_stage and how is None: continue           # carried over from the last scene
        if isinstance(el.get('at'), list) or isinstance(el.get('x'), list) or isinstance(el.get('y'), list):
            continue                                                      # hand-made path, keep it
        x, y, h = el['x'], el['y'], el.get('h', 320)
        floaty = el.get('helmet') or el.get('motion') in ('float', 'drift', 'swim')
        how = how or ('float' if floaty else 'walk')
        at = at_of(el)
        if how == 'peek':
            dur = 1.1
            a0 = max(0.0, at - dur / sec); a1 = round(a0 + dur / sec, 4)
            el['y'] = [[round(a0, 4), H + h * 0.15], [a1, y]]
            el['at'] = round(a0, 4); el['_entrance'] = 'peek'
            continue
        edge = -h * 0.6 if x < W / 2 else W + h * 0.6
        dist = abs(x - edge)
        dur = min(2.4, max(1.1, dist / WALK_PX_PER_S))
        a0 = max(0.0, at - dur / sec); a1 = round(min(0.98, a0 + dur / sec), 4)
        el['x'] = [[round(a0, 4), round(edge)], [a1, x]]
        if how == 'float':
            el['y'] = [[round(a0, 4), y - 60], [a1, y]]
        el['at'] = round(a0, 4)


# ---------------------------------------------------------------- finish
LEAD_SKIP = {'char', 'cap', 'line', 'arrow', 'burst'}


_SIZE = dict(ship='s', icon='s', sun='r', globe='r', photo='s', bh='r')  # sizes the engine carries over by itself
_NOT_LOOK = {'dup', 'x', 'y', 't', 'at', 'until', 'enter', 'sfx', 'ident', 'morphKey', 'nokey', 'isGround', 'secs', 'fadeEnd', 'swapType', 'exit', 'on', 'idx'}


def _edge(v, last):
    if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) == 2 and isinstance(v[0][0], (int, float)): return v[-1 if last else 0][1]
    return v


def carry_jumps(a, b):
    """What stays on screen from scene a into scene b must look the same on both sides, or it jumps in one frame."""
    def key(e, last):
        r = lambda v: round(_edge(v, last)) if isinstance(_edge(v, last), (int, float)) else _edge(v, last)
        return (e['t'], e.get('who') or e.get('k') or e.get('s') or '', r(e.get('x', 0)), r(e.get('y', 0)))
    out, used = [], set()
    for eb in b['els']:
        if eb['t'] in ('char', 'text', 'rect') or at_of(eb) > 0.01: continue
        for i, ea in enumerate(a['els']):
            if i in used or ea['t'] != eb['t'] or (ea.get('until') or 1) < 1: continue
            if key(ea, True) != key(eb, False) and not (eb.get('ident') and ea.get('ident') == eb['ident']): continue
            used.add(i)
            for k in sorted((set(ea) | set(eb)) - _NOT_LOOK - {_SIZE.get(eb['t'])}):
                va, vb = _edge(ea.get(k), True), _edge(eb.get(k), False)
                if k == 'rungs':  # marks with their own `at` appear later on purpose
                    va, vb = [(r['y'], r['label']) for r in va], [(r['y'], r['label']) for r in vb if 'at' not in r]
                    if sorted(va) == sorted(vb): continue
                if k in ('from', 'to') and 'v' in eb: continue
                if vb is True and va not in (None, False): continue  # a cue that has happened by now
                # a place's setting that is left out falls back to its usual value (nearly always 0)
                if str(eb.get('ident', '')).startswith('place-') and k != 'swap' and isinstance(ea.get(k, eb.get(k)), list) and (va is None) != (vb is None) and isinstance(va if vb is None else vb, (int, float)) and (va or vb): out.append(f"carry UNSET {a['id']} -> {b['id']}: {eb['t']} {k}: {va} then {vb}")
                if va != vb and va is not None and vb is not None: out.append(f"carry JUMP {a['id']} -> {b['id']}: {eb['t']} {k}: {str(va)[:40]} then {str(vb)[:40]}")
            break
    return out


def late_carry(a, b):
    """Something that arrives in the last moments of scene a and is still there in scene b has no time to ease in: it pops."""
    w = WIN[a['id']]; n = max(1, w['len'] - w['start_at']); out = []
    for ea in a['els']:
        left = (1 - at_of(ea)) * n
        if left >= 15 or (ea.get('until') or 1) < 1: continue
        for eb in b['els']:
            if at_of(eb) <= 0.01 and eb['t'] == ea['t'] and all(_edge(ea.get(k), True) == _edge(eb.get(k), False) for k in ('x', 'y', 's', 'who', 'k')):
                out.append(f"carry POP {a['id']} -> {b['id']}: {ea['t']} {str(ea.get('s') or ea.get('who') or '')[:40]} arrives {left:.0f} frames before the scene ends"); break
    return out


def finish(expect=None, out_name='scenes.json'):
    """Apply the automatic direction and write scenes.json next to make_scenes.py."""
    ids = [s['id'] for s in S]
    missing = [p['scene'] for p in TIMING['paragraphs'] if p['scene'] not in ids]
    extra = [i for i in ids if i not in WIN]
    if missing: print('WARNING: scenes in the narration but not in make_scenes.py:', missing)
    if extra: print('WARNING: scenes in make_scenes.py but not in the narration:', extra)
    if expect: assert ids == expect, ids
    order = {p['scene']: i for i, p in enumerate(TIMING['paragraphs'])}
    S.sort(key=lambda s: order.get(s['id'], 1e9))
    prev = None
    for s in S:
        w = WIN.get(s['id'])
        if not w: continue
        entrances(prev if prev and not w['first'] else None, s, w)
        prev = s
    for s in S:
        if s['id'] in WIN: direct(s, WIN[s['id']])
    for s in S:
        for e in s['els']:
            if e.get('t') == 'char': e.setdefault('nokey', True)
    # no empty stage in the pause before the words
    for s in S:
        w = WIN.get(s['id'])
        if not w: continue
        n = max(1, w['len'] - w['start_at'])
        f0 = max(0.0, (w['speech'] - w['start_at']) / n)
        lead = [e for e in s['els'] if e.get('t') not in LEAD_SKIP and not e.get('nokey') and not e.get('bg')]
        if not lead or any(at_of(e) <= 0.004 for e in lead): continue
        pick = [e for e in lead if e.get('enter') != 'stamp' and not isinstance(e.get('at'), list) and at_of(e) <= f0 + 4.5 * FPS / n]
        if pick:
            min(pick, key=at_of)['at'] = 0
    for a, b in zip(S, S[1:]):
        if a['id'] in WIN and b['id'] in WIN and not WIN[b['id']]['first']:
            for m in carry_jumps(a, b): print(m)
            for m in late_carry(a, b): print(m)
    out = os.path.join(VDIR, out_name)
    json.dump(S, open(out, 'w'), indent=1)
    print('wrote', len(S), 'scenes to', out)
    return S
