# 011 QA log

All rounds ran in the cloud with `bash tools/qa/qa.sh 011` (480p30 chapters, 1 frame per second contact sheets,
scene-change strips, pop/snap detector). I also made my own 1 fps sheets per chapter and looked at every one.

## Round 1 (chapter 4 only)
- Found: a pop at almost every scene change.
  - The dim veil (DIM) sat after the Sun in some scenes. Fixed: the order is always GROUND, DIM, SUN.
  - The veil's strength jumped between scenes. Fixed: `smooth_carry()` eases every carried number.
  - The jacket costume popped in. Fixed: it fades in (`o`).
- Remotion crash on keyframe times that tie (`[0.93, 1, 1]`). Fixed: `sanitize()` de-ties every keyframe list.
  The temperature curve points (`pts`) are excluded from it (it broke the curve in ch08).

## Round 2 (all 13 chapters, 44 flags)
Layout fixes from the sheets:
- Ch1: S04 bread basket and text moved clear of the map; S05 quote box right side, name tag clear; "Weird Clouds?" smaller.
- Ch2: S08 smaller cloud blob; S12 "A Second Witness?" title, inset map arrives on "second witness".
- Ch3: S22 second bracket lifted; S23 rebuilt ("Not Pitch Black..." / "...But a Broken Sun for a Whole Year").
- Ch5: S32/S33 labels moved off the tree slice; S34 title leaves on time.
- Ch6: S36 core and squash limits; S39/S40 text and layer positions; S42 title at start; S45 map zoom 2.6.
- Ch7: Stella moved to x1400 (S48/S49); shards and texts re-spaced; S50 ribbon; S51 balance re-laid out.
- Ch9: S58 DNA at start, map recentred, Britain label below; S59/S60 text and stamp moved.
- Ch10: S66 badge moved below the story.
- Ch11: S72 "536" and "Today" arrive together on "much better"; new "The Bad News" title; the quote box arrives
  with "same scientists" (it sat empty for 4 s before).
- Ch13: the cast walk in 0.8 s apart (they bunched up at the left edge).

Flags read one by one (strips):
- About 35 were one bug: the new scene was drawn on top of the old one, so the carried dim veil (and carried
  boards and maps) covered the leaving pieces in one frame. Sent the fix to the orchestrator; it is on main as
  a6c971c (older scene drawn above the newer one during the hand-over). Checked on test strips: gone.
- S01->S02: Sun brightened at the cut (veil was after the Sun in S01). Fixed order.
- S10->S11: the Procopius scroll now stays into S11 and leaves on its own.
- S47->S48: Ollie and the phone now carry into S48; Ollie walks off left, the phone fades.
- S36->S37: the ice core grew in one frame when it glided to its new spot. `smooth_carry()` now also eases
  w/h/s of a gliding prop, and every prop reads w/h/s as keyframes.
- S57 counter ticking and S67 coin flip flags are intended motion.

## Round 3 (all chapters, with engine a6c971c)
- 44 flags down to 20. Fixed: Reggie's held scroll popped off at S09->S10 (wear items now take `fade`);
  map pins and highlight blobs vanished at S15->S16 and S63->S64 (pins fade with `until`, blobs with `hotEnd`);
  the jacket popped off at S25->S26 (fades); volcano plume, chimney smoke and winter snow loops now fade
  in and out each cycle; the sunlight beams vanished at S39->S40 (eased).
- New layering problem found: with the old scene fully on top, a leaving board covered the carried cast
  (S48->S49) and a leaving ground or veil drew over the carried veil or cast. Sent a two-layer split to
  the orchestrator (main c46c412), then a better rule for which layer a leaving piece goes to (more carried
  pieces above it than below it). Tested on 6 cuts: all clean.

## Round 4 (all chapters)
- 16 flags: the S74->S75 title, S32->S33 tree, S05->S06 and S25->S26 fixed by the layer rule above;
  S63->S64 fixed by the pin and blob fades. The rest are intended motion: a calendar page flip (S03),
  year counters (S09, S57, S69), a tree growing (S31), coins multiplying (S67).

## Round 5 (all chapters, engine 169c205) and round 6 (ch10-12 recheck)
- Round 5: 11 flags. Fixed the last two real ones: S74->S75 card highlights now fade (`hotEnd`), and
  S67 coins grow in one by one instead of appearing at full size. S72 quote box now arrives just before
  "woefully" instead of sitting empty.
- Round 6: 2 flags, both intended motion (S67 coins growing in, S69 death-toll counter).
- Intended motion that the detector flags on purpose: S03 calendar flip, S09/S57/S69 counters, S31 tree
  growing, S67 coins.

## Accepted on purpose
- A few 1-3 s quiet openings where the narration itself pauses.
- Small props read small at 480p; checked at 1080p in the final.

## Listen list (pronunciations to check in the final audio)
Procopius, Cassiodorus, Pelusium, Yersinia pestis, Ilopango, Sasanian, Fimbulwinter, Sigl, Loveluck, Plunkett, Justinian.
