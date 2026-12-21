# 012 Dead Sea: status

| Item | State |
|---|---|
| Phase | FINAL-READY (pushed to main); final render queued by the orchestrator when the laptop is back |
| Script | narration/script.md v2, 71 scenes, 11 chapters, 2,458 words |
| Narration | cloud draft (Edge TTS Brian, -15%, no enhance): 19:21; laptop `narrate-draft` queued |
| Pronunciation | narration/pronunciation.toml (18 respellings; all applied in the scan) |
| Scenes | make_scenes.py (scenekit), all 71 scenes, every action timed to words |
| Props | props.tsx: 21 x012_* props (lake, gauge, ground, snow, ponds, river, map, chart, ...) |
| Music | index.ts: mystery, wonder, tension x3, wonder, mystery x2, tension, wonder, outro |
| QA | qa-log.md (rounds 1-4 done, last run 0 flags); qa_checks.py = scripted checks for fast moves, carry-over snaps, text overlaps |
| Upload kit | UPLOAD.md (titles, description, sources, tags, settings), CREDITS.md, thumbs.json (3) |
| Final render | not started (orchestrator queues narrate-draft check, final, thumbs when the laptop returns) |

Word cues are spread over each sentence's real length from narration/timing.json, so the laptop final (which reruns make_scenes.py on the release timing) stays in sync.

Open: chapter times in UPLOAD.md come from the draft timing; copy the final ones.
Fast-changing facts (lake level, Aqaba plant, water deal) re-checked 2026-12-21.
