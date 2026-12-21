# 012 - Review notes

## Package at a glance

| Item | Status |
|---|---|
| Topic check, titles, thumbnails | Below |
| Script | `script.md`, 2,880 spoken words |
| Runtime | About 16.9 min at 170 wpm, 18.0 min at 160 wpm, 19.2 min at 150 wpm. Inside 15 to 20 at any normal pace. |
| Screenplay | `screenplay.md`, 65 scenes over 11 chapters |
| Sources | `sources.md`, 22 sources, every tagged claim covered |
| Shorts, description, scenes.json | Not done yet (paused at the user's request until the first video's style is reviewed) |

## Topic check

- **Why it gets clicks:** a famous place everyone has heard of, a clear threat ("dying"), and three strong "wait, really?" moments: sinkholes swallowing beaches, salt snow, and proof the lake nearly vanished 120,000 years ago. The honest twist (it will probably not disappear) is the reveal that keeps people to the end.
- **Playlist:** Collapse (disasters and failures). Could also sit in Big Questions.
- **Risk:** the area is politically sensitive. The script stays factual and neutral: no blame on any country, both sides' diversions and both companies named, and political events reported only as dates and facts.

## Titles (all match what the video delivers)

1. Why the Dead Sea Is Dying (And Why It Won't Disappear)
2. The Dead Sea Is Sinking 1 Metre a Year. Here's What Happens Next
3. The Lowest Place on Earth Is Collapsing

My pick: **1**. It promises the twist, which the video pays off in chapter 8.

## Thumbnail concepts (max 3 words)

1. **"-1 M / YEAR"**: Stella floating on a thin Cobalt strip at the bottom of a deep, steep basin, depth gauge on the side, *shocked*.
2. **"IT'S SINKING"**: Ollie at the edge of a dark sinkhole that has cut a road in half, *shocked*, the lake far away in the background.

## Review pass 1: facts and honesty

Checked every sentence against `sources.md`. Changes made:
- Hook claim "shrinking faster than at any time in recorded history" had no source. Replaced with the sourced "stable for about 10,000 years, now shrinking fast" (S3).
- "1.3 billion in the early 20th century" changed to "before the big water projects of the 1950s and 60s", which is what the sources support.
- Removed unsourced details: sinkholes "overnight", "date palm groves damaged", colourful sinkhole water, "for centuries" of lake layering, "halfway down" the drill core.
- "The only place on Earth" to watch salt layers form softened to "one of the very few places".
- Lake Lisan date corrected to "around 27,000 years ago" (source says 24,000 to 26,000 BC).
- Water need reworded: the source says the lake needs about 800 million m³ in total, not 800 million extra.
- Added on-screen and spoken "estimate" and "model" labels for the industry share and the future level.
- Aqaba plant status dated to February 2026 and flagged to re-check before recording.
- Added sources for ocean salinity (NASA) and the Empire State Building height.

## Review pass 2: interest and pacing

- Hook was facts only. Added a teaser line with the three biggest surprises (salt snow, flooding hotels, the 120,000-year-old beach) so viewers know payoffs are coming.
- Each chapter now ends with a pull into the next ("And that dry new land is not safe to walk on..."; "So let's go back in time").
- The mid-video dip (around 6 to 9 minutes) is covered by the most visual material: the 15-floor building, the steps to nowhere, and the sinkhole cross-section.
- The ending asks a real question with two sides, which is better for comments than "like and subscribe".
- Kept sentences short for B2 English and voice-over. No jargon left unexplained (potash, desalination, evaporation, double-diffusion explained in plain words without the term).

## Review pass 3: screenplay and production

- Every scene uses only the locked cast or simple props. Water drops are limb-less mini Ollie variations, salt icons are props, crowds are mixed cast.
- No company logos, flags, real faces or traced landmarks. The skyscraper in S07 is a generic silhouette.
- Sinkhole scenes never show a character falling in.
- Political scenes (S58 to S61) are neutral: dates and facts, no villains.
- Four new reusable visuals are listed at the top of the screenplay (WaterTank, DepthGauge, CrossSection, ParticleFall). They should go into `shared/`, not this folder.
- Scene timings were recalculated from the final word count. Chapter timestamps in `script.md` match.

## Open questions for the user

- Narration pace: 160 wpm gives about 18 minutes. If the ElevenLabs voice runs faster than 170 wpm, the video drops just under 17 minutes, still inside the target.
- Thumbnail text in metres. A US-heavy audience might prefer "3 FT / YEAR".

---

# v2 (2026-12-21): rewrite with the lessons from video 001

Script now lives in `narration/script.md` (71 scenes, 2,458 spoken words, about 17.5 to 18 minutes at the 001 pacing: 001 was 2,572 words in 18.2 minutes). The root `script.md` is kept as draft 3 for reference.

What changed and why:
- One idea per scene, each with an action that lands on a word (screenplay v2 lists the cue word for every action).
- Real people are now played by cast with name tags: Jake Ben Zaken, Yael Kiro, Nadav Lensky, Gidon Bromberg, Ittai Gavrieli, Steven Goldstein, Zvi Ben-Avraham, Emi Ito, Danny Ionescu, Eran Halfi, Peleg Gottdiener. Names and roles checked against the sources (table in sources.md).
- Props never have faces: water drops, microbes and salt are faceless now (draft 3 gave drops eyes).
- Title Case chapters, new chapter names (It Snows Salt, It Almost Died Before, Down, but Not Gone).
- Myth labelled ("gone by 2050"), model results labelled (estimate), one person's observation labelled.
- Fact update: Jordan broke ground on the Aqaba-Amman desalination plant on 18 Nov 2026, deliveries expected by end of 2030 (S24). The old "not signed as of Feb 2026" line is gone.
- Added a recap at the start of chapter 8 and a line chart that shows the fall speeding up (1930, 1970, 1997, 2008, today; all sourced).
- Shared outro: next video 013 (antibiotics) + subscribe.

Words for the user to listen to (after the narration draft): Ein Gedi, Yarmouk, Lisan, Aqaba, Weizmann, Ben Zaken, Gavrieli, Ionescu, Zvi Ben-Avraham, Gottdiener, Halfi, Kiro.

## Decisions made without the user (2026-12-21, the user asked us to decide while they are away)

Disclaimer: these choices were made by Claude, not by the user. Each can be changed later.
- Title: "Why the Dead Sea Is Dying (And Why It Won't Disappear)". It promises the twist the video delivers.
- Units: metres everywhere, including the thumbnail ("-1 M / YEAR"), to match the narration.
- Names are said in their own language (Hebrew, Arabic, Romanian), for example Weizmann as "vites-mahn".
- Next-video teaser in the outro points to 013 (antibiotics), following the topic order.
- Git: this thread does not commit or push itself. The laptop queue commits on main, and the orchestrator handles pushing.
