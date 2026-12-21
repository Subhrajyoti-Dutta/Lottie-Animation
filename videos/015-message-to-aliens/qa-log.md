# Video 015 QA log

Tool: `bash tools/qa/qa.sh 015` (480p30 per chapter, 1 frame per second contact
sheets, scene-change strips, pop/snap detector). Every flag and every sheet was
looked at by eye.

## r1 (chapters 1 and 4)
- Build checks only: Remotion crash "inputRange must be strictly monotonically
  increasing" fixed by a keyframe-hygiene pass in make_scenes.py.
- Far planet with a clip box was invisible as the ground strip; replaced.
- Antenna stalks were ink coloured (invisible) and floated; now paper colour,
  lowered onto the head.

## r2 (chapters 1 and 4), 3 flags
- S03 0:28.9 crowd raced out in a few frames: slowed to a 3.4 s walk-out. Fixed.
- S28 6:22 counter digits changing: false positive (a number counting). Accepted.

## r3 (all 11 chapters), 6 flags + sheet review
Flags:
- S12 2:31.8 Bo vanished at the scene end: his walk-out was scheduled after
  the scene ended. walk_path() now always finishes the walk before the end.
- S28 6:22 (x2): counter, accepted as in r2.
- S38 8:45.0 the message grid snapped from colour to white and changed size:
  smooth_carry() now eases every grid setting (cell, lit, brackets, colour,
  dim, ...) over about 1 s when the grid carries into the next scene; cell
  size is now keyframable in x015_grid.
- S49 11:37.5 bars blinked off and faded back in (the shared bar replays its
  own fade-in on carry): carried bars now start with a negative `at`.
- S64 16:12.2 dust cloud appeared at full size: the puff now swells out of
  the impact.
Sheet review:
- S35, S48, S49 bars ran off the right edge (bars are left-anchored): moved.
- S21/S22 sky planet overlapped Kiki's "23 Across" grid: planet moved up and
  right, grid and label moved left.
- S38 sky planet covered "Which Frequency Means 1?": sky planet hidden here.
- S16 about 6 s with only Ollie: "Meet Ollie" heading added.
- S20 empty opening: "Here's the Trick" heading added.
- S58/S59 timeline labels 2008/2009/2017 overlapped: older label fades out
  before the next one appears.
- S66 captions "There Were 4 Billion of Us" and "We Live on the Third Planet"
  overlapped: re-spaced.
- S69 "Tell Us in the Comments" sat on Ollie's head: moved up and right.
- Accepted: S11 a long stretch with only a heading (the narration is a pause
  for thought there); S66 opening with the grid alone for about 4 s.

## r4 (all 11 chapters, after the r3 fixes), 2 flags
- S28 6:22 (x2): counter digits, accepted as before.
- Checked by eye: S38 grid now eases from colour to white and shrinks
  smoothly; S49 bars stay put; S21/S22 planet clear of both grids; S66
  captions spaced; S69 text clear of Ollie; S64 dust swells.
- Accepted: S23 opens with only "The Surprise" for about 4 s (the narration
  builds up to the number there).
Result: clean, ready for the final render.
