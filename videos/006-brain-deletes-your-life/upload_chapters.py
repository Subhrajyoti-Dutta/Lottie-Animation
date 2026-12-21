"""Prints YouTube chapter timestamps for video 006 from narration/timing.json (the chapter card
starts where the previous paragraph ends). Run after the release narration exists:
python3 videos/006-brain-deletes-your-life/upload_chapters.py"""
import json, os
t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'narration', 'timing.json')))
P = t['paragraphs']
for c in range(len(t['chapters'])):
    i = next(k for k, p in enumerate(P) if p['chapter'] == c)
    s = 0 if i == 0 else int(P[i - 1]['end'])
    title = t['chapters'][c]['title'].split('. ', 1)[-1]
    print(f'{s // 60}:{s % 60:02d} {title}')
