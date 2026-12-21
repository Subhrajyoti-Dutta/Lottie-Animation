# Shared production status (orchestrator updates this)

Last update: 2026-12-21 07:05 UTC

| Piece | State |
|---|---|
| Lessons doc | READY: docs/production/LESSONS-FROM-001.md |
| Video brief | READY: docs/production/VIDEO-BRIEF.md |
| Engine kit | READY: docs/production/ENGINE-KIT.md (VideoTemplate, per-video Root via tools/video/select.sh, registerElement, scenekit with motivated entrances, costume `wear` on cast, thumbnails) |
| QA tools | READY: tools/qa/qa.sh (cloud only) |
| Your folder stubs | READY: index.ts, props.tsx, thumbs.json, scenes.json, narration/timing.json (stub until narrate-draft runs) |
| Laptop queue (.queue/) | BEING INSTALLED. Requests already in .queue/inbox/ are kept and run once it starts. Check .queue/heartbeat.json. |
| Real images | Ask the orchestrator: give id, original file URL, page URL, credit, licence. The queue downloads on the laptop. |

## Notes
- After you re-clone (new bundle), run `bash tools/video/select.sh NNN` before tsc or any render: src/active.generated.ts is not in Git.
- Costumes (008, 014 asked): `ch(..., wear=[{'t': 'x008_antennae', 'at': 'head', 'scale': 1, 'dx': 0, 'dy': -20, 'behind': False}])`.
  Anchors: head, face, body, back, feet, in the character's 260 x 338 view box (feet at y 318). The costume bobs,
  leans and squashes with the body. `t: 'icon', k: 'rock'` wears a shared icon.
