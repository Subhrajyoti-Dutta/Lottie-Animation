# Engine kit for video threads (READY)

Read with LESSONS-FROM-001.md and VIDEO-BRIEF.md. Model to copy: video 001
(`videos/001-black-hole-fall/make_scenes.py`, 1,140 lines, 58 scenes).

## Your video folder

Already created for you (do not rename):

| File | What |
|---|---|
| `index.ts` | `makeVideo({...})`; set the music bed per chapter here (`'wonder' / 'tension' / 'mystery' / 'outro'`) |
| `props.tsx` | your own element types, `registerElement('xNNN_name', draw)` (prefix is checked) |
| `make_scenes.py` | you write it, with the scene kit; it writes `scenes.json` |
| `narration/script.md`, `voice.toml`, `pronunciation.toml` | narration input (001 format) |
| `narration/timing.json` | written by the queue's `narrate-draft` / `final` jobs (stub until then) |
| `thumbs.json` | `[{"scene": "S05", "p": 0.6, "title": "Big Title", "sub": "optional", "color": "lemon", "titleY": 800}]` |
| `CREDITS.md`, `UPLOAD.md`, `qa-log.md`, `STATUS.md` | yours |

## Scene kit (`tools/scenekit/scenekit.py`)

```python
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
init(__file__)
c = cue('S01')     # c(sec): scene fraction when the narration is `sec` s in; sent('S01', k) = start of sentence k
scene('S01', [...], bg='space')
...
finish()           # motion director + motivated entrances + nokey cast + no empty stage -> scenes.json
```

Helpers: `ch(who, x, y, h, expr, pose=, motion=, helmet=, hat=, entrance=)`,
`tx(text, x, y, size, color, at=, until=, enter='stamp')` (Title Case auto),
`name_tag(text, x, y, at)` (real people played by cast), `cap(source, at)`,
`badge(x, y, at, 'estimate')`, `counter(...)`, `stamp(...)`, `icon(k, x, y, s)`,
`bh(...)`, `real('image-id')` (photo fields + credit), `secs(sid)`.

Every element takes: `x`, `y` (number or keyframes `[[fraction, value], ...]`),
`at` / `until` (fractions), `opacity`, `rot`, `enter` ('rise' default, 'fade',
'stamp'), `ident` (identity for carry-overs), `nokey`, `sfx=[[fraction, family, priority]]`.

**Cast entrances are automatic and motivated** (user rule): a cast member not
on stage in the previous scene walks in from the nearer side, or floats in
(helmet / float motion), arriving exactly at its `at`. Set `entrance='peek'`
(rises from the bottom edge), `'float'`, `'walk'`, or `'none'` (only with a
reason a viewer would see, e.g. a door opens). Give a hand-made `x` keyframe
path when the entrance should come from somewhere specific (behind a prop).

Expressions: neutral happy excited amazed shocked worried scared confused
thinking sad love proud. Poses: point wave waveL chin armsUp (and None).
Sleepy faces (added 2026-12-21): `tired` (half-closed lids, droop) and `asleep` (eyes shut). Gradual sleepiness without changing faces: `lid` on a cast member, a number or keyframes from 0 (the face's own lids) to 1 (fully shut), e.g. `ch('ollie', 960, 900, 340, 'neutral', lid=[[0, 0], [1, 0.6]])`. The motion director adds no lively sentence-start gestures while a character is tired or asleep.
Motions (rest or keyframed): idle float bounce shake rock jump slow spin drift
walk hop talk think nod lean tumble still cheer celebrate shrug swim excite wave.

Sound families for `sfx`: appear, move, fast, reveal, impact, big, jump,
step, tick, fear, glide_up, glide_down, stretch, zap, rise, card, rumble.
Use them sparingly (max 3 per scene, varied). Many sounds are added
automatically from entrances and moves.

## Shared element types (fields read by each)

- `bh` (Engine.tsx): lens, r, spin
- `ship` (Engine.tsx): expr, motion, pose, s, who
- `text` (Engine.tsx): bg, enter, s
- `cap` (Engine.tsx): s
- `badge` (Engine.tsx): s
- `counter` (Engine.tsx): color, dec, from, prefix, secs, size, suffix, to
- `icon` (Engine.tsx): color, k, s
- `circle` (Engine.tsx): dashed, fill, o, r, stroke, w
- `rect` (Engine.tsx): fill, h, o, rx, stroke, sw, w
- `line` (Engine.tsx): color, dashed, dx, dy, secs, w
- `arrow` (Engine.tsx): color, dx, dy, w
- `row` (Engine.tsx): color, gap, n, r, rate
- `orbits` (Engine.tsx): k
- `spiral` (Engine.tsx): f, r, turns
- `city` (Engine.tsx): fill, hk, w
- `clock` (Engine.tsx): color, label, r, rate, speed, tick
- `timeline` (Engine.tsx): drawn, marks, sweep
- `ripple` (Engine.tsx): 
- `merge` (Engine.tsx): secs
- `hawking` (Engine.tsx): r
- `firewall` (Engine.tsx): r
- `scope` (Engine.tsx): r
- `smoke` (Engine.tsx): 
- `strike` (props.tsx): s
- `hands` (props.tsx): color, gap, s, strain
- `stuff` (props.tsx): R, R0, ball, n
- `sun` (props.tsx): dark, r
- `globe` (props.tsx): dark, r
- `ruler` (props.tsx): below, color, label, num, sig, size, w
- `well` (props.tsx): D, R, depth, o
- `flyer` (props.tsx): color, f, face, fadeEnd, kind, pts, rest, s
- `ring` (props.tsx): color, n, pulse, r, secs
- `wall` (props.tsx): a0, a1, cols, fall, r, secs
- `paper` (props.tsx): doodle, formula, h, k, lines, tilt, title, w
- `envelope` (props.tsx): s
- `chirp` (props.tsx): color, h, k, w
- `detector` (props.tsx): a, shake
- `inspiral` (props.tsx): d, k, r1, r2, reach, rm, wave
- `photo` (props.tsx): ar, credit, img, k, kind, s, stand, zoom
- `pulse` (props.tsx): color, dx, dy, f
- `town` (props.tsx): w
- `mini` (props.tsx): k, s
- `scale` (props.tsx): 
- `burst` (props2.tsx): color, k, r, secs
- `link` (props2.tsx): L0, color, dx, dy, knot, min, w, wob
- `tide` (props2.tsx): a0, d, flat, k, mr, r, speed
- `digital` (props2.tsx): color, fmt, h, label, lsize, size, suffix, v, w
- `bar` (props2.tsx): color, f, h, label, lsize, more, val, w
- `sign` (props2.tsx): color, h, pole, s, size, w
- `flip` (props2.tsx): color, head, pages, s
- `letters` (props2.tsx): R, alt, color, gap, k, rise, s, size
- `pancake` (props2.tsx): s
- `sats` (props2.tsx): flat, n, r, speed, half ('back' / 'front'). Round a body use `orbit()` from scenekit, which
  layers the two halves
- `compass` (props2.tsx): L, bend, n, r0, to
- `rack` (props2.tsx): busy, n, s
- `heartbeat` (props2.tsx): bpm, s
- `bigstar` (props2.tsx): k, r
- `galaxy` (props2.tsx): flat, o, r, speed, tilt, turn
- `chips` (props2.tsx): color, colors, gap, items, on, size, vertical
- `bubble` (props2.tsx): h, tail, w
- `jig` (props2.tsx): color, s, s2, side, size
- `warn` (props2.tsx): s
- `lightwave` (props2.tsx): amp, dx, dy, stretch, wl

Icons (`icon(k, x, y, s)`): book, calendar, cross, drain, earth, flame, heart, hole, laptop, light, marble, moon, notebook, puzzleA, puzzleB, radio, rock, rocket, server, spaghetti, telescope, thruster, tunnel, vacuum

Read the source for details: `shared/engine/Engine.tsx` (draw), `props.tsx`,
`props2.tsx`, `primitives.tsx`, and the 001 scenes that use each one.
Need something other videos could reuse (Earth with continents, Moon,
asteroid, brain, microbe, volcano, radio dish...)? Build it in your
`props.tsx` as `xNNN_...` first; the orchestrator may promote it later.

## Commands (cloud container)

```bash
bash tools/video/select.sh NNN          # which video the Remotion bundle holds (writes src/active.generated.ts)
python3 videos/NNN-*/make_scenes.py
npx tsc --noEmit -p .
bash tools/qa/qa.sh NNN [chapters...]   # 480p30 render + sheets + pop detector + strips -> .qa/NNN/rK/report.md
```
Compositions: `VNNN` (1080p30), `VNNN-chKK` (480p30 chapter), `VNNN-60`,
`VNNN-60-chKK` (finals), `VNNN-thumbK`. Single stills for a quick look:
`npx remotion still src/index.ts VNNN-ch02 /tmp/x.png --frame=120 --browser-executable=$BX`.
Copy `public/sfx` and `public/music` are made by `python3 tools/sound/make_sounds.py` (qa.sh does it).

## Morph key for your own props
A video prop (x0NN_*) has no key shape by default, so a scene whose main object is your prop gets no shape morph. Give it one:
`morphKey={"shape": "circle", "colour": "aqua", "w": 240}` (shapes: circle, square, pill, tall, star, kite, triangle; optional h, dx, dy). It works on any element.
