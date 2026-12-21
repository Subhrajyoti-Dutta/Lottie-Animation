"""Prints the YouTube chapter list from narration/timing.json (run again after the release narration).
Run: python3 videos/014-woolly-mammoth/chapters.py"""
import json, os, re
t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'narration', 'timing.json')))
for i, c in enumerate(t['chapters']):
    s = 0 if i == 0 else max(0, int(c['start'] - 4.5))  # the chapter card starts in the pause before the words
    title = re.sub(r'^\d+\.\s*', '', c['title']).replace('Hook', 'Intro')
    print(f"{s // 60}:{s % 60:02d} {title}")
