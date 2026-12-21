# 012 QA log

Each round: what was rendered and checked, what was fixed. Renders are 480p30 per
chapter in the cloud container (`tools/qa/qa.sh 012`), checked on the contact
sheets (1 frame per second), the pop/snap flags and the scene-change strips.

## Round 1 (2026-12-21, chapters 1 to 3, .qa/012/r2)

Checked: 13 contact sheets, 23 scene-change strips, 6 flags.

Found and fixed:
- Pops at S05>S06, S11>S12, S18>S19 and S19>S20 (flags): my own props faded
  themselves in from their own clock, so a prop carried into the next scene
  vanished for a frame and faded back. Removed every internal fade from
  props.tsx; the engine already fades elements in.
- Render crash: keyframes that tied at the end of a scene. make_scenes.py now
  nudges ties apart before writing scenes.json.
- Map looked like a lollipop (thin sea sliver, squares for ponds): the map now
  has land, the rift valley, a proper Mediterranean coast and dyked ponds.
- River schematic ran off the bottom edge: smaller and higher.
- S01 Stella mostly under water: bigger and floats higher.
- S04 "Proof" heading covered Reggie: moved to the top; pebble bigger.
- S08 Empire State label covered the tower: moved left.
- S10 Ollie stood in mid-air over the water and vanished when he dived: he now
  walks to the rim, dives, and pops up with his upper body showing; the scale
  moved right so they don't overlap.
- S15 stamp covered the "100 Million" text: moved under the pools.
- S16 a floating table bar: removed; heading now says "Not Overnight. But Broke."

## Round 2 (.qa/012/r3, all 11 chapters, cloud draft narration)

Checked: 45 contact sheets (1 frame per second, every chapter), 60 scene-change
strips, 7 flags; my own 1 fps sheets of every chapter as well.

Found and fixed:
- Word cues drifted late in fast sentences (0.38 s per word was too slow for
  some lines), so a few actions landed after the scene had ended: the S04
  pebble never appeared, the S34 Stella step and S49 gauge snapped in one
  frame. Cues are now spread over each sentence's real spoken length from
  narration/timing.json.
- S27 chart line overshot its next point for a frame (bug in x012_chart's
  partial segment). Fixed in props.tsx.
- S37>S38 ground: collapsed ground changed shape in one frame. S38 now has its
  own ground that rises in while the old one sinks away.
- S46>S47 craters and seeps vanished at the cut (the new underwater scene
  covers anything leaving). They now carry over into S47.
- S63>S64 pipeline map: a huge Mediterranean filled the frame and the new map
  covered the leaving cast in one frame. Coast hidden, map moved right, land
  fills the frame; Reggie and Bo now walk off, Ollie stays and becomes the
  hydrologist; the agreement chips and labels carry over and fade.
- S68>S69 lake changed width in one frame: both scenes use the same lake.
- S11>S12 lake level and S43>S44 salt snow amount snapped at the cut: both now
  ease from the previous scene's value. S21 Bo's hat popped off at the cut:
  no hat in S21.
- Chapter 10 had no cast at all: Reggie and Ollie now watch from the rims.
- Overlaps moved: S49/S50 old heading under the new one, S51 labels, S53
  labels on the caption line, S56 stamp over the headline card, S64 quote over
  Ollie, S67 gauge labels on the rim, S68 red crosses left over new headings,
  S69 gauge labels on the rim.
- Added two scripted checks (qa_checks.py in this folder): any keyframed
  move faster than 30 px in 0.35 s, and any carried element whose settings
  change at the cut. Both clean except S10 Ollie popping up "like a cork"
  (meant to be quick).

## Round 3-4 (2026-12-21, main engine a6c971c, worktree on origin/main)
- Full run on the shared main engine: all 11 chapters, 45 contact sheets,
  60 transition strips, 1 flag: S16 headline card value snapped from one
  number to the next. The card now rolls the old value up and out while the
  new one rises in.
- Looked at every sheet by eye as well. Fixed: S31 the pier stayed floating
  after the boat left (boat and Bo now sail off, pier fades out earlier);
  S47 divers sat too high (lowered); S52, S58, S59 had empty stretches (Tess
  walks the dry bed in S52, Kiki is placed in S58/S59).
- Rerun of chapters 2, 4, 7: 14 sheets, 21 strips, 0 flags.
- qa_checks.py clean: no fast moves, no text overlaps; the only carried
  settings that change are cast heights, which the engine glides.
- Verdict: final-ready. The laptop final reruns make_scenes.py on the release
  timing, so all word cues follow the final narration.
