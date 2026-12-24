# Where videos go (user rules, 2026-12-24)

Every rendered file lives outside the git folder, one folder per video:

```
~/Videos/<NNN Title>/            e.g. ~/Videos/001 Black Hole Fall/
  chapter 1/v1.mp4, v2.mp4       480p30 drafts of each chapter (newest two kept)
  chapter 2/ ...
  full/v3.mp4, v3.srt, v3-chapters.txt   latest version of every chapter stitched together (480p30)
  voice/v2.flac, v2.srt, v2-whisper-check.md   narration versions
  thumbnails/v1/thumb1.png ...
  final/                         only after the user approves the draft:
    <slug>-1080p60-vN.mp4, <slug>-vN.srt, youtube-upload/
    <slug>-8k60-vN.mp4           only when the user asks for the 8K
  PROGRESS.txt                   one page: how far along it is
```

- Versions are plain v1, v2, v3. A small change still gets the next number. Never "final-v1" or "v1 version 2".
- Only the newest two versions of each folder are kept; older ones are deleted automatically (user approved 2026-12-24).
- Drafts are always 480p30, rendered per chapter. A change to one chapter renders only that chapter again
  (tools/outputs/layout.py works out which chapters changed), then a new full stitch.
- 1080p60, Resemble Enhance and 8K only after the user has watched the draft and said go.
- Queue jobs: `draft` (480p30 chapters + full), `final` (1080p60 into final/), `render8k` (8K into final/), `thumbs`.
- Scratch files (render parts, temp frames, QA stills) stay in the git folder's `.tmp/` and are removed when done.
