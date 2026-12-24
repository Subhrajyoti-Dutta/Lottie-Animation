"""Prints the YouTube chapter list for video 001 from narration/timing.json.

    python3 videos/001-black-hole-fall/upload_chapters.py

A chapter starts where its chapter card starts: the end of the previous chapter's last paragraph.
YouTube rules (checked 2026-12-24): first timestamp 0:00, at least three, each chapter at least 10 s.
"""
import json, os

T = json.load(open(os.path.join(os.path.dirname(__file__), 'narration', 'timing.json')))
P = T['paragraphs']
NAMES = {0: "She crossed the line"}  # the first chapter reads better on YouTube as a hook line
rows = []
for i, p in enumerate(P):
    if i and P[i - 1]['chapter'] == p['chapter']:
        continue
    start = 0 if i == 0 else P[i - 1]['end']
    title = next(c['title'] for c in T['chapters'] if c.get('index', T['chapters'].index(c)) == p['chapter'])
    rows.append((int(start), NAMES.get(p['chapter'], title.split('. ', 1)[-1])))
for (a, _), (b, _) in zip(rows, rows[1:] + [(int(T['duration']), '')]):
    assert b - a >= 10, 'a chapter is shorter than 10 s'
print('\n'.join(f'{s // 60}:{s % 60:02d} {t}' for s, t in rows))
