"""Prints the YouTube chapter list for video 003 from narration/timing.json.

Run after the release narration exists (the queue's final job writes timing.json):
    python3 videos/003-neutron-star-impact/upload_chapters.py
A chapter starts where its chapter card starts: the end of the previous chapter's last paragraph.
"""
import json, os

T = json.load(open(os.path.join(os.path.dirname(__file__), 'narration', 'timing.json')))
P = T['paragraphs']
NAMES = {0: 'Five days from now'}  # the hook needs a friendlier name than "Hook"
out = []
for i, p in enumerate(P):
    if i and P[i - 1]['chapter'] == p['chapter']:
        continue
    start = 0 if i == 0 else P[i - 1]['end']
    title = next(c['title'] for c in T['chapters'] if c['index'] == p['chapter'])
    title = NAMES.get(p['chapter'], title.split('. ', 1)[-1])
    s = int(start)
    out.append(f'{s // 60}:{s % 60:02d} {title}')
print('\n'.join(out))
