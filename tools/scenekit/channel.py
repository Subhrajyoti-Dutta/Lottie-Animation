"""Channel-wide finishing touches for a video's make_scenes.py (videos 003 onwards), from the creator's reviews of
001 and 002 (docs/production/LESSONS-FROM-001.md):

    from channel import end_screen, finish_checked
    end_screen('S70')        # the shared ending: thanks, subscribe on the left, two video slots on the right
    finish_checked()         # finish() plus the checks below; use it instead of finish()

finish_checked() repairs keyframe order, slides text inside the safe side margins, keeps the watermark corner free, and
prints what a person must look at: labels that overlap, text on the horizon, cast members in the air or walking through
each other, watermark corner, sizes that jump.
"""
import json, os, re
import scenekit as SK

SAFE_X = 110          # title-safe side margin
WM = (1660, 880)      # watermark corner (YouTube draws the channel logo there)
HORIZON = (872, 932)  # the ground's edge runs through here


def phrase_time(sid):
    """T(phrase, off=0): scene fraction when `phrase` is spoken, plus `off` seconds."""
    c = SK.cue(sid); P = next(p for p in SK.TIMING['paragraphs'] if p['scene'] == sid)

    def T(phrase=None, off=0.0):
        if phrase is None: return c(off)
        for s in P['sentences']:
            i = s['text'].lower().find(phrase.lower())
            if i >= 0: return c(s['start'] + (s['end'] - s['start']) * i / max(1, len(s['text'])) - P['start'] + off)
        raise KeyError(f'{sid}: {phrase!r} not in the narration')
    return T


def end_screen(sid, who=('ollie', 'stella'), videos='other videos', first=None):
    """YouTube end screen (last 5 to 20 s): two 640 x 360 video slots on the right, a subscribe circle on the left.
    The scene's words: "... the other videos on this channel. Subscribe so ... And keep asking the big questions."
    followed by [pause 12]. Never names the next video, never says "Outro".
    videos = the words on which the video slots appear; first = [(phrase or None, heading), ...] in place of "Thanks for Watching"."""
    T = phrase_time(sid); tx, ch = SK.tx, SK.ch
    first = first or [(None, 'Thanks for Watching')]
    SK.scene(sid, [
        *[tx(s, 460, 190 if '\n' not in s else 210, 66 if '\n' not in s else 58, 'lemon', at=T(None, 0.2) if q is None else T(q, -0.1), until=T('keep asking', -0.3) if i == len(first) - 1 else T(first[i + 1][0], -0.13)) for i, (q, s) in enumerate(first)],
        tx('Keep Asking\nthe Big Questions', 460, 210, 58, 'lemon', at=T('keep asking')),
        dict(t='endslot', kind='video', x=1390, y=335, w=640, at=T(videos, -0.4), sfx=[[T(videos), 'reveal', 3]]),
        dict(t='endslot', kind='video', x=1390, y=755, w=640, phase=0.8, at=T(videos, 0.3)),
        dict(t='endslot', kind='subscribe', x=460, y=560, w=300, color='lemon', at=T('Subscribe', -0.2), sfx=[[T('Subscribe'), 'reveal', 3]]),
        ch(who[0], 690, 1000, 280, [[0, 'happy'], [T('keep asking'), 'excited']], pose=[[0, 'wave'], [T('Subscribe'), 'point'], [T('keep asking', -0.4), 'wave']]),
        ch(who[1], 240, 1000, 280, [[0, 'happy'], [T('Subscribe'), 'excited']], pose=[[0, None], [T('Subscribe'), 'point'], [T('keep asking', -0.4), None]]),
    ], bg='space')


# ---------------------------------------------------------------- checks
def _is_keys(v): return isinstance(v, list) and v and all(isinstance(q, (list, tuple)) and len(q) == 2 and isinstance(q[0], (int, float)) for q in v)
def _vals(v): return [q[1] for q in v] if _is_keys(v) else [v]
SKIP = {'pts', 'items', 'colors', 'marks', 'rungs', 'pages_list'}


def order_keys():
    for sc in SK.S:
        for e in sc['els']:
            for k, v in list(e.items()):
                if k in SKIP or not _is_keys(v): continue
                out = []
                for t, val in sorted(v, key=lambda q: q[0]):
                    if out and t <= out[-1][0]: t = round(out[-1][0] + 0.0005, 4)
                    out.append([t, val])
                e[k] = out


def size_of(e):
    s = e.get('size', 26 if e['t'] == 'cap' else 110 if e['t'] == 'counter' else 72)
    return max(_vals(s))


def text_w(e):
    size = size_of(e)
    if e['t'] == 'counter':
        s = f"{e.get('prefix', '')}{max(abs(e['from']), abs(e['to'])):,.{e.get('dec', 0)}f}{e.get('suffix', '')}"; k, pad = 0.53, 0
    else:
        s = str(e['s']); k = 0.62 if e.get('font') == 'body' or e['t'] == 'cap' else 0.56; pad = 60 if e.get('bg') else 0
    return min(max(len(l) for l in s.split('\n')) * size * k + pad, e.get('w', 1600))


def box(e):
    """Rest box of a text (its last place)."""
    w, n = text_w(e), str(e.get('s', '')).count('\n') + 1
    x, y, h = _vals(e['x'])[-1], _vals(e['y'])[-1], size_of(e) * 1.1 * n
    return (x, x + w, y - h / 2, y + h / 2) if e['t'] == 'cap' else (x - w / 2, x + w / 2, y - h / 2, y + h / 2)


def margins(sc):
    for e in sc['els']:
        if e.get('t') not in ('text', 'counter', 'cap'): continue
        w = text_w(e); cap = e['t'] == 'cap'
        lo, hi = (SAFE_X, 1920 - SAFE_X - w) if cap else (SAFE_X + w / 2, 1920 - SAFE_X - w / 2)
        if _is_keys(e['x']):
            for x in _vals(e['x'])[-1:]:
                if not lo - 1 <= x <= hi + 1: print(f"margin {sc['id']}: {str(e.get('s', ''))[:34]!r} ends at x={x}, outside {lo:.0f}..{hi:.0f}")
        else: e['x'] = round(min(max(e['x'], lo), max(lo, hi)))


def look(sc):
    def span(e):
        a = SK.at_of(e); u = e.get('until'); return a, (u if isinstance(u, (int, float)) else 1.01)
    T = [e for e in sc['els'] if e.get('t') in ('text', 'counter', 'cap', 'badge') and 's' in e or e.get('t') == 'counter']
    B = [(e, (e['x'] - 90, e['x'] + 90, e['y'] - 20, e['y'] + 20) if e['t'] == 'badge' and not _is_keys(e['x']) and not _is_keys(e['y']) else box(e) if e['t'] != 'badge' else None) for e in T]
    lab = 96 + 12.7 * len(SK.TIMING['chapters'][int(SK.WIN[sc['id']]['chapter'])]['title']) if 'chapters' in SK.TIMING else 430
    for i, (a, ba) in enumerate(B):
        if not ba: continue
        if ba[0] < lab + 8 and ba[2] < 112: print(f"chapter label {sc['id']}: {str(a.get('s', a['t']))[:34]!r} starts at x={ba[0]:.0f}, the label ends at {lab:.0f}")
        name = str(a.get('s', a['t']))[:34].replace('\n', ' / ')
        if sc.get('floor') is not False and a['t'] != 'badge' and not a.get('bg') and ba[2] < HORIZON[1] and ba[3] > HORIZON[0] and not (ba[2] > 905 or ba[3] < 890):
            print(f"horizon {sc['id']}: {name!r} y {ba[2]:.0f}..{ba[3]:.0f}")
        if ba[1] > WM[0] and ba[3] > WM[1]: print(f"watermark {sc['id']}: {name!r}")
        for b, bb in B[i + 1:]:
            if not bb: continue
            (a0, a1), (b0, b1) = span(a), span(b)
            if min(a1, b1) - max(a0, b0) < 0.004: continue
            if min(ba[1], bb[1]) - max(ba[0], bb[0]) > 6 and min(ba[3], bb[3]) - max(ba[2], bb[2]) > 6:
                print(f"overlap {sc['id']}: {name!r} and {str(b.get('s', b['t']))[:34]!r}")
    cast = [e for e in sc['els'] if e.get('t') == 'char']
    for e in cast:
        h = max(_vals(e.get('h', 320))); y = _vals(e['y'])[-1]; x = _vals(e['x'])[-1]
        if sc.get('floor') is not False and not e.get('on') and not e.get('helmet') and not 900 <= y <= 2.80:
            print(f"feet {sc['id']}: {e['who']} at y={y}, the ground is 900 to 1080 (floor=False?)")
        for t, (b, bb) in enumerate(B):
            if not bb or b.get('bg'): continue
            (a0, a1), (b0, b1) = span(e), span(b)
            if min(a1, b1) - max(a0, b0) < 0.02: continue
            if min(x + h * .3, bb[1]) - max(x - h * .3, bb[0]) > 6 and min(y, bb[3]) - max(y - h * 0.97, bb[2]) > 6:
                print(f"cast on text {sc['id']}: {e['who']} and {str(b.get('s', b['t']))[:34]!r}")
        if len(_vals(e['x'])) == 2 and _is_keys(e['x']) and not 0 <= _vals(e['x'])[0] <= 1920:
            (a0, x0), (a1, x1) = e['x']
            for o in cast:
                if o is e or _is_keys(o['x']) and len(o['x']) > 2: continue
                ox = _vals(o['x'])[-1]
                if SK.at_of(o) <= a1 and o.get('until', 2) > a0 and min(x0, x1) + 40 < ox < max(x0, x1) - 40:
                    print(f"walk {sc['id']}: {e['who']} walks through {o['who']}")


KEYABLE = {'char', 'bh', 'circle', 'icon', 'sun', 'globe', 'stuff', 'photo', 'galaxy', 'tide', 'bigstar', 'clock', 'heartbeat', 'digital', 'bubble', 'rack', 'flip', 'rect', 'paper', 'ship'}
HUD = {('flip', 'chip'), ('digital', 'tide'), ('x007_awake', 'awake')}   # small counters that stay in a corner


def transitions():
    """One shape leads from every scene to the next. Marks full-frame places as backdrops (the engine draws them under
    what is still leaving) and small counters as hud; neither counts as a carry-over. When nothing else carries over,
    the key shape of the old scene streams into the first shape of the new one, so that shape must be there early."""
    first = {s['id'] for s in SK.S if SK.WIN[s['id']]['first']}
    for sc in SK.S:
        for e in sc['els']:
            i = str(e.get('ident', ''))
            if e['t'] == 'x000_sky' or i.startswith('place') or i in ('day', 'field', 'night', 'room', 'city') and e['t'].startswith('x0'): e['backdrop'] = True
            if (e['t'], i) in HUD: e['hud'] = True

    def same(a, b):
        if a['t'] != b['t']: return False
        if a.get('ident') or b.get('ident'): return a.get('ident') == b.get('ident')
        if a['t'] == 'char': return a['who'] == b['who']
        if a['t'] == 'icon': return a.get('k') == b.get('k')
        return all(_vals(a.get(k))[-1] == _vals(b.get(k))[0] for k in ('x', 'y')) and a.get('s') == b.get('s')
    for prev, cur in zip(SK.S, SK.S[1:]):
        if cur['id'] in first: continue
        P = [e for e in prev['els'] if (e.get('until') or 1) >= 1 and not e.get('backdrop') and not e.get('hud')]
        N = [e for e in cur['els'] if SK.at_of(e) <= 0.01 and not e.get('backdrop') and not e.get('hud')]
        if any(same(a, b) for a in P for b in N): continue
        ok = lambda e: not e.get('nokey') and not e.get('backdrop') and not e.get('hud') and (e['t'] in KEYABLE or e['t'].startswith('x0'))
        if not any(ok(e) for e in P): print(f"transition {prev['id']} to {cur['id']}: no shape left on screen to lead on")
        if any(ok(e) for e in N): continue
        L = SK.secs(cur['id'])
        c = sorted((e for e in cur['els'] if ok(e) and isinstance(SK.at_of(e), (int, float)) and SK.at_of(e) * L <= 2.8 and not (e['t'] == 'char' and _is_keys(e['x']))), key=SK.at_of)
        pl = [next((e.get('ident') for e in q['els'][::-1] if e.get('backdrop')), None) for q in (prev, cur)]
        early = [e for e in cur['els'] if not e.get('backdrop') and not e.get('hud') and isinstance(SK.at_of(e), (int, float)) and SK.at_of(e) * L <= 2.8]
        if c: c[0]['at'] = 0
        elif not early and pl[0] == pl[1]: print(f"transition {prev['id']} to {cur['id']}: the new scene has no shape in its first 2.8 s")


def clear_label(sc):
    """A heading level with the chapter label moves right until it is clear of it (and shrinks if there is no room)."""
    if 'chapters' not in SK.TIMING: return
    lab = 96 + 12.7 * len(SK.TIMING['chapters'][int(SK.WIN[sc['id']]['chapter'])]['title'])
    for e in sc['els']:
        if e.get('t') != 'text' or _is_keys(e['x']) or _is_keys(e['y']) or _is_keys(e.get('size')): continue
        b = box(e)
        if b[2] >= 112 or b[0] >= lab + 14: continue
        room = 1920 - SAFE_X - lab - 14
        if text_w(e) > room: e['size'] = int(e.get('size', 72) * room / text_w(e))
        e['x'] = round(max(e['x'], lab + 15 + text_w(e) / 2))


def handover(wait=0.75):
    """A heading of the last scene is still fading out when the next scene starts: a new one in the same spot waits."""
    first = {s['id'] for s in SK.S if SK.WIN[s['id']]['first']}
    for prev, cur in zip(SK.S, SK.S[1:]):
        if cur['id'] in first: continue
        old = [e for e in prev['els'] if e.get('t') == 'text' and (e.get('until') or 1) >= 1]
        L = SK.secs(cur['id'])
        for e in cur['els']:
            if e.get('t') != 'text' or not isinstance(SK.at_of(e), (int, float)) or SK.at_of(e) * L >= wait: continue
            b = box(e)
            if any(o['s'] == e['s'] and _vals(o['x'])[-1] == _vals(e['x'])[0] and _vals(o['y'])[-1] == _vals(e['y'])[0] for o in old): continue
            if any(min(b[1], q[1]) - max(b[0], q[0]) > 6 and min(b[3], q[3]) - max(b[2], q[2]) > 6 for q in map(box, old)) and (e.get('until') or 2) * L > wait + 1: e['at'] = round(wait / L, 4)


def sound_names():
    """A sound the mixer does not know stops the render, so stop here instead (families live in shared/audio/SoundLayer.tsx)."""
    src = open(os.path.join(os.path.dirname(__file__), '..', '..', 'shared', 'audio', 'SoundLayer.tsx')).read()
    known = set(re.findall(r"^  (\w+): \[", src[src.index('const FAMILY'):src.index('} as const')], re.M))
    for sc in SK.S:
        for e in sc['els'] + [sc]:
            x = e.get('sfx') or []
            for q in ([[0, x]] if isinstance(x, str) else x):
                if q[1] not in known: raise SystemExit(f"{sc['id']}: unknown sound '{q[1]}' (known: {', '.join(sorted(known))})")


def finish_checked(no_floor=(), **k):
    """finish() with the channel's checks. no_floor: scenes without the drawn ground (also: scene(..., floor=False))."""
    for sc in SK.S:
        if sc['id'] in no_floor: sc['floor'] = False
    order_keys(); SK.finish(**k); order_keys(); transitions(); handover()
    for sc in SK.S:
        margins(sc); clear_label(sc); look(sc)
    sound_names()
    json.dump(SK.S, open(os.path.join(SK.VDIR, 'scenes.json'), 'w'), indent=1)
