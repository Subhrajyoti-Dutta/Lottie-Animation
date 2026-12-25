#!/usr/bin/env python3
"""Estimated narration/timing.json from script.md, so scenes can be built and checked before the voice is recorded.
    python3 tools/qa/estimate_timing.py 003
The real timing replaces it when the narration is made (the draft job copies it). Speed: characters per second below."""
import glob, json, sys, tomllib
sys.path.insert(0, 'tools/narrate')
from narrate.script import parse_script
CPS = 16.5   # en-US-AndrewNeural at +4 % (002, 25 Dec 2026)
vid = sys.argv[1]; d = glob.glob(f'videos/{vid}-*')[0] + '/narration'
own = tomllib.load(open(d + '/voice.toml', 'rb')); std = tomllib.load(open('tools/narrate/voice.toml', 'rb'))
pz = {**std['pauses'], **own.get('pauses', {})}
strip = own.get('script', {}).get('strip_patterns') or std['script']['strip_patterns']
ch = parse_script(open(d + '/script.md').read(), strip_patterns=strip)
t = pz.get('lead_in', 0.5); P = []; C = []
r = lambda v: round(v, 3)
for c in ch:
    if C: t += pz['chapter'] - pz['paragraph']
    s0 = t
    for p in c.paragraphs:
        ss = []; a = t
        for i, s in enumerate(p.sentences):
            if i: t += pz['sentence'] + 0.15
            e = t + max(0.6, len(s) / CPS + 0.25); ss.append(dict(index=i, text=s, start=r(t), end=r(e))); t = e
        P.append(dict(index=len(P), chapter=c.index, scene=p.scene, heading=False, text=p.text, start=r(a), end=r(t), sentences=ss))
        t += pz['paragraph'] + p.extra_pause
    C.append(dict(index=c.index, title=c.title, start=r(s0), end=P[-1]['end']))
dur = t - pz['paragraph'] + 1.5
json.dump(dict(version=1, mode='estimate', time_unit='seconds', duration=r(dur), chapters=C, paragraphs=P), open(d + '/timing.json', 'w'), indent=1, ensure_ascii=False)
print(f'{vid}: about {dur/60:.1f} min, {len(P)} scenes, {len(C)} chapters')
