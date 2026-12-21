# QA log, video 013

All rounds in the cloud container with `bash tools/qa/qa.sh 013` (480p30, contact sheets 1 frame
per second, pop/snap detector on every frame, strips at every scene change).

## Round 1 (chapters 1-2, first draft of scenes)

- Checked: 4 contact sheets, 7 scene-change strips, 3 flags.
- Found: empty beat between scenes when the main object was a video prop (no key shape to
  morph); memory frame faded in again on every carried scene (prop used `lt`); year tag hid
  the chapter label; props and text too small for 1080p; S07 bar overlapped the bubble;
  S07 had 4 s with only a heading; podium hid the President.
- Fixed: asked the orchestrator for `morphKey` on any element (done on main, 53af86a) and gave
  every main prop one; every scene now asks for a shape morph; memory frame no longer re-fades
  and its tag moved to the top right; sizes up about 25 to 40 percent; S07 redesigned
  (Tom Patterson peeks in, phage drops, sewage pipe); podium removed from S03.

## Round 2 (all 11 chapters, 43 sheets, 57 strips, 7 flags)

- Flags: S06 calendar page flip (intended, fine); S13->S14 bar faded out and back (the
  study paper left and the bar became the morph anchor); S17->S18 trapeze jumped (swing
  and width changed at the cut); S26->S27 year tag popped in; S31->S32 big dish missing
  (dish radius keyframes gave NaN); S35->S36 vial popped from small to big; S65 calendar
  flip (intended).
- Sheets: text at y 950+ clipped at the bottom; people icons too dark to read; skin germs
  tiny; trapeze had nobody on it; S51 columns invisible (shared rect cannot keyframe h);
  scan grid invisible until scanned; label overlaps on the S44 and S69 timelines; S70 text
  over the Subscribe sign; empty stretches: S37 (4-7 s), S48 (15 s of Tess and a heading),
  S60 (4 s, Reggie came late), S64 (3 s); S08/S28 main props arrived late; S39 podium
  looked like a bin.
- Fixed: S14 keeps the study paper and heading; trapeze width/swing keyframed, glides in
  S18, faceless acrobat added, net stays visible while it drops; memory tag fades in at
  the end of S26; dish radius keyframed; S36 vial grows from where S35 left it; all text
  at y <= 910; lighter people; bigger skin germs; new x013_col prop for S51 with a
  baseline; scan grid lighter; S44 drops the 1961 mark and fades the 1959 label; S69
  labels shortened; S48 now shows the hospital in Reno, the August 2016 page and the
  India line; S37 factory then tanks on the words; S60 Reggie on stage from the start,
  bed comes in at "coma"; S64 germ and pill from the start; S39 microphone instead of the
  podium; S21 tissue then strep at "caused by bacteria"; S22 a germ near Tess; S25 pills
  fall at "given"; S28 pill on stage from the start and moves down; S09 pills die at
  "switch"; S07 phage from the right.
