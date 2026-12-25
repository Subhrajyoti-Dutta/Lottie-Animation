"""fit_captions(): gives every caption enough time to be read.

The livelier narrator speaks fast, so a caption tied to a word can be gone before anyone has read it. Captions
that share one spot on the screen form a queue. Each one that is too short gets more time, in this order:
it stays until the next caption in its spot, it comes up to EARLY seconds before its word, the one before it
gives up time it does not need, and at last the next one waits up to LATE seconds. Call it after the scenes
are written and before finish_checked().
"""
import scenekit as SK

EARLY, LATE, GAP, FADE = 1.0, 0.5, 0.1, 0.4


def want(s):
    return 1.0 + 0.27 * len(s.split())


def _last(v, d=0):
    return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], (list, tuple)) else (v if v is not None else d)


def _box(e):
    lines = e['s'].split('\n'); z = _last(e.get('size', 48))
    z = z if isinstance(z, (int, float)) else 48
    return _last(e.get('x', 960)), _last(e.get('y', 120)), max(map(len, lines)) * z * 0.56 / 2, len(lines) * z * 0.6


def _same_spot(a, b):
    (x, y, w, h), (X, Y, W, H) = _box(a), _box(b)
    return abs(y - Y) < h + H and abs(x - X) < w + W


def merge_captions(rows):
    """Two captions that follow each other too fast become one: rows of (scene, start of A, start of B, new text)."""
    for sid, a, b, new in rows:
        sc = next(x for x in SK.S if x['id'] == sid)
        T = [e for e in sc['els'] if e['t'] == 'text' and isinstance(e.get('s'), str)]
        A = next((e for e in T if e['s'].startswith(a)), None); B = next((e for e in T if e is not A and e['s'].startswith(b)), None)
        if not A or not B: raise SystemExit(f'merge_captions {sid}: {a!r} or {b!r} not found')
        A['s'] = new; A['size'] = min(_last(A.get('size', 72)), int(900 / (0.53 * max(map(len, new.split(chr(10)))))))
        if B.get('until') is None: A.pop('until', None)
        else: A['until'] = B['until']
        if B.get('sfx') and not A.get('sfx'): A['sfx'] = B['sfx']
        sc['els'].remove(B)


def fit_captions(skip=()):
    moved = 0
    for sc in SK.S:
        if sc['id'] in skip: continue
        L = SK.secs(sc['id'])
        T = [e for e in sc['els'] if e['t'] == 'text' and isinstance(e.get('s'), str) and len(e['s']) > 3 and not e.get('hold')
             and not isinstance(e.get('x'), list) and not isinstance(e.get('y'), list) and '000000000' not in e['s']]
        rows = []
        for e in sorted(T, key=lambda e: e.get('at', 0) or 0):
            r = next((r for r in rows if _same_spot(r[-1], e) and (r[-1].get('until') or 1) <= (e.get('at') or 0) + 0.3 / L), None)
            r.append(e) if r else rows.append([e])
        for r in rows:
            st = [(e.get('at') or 0) * L for e in r]; en = [(e.get('until') if e.get('until') is not None else 1) * L for e in r]
            s0, e0 = st[:], en[:]; need = [want(e['s']) + FADE for e in r]; n = len(r)
            for i in range(n):
                lack = need[i] - (en[i] - st[i])
                if lack <= 0: continue
                if i + 1 < n: en[i] = max(en[i], min(en[i] + lack, st[i + 1] - GAP))
                elif r[i].get('until') is not None and en[i] < L: en[i] = min(L, en[i] + min(lack, 0.4))
                lack = need[i] - (en[i] - st[i])
                if lack > 0:                      # earlier
                    lo = max(0.0, s0[i] - EARLY)
                    if i:
                        spare = max(0.0, (en[i - 1] - st[i - 1]) - need[i - 1])
                        lo = max(lo, en[i - 1] - spare + GAP)
                    new = min(st[i], max(lo, st[i] - lack))
                    if i and en[i - 1] > new - GAP: en[i - 1] = new - GAP
                    st[i] = new
                lack = need[i] - (en[i] - st[i])
                if lack > 0 and i + 1 < n:        # the next one waits a little
                    d = min(lack, LATE); st[i + 1] = max(st[i + 1], min(s0[i + 1] + d, en[i + 1] - 0.8)); en[i] = max(en[i], st[i + 1] - GAP)
            for _ in range(3):                    # neighbours share what is left, so none of them only flashes
                for i in range(n - 1):
                    if en[i] < st[i + 1] - 0.6: continue
                    va, vb = en[i] - st[i] - FADE, en[i + 1] - st[i + 1] - FADE
                    ra, rb = va / (need[i] - FADE), vb / (need[i + 1] - FADE)
                    if min(ra, rb) >= 0.8 or abs(ra - rb) < 0.12: continue
                    d = (va * (need[i + 1] - FADE) - vb * (need[i] - FADE)) / (need[i] + need[i + 1] - 2 * FADE)   # >0: the second one comes earlier
                    new = min(max(st[i + 1] - d, s0[i + 1] - EARLY), s0[i + 1] + LATE)
                    st[i + 1] = new; en[i] = new - GAP
            for e, a, b, a0, b0 in zip(r, st, en, s0, e0):
                if abs(a - a0) > 0.02: e['at'] = round(max(0.0, a / L), 4); moved += 1
                if abs(b - b0) > 0.02: e['until'] = round(min(1.0, b / L), 4)
                for g in sc['els']:                # the little tag under it comes with it
                    if g['t'] == 'badge' and a < a0 - 0.02 and abs((g.get('at') or 0) * L - a0) < 0.9 and abs(_last(g.get('x', 0)) - _box(e)[0]) < 700 and 0 < _last(g.get('y', 0)) - _box(e)[1] < 130:
                        g['at'] = round(max(0.0, (a + 0.15) / L), 4)
    print(f'captions: {moved} moved so they can be read')
