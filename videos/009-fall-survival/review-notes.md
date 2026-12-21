# Review notes - 009 Falls

Three self-review passes before handing to SS. Each pass lists what was
checked and what changed.

## Pass 1 - Facts against sources

Checked every claim in the first draft against the source pages.

| Problem found | Fix |
|---|---|
| Hook said most fall deaths happen "from about where you are standing". WHO gives no height breakdown | Now: most deaths are older people, and many simply tripped or slipped on flat ground (WHO + Australian hospital data) |
| Alkemade: draft said his "harness fittings" were found unused in the wreck, and that "the Germans" gave him a certificate | RAF Museum: harness found in the wood, ripcord still stowed in the burnt pack; certificate signed by fellow British prisoners |
| Koepcke: "seat row acted like a helicopter blade" was not in any source | Replaced with the sourced "spun like a maple seed" (NYT 2021) |
| Koepcke: "father taught her", "found a hut on day nine" | Sources say her parents; she reached forest workers on day 11. Lost glasses and sandal now sourced |
| Vulović: "went back to work for the airline" not verified | Removed |
| Natasha Richardson: draft lacked the timeline | Added the sourced timeline (beginners' slope, walked to hotel, ambulance about 2 hours later, died 2 days later, aged 45) |
| Speed steps "cyclist, car in town" at 35 and 70 km/h were loose | Racing cyclist, country road, motorway |
| Skydivers "fall at terminal velocity for a minute at a time" | "Close to terminal velocity for up to a minute" |
| Joan Murray (fire ants) only had weak sources and speculative medicine | Cut |

## Pass 2 - Honesty, tone and length

- **Length:** first draft was 3,083 words (about 19 to 20.5 minutes). Too
  close to the 20 minute ceiling once music beats are added. Trimmed
  repeated explanations (SC12-13, SC16-18, SC44-45, SC48, SC50) to
  2,916 words: about 18 minutes at 160 wpm, 19.4 at 150, 17.2 at 170.
- **Hook:** the first draft spent 15 seconds on context before the hook.
  Rewrote the cold open so the payoff ("falls ten kilometres... and she
  lives") lands inside the first 10 seconds, as the brief asks.
- **Estimates:** our own physics numbers now carry an on-screen
  "Estimate" tag and are worked out in `sources.md`. The head-vs-forest
  comparison got an explicit "to be fair" caveat (SC56), because a
  millisecond hit on a head is not the same as a longer stop on a whole
  body.
- **Hip fracture deaths:** the draft blamed "weeks in bed, infections,
  blood clots". The cause-of-death study found co-morbidities matter
  more, so the line now says the fracture lands on top of other health
  problems (BMC Geriatrics 2016).
- **Reason three:** replaced unsourced "reflexes" wording with the CDC's
  listed risk factors (weakness, balance, vision, medicines).
- **Opinion:** the closing grab-bar line is opinion, now labelled on
  screen.
- **Sensitive content:** no graphic injury visuals, nothing about
  deliberate falls, real people shown only via cast characters or (for
  Natasha Richardson) a plain icon.
- **Scene and source ids** were both "S##" and easy to confuse. Scenes
  are now `SC##`, sources stay `[S#]`.

## Pass 3 - Flow, retention and screenplay

- **Mid-video hook:** added a line at the end of Part 1 (SC21) telling
  viewers to watch each landing because it is "the clue to the living
  room mystery". This bridges the long survivor section to the reveal.
- **Callbacks:** the speed gauge (capped at 200), the spring icon and the
  hard floor line repeat through the chapters and pay off in SC68 and
  SC74, so the video feels built, not templated.
- **Long scenes:** every scene over 18 seconds (22 of them) has at least
  two visual beats in the screenplay, so the picture changes every 5 to
  10 seconds.
- **Physics check on visuals:** SC52 first had Reggie's head reaching the
  floor "at the same time or sooner" than a dropped stone. Wrong: a
  toppling body starts slowly, so the stone lands first, but the head
  arrives faster. Fixed.
- **Small fact wording:** "a year earlier" became "fourteen months
  earlier" (Jan 1943 vs Mar 1944); "trapped in his turret" became
  "alone in his turret" (the source does not say trapped); "floors are
  more deadly, measured in lives" was not directly sourced, now "the
  falls that kill the most people are the ordinary ones".
- **Render cost:** all scenes are flat 2D. The only new motion system is
  SkyFall, which is the existing background panned vertically. No
  particles beyond the standard background, no blur.

## Open questions for SS

1. Is it okay to name Natasha Richardson (a real, well-known death), or
   would you rather keep that case anonymous ("a 45-year-old on a
   beginners' ski slope")? The script names her because it is the best
   documented "talk and die" case, and it is told factually.
2. The outro points to the black hole video. Keep that link, or point to
   whichever video is published before this one?

## v4 (2026-12-21) - rewrite to the lessons from video 001

What changed and why:
- **Format:** narration now lives in `narration/script.md` (one paragraph
  per scene, `[scene Sxx]`, `## N. Title` chapters in Title Case). The
  older `script.md` (draft 3) and `screenplay-v3.md` are kept for history.
- **Length:** at 001 pacing (Edge TTS Brian, rate -15%, pauses 0.75 /
  2.2 / 4.5) 001 ran 0.42 s per word. Draft 3 (2,916 words, 77 scenes)
  would run about 21 minutes. Cut to about 2,520 words and 69 scenes,
  about 18 minutes.
- **Acted out:** the narration now names who plays whom ("Bo is playing
  him"), and every idea has an action in the screenplay on its word.
- **Real people:** played by cast with name tags (001 rule). Natasha
  Richardson is now played by Kiki, gently: she sits down in the snow,
  laughs and walks off; nothing about the injury is shown on her.
- **Estimates:** marked "(estimate)" in the script, so the badge appears.
- **Shared outro:** now points to the Yellowstone video (010).
- **Haldane:** dropped the initials "J B S" (they would read badly in
  subtitles and as speech).
- **Facts re-checked 2026-12-21:** WHO 842,000 (2023) and CDC 41,400
  (2023) unchanged. No other fast-changing facts in this video.
- **Source ids** renamed R1-R27 so they never clash with scene ids S01-S69.

Self-review of v4 (3 passes): facts against sources.md (no new claims
added; every number already sourced), length and pacing, then
picture-first check of each screenplay row (each scene has an action on
a word, a motivated entrance, and a morph or carry-over transition).

## Editorial decisions made without the user (2026-12-21)

The user asked threads to decide on their own while they are away and to
list each choice. Disclaimer: these were Claude's choices; change any of
them on return.

1. **Natasha Richardson is named and played by Kiki** (name tag, 2009).
   Why: it is the best documented "talk and die" case, the facts are
   from the medical examiner via ABC News and Scientific American, and
   the 001 rule says real people are played by cast. It is told
   respectfully: no fall impact, no injury shown on her, calm music, no
   sound effects. Alternative if the user prefers: anonymise to "a
   45-year-old on a beginners' ski slope".
2. **Outro points to video 010 (Yellowstone)**, the next video in the
   backlog order.
3. **Title pick:** "Why You Could Survive the Worst Fall, but Die From a
   Tiny One" (matches the approved topic list; honest to the content).
