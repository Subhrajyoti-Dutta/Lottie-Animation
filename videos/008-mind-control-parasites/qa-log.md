# QA log: video 008

Each round: 480p30 chapter renders from `tools/qa/qa.sh 008` in the cloud container,
contact sheets (1 frame per second), the pop/snap detector, and scene-change strips.

## Round 0 (prop gallery stills)
- Checked all 15 costumes on Ollie and Bo, researchers' coats and every x008 prop on 5 stills.
- Fixed: Bo's woolly hat clashed with animal ears (hat off in costume), coat sat on the legs (moved up),
  x-ray window covered the face (now an inset beside the head with a pointer), ladder wheel near the
  right margin (ladder moved left), range labels too dark, lab-arena crickets walked the wrong way.

## Round 1 (chapters 1-3, .qa/008/r1)
- 0 detector flags. Sheets: everything too small, big empty areas; S04->S05 emptied the stage;
  "Who Is Driving?" came in only at the very last second of the hook.
- Fixed: scaled cast (300 -> 340-380 px), icons, headings and charts up by 30-50%; the hook's first card
  now carries over as the frame around the crowd grid in S05; title lands on "uncomfortable question";
  props that carry over no longer re-grow (`carried` flag set by make_scenes.py).

## Round 2 (all chapters, .qa/008/r2)
- Render crashed in chapter 4: `inputRange must be strictly monotonically increasing [0,0,0.1875]`
  (ladder_out with a=0 produced a duplicate keyframe time).
- Fixed: `clean_keyframes()` pass (sorts and nudges equal times) runs before and after `finish()`; a check
  over all 76 scenes finds 0 bad keyframe lists.

## Round 3 (all 13 chapters, .qa/008/r3, 8 detector flags)
- Pops fixed: S03->S04 ripple jump (ripple now starts on "needs to reach" and runs 1.6 s), S05 card circle
  radius snap (r keyframes 270 -> 400), S22->S23 and S27->S28 x-ray inset vanishing (`fade_lost_wear`
  fades any worn item a carried character loses), S43->S44 wasp mirror flip (animated `fx`),
  S58->S59 pin label swap (separate pins per place).
- Layout fixed: text overlaps in S27, S57, S66, S76; S38 bubble moved left; S40 Kiki walks clear of the
  ladder; bigger S46 chart, jars, enclosure icons, wolf icons, S62 icons; S71 strings shortened.
- Timing fixed: S25 rung lights on "timetable"; S26 Ollie arrives on "creature inside"; S45 larva text and
  glow; S59/S61 headings present from the start; S73 Ollie peeks in; S76 Ollie walks in; S32 Ollie carries.
- Carried characters that change place inside a chapter now walk (`walk_carries`) instead of gliding.
- Accepted: S64 counter flag (a number counting up is meant to change).

## Round 4 (all 13 chapters, .qa/008/r4, 5 detector flags)
- Flags fixed: S03->S04 and S04->S05 moon size/glow snap (same radius, fades out in S05), S36->S37 name tag
  cut (researcher, sun and captions now fade together), S58->S59 Kenya pin appearing at once (drops in
  after the Gabon pin leaves; same for Yellowstone in S61). S64 counter accepted again.
- Sheets: empty stage in S04 for 4 s (hosts now march in on a leash on "steer ... to their deaths");
  S11 Stella walked into Bo (Bo steps aside first); S13 and S17 had 3-5 s of empty stage (the previous
  scene's pin/heading and results chart now stay until the new idea arrives); S72 "No plan. No thinking."
  had 6 s of text only (a map and an empty thought bubble are crossed out on the words); S66 bars waited
  10 s for the last word (they now rise on "infected students").
- Researchers entered at scene start, not on their cue: `sci()` now passes its cue to the character.
- S24 cow was cut out in 3 frames (now walks off on "midday heat"); S33 moon sat on the ladder (drifts
  left first); ladder exits at chapter starts (S19, S53) now wait for the narrator's "Level two" /
  "Small brains" line instead of leaving straight after the chapter card; S57 leopard caption moved off
  the pin label; S61 range circles no longer cover the fading wolf.

## Round 5 (all 13 chapters, .qa/008/r5, 2 flags)
- Confirmed the round 4 fixes on the sheets. New fixes: S17 bird glided across the "Healthy" heading
  (now waits until the results fade); S57 healthy chimp now backs away to the right, clear of the source
  caption; S04 hosts are bigger and start marching on "creatures"; S05 worm card no longer snaps dimmer.
- S64 counter flag accepted (a number counting up).

## Rounds 6-7 (chapters 1, 3, 10, then 1 again)
- S04->S05: the carried card circle had an opaque fill that covered the leaving cricket for one frame;
  the circle now has no fill, so the card's contents fade out inside it. Chapter 1: 0 flags.
- Final state: 0 open flags except the accepted S64 counter.

## Rounds 8-9 (newest shared engine on main, after rebase)
- Rebuilt scenes.json with the newer scenekit (fixes "Level Two: A Schedule" and "CDC" capitals).
- Round 8, all 13 chapters: only the accepted S64 counter flag. Sheets: S57 healthy chimp sat half off the
  bottom edge (moved up beside the fence end, label inside the frame). Round 9 (chapter 10): 0 flags.
