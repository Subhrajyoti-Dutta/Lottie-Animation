# 014 woolly mammoth: status

- Phase: C (animation) done in the cloud; FINAL-READY. Waiting for the laptop (offline since about 07:48 UTC on 2026-12-21) to render the 1080p60 final, then 8K60.
- Narration: cloud draft (Edge TTS Brian, -15%, no enhance), 18.9 min, 77 scenes, 10 chapters. The laptop's own narration/timing.json wins: re-run `python3 videos/014-woolly-mammoth/make_scenes.py` after the laptop's narration so word cues follow the real timing (the script asserts if a cue word is missing).
- Animation: props.tsx (x014 costumes, silhouettes, maps, diagrams), make_scenes.py (all 77 scenes, word-timed), index.ts music plan, thumbs.json (3).
- QA: 5 rounds (qa-log.md). Round 4 covered all 10 chapters with 1 flag (fixed); round 5 on the changed chapters had 0 flags.
- Upload kit: UPLOAD.md (titles, description, chapters, sources, tags, settings), CREDITS.md (no real images), chapters.py (rebuild chapter times from the final timing).
- Open issues: dire wolf story (S48 to S50) and the Colossal timeline are live news, re-check before upload. Editorial choices made by Claude while the user was away are listed in review-notes.md.
