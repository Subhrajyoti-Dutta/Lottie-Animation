# 001 rough cut (v0.1, 2026-12-20)

First full render, made before Phases 2 to 5 are built, so the user can
review the whole video and give style feedback.

## How it is made
- `make_scenes.py` writes `scenes.json` (58 scenes, from screenplay.md).
  Times inside a scene are fractions of the scene, so a new voice
  recording only changes `narration/timing.json`.
- `narration/scenes-text.json` / `narration/script.txt`: the script split
  into one paragraph per scene (input for the narrate CLI).
- `narration/timing.json`: scene durations and sentence subtitles.
- Audio: `public/001/narration.wav` (not in Git).
- Render: `npm run render:001` (in the cloud container add
  `--browser-executable=<chrome-headless-shell path>`).

## Temporary choices (to replace)
- Voice: Kokoro TTS v1.0 (open source, Apache-2.0), voice `af_heart`,
  speed 0.92. Will be swapped for the Edge "Brian" narration pipeline.
- Characters: the Phase 1 SVG generator wrapped as-is
  (`shared/characters/Character.tsx`). Poses switch instantly (no tweening),
  and blinking is automatic. Phase 2 replaces this with a real component.
- Motions: simple formulas in `shared/engine/Engine.tsx` (float, bounce,
  stretch, squash, redshift, slow). Phase 3 replaces them.
- Subtitles: one sentence at a time (word level comes with whisperX).
- No music or sound effects yet. No real photos (EHT/NASA), all drawn.

## Update (standing rules applied, v0.2)
- Narration now comes from `tools/narrate` (Edge Brian, -12%). Run it on
  `narration/script.md` (one paragraph per scene, chapters as headings), then
  `./use_narration.sh <narrate version folder>`.
- No burned-in subtitles: upload narrate's `subtitles.srt`.
- Chapter title cards morph into a corner label; scene elements wait for the card.
- Title Case for headings; smooth rise/fade entrances (no overshoot pops).
- Real people are played by cast members with name tags.
