# Screenplay - 002 Apophis

Scene by scene plan for `script.md`, draft 3 (after three review passes, see
`review-notes.md`). Times assume narration at 155 words per minute. Later this
becomes `scenes.json`; components are the ones planned in the brief (section 6).

## Cast roles in this video

Characters are generic actors (character sheet rule). Roles here:

| Character | Role in this video | Why |
|---|---|---|
| **Ollie** (blue circle) | Our guide and stand-in for the viewer: curious, calm | Round and neutral, easy to follow for 19 minutes |
| **Reggie** (teal tall rectangle) | The orbit calculator: clipboard, telescope, graphs | Tall shape reads as "serious tool" next to charts |
| **Kiki** (yellow kite, girl) | The worrier: reacts to the odds | Bright yellow pops on the danger visuals |
| **Bo** (purple square) | The sceptic who asks the blunt questions | Square, stubborn silhouette |
| **Stella** (pink star, girl) | The sky-watcher: excited about the flyby | A star looking at the stars |
| **Tess** (orange triangle, girl) | The mission engineer for Ramses and OSIRIS-APEX | Pointed hat reads like a rocket nose |

Real people (Tholen, Binzel, Wiegert, Larsen, Descour) are never drawn. They
appear only as name cards (Inter 500, Paper on Navy) beside an object icon,
following the brief rule "never draw realistic humans" and avoiding putting
words in a real person's mouth.

## New assets this video needs (all flat 2D, built once, reusable)

| Asset | Look | Reuse later |
|---|---|---|
| `Apophis` rock prop | Lumpy, elongated rock. Body = Paper mixed 55% toward Deep (warm grey), inner shade bottom-left, 6 to 8 crater dots, no face | Any asteroid video |
| `Earth` | Cobalt circle, Aqua Mint simple continents, thin Paper atmosphere ring, inner shade bottom-left | Many videos |
| `Moon` | Paper circle mixed 20% toward Deep, crater dots | Many videos |
| Satellite icons | Small box + 2 panel rectangles, Lemon panels | Space videos |
| Radar dish, telescope, spacecraft icons | Simple flat shapes, no real logos | Space videos |
| `UncertaintyTube` | Soft translucent Flamingo band (static opacity, no blur) | Any probability topic |

New colour note: the rock grey is **derived** from existing palette values
(Paper + Deep), so no new palette entry. Flag for approval.

No NASA, ESA, JAXA or UN logos anywhere (trademarks). Names are written as text.

---

## Part 1 - Hook

**S01 - "A mountain will fly past Earth" (0:00, 26 s)**
- Component: `HookText` over custom space shot.
- Visual: black-navy space, Earth bottom-centre. A thin Paper ring around Earth labelled "satellites". The Apophis rock slides in from the right, passes *inside* the ring (drawn with a clear gap, "not to scale" note bottom-right in Inter 400, 40% opacity).
- On "Not past the Moon. Past us.": camera pulls back, Moon appears far left with a dotted line, then snaps back to Earth.
- On "with your own eyes": cut to night horizon silhouette; **Stella** (amazed, gaze up) and **Ollie** (happy, point) stand on a hill; a tiny Paper dot moves slowly across the stars.
- Text: "FRIDAY 13 APRIL 2029" (Fredoka 600, Lemon), then "INSIDE OUR SATELLITES".

**S02 - "This rock once scared the experts" (0:26, 49 s)**
- Component: `Counter` + `HookText`.
- Visual: same rock, now in red-tinted calendar frame "DEC 2004". A Counter climbs 0.3% to 1.6% to **2.7%** and flips to "1 in 37". **Kiki** (shocked, shake) beside it.
- On "named after Apep": the rock's outline briefly morphs into a simple Ink serpent silhouette made of flat curves (stylised, not Egyptian art copy), then back to rock.
- On the three questions: three Paper question cards pop up one by one, each with a tiny icon (up arrow, eye, Earth).
- Ends on title card "APOPHIS" with the rock rotating slowly.

## Part 2 - Meet the rock

**S03 - Size and makeup (1:15, 45 s)**
- Component: `ScaleCompare`.
- Visual: the rock stood on end next to an Eiffel-Tower-like lattice silhouette (generic lattice tower shape, labelled "about the Eiffel Tower's height") and **Reggie** tiny at the base for scale (magnified inset showing him waving).
- Labels: "~340 m average", "450 m+ long side".
- On "guess from its brightness": a dim dot with a "?" shows "~400 m (2004 guess)".
- On "stony, nickel and iron": rock cracks open diagrammatically (cut-away slice) with grey stone and small Lemon metal flecks.
- On "asteroid belt": mini solar system map, rock drifting from belt toward Earth's orbit (dotted path).

**S04 - Tumbling (2:00, 31 s)**
- Component: custom loop (rotation + wobble).
- Visual: rock tumbling end over end with a slow wobble; two small clocks: "31 h" and "264 h".
- On "rugby ball": **Bo** (confused) throws an oval ball that wobbles off-screen; quick gag, 2 s.
- On "every seven or eight years": `Timeline` strip with Earth-pass ticks every 7 to 8 years; 2029 tick glows Tangerine.

**S05 - Distance ladder (2:31, 41 s)**
- Component: `ScaleCompare` (vertical, log-style ladder clearly labelled).
- Visual: Earth at bottom. Rungs appear one at a time: ISS icon "400 km", satellite ring "35,800 km", Apophis "~32,000 km" (slots in *below* the satellite rung), Moon "384,000 km" far up (camera tilts up).
- **Ollie** rides an elevator platform up the ladder, looking down, worried at the Apophis rung.
- Text: "12x closer than the Moon". Then "Every few thousand years" stamp.
- Note: show the ladder as "not to scale" or use a broken axis; never imply the satellites are at the same height as the rock.

## Part 3 - The discovery

**S06 - Kitt Peak, June 2004 (3:12, 21 s)**
- Component: `ImageScene`-style flat illustration (our own drawing).
- Visual: desert night, simple observatory dome on a hill, label "Kitt Peak, Arizona, 19 June 2004". Inset: star field with a dot jumping across two frames ("Night 1", "Night 2"), then a "LOST" stamp.
- **Reggie** at a telescope, shrugs on "lose it".

**S07 - Found again (3:32, 17 s)**
- Component: `MapZoom` (world map) from Arizona to Australia.
- Visual: marker "Siding Spring, Australia, Dec 2004". Dot reappears, then a fan of possible orbit lines spreads from it.

## Part 4 - Why the odds went up

**S08 - The uncertainty tube (3:49, 38 s)**
- Component: custom `UncertaintyTube`.
- Visual: wide translucent Flamingo tube sweeping through space. Rock blurred along it (several faint copies). Small hurricane-cone icon flashes on the analogy line.
- Earth placed inside the tube; a pie-style fill shows "share of tube = chance".
- **Ollie** (thinking) points at the tube.

**S09 - Shrinking tube, rising odds (4:27, 27 s)**
- Component: `UncertaintyTube` + small `Counter`.
- Visual: two side-by-side panels (`Comparison`): left, tube shrinks and slides off Earth, counter goes to 0%. Right, tube shrinks *around* Earth, counter rises.
- Text: "Odds up = uncertainty down" (not "asteroid closer").
- **Bo** (confused) then (happy, "aha" pose) on the final line.

**S10 - Torino level 4 (4:55, 37 s)**
- Component: `BarChart` styled as a 0 to 10 scale (white, green, yellow, orange, red zones drawn with palette colours: Paper, Aqua Mint, Lemon, Tangerine, Flamingo).
- Visual: a pointer climbs to 4. Stamp "FIRST EVER LEVEL 4". Date ticker: 24 Dec 1.6% then 27 Dec 2.7%.
- **Kiki** (worried) under the scale, **Reggie** (thinking) with clipboard updating numbers.

**S11 - 97% miss, but... (5:32, 21 s)**
- Component: `PieOrStack` dot grid of 37 dots, one dot Flamingo.
- Visual: 36 Aqua Mint dots, 1 Flamingo dot pulsing. Then a simple plane icon over the grid with "1 in 37?" and **Kiki** shaking her head.

## Part 5 - The old photo

**S12 - Spacewatch precovery (5:53, 47 s)**
- Component: custom "archive" scene.
- Visual: a stack of old photo plates labelled "15 March 2004". **Reggie** flips through them, stops; magnifier zooms on a faint dot. Name card: "Jeff Larsen and Anne Descour, Spacewatch" (text only).
- `Timeline`: data span grows from Jun to Dec, then extends back to Mar ("+3 months").
- Tube shrinks one last time and Earth slides out. Stamps: "2029 EARTH IMPACT: RULED OUT", "MOON: RULED OUT".
- **Kiki** (sad to happy transition) exhales; on "The collision was gone", all three cheer briefly (`celebrate`).

## Part 6 - The keyhole problem

**S13 - Gravity bends paths (6:40, 17 s)**
- Component: custom orbit diagram.
- Visual: rock path near Earth bends visibly (exaggerated, labelled "exaggerated"). Future orbit ellipse shifts.

**S14 - Keyholes (6:58, 51 s)**
- Component: custom; golf mini-scene.
- Visual: a small glowing "keyhole" window near Earth in the 2029 plane; one path through it loops back to Earth "2036".
- Golf analogy: **Bo** putts on a flat green with one sloped patch; ball misses hole, rolls over patch, curls back toward the hole (no ball actually dropping in, to keep it an analogy).
- Size compare: keyhole "< 1 km" next to a cluster of tiny houses ("small village"), rock "~340 m" for scale, speed label "~7 km/s".

**S15 - 2036 fades, 2068 stays (7:49, 24 s)**
- Component: `Timeline` 2006 to 2020.
- Visual: 2036 card fades: "Aug 2006: level 0", "Jan 2013 radar: 7 in a billion" (radar dish icon). 2068 card stays lit, "1 in 150,000", flickering stubbornly.
- **Ollie** (confused) taps the 2068 card; it refuses to fall.

## Part 7 - Sunlight pushes asteroids

**S16 - Yarkovsky effect (8:13, 32 s)**
- Component: custom physics diagram.
- Visual: Sun on the right (light from top-right matches style guide). Rock rotates; the lit side warms (Tangerine tint), turns away, and emits wavy infrared lines (Flamingo, dashed). A small arrow shows the push opposite to the emitted heat.
- Text: "YARKOVSKY EFFECT" with a phonetic subtitle "yar-KOV-skee".
- **Stella** (amazed) holds up a flashlight toward a tiny rock as a toy demo.

**S17 - 170 m per year (8:45, 38 s)**
- Component: `Counter` + `LineChart`.
- Visual: name card "Dave Tholen and team, University of Hawai'i (Subaru telescope)". Counter: "170 m per year". Line chart: drift growing year by year toward the keyhole width line "< 1 km".
- Newspaper-style card (our own design, no real masthead): "2068 STILL IN PLAY" dated Oct 2020.
- **Bo** (worried) reads it.

## Part 8 - All clear

**S18 - Radar, March 2021 (9:23, 32 s)**
- Component: custom; `MapZoom` of the USA for two dish markers.
- Visual: markers "Goldstone, California" and "Green Bank, West Virginia". Dishes send Paper pulse rings to the rock (far away, "17 million km = 44x the Moon") and echoes return.
- Error-bar graphic: fuzzy band "hundreds of km" snaps down to a thin line "a few km".

**S19 - Risk list removal (9:54, 17 s)**
- Component: `HookText`.
- Visual: a list titled "RISK LIST" with Apophis name; a line strikes through it; date "26 March 2021". Text: "No impact for 100+ years".
- **Kiki**, **Bo**, **Ollie** `celebrate`.

## Part 9 - What if it had hit?

**S20 - Thought experiment label (10:12, 21 s)**
- Component: `HookText` with persistent corner tag "THOUGHT EXPERIMENT: THIS WILL NOT HAPPEN" (Lemon on Ink) for the whole Part 9.
- Visual: `Counter` 0 to "~1,200 megatons (estimate)".
- **Ollie** (neutral) beside a "what if?" sign.

**S21 - Energy comparisons (10:32, 34 s)**
- Component: `BarChart` (log scale, labelled) or stacked icons.
- Visual: bars: "Chelyabinsk 2013: ~0.5 Mt", "Largest bomb test 1961: 50 Mt", "Apophis estimate: ~1,200 Mt". Bomb represented only as a neutral labelled bar (no mushroom cloud imagery, keeps it non-graphic and ad-friendly).
- Chelyabinsk beat: flat city skyline (shapes), a streak in the sky, window icons cracking; counters "7,200 buildings", "~1,500 needed medical help". Crowd of mixed small shape characters (crowd generator) looking up, a few ducking. No injuries shown.

**S22 - Regional, not global (11:06, 28 s)**
- Component: `ScaleCompare`.
- Visual: rock (340 m) next to a much bigger circle "dinosaur asteroid ~10 km" (30x). Then a globe with a small shaded region labelled "regional damage (140 m+)", not the whole planet.
- **Reggie** (serious) taps the "140 m" line.

## Part 10 - The night of the flyby

**S23 - Date and brightness (11:34, 21 s)**
- Component: `HookText` + star chart.
- Visual: "FRIDAY 13 APRIL 2029, ~21:46 UT". A simple Big Dipper pattern of 7 Paper stars; Apophis dot matches their brightness.
- **Stella** (excited, jump).

**S24 - How it moves (11:55, 22 s)**
- Component: custom sky animation.
- Visual: night sky; Apophis dot drifts slowly, then speeds up near closest point; a Moon-width ruler shows it crossing more than one Moon width per "1 minute" timer.
- **Stella** and **Ollie** turn their heads to follow it (`look around`).

**S25 - Where to watch (12:17, 20 s)**
- Component: `MapZoom` (world map, flat).
- Visual: three highlight zones appear in order: "Start: Australia, Asia", "Middle: E Africa, S Europe, Asia, Middle East", "Closest: E South America, N Africa, parts of Europe". North America dimmed with "no clear view".
- Note: zones are approximate; add on-screen "approximate, based on published maps" in small text.

**S26 - Satellites are safe (12:36, 12 s)**
- Component: custom orbit diagram, side view.
- Visual: equatorial satellite belt as a flat ring; rock path crosses inside the ring's radius at a steep angle, clearly missing the belt. Green check.
- **Bo** (relieved).

**S27 - Billions of viewers (12:49, 24 s)**
- Component: `Counter` + crowd.
- Visual: name card "Richard Binzel, MIT". Counter "up to 2 billion" near closest approach, then "up to 90% of people at some point" with a dot-grid of 10 dots, 9 lit. Small caption "prediction, weather permitting".
- Crowd of mixed-shape characters on rooftops pointing up.

## Part 11 - What Earth does to Apophis

**S28 - Tidal shake (13:12, 41 s)**
- Component: custom.
- Visual: arrows on the rock: long arrow on near side, short on far side ("stronger pull / weaker pull"), rock stretches slightly (squash and stretch, mild). Mini ocean-tide inset on Earth for the comparison.
- On "quakes and landslides": small pebbles slide on the rock surface, dust puffs (flat circles). Patches of fresher, slightly lighter rock appear.
- Stamp: "Will not break apart".
- **Kiki** (shocked, empathetic) "poor rock" expression.

**S29 - New orbit (13:54, 33 s)**
- Component: custom orbit map.
- Visual: two orbits around the Sun with Earth's orbit for reference: "before: 0.9 yr" (orbit a bit smaller than Earth's), "after: 1.2 yr" (a bit larger). Group labels "Aten" then "Apollo".
- On "never run that experiment in a lab": **Reggie** in a tiny lab coat (prop) looks at a small rock in a beaker, shrugs; cut back to the big flyby.

## Part 12 - Two spacecraft

**S30 - Ramses (14:27, 33 s)**
- Component: `Timeline` + spacecraft icon.
- Visual: timeline "Spring 2028 launch (H3 rocket)" to "Feb 2029 arrive" to "13 Apr 2029 flyby". A boxy spacecraft icon with two tiny CubeSat cubes flies alongside the rock.
- **Tess** (excited) at a console; on "schedule is tight" she shows (worried) with a calendar ticking.

**S31 - OSIRIS-APEX (14:59, 39 s)**
- Component: custom.
- Visual: a second spacecraft icon (different shape) with a label "OSIRIS-REx" that peels off to "OSIRIS-APEX". Quick flashback: capsule icon dropping to Earth "Bennu sample, 2023". Then a slingshot path past Earth "Sept 2025, ~3,400 km".
- Arrival: spacecraft hovers above rock surface, "~5 m" gap label, thrusters puff and blow away dust and pebbles. Caption "18 months of study".
- **Tess** (happy, point).

**S32 - UN year (15:38, 6 s)**
- Component: `HookText`.
- Visual: banner "2029: International Year of Asteroid Awareness and Planetary Defence" (text only, no UN emblem).

## Part 13 - Could anything go wrong?

**S33 - Small asteroid nudge (15:44, 36 s)**
- Component: `Comparison` + dot grids.
- Visual: a pebble-sized asteroid heading for Apophis. Name card "Paul Wiegert et al., 2024". Two odds cards: "push toward a keyhole: < 1 in 1,000,000", "change the 2029 miss: < 1 in 1,000,000,000". Then a telescope icon labelled "one check in 2027".
- **Bo** (sceptical) asks; **Reggie** (calm) answers with the cards.

## Part 14 - The real lesson

**S34 - 2024 YR4 (16:20, 26 s)**
- Component: `LineChart`.
- Visual: probability line for 2024 YR4 rising to 3.1% (18 Feb 2025) and dropping to near 0 (24 Feb 2025). Ghost overlay of the Apophis 2004 curve with the same rise-and-fall shape.
- Size compare: YR4 (~60 m) small next to Apophis (~340 m).

**S35 - DART and NEO Surveyor (16:47, 32 s)**
- Component: custom.
- Visual: small spacecraft hits a small moonlet orbiting a bigger asteroid; orbit timer changes "11 h 55 min" to "11 h 23 min" ("-32 min"). Then a space telescope icon scanning; dot field lights up with labels "140 m+".
- **Tess** (celebrate).

**S36 - Takeaway (17:19, 20 s)**
- Component: `HookText`.
- Visual: montage of earlier props in a row: old photo, radar dish, uncertainty tube shrinking to a thin line. Text: "Fear came from not knowing."
- All six characters gather; calm, happy.

## Part 15 - Outro

**S37 - Go outside and look (17:39, 33 s, plus end screen)**
- Component: night scene + `EndScreen`.
- Visual: the hill from S01 again, now with all six cast members on it, looking up as a small moving star crosses. Text: "13 April 2029. Look up."
- Comment prompt card: "Where would you watch it?" Then `EndScreen` with slots for two videos and subscribe.

---

## Planned pauses (counted in the timing)

About 45 seconds in total: 3 s after S01's last line, 2 s after each Part title card (14 x 2 s), 3 s on the "RULED OUT" stamps (S12), 3 s on the takeaway text (S36), and 8 s for the end screen.
