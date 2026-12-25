"""Full-frame places: the finishing step for videos whose scenes happen in drawn rooms, streets and labs.

A place is an element with ident='place-NAME', x=960, y=540 (drawn by the video's places.tsx with
shared/engine/placekit.tsx). finish_places() makes a new place open like an iris on top of the old one, out of
the cast member who carries over, and blends the furniture when the same place carries over with other items.
Call it after the scenes are written, before fit_captions() and finish_checked().
"""
import re
import scenekit as SK


def _first(v): return v[0][1] if isinstance(v, list) else v
def _last(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], (list, tuple)) else v
def e_last(e, k): v = _last(e.get(k)); return v if isinstance(v, (int, float)) else None
def _place(sc): return next((e for e in sc['els'] if str(e.get('ident', '')).startswith('place-')), None)
def _last_place(sc): return next((e for e in sc['els'][::-1] if str(e.get('ident', '')).startswith('place-') and (e.get('until') or 1) >= 1), None)   # never the old place this step put in


def end_sky(tint='violet'):
    """The night sky behind the end screen, opening like the places do. Call right after end_screen()."""
    SK.S[-1]['els'].insert(0, dict(t='x000_sky', x=960, y=540, tint=tint, gr=1, ident='place-sky', iris=1, enter='iris', nokey=True))
    SK.S[-1]['floor'] = False


def fade_wear():
    """A cast member who carries over puts a new hat or glasses on (or takes them off) in half a second, never in one frame."""
    key = lambda w: (w.get('t'), w.get('k'), w.get('at'))
    for prev, cur in zip(SK.S, SK.S[1:]):
        if SK.WIN[cur['id']]['first']: continue
        f = round(0.5 / SK.secs(cur['id']), 4)
        for e in cur['els']:
            if e.get('t') != 'char' or _num(e.get('at')) > 0.06: continue
            o = next((q for q in prev['els'] if q.get('t') == 'char' and q.get('who') == e.get('who') and (q.get('until') or 1) >= 1), None)
            if not o: continue
            A, B = o.get('wear') or [], e.get('wear') or []
            ka, kb = [key(w) for w in A], [key(w) for w in B]
            if ka == kb: continue
            e['wear'] = [w if key(w) in ka else dict(w, show=[[0, 0], [f, 1]]) for w in B] + [dict({k: v for k, v in w.items() if k != 'show'}, show=[[0, 1], [f, 0]]) for w in A if key(w) not in kb]


def _num(v): return v if isinstance(v, (int, float)) else 0


def settle(*items, secs=0.8):
    """A setting of a place that the next scene no longer uses goes back to rest smoothly instead of in one frame.
    items: (scene, setting) or (scene, setting, resting value). Call before finish_places()."""
    for sid, key, *to in items:
        i = next(i for i, s in enumerate(SK.S) if s['id'] == sid); po, pn = _last_place(SK.S[i - 1]), _place(SK.S[i])
        assert po and pn and po['ident'] == pn['ident'] and key not in pn, (sid, key)
        pn[key] = [[0, _last(po[key])], [round(secs / SK.secs(sid), 4), to[0] if to else 0]]


def finish_places():
    fade_wear()
    for s in SK.S:
        s['els'] = [e for e in s['els'] if e]
        for e in s['els']:
            if 'sfx' in e and not e['sfx']: e.pop('sfx')
    first = {s['id'] for s in SK.S if SK.WIN[s['id']]['first']}
    for prev, cur in zip(SK.S, SK.S[1:]):
        if cur['id'] in first: continue
        po, pn = _last_place(prev), _place(cur)
        if not po or not pn: continue
        if po['ident'] == pn['ident']:
            for k in po:                             # where things stand in the place stays the same unless the scene says otherwise
                if k not in pn and re.fullmatch(r'[a-z][xy]', k) and isinstance(_last(po[k]), (int, float)): pn[k] = _last(po[k]); print(f"kept {prev['id']} -> {cur['id']}: {pn['t']} {k} {pn[k]}")
                elif k not in pn and isinstance(po[k], (int, float)) and not isinstance(po[k], bool) and po[k] and k not in ('at', 'until', 'sec', 'swap', 'dup'): print(f"left out {prev['id']} -> {cur['id']}: {pn['t']} {k} {po[k]}")
            if po.get('items') != pn.get('items'):
                pn['was'] = po.get('items', '*'); pn['swap'] = [[0, 0], [round(0.9 / SK.secs(cur['id']), 4), 1]]
            continue
        m = next((e for e in prev['els'] if e['t'] == 'char' and e['who'] in {c.get('who') for c in cur['els']} and (e.get('until') or 1) >= 1), None)
        if not m: m = next((e for e in prev['els'][::-1] if e['t'] == 'char' and (e.get('until') or 1) >= 1), None)
        if m and e_last(m, 'x') is not None: pn['from'] = [round(e_last(m, 'x')), round(e_last(m, 'y') - e_last(m, 'h') * 0.5)]
        f = 1 / SK.secs(cur['id'])
        old = {k: (_last(v) if k != 'items' else v) for k, v in po.items() if k not in ('from', 'at', 'was', 'swap')}
        old['until'] = round(1.9 * f, 4); pn['at'] = round(0.1 * f, 4)
        cur['els'].insert(0, old)
    for s in SK.S:                                   # the same place twice in one scene: the first gets colour blends of its own
        pl = [e for e in s['els'] if str(e.get('ident', '')).startswith('place-')]
        for i, e in enumerate(pl):
            if any(o['t'] == e['t'] for o in pl[i + 1:]): e['dup'] = 1


def finish_sky(tints, default='blue', own=()):
    """Deep space (shared/engine/skies.tsx) behind every scene, coloured per chapter: tints = {1: 'violet', ...}, chapters
    counted from 1. The moon landscape rises wherever the scene has a floor. Scenes keep their own places on top.
    scene(..., ground=True) shows the moon ground although the scene brings its own floor for a part of the time.
    own: idents of the video's full-frame places; when one follows another, the old one stays underneath until the new
    one has arrived, so the sky does not flash up in between."""
    first = {s['id'] for s in SK.S if SK.WIN[s['id']]['first']}
    for prev, cur in zip(SK.S, SK.S[1:]):
        if cur['id'] in first: continue
        po = next((e for e in prev['els'] if e.get('ident') in own and 'until' not in e), None)
        pn = next((e for e in cur['els'] if e.get('ident') in own and SK.at_of(e) <= 0.01), None)
        if not po or not pn or po['ident'] == pn['ident']: continue
        f = 1 / SK.secs(cur['id']); old = {k: _last(v) for k, v in po.items() if k != 'at'}
        old['until'] = round(1.6 * f, 4); pn['at'] = round(0.1 * f, 4); cur['els'].insert(0, old)
    for sc in SK.S:
        no = int(SK.WIN[sc['id']]['chapter']) + 1
        gr = 1 if sc.pop('ground', None) else 0 if sc.get('floor') is False else 1
        i = SK.S.index(sc); old = SK.S[i - 1]['els'][0]['gr'] if i else gr
        old = old[-1][1] if isinstance(old, list) else old
        if old != gr and not SK.WIN[sc['id']]['first']: gr = [[0, old], [round(min(0.4, 1.2 / SK.secs(sc['id'])), 4), gr]]
        sc['els'].insert(0, dict(t='x000_sky', x=960, y=540, tint=tints.get(no, default), gr=gr, ident='sky', enter='fade', nokey=True))
        sc['floor'] = False
