# QA log: 002 Apophis 2029

Cloud container, `tools/qa/qa.sh 002` (480p30 per chapter, 1 frame per second sheets, pop/snap detector,
strips at scene changes). Draft narration made in the cloud (Edge TTS, 19.6 min); Whisper not run (not available in the cloud).

## Round 1 (21 Dec 2026, chapters 1 to 15)

Checked every contact sheet (1 frame per second) and every flagged strip. Fixed:

- Render crash in chapter 4: Torino pointer keyframes out of order (S21). Added an automatic keyframe-order check to make_scenes.py.
- Chapter 7 warnings: heat-wave prop read a keyframed radius as a plain number (S36). Fixed.
- Rock turned twice (engine rotation plus the prop's own), so in S06 it stood up and then lay down again. The prop now only adds tumble and wobble.
- Rock "stretch" clashed with the engine's own stretch for every element; renamed to `tidal`.
- S01 to S04: pop at the S04/S05 hand-over (rock still fading in); rock now fully in 1 s after "Sun god".
- S02, S45, S46, S61: Apophis seen by eye drew a streak like a shooting star, which the script says it is not. New trail-free moving point of light.
- S03: "1 in 37" landed while the counter still read 1.8%; counter now reaches 2.7% exactly on "thirty seven".
- S07: "Asteroid Belt" label sat on top of the Jupiter label; moved.
- S14: glare circle spilled outside the star-field panel; now stays inside.
- S15: calendar covered the chapter label and the map corner; moved right.
- S16 to S20, S26: bar value texts overlapped the bar labels; now separate labels under the bars.
- S21/S22: calendar now carries over from S21 into S22 (no empty start in S21).
- S32: a 1,000 to 7 "in a billion" count-down implied a starting number that is not in the sources; replaced with one stamp "About 7 in a Billion".
- S33: card was empty for 4 s; the struck-out 2036 card now opens the scene and the 2068 card appears on its word.
- S35: "Yarkovsky Effect" overlapped "Warm Side Turns Away"; Reggie added (scene had no cast for 22 s).
- S38/S39: no cast for 25 s; Stella added, watching.
- S43: stamp overlapped the counters; counters now leave before the stamp.
- S44: the empty-stage rule moved the red X to the start of the scene (before the myth was said); Earth now opens the scene. Myth stamp leaves before "Tracking Them Matters". Reggie no longer covers the region label.
- Captions now match sources.md exactly (S36, S41, S43, S49); S40 risk list shows only Apophis by name (other entries not checked).
- Added a report of every element the empty-stage rule moves to the start (S04 title, S10 elevator, S42 first bar, S48 Earth: all fine).
- Rock tumble now runs on the video clock, so its angle no longer jumps when it carries into the next scene (flags S34/S35, S35/S36, S56/S57).
- Torino scale zones now light up smoothly instead of switching (flag S21).
- Shared `bar` restarts its own fade when carried (flag S18/S19); replaced in S18 to S20 by `x002_meter` with no fade of its own. Reported to the orchestrator as a shared engine fix (any carried prop should get lt + 60).
- S07 tower no longer re-grows when carried from S06.
- S49 "Up to 0/1/2 Billion" count looked silly; now one stamp "Up to 2 Billion".
- S50: far-side arrow no longer sits on the rock; tide inset moved up; Kiki added. S54: OSIRIS-APEX now really swings past Earth; Tess added to S54 and S55. S55: title no longer overlaps "18 Months". S59: "DART" kept in capitals. S60: opens on the rock with a red X ("never came from the rock"). S62: next-video box now shows a collapsing star.
- Counter digit changes (S22, S36, S41, S43) are flagged by the detector by design; checked, fine.

## Round 2 (21 Dec 2026, all chapters)
Rendered all 15 chapters (.qa/002/r4), 6 flags (all counter digits, fine). Every contact sheet reviewed.
- S11: Moon moved left, rock slides in from the left; "12 Times Closer Than the Moon" moved to the right side so it no longer covers the Moon label.
- S43: Chelyabinsk labels moved down from the corner tag; city stays until the "2,000 times" stamp, so the stage is never empty.
- S41 to S44: "Thought Experiment" tag moved to top centre; it no longer covers the corner chapter label.
- S53: removed an empty box that sat alone for 5 s; Tess and the rock are on stage from the start.
- Thumbnails: titles moved so they no longer cover labels or cast (thumb 1 dropped its date line).

## Round 3 (21 Dec 2026, chapters 2, 9, 12 on main 3fbcb08)
Rendered .qa/002/r5 and r6. 1 flag (S41 counter digits, fine). S11, S43 and S53 fixes confirmed on the sheets. Thumbnails re-rendered and checked.
