# 003: Review log

Three review passes on `script.md` and `screenplay.md` before handing over.

## Pass 1: facts

Checked every number against its source or recalculated it (`sources.md`).

| Found | Fix |
|---|---|
| "Light from it left before the steam engine": wrong if the star is 200 light-years away (NASA's figure) | Replaced with "its light takes centuries to reach us" |
| Gliese 710 "16,000 AU" came from an older ESA (Gaia DR1) estimate | Now "less than 17,000 times the Earth to Sun distance", backed by Gaia DR2 (S19) |
| "Over a million Earths fit in the Sun" was vague | NASA's figure: 1.3 million (S11) |
| Roche limit "two to three Moon distances" was off | Calculated range is 1.6 to 3.1, now "one and a half to three" (C9) |
| Lensing "visible in binoculars three weeks out" was wrong: the effect is about 22 arcsec, below what the eye can resolve | Binoculars show nothing; only big telescopes catch it (C5) |
| "A small dark disc in a telescope" was wrong: the star is about 0.4 arcsec and dark | Now: stars smear into arcs around an empty point |
| Moon lost "a little over a day out" ignored that orbits become unstable well before the Hill radius | Now "one to two days out" (C8) |
| Break-up "half an hour" ignored the rigid case | Now "a quarter of an hour to half an hour" (C10) |
| Energy "10^40 J" and "at least 10^17 × dinosaur": real value 8.9 × 10^40 J gives 0.9 to 9 × 10^17 | "almost 10^41 J" and "roughly a hundred million billion times, possibly ten times more" |
| "Released over a few minutes" overstated the model | "nearly all of it in less than an hour, in our simple model" |
| "NASA once worked out" (credit cards) overstated the source | Named as NASA's Astronomy Picture of the Day (S6) |
| "Brighter than the full Moon" without saying in what light | "measured in gamma rays" |
| "Billions of years before Earth existed" (gold) not sourced | "long before Earth existed" |
| Gold claim strength | Kept "might" and "quite possible", and the script says the share is still debated (S18) |

## Pass 2: story and retention

| Found | Fix |
|---|---|
| Countdown times were ambiguous (until what?) | Defined "zero hour" = Earth crossing the Roche limit; all times count to it; on-screen countdown chip added |
| Hook said "it would never hit us", but debris does fall onto it | "Earth would never crash into it in one piece" (still a strong twist, and honest) |
| Section 3 (odds) is the slowest part | Kept short (2.5 min) and ends on "unlikely is not impossible" to re-open the loop |
| The odds line sounded like a measured fact | Now flagged in narration as "our judgement, not a measured number" |
| Coastal tides "higher than any in history" was speculation dressed as fact | "likely several times higher than normal" |
| Near-miss "we'd die" was too certain | "A big enough change would make Earth too hot or too cold... probably not the new orbit" |
| "Most dangerous things in the galaxy" overclaimed | "some of the most dangerous objects" |
| Screenplay: some scenes ran 33 to 45 seconds on one idea | Added mid-scene beats to S13 and S32 |
| Cast could look hurt during the break-up | Cast moves to a "studio box" from S31; no character is ever shown being harmed |

## Pass 3: language and length

| Found | Fix |
|---|---|
| "Taffy" is not known to many B2 viewers worldwide | "chewing gum being pulled apart" |
| "Atoms squeezed out of existence" was inaccurate | "its atoms break down" |
| "Densest stuff you could ever touch" (black holes aside, unclear) | "some of the densest stuff in the universe" |
| "Magnetic field that bends atoms" not sourced | "far stronger than anything we can make on Earth" (S6) |
| Repeated "most of it" in two sentences | Reworded |
| Length check | 2,832 narration words = 17.2 min at 165 wpm, 18.9 min at 150 wpm. Inside the 15 to 20 minute target with room for pauses |

## Open points for the user

1. **Voice pace:** if the ElevenLabs voice runs faster than 165 wpm, the video
   drops under 17 minutes. Still inside target, but worth checking on the
   black hole video first.
2. **Props:** the screenplay uses flat props (Earth, Sun, neutron star,
   telescope, car). The cast rule says only our characters may appear; I read
   that as "no other characters", with faceless props allowed. Please confirm
   on the black hole video.
3. **Earth as a character?** Option: Ollie (the blue circle) could play Earth.
   I chose not to, so the cast is never shown being destroyed.

## Round 4 (2026-12-21): lessons from video 001

| Lesson | Change |
|---|---|
| One idea at a time, picture first | Split 44 long scenes into 70 short ones; each scene's key action lands on a named word (see screenplay v4) |
| Real people played by cast with name tags | Added Jocelyn Bell's 1967 pulsar discovery, played by Kiki with a name tag (source S22) |
| Myths named | "Earth hits it like an asteroid" is now called out as a myth in S52 |
| Estimates labelled | Every [C#] number has "(estimate)" in the script and an estimate badge on screen |
| Title Case chapters, shared ending | 11 chapters with Title Case titles; the ending invites viewers to the other videos and names none |
| Length at 001 pacing | 2,572 words took 18.2 min in 001. Trimmed 003 to about 2,430 words, about 17.5 min |
| Pronunciation | Added `narration/pronunciation.toml` (RX J1856.5-3754, SGR 1806-20, Gliese, Roche, magnetar, LGM, joules, NICER) |
| Cast safety | Cast moves into a "studio" panel from S48, never shown hurt |
| Entrances | Every entrance in the screenplay is a walk-in, peek or float with a reason |

## Decisions made without the user (2026-12-21, user away)

Disclaimer: the user asked for every editorial choice to be made without
waiting for them. These were my calls, and each one can be changed later.

1. **Title:** "What If a Neutron Star Hit Earth?" (best for search; the video
   answers it honestly). Alternatives stay in README.md.
2. **Props:** flat props with no faces (Earth, Sun, Moon, neutron star,
   telescope, car and so on) are allowed. Only the six cast members have faces.
3. **Earth is a prop, not Ollie:** no cast member plays Earth, so no
   character is ever shown being torn apart.
4. **Real person:** Jocelyn Bell (1967 pulsar discovery) is played by Kiki
   with a name tag, following the 001 rule.
5. **Ending:** invites viewers to the other videos; no next video is named.
6. **Music beds:** tension for the hook, wonder for chapters 2, 3 and 10,
   mystery for 4, 6 and 9, tension for 5, 7 and 8, ending music at the end.
7. **Thumbnail pick:** "Earth Gets Pulled Apart" (S52). Two others in
   `thumbs.json`.
8. **"Hit" in the title:** kept, even though the video says it never really
   hits; the video answers the question people search for.
9. **YouTube chapter for the hook** is called "Five days from now" instead of
   "Hook".

## Words to listen to in the release narration

Respelled in `narration/pronunciation.toml` and checked in the cloud with
`narrate --dry-run`, but nobody has listened to them yet: "RX J1856.5-3754"
(S25), "SGR 1806-20" (S61), "Gliese" (S27), "Roche" (S49), "magnetar" (S19,
S61), "LGM" (S11), "NICER" (S13), "joules" (S55, S56), "Jocelyn Bell" (S10).
