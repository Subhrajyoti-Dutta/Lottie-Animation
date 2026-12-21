"""Prints YouTube chapter timestamps for video 002 from narration/timing.json.
Run after the final job (release timing): python3 videos/002-apophis-2029/chapters.py"""
import json, os
t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'narration', 'timing.json')))
for i, c in enumerate(t['chapters']):
    s = 0 if i == 0 else int(c['start'])
    title = c['title'].split('. ', 1)[-1]
    print(f"{s // 60}:{s % 60:02d} {title}")
print(f"(mode: {t.get('mode')}, length {int(t['duration']) // 60}:{int(t['duration']) % 60:02d})")
