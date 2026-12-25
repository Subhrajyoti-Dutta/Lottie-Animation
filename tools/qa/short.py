"""Captions that are on screen too briefly to read. Wanted: 1 s plus 0.27 s for every word.

Run: python3 tools/qa/short.py 003
(First version by the session that made video 002, 25 Dec 2026.)
"""
import glob, json, sys
sys.path.insert(0, 'tools/scenekit')
import scenekit as K

V = glob.glob(f'videos/{sys.argv[1]}-*')[0]
W = K.scene_windows(json.load(open(V + '/narration/timing.json')))
S = json.load(open(V + '/scenes.json'))
S = S['scenes'] if isinstance(S, dict) and 'scenes' in S else S
n = 0
for sid, sc in (S.items() if isinstance(S, dict) else [(x.get('id'), x) for x in S]):
    L = W[sid]['len'] / 30
    els = sc['els']
    nxt = [x for x in (S if isinstance(S, list) else [])]
    for e in els:
        t = e.get('s') if isinstance(e.get('s'), str) else None
        if not t or e.get('t') not in ('text', 'title', 'stamp', 'label', 'sign', 'badge', 'nametag') and not e['t'].startswith('text'):
            continue
        a = e.get('at', 0) or 0; b = e.get('until', 1) or 1
        d = (b - a) * L - 0.4; w = 1.0 + 0.27 * len(t.split())
        # a caption that stays in the next scene is fine
        i = next(k for k, x in enumerate(S) if x['id'] == sid)
        if b >= 1 and i + 1 < len(S) and any(x.get('s') == t for x in S[i + 1]['els']):
            continue
        if d < w:
            n += 1; print(f'{sid} {t[:44]!r:47} at {a * L:5.1f} of {L:4.1f} s   visible {d:.1f} s, want {w:.1f}')
print(n, 'short captions')
