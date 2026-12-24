# 002 Apophis: status

- 24 Dec 2026: reworked against the user's review of video 001 (see qa-log.md round 4). Next: 480p30 draft
  on the laptop (tools/queue/jobs/draft.sh 002, run directly; the queue service stays off), then the user's
  review. No 1080p or 8K until the user approves the draft.
- Files: make_scenes.py -> scenes.json, props.tsx (x002_* props), index.ts (one music bed), thumbs.json,
  UPLOAD.md, upload/ (title, description, tags, chapters, pinned comment), CREDITS.md, chapters.py, qa-log.md.
- Built on the cloud draft timing; draft.sh makes the laptop narration and re-runs make_scenes.py, so word cues
  stay in sync.
- After the draft: refresh upload/chapters.txt and description.txt from full/vN-chapters.txt.
- Open: pronunciation check by Whisper (draft.sh prints it).
