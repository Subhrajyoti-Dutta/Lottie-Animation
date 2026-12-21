# 005 Wow! signal: status

- Phase: FINAL-READY. Scenes built and QA'd in the cloud (4 rounds, laptop was offline). Next: on the laptop, make the release narration from narration/script.md, then re-run `python3 videos/005-wow-signal/make_scenes.py` (cue times come from narration/timing.json), then `final` (1080p60, then 8K60).
- Version: script draft 4 + narration v3 (draft, Edge TTS Brian -15%, no enhance), 1177 s = 19:37, -16 LUFS, 0 clipped.
- Built: make_scenes.py -> scenes.json (60 scenes, 11 chapters), props.tsx (005 props + headband costume), index.ts music map, thumbs.json (3), CREDITS.md, UPLOAD.md.
- QA: see qa-log.md.
- Open issues:
  - Pronunciations still to check by ear on the final narration: Ehman, Cocconi, Méndez, Caballero, Arecibo, Cendes.
  - All visuals are drawn (no real photos); real people are played by the cast with name tags.
