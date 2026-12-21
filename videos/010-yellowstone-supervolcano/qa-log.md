# QA log, video 010 (Yellowstone supervolcano)

All QA runs are in the cloud container with `tools/qa/qa.sh 010` (480p30, contact sheet at 1 frame per
second, pop/snap detector on every frame, strips at every scene change). Timing: cloud draft narration
(Edge TTS Brian, 19.2 min); word cues are estimated from sentence times, so they re-time themselves on
the release narration.

## Round 1-2 (chapter 1 only)

- make_scenes.py would not run: phrases with apostrophes and numbers with commas did not match the
  timing text. `_norm` now drops apostrophes and joins "2,450" / "3.46"; the last word of a phrase may be
  the start of a longer word ("Let" matches "Let's").
- Remotion crashed: two keyframes on the same fraction. `_fix_keys` nudges ties apart after `finish()`.
- S03 magma was a dot (its radius was keyframed, the prop read a number). Fixed with `kf`.
- S03 had nothing on screen for "threw out 1,000 km³": added a growing cube that then pours into the
  Connecticut outline. "20 Storeys" overlapped the estimate badge: moved.
- S05 empty thought bubble for 4 s (the no-empty-stage rule pulled it to the start): added a heading at 0;
  both questions now sit inside the bubble; town, city and globe no longer overlap Bo.

## Round 3 (all 12 chapters, 44 sheets, 16 flags)

Pops and snaps (all 16 flags):
- Carried props faded in again at every scene change (magma, ground, cubes, map, thermometer), because
  the props had their own fade-in on local time. Removed; the engine already fades in new elements.
- Steam puffs, ash puffs, wind arrows and haze arrows popped in at full strength at the start of each
  loop. They now fade in and out on an envelope.
- Plume puffs upwind popped on when the umbrella started. Now eased.

Broken elements:
- `rect` and `line` cannot keyframe width/height/length: the 20-storey bar, the S19 lava lake, the S25 gap
  lines and the S35 timeline were invisible. New `x010_rect` (keyframed w/h, anchor left/bottom).
- `row` cannot keyframe its count (S22 sensors): now a fixed row that draws on.

Empty stages and weak openings (a heading or the previous scene's picture now holds every opening):
S07, S09, S13 (timeline carries over and the first dot grows), S18, S20 (scan line), S22, S25 (dots land on
each number), S29 (big phone), S32 (three myths ticked off), S35, S36, S40, S42, S45 (globe and haze carry
over, Tambora burst), S46, S48, S52, S53, S54, S58, S61.

Layout:
- Toba cube ran off the bottom (S18); cube row overlapped (S17, now bottom-aligned with a 1,000 km³ line);
  St. Helens label touched the "1,900×" heading (S14); sheet slid off the left edge (S10); hotspot scene
  put Stella inside the rock (S09); Reggie floated in mid-air (S29) and flew up to the surface (S23);
  dig site ran off the right edge (S50); name tag at the bottom edge (S47); "Earthquake Lake", "No Warning
  on Instruments", "No Extinctions", "A Few Every Year" too low (S55, S56, S51, S57); pressure-cooker steam
  covered the heading (S57); outro cast floated in the air (S63).
- Ollie no longer rides the S30 wave; a GPS station rides it instead (it is how the uplift is measured).

Accepted on purpose:
- The S04 to S05 and S40 morphs draw a thin line between shapes for under a second (engine morph).
- The S38 umbrella cloud reaches the screen edges: it is meant to cover everything.

## Round 4 (all chapters): 9 flags

Fixed: carried elements that changed value at the cut (S17 to S18 cube size, S46 to S47 thermometer,
S50 to S51 dig site, S58 to S59 light bulb) now ease over the first half second; cube labels fade in
with the cube; phone text fits the screen; S17 keeps the same labels as S16; truck no longer covers
"45 km" (S07).

## Round 5 (all chapters): 4 flags

- S03 0:30.0: the counter reaching 1,000 (text gets wider). Accepted.
- S18 4:09.9: cube shrinking at the cut, now eased (value 18, was 90). Accepted.
- S48 13:49.8 and S59 17:50.5: an old thermometer and a name tag vanished at the cut. Both now leave
  before the cut with their own fade.

## Round 6 (chapters 8 and 11): 0 flags

Animation QA is clean on the draft narration. Remaining work needs the laptop: `final` re-times every cue
to the release narration (cues are word-anchored, so no manual change is needed), then a frame check of
the final report.
