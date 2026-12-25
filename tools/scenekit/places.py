"""Full-frame places: the finishing step for videos whose scenes happen in drawn rooms, streets and labs.

A place is an element with ident='place-NAME', x=960, y=540 (drawn by the video's places.tsx with
shared/engine/placekit.tsx). finish_places() makes a new place open like an iris on top of the old one, out of
the cast member who carries over, and blends the furniture when the same place carries over with other items.
Call it after the scenes are written, before fit_captions() and finish_checked().
"""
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


def finish_places():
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
            if po.get('items') != pn.get('items') and 'items' in po and 'items' in pn:
                pn['was'] = po['items']; pn['swap'] = [[0, 0], [round(0.9 / SK.secs(cur['id']), 4), 1]]
            continue
        m = next((e for e in prev['els'] if e['t'] == 'char' and e['who'] in {c.get('who') for c in cur['els']} and (e.get('until') or 1) >= 1), None)
        if not m: m = next((e for e in prev['els'][::-1] if e['t'] == 'char' and (e.get('until') or 1) >= 1), None)
        if m and e_last(m, 'x') is not None: pn['from'] = [round(e_last(m, 'x')), round(e_last(m, 'y') - e_last(m, 'h') * 0.5)]
        f = 1 / SK.secs(cur['id'])
        old = {k: (_last(v) if k != 'items' else v) for k, v in po.items() if k not in ('from', 'at', 'was', 'swap')}
        old['until'] = round(1.9 * f, 4); pn['at'] = round(0.1 * f, 4)
        cur['els'].insert(0, old)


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
