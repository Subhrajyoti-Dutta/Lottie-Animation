# 012 Dead Sea: status

| Item | State |
|---|---|
| Script | narration/script.md (December 2026): simpler and livelier, 69 scenes, 12 chapters |
| Narration | recorded with the narrator the user picked ("Brian livelier") |
| Animation | places.tsx (12 full drawn places, 9 big pictures), props.tsx, make_scenes.py (69 scenes, timed to the narrator's words) |
| Upload kit | UPLOAD.md, CREDITS.md, thumbs.json (3) |
| Draft | 480p30 through the idle queue (`tools/queue/idle.py`) |

Run `python3 videos/012-dead-sea-dying/make_scenes.py` after any change of the script or timing, then `npx tsc --noEmit -p .`.
Fast-changing facts (lake level, Aqaba plant, water deal) were last checked on 2026-12-21.
