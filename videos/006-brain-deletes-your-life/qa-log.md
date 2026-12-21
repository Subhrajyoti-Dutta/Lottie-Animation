# 006 QA log

Tool: `bash tools/qa/qa.sh 006` in the cloud (480p30 chapters, contact sheets at
1 frame per second, pop/snap detector on every frame, strips at every scene
change). Timing: cloud test narration (draft v2, 18:43, same voice settings)
until the queue's narrate-draft timing arrives.

## Round 1 (chapter 1 only)
- Card icon changes popped (S03 alarm/bowl/chat/laugh). Fixed: icons cross-fade over 0.4 s.
- Brain prop read as a cloud. Redrawn as a side-view brain (cerebrum, cerebellum, stem, folds).
- S05 three panels were small, words sat on Bo's hat. Restaged: three tall panels, cast walk in, labels.
- S06 memory cards appeared and crumbled within a few frames. Now they float up out of the brain, crumble over 1.6 s.

## Round 2 (all 11 chapters)
- Actions after the last word were squeezed into the last frames (S03 crumble, S25, S28, S30, S37, S44, S52).
  Added a LATE check in make_scenes.py that lists every cue past the scene end; all fixed or under 0.3 s.
- Non-monotonic keyframes (S13 'events' matched the wrong sentence) crashed the render. Added an assert.
- Year tags overlapped the corner chapter label. Moved to the top right.
- Cast vanished at scene changes (S12 Reggie). Added motivated exits: a cast member not in the next
  scene walks off to the nearer side during the next scene's opening pause.
- Many scenes were sparse and small (cast 140-200 px, props 70 px, empty stages for 5-14 s).
  Restaged S07-S09 (desk, list of syllables written on the word), S11-S13, S17-S25, S28-S30, S34-S36,
  S38 (new synapse-size bars; keyframed rect heights did not render), S44, S46, S53, S56, S58-S60, S67-S70.
- S15 "gone" dots did not match the remembered ones. Fixed (keep='lit').
- Reggie wore his hat as Henry in S50. Fixed.
- "Like Ai" in a heading: AI added to the Title Case keep list.

## Round 3 (all 11 chapters)
- Belt cards popped in at full size (S32), Keep label popped. Cards now fade and drop in; belt bigger and runs all scene.
- Moon icon ignored its colour (grey). New crescent moon prop (S33, S34, S68).
- S19/S21/S24/S38 had 4-7 s with nothing happening before the first cue. Added an opening element tied to the first sentence.
- S25 wheel cut by the bottom edge. Moved up.
- S26 calendar moved too fast. Slowed to 1.6 s.
- Remaining detector flags checked by eye: counter digits (S39), calendar page flip (S49), dot grid exit (S16). All smooth.
