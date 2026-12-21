# 008 status (mind-control parasites)

Updated: 2026-12-21

| Item | State |
|---|---|
| Phase | A done (script v4). B: cloud draft narration made (18.0 min). C: scenes built and QA'd in the cloud (rounds 0-5, see qa-log.md). Final render waits for the laptop. |
| Narration script | narration/script.md, 76 scenes, 13 chapters, about 2,370 spoken words (about 17 to 17.5 min at 001 pacing) |
| Voice | narration/voice.toml (001 pacing: -15%, pauses 0.75 / 2.2 / 4.5) |
| Pronunciation | narration/pronunciation.toml (Ophiocordyceps, Toxoplasma, gondii, Ponton, Libersat, Berdoy, Kimo, Dunedin, Maasai Mara, Gabon, phenotype) |
| Screenplay | screenplay.md v4, scene ids S01 to S76 match the narration |
| Sources | sources.md (S1 to S22), unchanged; every claim in the v4 script is tagged |
| Superseded | script.md in this folder is draft 3 (kept for history); narration/script.md is the source of truth |
| Scenes | make_scenes.py -> scenes.json (76 scenes), props.tsx (x008_* props), index.ts (music per chapter) |
| Upload kit | UPLOAD.md (titles, description, chapters, sources, tags, checklist), thumbs.json, CREDITS.md, chapters.py |

Open issues:
- Laptop: pull main, run narrate-draft/final there (its timing.json replaces the cloud draft; scenes are
  timed from timing.json, so rebuild with `python3 videos/008-mind-control-parasites/make_scenes.py` first).
- Accepted weaknesses: a few quiet 2-4 s stretches while the narrator sets up a study; chimp and hyena
  icons are small next to the cast.

## Decisions made without the user (user asked us to decide while away, 2026-12-21)

- Ollie plays every victim animal (running gag), instead of rotating the cast. Reason: one face to follow for 17 minutes.
- The video ends on the shared outro, not on the "which surprised you most?" comment question (cut for pacing).
- Thumbnails: S35 "Who's Driving?" (zombie ant under the leaf) first, then S03 and S67 (thumbs.json).
- Music: mystery for hook and puzzles, wonder for discoveries, tension for the surgeon/puppet chapters.
- Title pick: "The Parasites That Make Animals Walk to Their Death" (most literal, matches the video).
