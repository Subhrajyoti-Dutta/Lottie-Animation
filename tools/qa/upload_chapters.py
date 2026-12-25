#!/usr/bin/env python3
"""Fill in the YouTube chapter times of a video's UPLOAD.md from narration/timing.json.

    python3 tools/qa/upload_chapters.py 004            # rewrite the list in UPLOAD.md
    python3 tools/qa/upload_chapters.py 004 --print    # only show it

A chapter starts where the previous chapter's last paragraph ends (that is where its card starts).
The list in UPLOAD.md is the block of indented "m:ss Title" lines after the line "Chapters".
"""
import glob, json, re, sys

vid = sys.argv[1]
base = glob.glob(f'videos/{vid}-*')[0]
T = json.load(open(f'{base}/narration/timing.json'))
P, titles = T['paragraphs'], {c['index']: c['title'].split('. ', 1)[-1] for c in T['chapters']}
out = []
for i, p in enumerate(P):
    if i and P[i - 1]['chapter'] == p['chapter']:
        continue
    s = int(0 if i == 0 else P[i - 1]['end'])
    out.append(f'{s // 60}:{s % 60:02d} {titles[p["chapter"]]}')
if '--print' in sys.argv:
    print('\n'.join(out)); sys.exit()
path = f'{base}/UPLOAD.md'
text = open(path).read()
new, n = re.subn(r'(?m)^( *)Chapters\n(?:\1\d+:\d\d .*\n)+', lambda m: m[1] + 'Chapters\n' + ''.join(m[1] + l + '\n' for l in out), text, count=1)
if not n:
    sys.exit(f'no chapter list found in {path}')
open(path, 'w').write(new)
print(f'{path}: {len(out)} chapters')
