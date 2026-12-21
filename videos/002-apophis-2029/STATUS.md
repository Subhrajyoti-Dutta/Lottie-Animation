# 002 Apophis: status

- Phase: scenes and QA done (cloud draft timing, 19.6 min, 15 chapters, 62 scenes). Next: final narration + 1080p60 render via the laptop queue, then thumbs, then 8K60 if space allows.
- Files: make_scenes.py -> scenes.json, props.tsx (x002_* props), index.ts (music per chapter), thumbs.json, UPLOAD.md, CREDITS.md, chapters.py, qa-log.md.
- Built on the CLOUD draft timing. The laptop's own narrate-draft/final timing will differ a little; scene cues are word-based (words()), so re-run make_scenes.py after the final narration, then render.
- Waiting on: the laptop (offline all of 21 Dec so far). Queue `final` then `thumbs`.
- Open issues: pronunciation not yet checked by Whisper (cloud cannot run it). Refresh UPLOAD.md chapter times with chapters.py after final.
