# 004 QA log

Tool: `bash tools/qa/qa.sh 004 <chapters>` (480p30, contact sheet 1 frame per
second, pop/snap detector on every frame, strips at scene changes). Every
sheet and every flagged strip was looked at.

## Round 1 (chapters 1-2)
- Checked: 2 chapters, ~2:47 of video.
- Fixed: "Not So Sure" stamp position; myth flame size; core view now starts
  where the Sun was; fusion sparks bigger; tonnes counter showed hours
  (fmt num); elevator doors opened too fast after "Ding" and faded before
  shutting (new open/close timing); scaled doors slid outside the frame
  (clip path); Sun rays looked like a gear (thin soft rays); Remotion crash on
  duplicate keyframe times (keyframe sanitiser in make_scenes.py).

## Round 2 (chapters 3-6)
- Flags: S16 4:27 pop, S25 7:40 pop, S27 8:22 pop, S30 frozen 6 s.
- Fixed: S17 sea + small Sun + "~10% Brighter"; S18 sea level; S20 label
  position; S22 chart layout and peak label; S24 myth heading + strike + coin;
  S27 caption timing; S28 counter/badge layout; S30 badge timing; S15 name
  tags; galaxies and bubble blinked when carried (wrapper keeps them steady);
  S30 frozen doors (hum, breathing light, "Next: The Big One" panel).

## Round 3 (chapters 7-12)
- Flags: S38 11:21 pop (giant Sun size jumped), S52 15:22 pop, S56 16:46 pop.
- Found on sheets: S37 name tags overlapped each other and the source line,
  paper covered the Sun; tide team walked off the left edge at full pull;
  S39 "Earth's Turn" in red on red; today's Sun too small to see; S42 4 s
  empty stage; S44 name tag on top of the source line; S46 Kiki tag vs text;
  S53 6 s empty stage; S56 dark Earth invisible.
- Fixed (round 4 changes): all of the above. Also: dots grid and nebula
  blinked out when carried into the next scene (props no longer fade in by
  their own clock; the engine fade handles entrances); S27 core cut-away
  closed after the scene ended (now closes inside the scene); S52 giant
  grows smoothly from the S51 size; rope travel matches the team travel.

## Round 4 (chapters 1-6, .qa/004/r4) and round 5 (chapters 7-12, .qa/004/r5)
- Flags: S30 frozen 8.5 s (giant Sun hold); S39 pop (S38 giant jumped back:
  a cue before the scene start made keyframes run backwards).
- Fixed: S30 giant keeps creeping closer, "Like a Glowing Wall" label, heat
  shimmer starts on "glowing wall"; S38 growth keyed on fixed seconds;
  make_scenes.py now warns about out-of-order keyframes instead of silently
  sorting them; S04 "Rough Numbers Wear This Tag" label next to the badge;
  S09/S10 faint young Sun shown dim on the chart, brightens on "ten percent";
  S11 18 s static: living sea, "Blue Sky / Oceans / Nothing Wrong?" chips on
  the words, "But Trouble Is Coming"; S15 a ticking clock for "a second
  clock"; S26 estimate badge moved off the Sun; S29 text (shared title-case
  turned "A" after a full stop into "a": reworded); Tide/Wind labels lifted
  above the teams (all tug-of-war scenes); S37 name tags lifted; S39 giant
  keeps swelling + "~500,000 Years Before Its Peak"; S40 continues from it;
  S44 "Dragged In by Tides" no longer on Bo; S48 telescope beside the Sun,
  not on it; S49-S50 L2 Puppis wind rings (mass loss acted out); S51 the
  Puppis star shrinks into our Sun instead of a full-stage fade; S58 Ollie
  walks from the timeline onto Earth instead of vanishing and popping up.

## Round 6 (all chapters, .qa/004/r7 to r10, on main a6c971c engine)
- 0 flags in all 12 chapters. Every sheet looked at again for the scenes
  changed in rounds 4-5: all fixes landed.
- One more fix: S40 opened with 6 s of a still giant; added "In a Flash?"
  on the narrator's question before "Not a Flash" (ch07 re-rendered, clean).
- Accepted (not fixed): chapter-start doors open within ~1.2 s of the chapter
  card (matches the "Ding"); S35 rocket appears only ~1 s before the scene
  ends (lands on "packing"); some name tags and bottom captions sit under
  the QA sheet label bar but render fully (checked on stills).
- Status: QA clean on the DRAFT narration. The final job re-runs
  make_scenes.py on the release timing, so a last sheet check on the final
  render is still worth doing.
