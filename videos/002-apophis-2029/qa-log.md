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

## Round 4 (24 Dec 2026, rework against the user's review of video 001)
New cloud draft narration (19.8 min, normal Edge TTS voice, no enhancement). All 15 chapters rendered (.qa/002/r8)
and every contact sheet checked scene by scene against the 001 review: text near edges, text hidden behind
objects, panels moving with text, unclear "blob" icons, uneven spacing, sudden darkening at hand-overs, cut-off
cast, anything in the bottom-right corner (the logo watermark goes there), "Outro" or a named next video.
- Channel name is now Edge of Why; chapter 1 is "Friday the 13th", chapter 15 "Look Up" (no "Outro").
- Music: one seamless bed ('journey') for the whole video, 4 s fade in, 9 s fade out (no restart per chapter).
- S04/S05: new Apep serpent (body follows a path and coils round the Egyptian sun, then shrinks into the rock in
  the pause before S05). The old sun glow was a hard grey disc; now a soft gradient.
- S10 to S12: Ollie's head no longer cut off at the Moon rung; rung labels clear of the platform; Ollie walks
  away from the labels.
- S14: grey glare blob replaced by a pulsing dashed ring; "Lost" and "Where Next?" moved below the field.
- S15: map no longer covers the cast's heads. S16/S17: "somewhere in here" label appears on its words and
  carries over; the hurricane is now a real spiral storm (x002_hurricane), not the shared swirl.
- S21/S22: odds counter stays in one place (no vanish and reappear).
- S24/S26/S27: plates and card moved off the cast; Earth and the risk tube are on stage while the bar fills; S27
  opens with Earth outside the tube before the stamps.
- S30: "A Tiny Window Near Earth" no longer under the path; the bent path now curls into the keyhole.
- S35: "Invisible Infrared Light" no longer on Reggie. S37: drift curve starts drawing on "sounds like nothing".
- S40: Bo and Ollie pop up in place instead of walking through Kiki (new walk-in check in make_scenes.py).
- S41: "estimate" badge after the number. S43: meteor flash no longer covers the headings.
- S45: calendar moved off the corner chapter label. S48: "busy belt" label no longer on Earth; the rock no
  longer crosses the myth stamp.
- S49: grey circles replaced by drifting clouds (x002_cloud); "prediction" badge off the source line.
- S50/S51: tide inset stays into S51 (was on screen for 1.5 s); "Won't Break Apart" no longer on the rock.
- S53: "No Room to Be Late" moved up from the bottom edge. S55: "About 5 m" off the craft.
- S56/S57: cards clear of the name tag; telescope arrives on "notice".
- S61: "A Mountain From the Birth of the Solar System" no longer over the Big Dipper.
- S62: end screen with two video frames on the right (640x360 at 1390,335 and 1390,755) and a 300 px subscribe
  circle on the left (460,560), 12 s silent tail. No "next video" name.
- Cast moved out of the bottom-right corner in S21 to S26, S39, S42, S50, S51, S60. make_scenes.py now slides
  text inside a 110 px margin and warns about text in the corner or a walk-in through another cast member.
- Flags: S22 counter (moved, fixed), S36/S41 counter digits (by design).

## Round 5 (24 Dec 2026, first full draft v1 looked through; fixes are in v2)
- Scene changes: 10 changes inside chapters had no carry-over and no morph (props without a key shape). They now have a
  `morphKey` (or a shared ident, S04/S05), so every change inside a chapter carries something over or morphs.
- Text or objects touching, moved apart: S03 stamp, S06 ruler, S07 heading on Jupiter's orbit, S15 map label, S26/S27
  "Earth Is Outside" and "The Close Pass Stayed", S31 ruler, S36 telescope label, S37 date behind the signpost, S41
  "Depends on Speed and Angle", S46 heading, S48 last line, S56 name tag, S58 "Apophis, 2004", S59 bottom lines.
- S44: Apophis now sits inside the dinosaur asteroid's circle (it was hidden behind it), label inside too.
- S58: "3.1%" was stuck half faded for 10 s. S03/S61: the cast stands on the curved horizon (`hill(x)`), no floating feet.
- S61/S62: Stella and Ollie no longer pass through each other on the way to the end screen.
- Still open: sparse stretches without cast (S39, S42, S58); each chapter card starts on an empty stage by design.

## Round 6 (25 Dec 2026, user feedback on v1 up to 0:43; fixes are in v2)
- Pronunciation: the hyphenated respellings were the fault (Brian reads each piece as a word). Now Apoffis, Ahpep, Tohlen,
  Descoor, Osiris Rex, Osiris Apex, Y R-4; all other names are said as written. Every paragraph transcribed on its own:
  no other word misheard. Tholen and Descour have no source for how the people say them.
- Floating feet: the engine now draws a solid ground; on the giant Earth (S02, S03, S45, S46, S61) feet follow the curve and
  the body leans with it. The Earth is wider and flatter so six characters fit.
- Shadows: drawn on the ground under the feet, not on the body. None on the elevator (S10 to S12).
- Signs, telescopes, town, observatory, dishes and the scale line stand on the ground too; text moved off the horizon line.
- S40: Bo and Ollie walk in (they used to pop up through the ground). The Earth leaves a scene after the cast.

## Round 7 (25 Dec 2026, user watched all of v1; fixes are in v2)
- Redrawn (drawings.tsx, rock.tsx, land.ts): serpent, three cards, Eiffel Tower, ground and atmosphere, observatory, world map,
  golf green, drift graph, radar dishes, position cloud (was a bare cone), Chelyabinsk, dinosaur asteroid, swing-by (a real
  hyperbola), YR4 graph, DART moonlet. No photo of the dinosaur asteroid exists; it is drawn.
- S22: the percentage jumped because a counter carried over from S21 started at its end value. Now keyframed, digits roll.
- S35, S44: crosses moved beside the words. S35: the warm patch starts on the sunlit side, then turns away.
- S29, S48: Apophis is a small cratered rock (was a hexagon, shared `flyer`). S60: the second lone cone replaced too.
- S40: the date moved so nobody walks through it. S54: caption clear of the dotted path.
- Shared: walk direction, no cast shadows, slow music rise, pause before chapter cards, orbits in two halves.

### After watching the v2 render from start to end
- The "Thought Experiment: This Will Not Happen" tag no longer sits over Chelyabinsk, which really happened.
- "Earth Is Outside" is under Earth, clear of the pink band.
- Long dates fit inside the calendar page.
- The Subaru Telescope is the observatory with its telescope showing, and the small telescope on a tripod is redrawn.

## v6 (25 Dec 2026): music
- User: "multiple parts of the music one over each other". Measured in v5: the bed itself played once (no doubled loop or
  stitch). What did overlap: a full F chord pad on each of the 14 chapter cards over another chord of the bed; chimes and
  mallets outside the chord; inside the bed each chord rang 1.2 s into the next, plus a heavy reverb.
- Now: new bed 'voyage' (216 s loop, voices move by small steps, 0.5 s hand-over), card sound without notes, chimes and
  mallets tuned to the current chord (shared/audio/chords.json).
