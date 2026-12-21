# 009 QA log

Method: `bash tools/qa/qa.sh 009 <chapters>` in the cloud container (480p30, contact sheet at 1 frame per second,
pop/snap detector on every frame, strips at every scene change and flag). I looked at every sheet and every flag.

## Round 1 (2026-12-21, cloud draft narration)

Chapter 1 (.qa/009/r1): 0 flags. Fixed: plane overlapping the map and the "January 1972" title (S03); 5 s of standing still
in S03 (Stella now walks aside on her name, "Flight Attendant" label added); height label overlapping the sofa (S04);
Ollie overlapping the source caption (S05); plane and "Almost None" overlapping the dot grid (S05); air lines over the
"Jet Height" label and bottom text past the safe margin (S06); Everest rising too late (S01).

Chapters 2-3 (.qa/009/r2): 2 flags.
- 1:25.3 S07 to S08: Ollie jumped about 170 px at the cut (his step-off keyframes were past the scene end). Fixed: the step
  off now happens at the start of S08, the cliff carries over and slides up out of frame while he falls.
- 6:29.0 S28 to S29: the seat row vanished in one frame. Fixed: the seats carry into S29 and sink and fade.
Other fixes: gauge overlapping its heading (S08), icons too close to the right edge (S08), chart line running into the
heading (S09), empty frame between S11 and S12 (the car now drives off), "Balanced" over the arrow (S12), second Ollie
drifting through the chart before his cue and the estimate badge staying on (S14), 4 s of empty stage (S15: gauge kept,
floor rises earlier), 5 s of static shaft (S16: Tess watches from the edge), big brown glow behind the bomber (S19),
empty stage after Bo jumps (S20: he now falls into the clouds and carries into S21), "Full Speed" over the gauge (S21),
boots sliding off too late (S22), officials overlapping the evidence (S23: they walk away), titles over the plane
(S24, S27), Reggie gliding upward at a cut (S25), caption hidden behind the station (S25), sling over Reggie's face (S26),
Kiki sitting on top of the seats instead of in them (S28), forest floor covering the canopy (S29), creek and stream
drawn in the wrong order (S30: "stream" matched "downstream"), lab coat hiding Kiki (S31), 7 s of empty slope (S32: the
plane section is there from the start), bottom text past the margin (S34), empty panel for 4 s and text over panel
borders (S36).

Chapters 4-5 (.qa/009/r3): 2 flags.
- 11:14.2 S46: the spring snapped flat. Fixed: the squash and flatten now take about 1.2 s.
- 13:20.1 S54: the people dots popped in. Fixed in the prop: every dot now grows in.
Other fixes: bottom labels past the margin (S40, S49, S51), 8 s with only Bo and a title (S42: bar tracks and a small
pine-and-snow picture now arrive on the words), 6 s of empty desert track (S43: Reggie waits on the parked sled under
"Survive 50 g?"), ball floating above the slope (S44), head and stone labels overlapping (S48), 7 s static at the
starts of S53 and S55 (bar tracks arrive with the first numbers).

Chapters 6-8 (.qa/009/r4): 6 flags.
- 17:23.5 S66: Kiki jumped off stage in one frame (her exit keyframe tied with her arrival). Fixed: she walks in before
  "a safer home", rolls up the rug, and walks off carrying it on "rails".
- 17:34.5 S67: the medal appeared at full size in one frame. Fixed in the prop: it fades in while it drops.
- 18:14.7, 18:16.7, 18:20.7 S69: the volcano smoke puffs jumped back to the start of their loop every 2 s. Fixed in the
  prop: each puff now fades in and out over its cycle.
Other fixes: "3. Falling More" too wide for its card (S56, now two lines), dark text in a dark bubble (S57), bottom
labels past the margin (S57, S62, S64, S67), 10 s with only Grandpa and the title (S62: the hospital bed is there from
the start), "Nobody Looks" hidden behind the balance base (S65), white heading lost behind white clouds (S68, now
yellow), floor arriving after Grandpa and 4 s with no heading (S68: floor first, new heading "Can a Tiny Fall Kill You?
Yes."), two Ollies on screen at once (S68: Bo makes the phone call), everything vanishing at the S68 to S69 cut (S69:
Bo and Grandpa Ollie carry over and walk to the line-up; Bo's phone fades out).

## Round 2 (.qa/009/r5, all chapters, cloud draft narration)

2 flags, both fixed:
- 6:29.0 S28 to S29: Kiki jumped from behind the seats to in front of them at the cut (draw order changed). Fixed:
  the seats stay in front of her in S29 too, then sink away.
- 13:20.1 S54: the people dots still grew in too fast. Fixed: the fill now takes about 2 s and each dot grows over a
  quarter of it.
Contact-sheet fixes: "January 1943", "Christmas Eve 1971" and "1954" overlapping the corner chapter label (S24, S27,
S43); German officials looked like grey bins (S23: redrawn as faceless figures with peaked caps, coats and boots);
6 s of a parked car (S11: pine trees now slide past and a "Hand Out of the Window" label arrives on the words);
10 s of standing still in S30 (Kiki points downstream, "Her Parents: Biologists" note); the spring flattening and
"Very Short Stop" landing on the last word of a chapter, where they were cut off (S46: moved to "what happens");
"To Be Fair" sign under the closing line (S52); two dot groups overlapping (S54); 4 s with only a heading (S55: the
bar tracks arrive with "One big study"); "Emergency" stamp landing on the last word (S59: now on "knock to the head");
10 s with an empty left half (S60: the older head slides left and its bleed grows on "forty times").
Note: the contact sheets crop the bottom eighth of each frame under the time label; text at y 900 to 960 that looks
cut off in a sheet is fully inside the frame (checked on a full frame at 0:59).

## Round 3 (.qa/009/r6, chapters 1-7) and round 4 (.qa/009/r7, all chapters, newest shared engine a6c971c+)

- r6: 1 flag, 6:29.0 S28 to S29: the middle treetop popped back up at the cut (S28 ends with it pressed down, S29 began
  with it up). Fixed: S29 keeps it pressed down.
- r7: 1 flag, 16:10.0 S62 to S63: with the new scene layering (older scene drawn above the newer one during the
  hand-over) the hospital bed covered Grandpa as he got up. Fixed: the bed carries into S63, drawn behind him, and fades.
- Contact sheets r7: every fix from round 2 checked and in place (officials, titles clear of the corner label, pines,
  S30 pointing, S46 timing, S52 sign, S54 dots, S55 bars, S59 stamp, S60 head). No new issues found.
