"""Prints the YouTube chapter list for UPLOAD.md from narration/timing.json (run after the release narration)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
t = json.load(open(os.path.join(D, 'narration', 'timing.json')))
P = t['paragraphs']; seen = set()
for i, p in enumerate(P):
    if p['chapter'] in seen: continue
    seen.add(p['chapter'])
    s = 0 if i == 0 else P[i - 1]['end']
    title = next(c['title'] for c in t['chapters'] if c['index'] == p['chapter']).split('. ', 1)[1]
    print(f"{int(s // 60)}:{int(s % 60):02d} {title}")
print(f"(total {int(t['duration'] // 60)}:{int(t['duration'] % 60):02d})")
