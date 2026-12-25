#!/usr/bin/env python3
"""Builds a video's scenes and lists EVERY cue phrase that is no longer in the narration (not only the first).
    python3 tools/qa/cues.py 003     (uses narration/timing.json; run estimate_timing.py first after a script change)"""
import glob, re, sys
f = glob.glob(f'videos/{sys.argv[1]}-*/make_scenes.py')[0]
s = open(f).read()
s, n = re.subn(r'^(\s*)raise KeyError\((.*)\)\s*$', r'\1print("CUE", \2); return 0.5', s, flags=re.M)
if not n: print('note: no KeyError line found in', f)
sys.argv = [f]; sys.path.insert(0, 'tools/scenekit')
exec(compile(s, f, 'exec'), {'__file__': f, '__name__': '__main__'})
