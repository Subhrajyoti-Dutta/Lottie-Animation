# Review notes: Video 010

Three passes on the script, two on the screenplay, before the user sees it.

## Script

### Pass 1: facts
- Every number checked against its source page (see `sources.md`).
- Removed a "bury Manhattan 10 km deep" comparison: could not confirm Manhattan's area from an official page. Replaced with Connecticut at about 70 m deep, worked from Census and USGS figures.
- "Yellowstone has done it twice, and nearly a third time" was wrong (the middle eruption was only 280 km³). Now "crossed that line twice".
- Pyroclastic flows: "faster than any car" was not supported. Now "usually faster than 80 km/h, hundreds of degrees hot" (USGS).
- "1.5 °C is two to three times Tambora's chill" tightened to "about three times" (1.5 / 0.5).
- Uplift "several centimetres a year" understated the USGS figure. Now 7 to 12 cm (3 to 5 inches).
- "Ash clogs engines and filters" had no checked source. Replaced with what USGS says: hard rock and glass, conducts electricity when wet, can cut power and make roads impassable.
- "Great Plains is some of the most important farmland in the world" softened to "America's".
- Tambora "biggest eruption in recorded history" now cited (Live Science).

### Pass 2: honesty and tone
- Checked that nothing implies an eruption is coming. The opening rumours are clearly framed as rumours, then debunked.
- No invented death toll. The flows section says anyone left in the zone would not survive, and stresses warning time.
- Climate: the 2024 result is called "the latest estimate, not the final word", and the USGS line that consequences cannot be predicted is kept.
- Chapter headings "Day zero", "Week one", "Week two", "Year one" were removed. They implied a fixed timeline the science does not support (eruptions may run over years to decades).
- The 1959 campground deaths are stated plainly and shown without characters getting hurt.

### Pass 3: interest and pacing
- Cold open opens on a concrete image (a sponge of hot rock 4 km down), a big physical comparison, and two clear questions.
- Two planted callbacks hold attention: Toba ("remember Toba... it brings good news") and the boardwalk payoff at the end.
- The phone-ringing analogy rewritten so it makes sense with three events and two gaps.
- Each section ends on a turn or a question that leads into the next.
- Length checked at 2,830 words: about 18 minutes at a normal pace, inside 15 to 20.

## Screenplay

### Pass 1: style rules
- Every expression used is in the locked set. Replaced "relieved" (not in the set) with worried turning to happy.
- Removed a fingernail shot on a character's hand: the cast wear gloves.
- No outlines, blur or 3D. Ash is Paper particles, heat is Tangerine and Lemon.
- Only the six locked characters appear; new things are props, maps and diagrams.

### Pass 2: clarity and sync
- Every on-screen number matches the script and has a source caption.
- Scene times line up with the section word counts at 155 words a minute.
- Each section gives one character a clear job (Ollie asks, Stella explains, Bo spreads rumours, Reggie is the ranger, Kiki is the tourist, Tess is the farmer) so viewers can follow who is speaking for what.
- Hard scenes (flows, 1959 slide) stay abstract and respectful.

## Open questions for the user (after video 001 review)
- Should characters speak lines aloud (voiced dialogue) or stay silent while the narrator talks? The screenplay assumes silent acting plus narrator.
- Do you want on-screen source captions on every number, or only in the description?

---

# Version 4 (2026-12-21): lessons from video 001

The voiced script is now `narration/script.md` (63 scenes, 12 chapters,
about 2,420 spoken words, about 17.5 to 18.5 minutes at the 001 pacing:
rate -15%, pauses 0.75 / 2.2 / 4.5 s). `script.md` is kept as draft 3.

## Pass 1: lessons applied
- One paragraph per scene, `[scene Sxx]` labels, Title Case chapters, shared outro (teases video 011, the year 536).
- Hook rebuilt as a picture first: Kiki on the boardwalk, then the camera sinks to the magma.
- Real people are now played by cast with name tags: Brandon Schmandt (Reggie), Larry Mastin (Ollie), Zachary McGraw (Tess), Brian Wilcox (Bo).
- Myths get MYTH then FACT stamps; our own calculations and model results carry "(estimate)" and the on-screen badge (Connecticut 70 m, about 1,900x, about 9,000 km, Toba 8 degrees, 1.5 degrees, "about 3x").
- Every scene in the screenplay is acted out, with a motivated entrance for every cast member (walks in from a side, peeks from behind a cube, rides in a car or beside the truck).
- Trimmed about 400 words (from 2,830) so the slower 001 pacing stays under 20 minutes.

## Pass 2: fresh facts (web-checked 2026-12-21)
- Visits updated to 2025: 4,762,988 (NPS, March 2026). Was 4.74 million (2024).
- Added: Biscuit Basin exploded again on June 13 and September 27, 2026 (USGS). Alert level NORMAL / GREEN (USGS monthly update, October 2026).
- Fixed a source error: the 2025 Nature magma-cap paper is Duan, Song, Schmandt et al., not "Bennington et al.". The script no longer says Schmandt "led" the team; it calls him "one of the scientists", which the Rice release supports.
- No other claims added without a source.

## Pass 3: voice and visuals
- "St. Helens" respelled "Saint Helens" for the voice only (could be read "street").
- Respellings (lowercase, hyphens) for Schmandt, Mastin, Zachary, Toba, Tambora, Pinatubo, Des Moines, caldera, pyroclastic, hydrothermal. To be confirmed with `--test-words --whisper`.
- Removed the "sleeping animal with closed eyes" thumbnail idea: props never get faces. The magma is a breathing blob only.
- The 1959 deaths scene has no characters and no sound effect.
- One real image planned: NPS photo of the Biscuit Basin boardwalk after the 2024 explosion (USGS media page, "Public Domain"). Needs the orchestrator to download it into shared/images.

## Words for the user to listen to (after narrate-draft)
Schmandt, Mastin, Toba, Tambora, Pinatubo, Des Moines, caldera, pyroclastic, "Saint Helens".

## Decisions made without the user (2026-12-21, user away; they asked us to decide)
- Title: "What If Yellowstone Erupted Tomorrow? (The Honest Answer)".
- Characters act silently; only the narrator speaks.
- Source captions appear on screen for every sourced number, and in the description.
- Real scientists are played by cast with name tags (001 rule).
- S56 uses the public-domain NPS Biscuit Basin photo (added; cropped to the debris, no people).
- Thumbnail for launch: "YOUR CITY?" on the ash bull's-eye (thumbs.json entry 1); entries 2 and 3 are spares.
- Music beds per chapter (index.ts): mystery for the hook and the deep-science chapters, tension for the
  eruption and ash chapters, wonder for the myths and the "what's coming" chapters, outro last.
- No death toll for a super eruption is given anywhere (no reliable source); the S52 summary uses
  "catastrophic / years / hard years" instead.
- The S30 uplift is shown with a GPS station riding the ground, not a cast member, because GPS is how
  the uplift is measured.
- Chapter times in UPLOAD.md come from the draft narration and must be replaced with the final report's.
