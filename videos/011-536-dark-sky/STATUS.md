# Video 011 status (536 AD: The Year the Sun Went Dim)

| Item | State |
|---|---|
| Phase | C (animation + QA) in the cloud; final render waits for the laptop |
| Script | narration/script.md v4, trimmed: 77 scenes, 13 chapters, 2,428 spoken words |
| Screenplay | screenplay.md v4 (scene ids S01 to S77). Old shot list kept as screenplay-v3.md |
| Narration | cloud draft (Edge TTS Brian, kit pacing): 19.0 min (1138 s). timing.json from that draft. The laptop's final job re-makes it |
| Pronunciation | narration/pronunciation.toml (Procopius, Cassiodorus, Pelusium, Yersinia pestis, Ilopango, Sasanian, Fimbulwinter, Sigl, Loveluck, Plunkett and more). Listen list in qa-log.md |
| Animation | make_scenes.py -> scenes.json (77 scenes), props.tsx (~60 x011_* props), mapdata.ts (Natural Earth 110m, public domain), index.ts (music beds per chapter) |
| QA | rounds 1-6 in the cloud (480p, every second + every scene change), see qa-log.md. Clean: only intended-motion flags left |
| Upload | UPLOAD.md (titles, description, chapters, tags, decisions), CREDITS.md, thumbs.json (3 thumbnails) |
| Final | final-ready. Next: when the laptop is back, the orchestrator pulls main and queues `final` then `thumbs`. scenes.json was built on the cloud draft timing: if the final narration's timing differs, re-run make_scenes.py first |

Rules for whoever touches this next:
- Never overwrite the laptop's narration/timing.json with an older copy; the final job writes its own.
- Run `python3 videos/011-536-dark-sky/make_scenes.py` after any change, then `npx tsc --noEmit -p .`.
- Keep the DIM veil before SUN in every scene (order swap = pop). Carried props ease their own settings via smooth_carry().
