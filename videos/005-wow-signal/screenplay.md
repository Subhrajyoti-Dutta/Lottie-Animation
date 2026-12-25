# Screenplay: The Wow! signal (draft 4)

> Old text. Since 25 December 2026 the script is simpler (10 chapters) and all pictures are redrawn: see `make_scenes.py`.

Matches `narration/script.md` scene ids S01 to S60 (draft 4, 2026-12-21).
Rewritten with `docs/production/LESSONS-FROM-001.md`: every idea acted out on
the word, motivated cast entrances, shape-morph transitions, living
backgrounds, no faces on props. Exact timing comes from `narration/timing.json`
and `cue()` in `make_scenes.py`.

> Built version (2026-12-21): `make_scenes.py` is the source of truth for what is
> on screen. Where it differs from this screenplay, the build wins. Main changes:
> all visuals are drawn (no photos), S08 to S10 and S58 were re-laid out after QA,
> exits are walks off stage, and Stella's headband is a drawn costume.

## Casting

| Role | Played by | Look | Entrance style |
|---|---|---|---|
| Jerry Ehman (finds the signal) | Ollie | No hat, red pen prop, name tag "Jerry Ehman" | Already at his desk in S01 (no entrance needed); later walks in from the left |
| "The Believer" (running gag) | Stella | Beanie; swaps to a toy antenna headband when she thinks "aliens" | Hops in from the right edge |
| "The Skeptic" (running gag) | Tess | Pointy hat, tiny clipboard | Walks in from the left, clipboard first |
| Curious guide | Kiki | Bow | Walks or rides in on the prop the scene is about |
| Robert Gray | Reggie | Striped bobble hat, small backpack, fishing rod in S34 | Walks in from the right carrying his dish |
| Abel Méndez | Bo | Tilted beanie, laptop | Peeks out from behind the Arecibo data box |
| Cocconi, Morrison, Frank Drake, Simon Ellingsen, Alberto Caballero, David Kipping, Antonio Paris, Michael Garrett, Yvette Cendes | Small cast variations (60% size, random palette, no hats) with name tags | Cameos | Walk in from the nearest edge, or are already in place when the scene morphs in |

Rules kept from 001: props never get faces; only cast members move with
faces. From chapter 2 on, cast members are `nokey` (never the morph anchor).
Real people always have a name tag; no portraits.

## Recurring visual language

- The Wow! signal is always **Lemon**. Background noise is Paper at 25%.
  Hydrogen and the hydrogen line are **Aqua Mint**. The red pen circle is
  **Flamingo**. Magnetar flash: Grape core with a Paper ring.
- The printout strip is the video's main carry-over shape: it morphs into the
  volume chart (ch 3), the radio dial (ch 4), the beam windows (ch 5), the
  suspect board (ch 7) and the archive river (ch 10).
- "72" chip: once introduced in S09 it lives in the top-right corner until S16.
- Estimate badge on S07 (tennis courts) and S36 (62 days).

## Real images (only if the licence checks out; otherwise draw)

Request via the orchestrator; add to `CREDITS.md`.
- Big Ear aerial photo (bigear.org / NAAPO): licence unclear, **draw it** unless a free licence is found.
- Wow! printout scan: licence unclear (Ohio History Connection holds the original), **draw it**.
- Very Large Array photo: NRAO/AUI/NSF images are CC BY 3.0. Candidate for S32.
- Arecibo Observatory photo: candidates on Wikimedia Commons with CC BY or public domain (NSF/NAIC). Candidate for S44.
- Green Bank Telescope photo (NRAO, CC BY 3.0). Candidate for S35.

## New props for `props.tsx` (prefix `x005_`)

Check the shared catalogue first; build only what is missing.
`x005_printout` (dot-matrix strip, scrolls, column highlight), `x005_bigear`
(flat reflector + curved wall + receiver, drawn side-on), `x005_beam` (window
that the sky drifts through, 1 or 2 horns), `x005_meter` (volume bar +
sparkline), `x005_dial` (frequency dial with glowing 1420 band and a fence),
`x005_tower` (city with one tall tower), `x005_suspect` (suspect card with
stamp), `x005_cloud` (cold hydrogen cloud of dots that can sync), `x005_magnetar`
(dense sphere with field lines and burst), `x005_lighthouse`, `x005_databox`
(old box with tape reels and printouts), `x005_headband` (toy antenna headband
on Stella).

---

## 1. Hook

**S01** Night, desk lamp glow on the navy world. Ollie (Ehman) is already at a desk, scrolling the `x005_printout` with both gloves; ones, twos and blanks roll by, his eyes follow. On "Then he stops" the paper stops, he leans in.
**S02** On "letters", one column lights Lemon: 6 E Q U J 5. Ollie picks up the red pen, the Flamingo circle draws itself, "Wow!" writes in the margin on the word. Ollie turns to camera, **amazed**.
**S03** The printout slides left and becomes a meter: noise line, then a Lemon spike to "30x" on "thirty times". A "72 s" counter runs on "seventy-two seconds", then the spike drains away on "gone". Text: "Never heard again".
**S04** Stella hops in from the right, puts on the antenna headband on "Aliens" (**excited**, small jump). Tess walks in from the left, clipboard first (**thinking**), on "isn't so sure". They look at each other; Kiki is not here yet.
**S05** A generic journal card (our design, "The Astrophysical Journal, Dec 2026", no logo) slides in between them. Three icons arrive one by one on "dead star", "cold gas", "box of old data". On the question, the Wow! circle glows; title card morphs from the circle.

## 2. The Ear in the Field

**S06** Chapter card. Morph: the circle flattens into a field horizon. Big Ear (`x005_bigear`) builds from left to right as a drawn landscape; name tag "Big Ear, Ohio State University" and "Delaware, Ohio".
**S07** Kiki walks in from the left onto the flat reflector and keeps walking (it is long). On "radio waves bounced", a Lemon wave line bounces reflector, curved wall, receiver, on the words. On "two thousand two hundred", a Counter; tennis courts outline one by one beside it (8 plus a sliver), estimate badge.
**S08** Kiki sits on the edge of the reflector like a train seat; the star field drifts past behind a fixed window. Small Earth inset turns slowly. On "waited", Big Ear's beam window stays still while stars roll through.
**S09** One star crosses the window; a stopwatch counts 0 to 72 on "seventy-two seconds". The "72" chip flies to the top-right corner on "Remember that number".
**S10** Timeline chip "1973". Nights pass (moon arcs over Big Ear); the printout grows longer, all ones and blanks. Ollie walks in from the left with a mug, yawns, **neutral**; on "Nothing. Just noise." he shrugs.

## 3. Six Letters on a Printout

**S11** Chapter card. Night, Big Ear alone, clock "11:16 pm" on a small control-room window. The printer chatters; no one is there. Paper curls out.
**S12** Morph: the paper becomes the desk printout from S01. Ollie at the desk again, name tag "Jerry Ehman" appears on "Ollie is playing him". On "Until he found this" the column lights; the six characters land one per spoken letter.
**S13** Stella peeks in from the right holding "6EQUJ5" like a coded message (headband on). On "myth", a "MYTH" badge. On "volume meter", the letters slide into a vertical ruler.
**S14** The ruler builds on the words: blank = 0, 1 to 9, then A = 10, B = 11, "and so on" fills the rest quickly. Tess hands Stella the ruler, small smile.
**S15** The ruler tips over into a `LineChart`: points 6, 14, 26, 30, 19, 5 land on each spoken value, Lemon line, letter above each dot. Ollie traces it with his glove.
**S16** The beam-crossing curve from S09 slides in and overlays the Wow! curve: they match on "Exactly". A small plane icon crosses too fast and greys out; a ground tower icon stays put and greys out.
**S17** The 72 chip pulses once. Kiki peeks in from the bottom-left corner, **excited**; a "1" badge (first clue) and an empty "2" badge.

## 4. The Magic Number

**S18** Chapter card. Timeline slides back to 1959. Two small cast variants with name tags "Giuseppe Cocconi" and "Philip Morrison" walk in from the left; a generic "Nature, 1959" page floats between them. A "?" over their heads.
**S19** The `x005_dial` stretches off-screen both ways with thousands of ticks. Morph: the dial becomes a top-down city grid (`x005_tower`, made-up city). Kiki is in the middle, turning, **worried**.
**S20** A hydrogen atom (two Aqua Mint dots) drifts in; the small dot flips on "drops", a ripple goes out labelled "1420 MHz" on the number. Short label "Hydrogen: most common element".
**S21** In the city, one tower rises on "tallest tower", labelled "1420 MHz". Kiki and a friend shape walk to it from opposite sides and wave.
**S22** Timeline 1960. Small cast variant "Frank Drake" at a small drawn dish aimed at two labelled stars. A Lemon blip, he jumps (**excited**); camera eases out: a plane flies past; he slumps (**sad**). Text "Lesson 1: it's usually us".
**S23** Back to 1977: the Wow! Lemon marker lands next to the Aqua Mint 1420 tower on the dial. A "PROTECTED" fence draws around the band on "protected".
**S24** Fifty slim channel bars; only one lights Lemon on "just one of them". `Comparison`: left, a crowd of small shapes shouting (wide smear across many bars); right, Ollie whistling one note (single bar).
**S25** Checklist card; five ticks land on Strong, Narrow, Hydrogen line, Protected band, Moving with the stars. Stella celebrates (jump, headband bounce). Tess raises one finger on "one finger up". Music stops on "problem".

## 5. The Signal That Switched Off

**S26** Chapter card. Morph: the checklist card becomes two side-by-side beam windows ("Horn 1", "Horn 2") over the drifting star field.
**S27** A Lemon source drifts into Horn 1 (meter rises), then into Horn 2 on "never showed up": nothing. A soft empty beat in the sound. Kiki watches both, **confused**.
**S28** A "?" hops between the two windows ("which horn?"). Morph into a simple star chart: Sagittarius lines draw, then two small side-by-side boxes south of "Chi Sagittarii". Ollie walks in from the left with a magnifying glass.
**S29** Tess presses a big "TEST AGAIN" button; nothing happens (**sad**). The star field slowly pans: "So people went looking".

## 6. The Hunt

**S30** Chapter card. Big Ear at night; a tally counter climbs to 50 on the quote, then to "about 100". QuoteCard (Ehman, 1994).
**S31** Reggie walks in from the right with a backpack and a small dish under one arm; name tag "Robert Gray". He sets the dish down.
**S32** Three vignettes, each ending with a soft "nothing" stamp: backyard dish with a "swap meet" tag; a bigger dish tagged "Harvard project, Massachusetts"; a drawn VLA (or licensed NRAO photo) with a few grey blobs labelled "natural".
**S33** World map: a dotted line from North America to Tasmania. Reggie and a small variant "Simon Ellingsen" sit under a long night; a clock runs to 14 h. A faint Lemon flicker labelled "not quite identical", then gone.
**S34** Reggie with a fishing rod in space; the line tugs once on "tug", then goes slack on "never came back". QuoteCard.
**S35** Star chart zooms into the Wow! boxes; one star gets a ring and the label "Sun-like star, about 1,800 light-years". Small variant "Alberto Caballero" points. Two telescope icons (or licensed Green Bank photo) aim at it; result card "No signs of technology".
**S36** A lighthouse in space swings at random. Reggie and small variant "David Kipping" at a chalkboard; a calendar fills "62 more days" with an estimate badge.
**S37** Quiet. Reggie walks off to the right, slowly. His hat stays on the small dish. Music drops to one soft note; hold.

## 7. The Suspects

**S38** Chapter card. Tess walks in with her clipboard; a `x005_suspect` board slides up behind her. Four cards (Planet, Asteroid, Plane, Satellite or spacecraft) flip on their words and get "UNLIKELY" stamps.
**S39** Card 5 "Us": Earth sends a wave that bounces off tumbling space junk back to Big Ear. Stamp "STILL POSSIBLE" (Aqua Mint). Tess nods.
**S40** Card 6 "Comets": two fuzzy comets drift through the horn windows; a made-up headline card "MYSTERY SOLVED?" with a "MYTH" badge. Small variant "Antonio Paris". Three reasons as icons on the words (clock, dim bulb, cloud that can't vanish). Stamp "REJECTED". Ollie shakes his head.
**S41** Card 7 "Aliens": Stella's headband on a "?" card. Stamp "NOT RULED OUT" (Lemon). QuoteCard ("half-vast data").
**S42** The board slides away; a dusty box labelled "OHIO DATA / ARECIBO 2020" slides in from the right and stops center, lid closed.

## 8. The Twist

**S43** Chapter card. The lid lifts a little; Bo peeks out from behind the box, then steps around it with his laptop; name tag "Abel Méndez".
**S44** Map ease to Puerto Rico; drawn Arecibo dish in the hills (or licensed photo). Timeline chip "Dec 2020": platform drops (gentle 2D fall, dust puff, no pop). Rewind wipe to "Feb to May 2020": the dish scanning.
**S45** Bo opens the box; small Lemon sparks drift out like fireflies, each a hundred times fainter than a big Lemon star beside them. Each spark traces back to a small Aqua Mint cloud.
**S46** One cloud grows to center. A "x100?" brightness slider rises; Kiki peeks in from the left, **amazed**.
**S47** A magnetar (`x005_magnetar`) drifts in from the far side; field lines loop. Counter "over 1,000,000,000,000x Earth's magnet". A burst flash on "erupt"; card "1979: the Sun's energy for 1,000 years".
**S48** The cloud as many Aqua Mint dots, each blinking at random (humming). The Grape flash sweeps across on "hits the cloud"; all dots sync and blink together; one Lemon pulse leaves toward Earth on "one short, powerful burst". Small cast variants as a choir open their mouths together on "same note". Label "Superradiance (proposed)".
**S49** The S25 checklist returns; four ticks re-land for the cloud idea. Journal card "The Astrophysical Journal, 14 Dec 2026".
**S50** Old tape reel and printout slide into Bo's laptop. The S15 chart redraws taller: old peak vs new peak "more than 4x". Dial marker shifts slightly right; sky boxes shift slightly.
**S51** A dotted "old search" beam misses the new box by a little. A "preprint" badge on the second paper card.
**S52** A filing drawer labelled "1980" slides open; a small Aqua Mint cloud floats out. Ollie peeks over Bo's shoulder (**amazed**), a passing-the-torch look, not a claim that they met.

## 9. Case Closed?

**S53** Chapter card. A "CASE CLOSED" stamp swings down; Tess catches it mid-air. Two cards arrive on the words: "Never confirmed in space", "No flare recorded".
**S54** Two QuoteCards, each held up by a small cast variant with a name tag: "Michael Garrett", "Yvette Cendes". Kiki reads them, **thinking**.
**S55** Three doors ("Interference", "Other natural signal", "Alien transmitter") all left ajar with light spilling out. QuoteCard "No, I don't think so." Bo shrugs gently.

## 10. So, Was It Aliens?

**S56** Chapter card. A wide bar fills "Probably not" with a thin sliver "Not definitely not" (no numbers). Stella takes off her headband and holds it, **sad**; Tess pats her shoulder.
**S57** A future-checklist card gains a line "Check for cold hydrogen clouds" with a tick. Stella puts the headband back on, **excited**, a small "checker" sticker on it.
**S58** Big Ear's field fades into grass with a golf flag; the Arecibo dish fades out; Reggie's hat on the little dish (callback). The printout stretches into a long glowing river of marks, "tens of thousands of signals"; far down the river, a faint Flamingo circle with "?". Kiki walks toward it.

## 11. Ending

**S59** Stella adjusts her headband (**happy**). Tess rolls her eyes, smiling.
**S60** Shared ending: two video slots on the right, subscribe on the left, Tess and Stella wave.
