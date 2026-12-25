# 015 Message to aliens: status

| Item | State |
|---|---|
| Script | narration/script.md (December 2026): simpler and livelier, 66 scenes, 12 chapters |
| Narration | recorded with the narrator the user picked ("Brian livelier") |
| Animation | places.tsx (full drawn places and props), props.tsx, make_scenes.py (66 scenes, timed to the narrator's words) |
| Upload kit | UPLOAD.md, CREDITS.md, thumbs.json (3) |
| Draft | 480p30 through the idle queue (`tools/queue/idle.py`) |

Run `python3 videos/015-message-to-aliens/make_scenes.py` after any change of the script or timing, then `npx tsc --noEmit -p .`.
script.md, screenplay.md, screenplay-draft3.md, sources-v4-notes.md, qa-log.md and README.md in this folder describe the first,
longer version; narration/script.md is the one that is used.
