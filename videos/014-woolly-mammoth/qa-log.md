# QA log: video 014

Tools: `bash tools/qa/qa.sh 014` in the cloud container (480p30 per chapter, contact sheets at 1 frame per second,
pop/snap detector on every frame, strips at every scene change and flag). Narration: cloud draft (Edge TTS, no enhance), 18.9 min.

## Round 1 (chapter 1 only)

- Checked: 3 contact sheets, 5 scene-change strips, 4 flags.
- Found: carried props (bench, box, snow, calendar) blinked out for one frame and faded back in at every scene change. Cause: my props faded in on their own local clock, which restarts when a prop carries into the next scene. Fixed: removed the self fade-ins from every x014 prop (the engine already fades new elements in).
- Found: S03 opened on an almost empty hill for 4 s; Stella's peek over the hill was too low to see her eyes. Fixed: heading from the first frame, the wolves start trotting in on "brought back", Stella rises higher.
- Found: Tess's fur poncho covered her mouth; its zig-zag hem was flat (bug in the hem helper with right-to-left points). Fixed both; the mammoth silhouette's tusk now curves like a tusk.
- Found: source captions that did not match sources.md. Fixed: every caption now names a source listed in sources.md.

## Round 2 (all chapters, stopped in chapter 4)

- The render crashed in chapter 4: S35's scissors had two keyframes at the same time (Remotion needs strictly increasing times). Fixed, and added `sanitize()` to make_scenes.py, which nudges tied keyframe times apart in every scene before and after the motion director runs.
- S51: the edit-count overlay overlapped the slider. Fixed.

## Round 3 (all 10 chapters, 43 contact sheets at 1 frame per second, 67 scene-change strips, 8 pop flags)

Every contact sheet was viewed. Fixes:
- Empty or sparse openings filled (something on stage from the first frame): S23 tooth, S24 chromosome with a "2024" chip, S32 company card and heading, S34 cells, S55 bars with a heading, S64 heading earlier, S66 new heading "Same Tools, Animals Alive Today", S70 chart axis, S72 a faint ice-blue "real mammoth" that fades as the NO lands.
- Overlaps fixed: chapter 2 labels and pyramid (S13, S14), S26 goat label, S27 text timings, S70 chart moved down (its "about 300" label and red marks hit the heading), S71 map moved down (top edge sat under the heading).
- Staging: S28 ibex silhouette plus "The Clone, 2003"; S32 Bo and Reggie no longer cross paths into S33; S47 wolf moved; S51 Ollie resized.
- S68 -> S69: Kiki and Stella vanished and re-entered as the "herd" (different ids). Now they carry over and glide left without crossing; Stella's elephant ears fade in; Bo walks in behind.
- Pop flags (all 8 checked):
  - S19 -> S20 (4:05) egg jumped from small to big in one frame: size now grows over 6% of the scene (egg size is keyframeable).
  - S30 -> S31 (6:35) DNA grid swapped into the dot field in one frame (shared id): unpaired, now a crossfade.
  - S59 -> S60 and S60 -> S61 (13:44, 13:58) permafrost cross-section and snow field shared the id "ground" and swapped in one frame: snow now has its own id.
  - S04 -> S05 (0:41) Bo's name tag vanished under the carried snow band: low text now fades out just before a cut into a scene that keeps the snow (`clear_under_snow()`).
  - S36, S37 (8:04, 8:12) step circles switched colour at the halfway point: colour now blends.
  - S39 -> S40 (8:54) Kiki left and Tess's gaze reset: Kiki stays, Tess keeps looking at the quote, Stella enters further right.

## Round 4 (all 10 chapters, 43 sheets, 67 strips, 1 flag)

- 7 of the 8 round-3 flags are gone. The last one: S39 -> S40 (8:54) the "Elephant (Edited)" tag faded out at the end of S39 and popped back in S40. Fixed: the S39 tag no longer ends, so it carries over.
- Sheets viewed for chapters 7 to 9. Fixed: S63 magnifying glass was invisible on the light card (white rim, whole glass at 25% opacity); it now has a dark rim and sits left of the lines instead of covering their first words. S66 opened on 6 s of empty stage: now a DNA helix and "Gene and Cloning Tools" until the spotlight lands. S72 ghost mammoth made larger.

## Round 5 (chapters 4, 7, 9 after the round-4 fixes)

- 15 sheets, 21 strips, 0 flags. Stills checked for S63 and S66 after the last two tweaks.
- Accepted (not changed): short 1 s gaps where a heading morphs into the next one; S65 opens with Kiki alone for about 3 s while the narrator introduces the tools.

## Round 6 (chapters 4 and 7 on main 274897b: shared ids now pair only same-type elements)

- 11 sheets, 18 strips, 0 flags. S30 -> S31 (DNA grid to dot field) and S59 -> S60 -> S61 (cross-section, snow field, cross-section) now exit and enter with the normal stagger; no one-frame swaps. scenes.json regenerated (shared title case now keeps "A" after a colon).
