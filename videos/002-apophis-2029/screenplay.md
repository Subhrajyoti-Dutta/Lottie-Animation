# Screenplay - 002 Apophis (draft 4, after the video 001 lessons)

Matches `narration/script.md` scene for scene (S01 to S62). Timing comes from
`narration/timing.json`; every action below lands on the word in quotes, using
`cue()` in `make_scenes.py`.

## What changed from draft 3 (lessons from 001)

- One idea per scene (37 scenes became 62), each ACTED OUT, picture first.
- Real people are now played by cast members wearing a lemon name tag.
- Myths are named on screen with a "Myth" stamp, then corrected.
- Estimates carry an "estimate" badge. Part 9 keeps a "thought experiment" tag.
- Transitions are shape morphs or a carried element; nothing hard-cuts.
- Cast entrances are motivated (walk in from the side they come from, ride a
  prop, peek from behind a prop, float in space). No fade-ins mid-stage.

## Cast in this video

| Cast | Plays | Name tag |
|---|---|---|
| Ollie (blue circle) | Our guide; rides the distance elevator | none |
| Reggie (teal rectangle) | David Tholen (discoverer, later measures the sunlight push) | "David Tholen" |
| Bo (purple square) | Roy Tucker (S13), Jeff Larsen (S24 to S25), the sceptic elsewhere | per scene |
| Tess (orange triangle) | Fabrizio Bernardi (S13), Paul Wiegert (S56), mission engineer (S53 to S55) | per scene |
| Stella (pink star) | Anne Descour (S24 to S25), the sky-watcher (S45 to S49, S61) | per scene |
| Kiki (yellow kite) | The worrier who reacts to the odds; Richard Binzel with a map (S49) | per scene |

Props never get faces: the rock (`x002_rock`), Earth, Moon, satellites,
telescopes, radar dishes, spacecraft.

## Props this video needs

Shared first (catalogue in docs/production/STATUS.md). Own props go in
`props.tsx` with the `x002_` prefix:

| Prop | Look |
|---|---|
| `x002_rock` | Lumpy, elongated rock, warm grey (Paper mixed 55% toward Deep), inner shade bottom-left, crater dots, optional tumble and wobble |
| `x002_tube` | Translucent Flamingo uncertainty tube with soft ends; width animatable; optional "faint copies" of the rock inside |
| `x002_keyhole` | Small glowing window (Lemon ring) on a plane near Earth |
| `x002_scale` | Torino 0 to 10 bar with zone colours (Paper, Aqua Mint, Lemon, Tangerine, Flamingo) and a moving pointer |
| `x002_elevator` | Vertical distance ladder with a platform Ollie rides; labelled rungs |
| `x002_dish` | Radar dish that sends pulse rings and receives echoes |
| `x002_plates` | Stack of old photo plates that flip; magnifier |
| `x002_golf` | Flat putting green with one sloping patch, ball, hole |
| `x002_craft` | Two generic spacecraft (boxy Ramses-like with 2 cubes; OSIRIS-APEX-like with sample arm). No logos |

## Scenes

### 1. Friday the 13th

- **S01** Space, Earth lower centre (slow parallax stars). The rock glides in from the right edge on "mountain of rock". On "Not past the Moon" the camera pans left to a small Moon, then back on "Past us" as the rock keeps coming.
- **S02** A thin ring of satellite dots fades up around Earth (stagger, word by word) on "ring". The rock passes inside it (gap clearly visible; small "not to scale" caption). Morph: Earth shrinks into the hill horizon. Stella and Ollie walk in from the left onto the hill on "your own eyes", look up; a tiny Paper dot slides across the stars.
- **S03** The moving dot morphs into a calendar page "December 2004". Kiki walks in from the right, reads it. Counter climbs 0.3% to 1.6% to 2.7%, flips to "1 in 37" on "thirty seven"; Kiki goes worried then shocked (shake).
- **S04** The "1 in 37" text morphs into a flat Ink serpent outline (simple curves) that coils around a small Sun; on "Apophis" it straightens into the rock silhouette with the title "Apophis".
- **S05** Three question cards drop in one by one on each question (up-arrow, eye, Earth icons). Ollie walks in from the left under them, thinking, then nods on "Let's find out". Cards leave one by one; chapter card.

### 2. Meet the Rock

- **S06** The rock tumbles in and stands on end beside a generic lattice tower (no Eiffel logo, labelled "about the Eiffel Tower's height"). Reggie walks in from the right, tiny at its base, looks up (amazed). Labels "~340 m average" then "450 m+ long side" on the words.
- **S07** The rock rotates into a cut-away slice: grey stone with Lemon flecks on "nickel and iron". Morph: the slice shrinks into a dot in the asteroid belt on a mini solar-system map; on "again and again" the dot's orbit loops past Earth's orbit.
- **S08** Back to the big rock: it tumbles end over end (31 h clock) while wobbling (264 h clock). Bo walks in, throws an oval ball on "rugby ball"; it wobbles away off stage forever.
- **S09** Two orbits around the Sun (Earth's, the rock's); both run; a tick mark appears on a timeline strip every 7 to 8 years; the 2029 tick glows Tangerine on "neither".
- **S10** The timeline strip rotates up into the vertical elevator (`x002_elevator`). Ollie hops onto the platform from the left on "Ollie". Platform rises: ISS icon passes on "400 kilometres"; satellite rung on "35,800".
- **S11** Camera tilts up to the Moon rung on "384,000"; then down to a new rung appearing BELOW the satellite rung, the rock sliding onto it on "32,000". Ollie looks down at it, worried. Text "12x closer than the Moon".
- **S12** Stamp "Every few thousand years" on "few thousand"; Ollie rides down and steps off; chapter card.

### 3. The Dot That Got Away

- **S13** Night desert, a dome on a hill, label "Kitt Peak, Arizona, 19 June 2004". Bo (tag "Roy Tucker"), Reggie (tag "David Tholen") and Tess (tag "Fabrizio Bernardi") walk in one by one from the left as each name is said and stand at a telescope.
- **S14** Inset: star field, a dot hops across "night 1", "night 2" on the words; on "lose it" the dot fades into the glare; Bo shrugs.
- **S15** Map glides from Arizona to Australia; marker "Siding Spring, Dec 2004"; the dot reappears; a fan of possible orbit lines spreads out on "orbit". Reggie looks at a sheet, confused on "strange".

### 4. Why the Odds Went Up

- **S16** The fan of lines blends into the blurry tube (`x002_tube`) with faint rock copies inside. Ollie walks in from the left and points along it.
- **S17** A small hurricane cone draws itself beside the tube on "hurricane"; text "somewhere in here".
- **S18** Earth slides into the tube; a fill meter shows "share of the tube = chance".
- **S19** Left panel: the tube narrows and drifts away from Earth; meter falls to 0%. Bo nods.
- **S20** Right panel: the tube narrows AROUND Earth; meter rises. Text "Odds up = uncertainty down" on "uncertainty got smaller". Kiki walks in from the right, alarmed.
- **S21** The meter morphs into the Torino scale (`x002_scale`); pointer climbs to 4 on "level 4". Stamp "Never reached before" on "Nothing had ever". Kiki worried.
- **S22** Date ticker 24 Dec 1.6% to 27 Dec 2.7% on the words.
- **S23** Dot grid: 36 Aqua Mint dots and one pulsing Flamingo dot on "97 percent"; a plane icon glides over the grid on "plane"; Kiki shakes her head.

### 5. The Photo That Changed Everything

- **S24** Archive room. Bo (tag "Jeff Larsen") and Stella (tag "Anne Descour") walk in from the right carrying a stack of photo plates (`x002_plates`).
- **S25** They flip plates; one labelled "15 March 2004"; the magnifier zooms on a faint dot on "found it"; both go amazed.
- **S26** A timeline bar of observations stretches back three months on "three months"; the tube shrinks and Earth slides outside it on "Earth fell outside".
- **S27** Stamps: "2029 Hit: Ruled Out", "Moon: Ruled Out", one after the other. Kiki walks back in and celebrates with Bo and Stella.

### 6. The Keyhole Problem

- **S28** The rock's path near Earth bends (marked "exaggerated") on "bends its path"; the future orbit ellipse shifts.
- **S29** A tiny glowing keyhole (`x002_keyhole`) appears near Earth; one path through it loops back to Earth with a tag "years later".
- **S30** Golf green (`x002_golf`). Bo walks in with a putter, putts; ball misses on "misses", rolls over the sloping patch, curls back toward the hole (does not drop in).
- **S31** Keyhole label "2036" and "less than 1 km"; next to it a cluster of tiny houses "a village"; the rock "~340 m" and "7 km/s".
- **S32** Timeline: radar dish icon "Goldstone, Jan 2013"; counter "7 in a billion"; the 2036 card fades.
- **S33** A "2068" card stays lit, "1 in 150,000"; Ollie walks in and pushes it; it springs back (gentle). Ollie confused.

### 7. Sunlight Pushes Asteroids

- **S34** Text "Sunlight pushes asteroids" word by word; the Sun at upper right (light from the top-right, as the style guide says).
- **S35** The rock spins: the lit side warms (Tangerine tint), turns away, and dashed Flamingo heat waves leave it; a small push arrow points the other way on "push". Text "Yarkovsky effect" on its name.
- **S36** Reggie (tag "David Tholen") walks to a telescope labelled "Subaru, Hawaii"; a counter reads "170 m per year" on "170 metres".
- **S37** A line chart: drift adds up year by year toward the dashed "keyhole width < 1 km" line. A notice board slides in: "2068: still in play" (Oct 2020). Kiki worried.

### 8. The All Clear

- **S38** Wide space shot: Earth, Moon, and the far rock; label "17 million km = 44x the Moon".
- **S39** Two dishes (`x002_dish`) rise from the lower edge on "Goldstone" and "Green Bank"; pulse rings travel to the rock and echoes come back.
- **S40** A fuzzy band "hundreds of km" shrinks to a thin line "a few km" on "a handful". Text "No impact for 100+ years". A list "Risk list" with "Apophis" gets a strike on "came off". Kiki, Bo and Ollie walk in and celebrate.

### 9. What If It Had Hit?

- **S41** Corner tag "Thought experiment: this will not happen" (stays for S41 to S44). Counter 0 to "1,200 megatons" with an "estimate" badge. Ollie stands by a "what if?" sign.
- **S42** Bars on a log scale: "Largest bomb test, 1961: 50 Mt", "Apophis: ~1,200 Mt" (neutral bars, no mushroom cloud).
- **S43** Flat skyline of shapes; a streak crosses the sky on "exploded"; windows crack (icons only) on "shockwave"; counters "7,200 buildings", "~1,500 needed medical help". A crowd of small mixed shapes looks up. Then a third bar "Chelyabinsk: ~0.5 Mt" joins the chart, tiny next to Apophis.
- **S44** "Myth: it would end the world" stamp, then crossed out on "No". Rock (340 m) next to a much bigger circle "dinosaur asteroid ~10 km". Globe with one shaded region "regional damage (140 m+)". Reggie taps the "140 m" line.

### 10. The Night of the Flyby

- **S45** Calendar "Friday 13 April 2029, ~21:46 UT". Night sky with a Big Dipper pattern; the Apophis dot matches their brightness. Stella walks in from the left, excited (jump).
- **S46** The dot drifts slowly, then speeds up; a Moon-width ruler and a one-minute timer show it crossing more than one Moon width on "every minute". Stella and Ollie follow it with their heads.
- **S47** Flat world map: three zones light up in order on the words; North America dims with "no clear view". Small caption "approximate".
- **S48** "Myth: it will hit our satellites" stamp. Side view: equatorial belt ring; the rock's path crosses inside the ring's radius at a steep angle and misses the belt. Green check. Bo relieved.
- **S49** Kiki (tag "Richard Binzel, MIT") walks in holding the map; counters "up to 2 billion" and "up to 90%" with a "prediction" badge; a cloud drifts over a tiny city on "Clouds and city lights".

### 11. What Earth Does to Apophis

- **S50** Big rock. Two arrows: a long one on the near side, a short one on the far side ("stronger pull", "weaker pull"); the rock stretches slightly (mild squash and stretch). Mini ocean-tide inset on "ocean tides".
- **S51** Pebbles slide and dust puffs on "landslides"; spin axis wobbles on "spins"; lighter patches appear on "Fresh rock". Stamp "Won't break apart". Kiki concerned for the rock.
- **S52** Orbit diagram: "0.9 years" orbit morphs into a slightly larger "1.2 years" orbit on "Afterwards". Reggie in a small lab coat holds a beaker with a pebble, shrugs on "No lab".

### 12. Two Spacecraft, One Appointment

- **S53** Tess (mission engineer) walks to a console. Timeline "Spring 2028 launch" to "Apophis, April 2029"; the boxy craft with two tiny cubes flies to the rock and rides beside it. On "tight", a calendar ticks; Tess worried.
- **S54** Second craft labelled "OSIRIS-REx"; a capsule drops to Earth "Bennu sample, 2023"; the label morphs to "OSIRIS-APEX"; it swings past Earth on "swung past".
- **S55** It hovers above the rock surface with a "~5 m" gap; thrusters puff and blow dust and pebbles away on "blowing away"; caption "18 months". Banner "2029: International Year of Asteroid Awareness" (text only, no emblem).

### 13. Could Anything Still Go Wrong?

- **S56** Bo asks (confused). Tess (tag "Paul Wiegert") walks in with two cards: "push toward a keyhole: < 1 in a million", "change the 2029 path: < 1 in a billion". A pebble asteroid drifts toward the big rock and misses.
- **S57** Telescope icon "one check in 2027"; Bo relaxes (happy).

### 14. The Real Lesson

- **S58** Line chart: 2024 YR4 odds rise to 3.1% (18 Feb 2025), then fall near 0; a ghost of the Apophis 2004 curve overlays with the same shape. Size compare: YR4 (~60 m) small beside Apophis.
- **S59** A small craft hits a moonlet orbiting a bigger asteroid on "crashed"; the orbit timer changes "11 h 55 min" to "11 h 23 min" on "32 minutes". Tess celebrates.
- **S60** Earlier props line up and glide past (old photo, radar dish, the tube shrinking to a thin line). Text "Fear came from not knowing" word by word. All six cast walk in from both sides and gather.

### 15. Look Up

- **S61** The hill from S02 again at night; the six cast members on it, looking up as a small moving star crosses. Text "13 April 2029. Look up."
- **S62** End screen (24 Dec 2026 rules): "Thanks for Watching", subscribe circle on the left, two empty video frames on the right for YouTube's end-screen elements, Ollie and Stella wave; no named next video; 12 s pause at the end.
