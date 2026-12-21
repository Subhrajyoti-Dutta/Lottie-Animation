# 010 screenplay: The supervolcano under Yellowstone

Version 4 (2026-12-21), rewritten with the lessons from video 001
(`docs/production/LESSONS-FROM-001.md`). Scene ids match
`narration/script.md` (S01 to S63). Real times come from `narration/timing.json`.

## Rules for this video

- Locked style: navy world, light from the top-right, flat shapes, no outlines,
  no blur, no 3D. Glow and heat are stacked flat shapes.
- **Every idea is acted out** and lands on its word with `cue()`. No icon just sits there.
- **No empty stage**: the first prop or heading of a scene is already moving when the words start.
- **Entrances are motivated**: walk in from the side the character comes from,
  peek from behind a prop, ride in on a prop (car, truck, ground wave). Never
  fade in mid-stage, never scale-pop. Exits are walks off or carry-overs.
- **Transitions**: one shape morphs into the next thing, or a carry-over glides
  to its new place; the rest leaves one by one. From chapter 2 on, cast are `nokey`.
- **Real people are played by the cast with a name tag** (Inter, small Paper pill):
  Reggie = Brandon Schmandt (Rice), Ollie = Larry Mastin (USGS),
  Tess = Zachary McGraw (NASA GISS / Columbia), Bo = Brian Wilcox (NASA JPL).
- **Myths** get a Flamingo "MYTH" stamp, then an Aqua Mint "FACT" stamp replaces it.
  **Estimates** get the small "estimate" badge next to the number.
- **Source caption** (Inter, bottom-left, 3 s) on every sourced number, e.g. "USGS".
- **Colour meaning**: Tangerine and Lemon = heat and magma; Paper particles = ash;
  Cobalt = cold; Aqua Mint = science and safety; Flamingo = alarm.
- **Props never get faces.** The sleeping magma "animal" is shown only as a
  breathing blob shape, with no eyes or mouth.
- Keep big props 60 px inside the frame; 40 px clear space around text.

## Cast roles

| Character | Role | Look in this video |
|---|---|---|
| Kiki | Tourist on the boardwalk (hook, Biscuit Basin, outro) | Camera prop |
| Ollie | The curious one; plays Larry Mastin (S39) | Name tag when playing Mastin |
| Stella | The guide and scientist who explains | Clipboard prop, magnifying glass |
| Bo | The doom-poster with a phone (myths); plays Brian Wilcox (S58) | Phone prop; name tag in S58 |
| Reggie | Park ranger; plays Brandon Schmandt (S22 to S23) | Cap in Aqua Mint shade; torch at night |
| Tess | Farmer (ash, cold years); plays Zachary McGraw (S47) | Pointy hat; Paper shawl in 1816 scene |

## Shared or new pieces

Reuse from the props catalogue first (STATUS.md). Video-only props go in
`props.tsx` as `x010_*`:

| Piece | Use |
|---|---|
| `x010_boardwalk` (planks, rail) + `x010_pool` (blue pool with rising steam puffs) | S01, S56 to S57, S62 |
| `x010_cutaway` (ground layers in Deep and Navy, can slide up as the camera sinks) | S02, S08, S20 to S23, S59 |
| `x010_magma` (Tangerine blob with Lemon melt dots, slow "breathing" scale 1.00 to 1.03, no face) | S02, S21 to S23, S59 |
| `x010_caldera` (top-down oval bowl with a road) | S07, S16 |
| `x010_hotspot` (rising Tangerine column) + `x010_paper` (sliding sheet with scorch trail) | S09 to S11 |
| `x010_cube` (volume cube with label, grows from a corner) | S13 to S18, S49 |
| `x010_usmap` (flat US map with state outlines for CT, DE, WY, city pins) | S03, S15, S37, S39 to S42 |
| `x010_plume` (fan plume, umbrella cloud disk) | S38 to S39 |
| `x010_ashgauge` (tube that fills with Paper particles) | S40 |
| `x010_flow` (low rolling ash wall) | S36 |
| `x010_globe` (flat globe with haze ring) + `x010_thermo` (thermometer bar) | S43 to S48 |
| `x010_truck` (shaking survey truck, Grape body) + sensor dots | S22 |
| `x010_drill` (rig with slanted wells) | S58 to S59 |
| Calendar strip with phone icons; odds dot field; stamps MYTH / FACT | S25 to S31 |
| Real image: NPS photo of Biscuit Basin after the July 2024 explosion (public domain) | S56 |

---

## 1. Hook (S01 to S05)

**S01 · "Kiki is on holiday..."**
The boardwalk and a steaming blue pool are already on stage, steam puffs
rising. Kiki walks in from the left along the boardwalk, happy, stops, lifts
her camera; a flash on "photo". On "no idea what's under her feet" she looks
at the camera, then down. Sound: soft camera click.

**S02 · "Let's look. Four kilometres down..."**
Camera pans slowly down past Kiki's feet: the boardwalk becomes the top line
of `x010_cutaway`, rock layers slide up. At the bottom, `x010_magma` is
already gently breathing. Label "≈ 4 km down" arrives word by word. On
"breathing" the blob swells slowly once. Source: "Rice University, 2025".

**S03 · "...about a thousand cubic kilometres..."**
The magma blob morphs (keyed) into a Fredoka counter that ticks 0 to
"1,000 km³" on "thousand". The counter morphs into grey Paper particles that
pour into a Connecticut outline (`x010_usmap` zoom) and fill it; a small
building icon beside it is matched in height: "≈ 70 m deep" plus estimate badge.

**S04 · "Every year or two, the internet..."**
Bo walks in from the right, eyes on his phone, worried. Three headline cards
pop from his phone one by one with a gentle overshoot-free rise:
"ANIMALS FLEEING", "GROUND BULGING", "OVERDUE!!". Bo turns to the camera, shocked.

**S05 · "So today, two honest questions..."**
Ollie walks in from the left, looks at the headline stack, thinking. Two
question cards rise between them: "Is it about to blow?" and "How bad would
it be?". On "your city" a tiny city pin appears; on "the whole planet" the pin
zooms out into a globe outline (carry-over into the chapter card).

## 2. A Volcano You Can Drive Through (S06 to S11)

**S06 · "You can't climb the Yellowstone volcano..."**
A classic cone volcano (Tangerine, smoke puff) rises from the ground line.
Stella walks in from the right with her clipboard, looks at it, shakes her head;
on "No cone" the cone sinks back into the ground.

**S07 · "Instead, there's a hole..."**
The ground line bends down into the `x010_caldera` oval, seen from above.
Labels "85 km" and "45 km" draw along its sides. A tiny car drives across the
road; Kiki waves from the window. Counter "≈ 4.8 million visits (2025)".
Source: "NPS".

**S08 · "A caldera forms when a volcano empties..."**
Side cutaway: a cone sits over a Tangerine chamber. On "empties" the chamber
drains upward in puffs; on "falls into the hole" the roof slides down into it
with an eased drop (no bounce). Stella mimes the fall with both hands. Text:
"Caldera = collapse".

**S09 · "...a hotspot..."**
Camera pulls down to a deep cross-section. `x010_hotspot` column rises
slowly from the bottom on "rising". Stella points at it, excited.

**S10 · "But the ground above it doesn't..."**
The cross-section's top layer becomes `x010_paper`, sliding slowly to the
left (southwest). A small candle flame (the hotspot) burns a scorch trail on
it. Inset: a fingernail icon grows beside a tiny ruler; Ollie walks in from the
left, compares, amazed. Text: "a few cm a year". Sources: "USGS", "Yaemsiri 2010".

**S11 · "You can still see the scorch marks..."**
The paper morphs into a flat map of the north-western US. Old caldera rings
light up one by one along the Snake River Plain, oldest first, ending at the
Yellowstone pin. Label: "750+ km · ≈ 17 million years". Ollie nods.

## 3. The Three Giant Eruptions (S12 to S18)

**S12 · "...three eruptions big enough..."**
The ring chain morphs into a horizontal timeline bar; three markers drop onto
it at 2.1 Ma, 1.3 Ma, 631,000 years. Stella walks in along the bar.

**S13 · "The first, about 2.1 million years ago..."**
The first marker grows into a big Tangerine `x010_cube` on "monster": "2,450 km³".

**S14 · "...meet Mount St. Helens..."**
A small grey mountain slides in from the right; its side puffs out. Next to the
big cube a tiny cube appears: "1.3 km³". Ollie peeks in from behind the big
cube, squints at the tiny one, then amazed. "≈ 1,900× bigger" plus estimate badge.

**S15 · "...buried about 15,500 square kilometres..."**
The big cube melts (keyed) into a Tangerine flow blob that spreads over a
Connecticut outline and spills past its border on "more than".

**S16 · "The second... The third..."**
A small cube "280 km³" rises on "smaller", then a medium cube "1,000 km³" on
"thousand". The medium cube's top face becomes the caldera oval from S07 for
a beat ("the caldera you can drive through").

**S17 · "...a super eruption..."**
A dashed Flamingo line draws across at 1,000 km³: "SUPER ERUPTION". Two cubes
cross it, glowing faintly. Bo walks in from the right, worried, phone up.

**S18 · "...Toba... five times bigger..."**
A huge cube lowers in from the top: "Toba, ≈ 74,000 years ago, ≈ 5,300 km³".
Everything else looks tiny. A paper sticky note flutters onto it: "remember me".
Ollie and Bo look up, amazed.

## 4. What's Really Down There (S19 to S23)

**S19 · "...a huge underground lake of glowing lava..."**
Bo holds up his phone; it shows a cartoon lava lake that grows to fill a cave
on stage. On "That picture is wrong" a Flamingo "MYTH" stamp lands and the lake drains away.

**S20 · "Scientists scan the inside..."**
Cross-section. Paper wave lines pulse from the surface; where they cross the
magma zone they slow and bunch up (`cue` on "slow down"). Stella with clipboard, thinking.

**S21 · "...mostly solid... 16 to 20 percent..."**
Zoom into the zone: a tight grid of Cobalt and Aqua Mint crystal shapes with
thin Tangerine melt between them. A meter fills to 16 to 20% on the number.
"FACT" stamp: "Mostly solid". Source: "Maguire et al., Science 2022".

**S22 · "...a 53,000 pound shaking truck... at night..."**
The navy deepens to night; a few stars. `x010_truck` drives in from the
left on the road, shaking gently. Reggie, in his cap, with name tag
"Brandon Schmandt, Rice University", walks beside it with a torch. Sensor dots
light up across the ground one by one as the truck passes: "600+ sensors".

**S23 · "...a lid, about 3.8 kilometres down... steady breathing..."**
The echo lines drop to a thin layer: "Cap ≈ 3.8 km". Small Paper bubbles leak
up slowly through cracks. On "steady breathing" the magma blob swells and
settles once. A rock blanket draws over it. Reggie smiles, tips his cap.

## 5. Three Myths (S24 to S31)

**S24 · "Myth number one: Yellowstone is overdue."**
Bo walks in from the right, excited, holding up his phone: "OVERDUE!!". Flamingo
"MYTH 1" stamp.

**S25 · "Here's the maths behind it..."**
The S12 timeline glides back in. Two gap brackets draw: "800,000 years", "670,000
years". A third bracket for "631,000 years so far" pulses. Bo points: "any day now?"

**S26 · "Two gaps aren't a pattern..."**
The timeline morphs into a week calendar strip. Phone icons ring on Mon, Wed,
Fri; a question mark sits on Sun. Ollie walks in, confused, then shakes his head
with a grin. "FACT" stamp replaces "MYTH": "2 gaps ≠ a pattern". Source: "USGS".

**S27 · "...one chance in 730,000, each year..."**
The calendar morphs into a huge field of dim dots; one lights up. A small plain
rock (asteroid, no face) drifts by on the right with "≈ same odds". Text: "1 in 730,000 a year".

**S28 · "Myth number two: the animals are fleeing..."**
Bo's phone shows bison shapes running. Camera pulls back: a park map, and the
bison are running into the park, not out. "MYTH 2" then "FACT" stamp.

**S29 · "...hundreds of mountain lions... In July."**
Bo's phone: "HUNDREDS of lions!". Pull back: the road is covered in snow; a
calendar on a post reads JULY. Reggie walks in from the left holding a sign:
"We have about 40". Bo, embarrassed (confused), lowers the phone.

**S30 · "Myth number three: the ground is rising fast..."**
A ground line rises and sinks slowly in a loop. Ollie rides it like a gentle
wave, happy. Text: "2004 to 2010: up 7 to 12 cm a year". On "breathing, not
bulging" the loop slows into a calm breath. "MYTH 3" then "FACT".

**S31 · "...one and three thousand every year... alert level is Normal."**
Small quake squiggles pop up across the park map and fade; a rock icon cracks
on "cracking". An Aqua Mint status card slides up: "Alert level: NORMAL". Bo
pockets his phone, sad, and walks off to the right.

## 6. What If It Woke Up? (S32 to S35)

**S32 · "...let's pretend the odds come up..."**
Ollie, alone on stage, rolls a big die prop; it tumbles slowly and lands.
Lights dim a little; text "WHAT IF?".

**S33 · "...weeks, months, maybe even years of warning..."**
A control room: Stella at a screen with seismograph lines; one starts to jump.
Map: car arrows flow out along highways; Kiki and Reggie drive off to the right
in a car (exit motivated). Text: "Warning: weeks to years". Source: "USGS".

**S34 · "...rain, snow and hail falling between layers of ash."**
A layered cliff (Paper, grey, Deep stripes). Stella walks in with a magnifying
glass; tiny raindrop, snowflake and hailstone icons appear between the layers
one by one as she passes.

**S35 · "...started and stopped... days... weeks or months... decades..."**
The cliff layers rotate into a timeline that stretches: "weeks", "months",
"years", "decades". Eruption puffs appear along it at uneven gaps, each on its
word. Ollie walks along it, amazed. Text: "A terrible season... or a generation".

## 7. The Flows and the Ash (S36 to S42)

**S36 · "...a pyroclastic flow..."**
A forest strip. `x010_flow`, a low rolling grey-Tangerine wall, rolls from left
to right; trees tilt and fade one by one as it passes. Text: "> 80 km/h ·
200 to 700 °C". No characters on stage. Source: "USGS".

**S37 · "...about 7,500 square kilometres... Delaware..."**
Map: the flow zone fills around the park; a Delaware outline slides over it for
comparison and fits inside. Reggie stands at an "Evacuated" road sign, sad.
On "The real story is the ash" the camera starts to pull up and out.

**S38 · "...an umbrella cloud... even against the wind."**
Side view. A normal plume drifts east in a fan along wind arrows. Then the super
plume rises and flattens into a wide disk spreading both ways, pushing back
against the arrows on "even against the wind". Ollie, shocked, shields his eyes.

**S39 · "...a team led by Larry Mastin..."**
Ollie, now with name tag "Larry Mastin, USGS", sits at a computer. The disk
morphs into a top-down US map with a Paper bull's-eye centred on Wyoming.
Text: "1,500+ km upwind". Source: "Mastin et al., 2014".

**S40 · "City by city..."**
City pins appear one at a time, each on its name, each with an
`x010_ashgauge` that fills: Billings and Casper fill past "1 m"; Minneapolis and
Des Moines "cm"; Seattle and Portland "a few cm"; California "mm to cm"; New York
and Washington "mm". Kiki at the New York pin brushes a dusting off her bow.

**S41 · "...tiny, hard, scratchy bits of rock and glass..."**
Close-up: jagged glass shards beside a soft, round campfire-ash puff. A tiny
spark jumps on a wet pile. Then a flat-roofed barn under a growing Paper layer;
its roof sags at the "10 cm" mark; a rain cloud doubles the weight icon. A power
line sparks; a "ROAD CLOSED" sign slides in.

**S42 · "...the middle of that bull's-eye..."**
Map of the Plains states tinted grey; crop rows wilt one after another. Tess walks
in from the right through her field, sad, kneels by a wilted plant. Text: "Farming
hit for many years". Source: "USGS".

## 8. The Cold Years (S43 to S48)

**S43 · "...sulfur gas... bounce sunlight back..."**
The map rolls up into `x010_globe`. A thin Paper haze ring forms; sun arrows hit
it and bounce back on "bounce". A thermometer starts to dip.

**S44 · "...Mount Pinatubo... 0.7 degrees... three years."**
A small puff on the globe at the Philippines. `x010_thermo` drops to "−0.7 °C",
and a three-year bar fills. Stella beside it with clipboard. Source: "USGS".

**S45 · "...Tambora... the year without a summer..."**
Cobalt tint. A village: frost on crops (New England), a rain cloud with no rain
over an empty bowl (India), a flooded rice field (China), each panel slides in on
its word. Tess in a Paper shawl stands in the first panel, sad. Text: "1816".

**S46 · "...as much as 8 degrees Celsius (estimate)."**
Thermometer comparison: a Flamingo bar plunges to "−8 °C" with estimate badge and
label "older estimate". Bo walks in, shocked.

**S47 · "...a team led by Zachary McGraw..."**
Tess, name tag "Zachary McGraw, NASA / Columbia", at a screen. Small droplet dots
clump into bigger balls; fewer sun arrows bounce back. A Cobalt bar stops at
"≤ 1.5 °C" with estimate badge: "2024 study". Bo, now confused, scratches his head.

**S48 · "That's the latest estimate, not the final word..."**
"Latest estimate" tag pins onto the Cobalt bar. Bars side by side: 0.5 °C (1816)
and 1.5 °C, "≈ 3×". A row of price tags ticks up across the globe. Tess, worried.

## 9. Is It the End of Humanity? (S49 to S52)

**S49 · "Remember Toba..."**
The Toba cube from S18 lowers back in, sticky note fluttering. Ollie, worried.

**S50 · "...Pinnacle Point... nine thousand kilometres... 400,000..."**
World map: an arc draws from Sumatra to South Africa: "≈ 9,000 km" (estimate
badge). A dig-site cutaway: Stella in a pit with a brush, excited; a thin glittering
ash line, stone tool icons appear below, in and above it; counter to "400,000+".

**S51 · "...didn't die out... new tools..."**
Tool icons above the line change into newer shapes. Six small cave-painting style
handprints appear one by one (no faces). Text: "They thrived". Ollie, amazed.

**S52 · "So, how bad would it really be?"**
Three cards stack: "Around the park: catastrophic", "The heartland: years",
"The world: hard years". The whole cast walks in from both sides in a line,
worried; on "Not even close" a fourth card stamps: "End of humanity? NO", and
they turn happy.

## 10. What's Actually Coming (S53 to S57)

**S53 · "Smaller things. Much more often."**
The cards shrink into three small icons: a lava drop, a quake squiggle, a steam puff.

**S54 · "...about 80 smaller eruptions... slow lava flows..."**
The lava drop grows into a slow, gooey Tangerine flow across a plateau. Ollie
walks beside it at the same slow pace, happy. Text: "≈ 80 since · last ≈ 70,000
years ago". Source: "USGS".

**S55 · "...1959... Earthquake Lake."**
Night campground with tents (no characters; respectful). The mountainside slides
down as flat shapes. A river backs up into a new blue lake. Text: "1959 · M7.3 ·
at least 26 died". Then "Earthquake Lake". Quiet music; no sound effect.

**S56 · "...Biscuit Basin... July 23rd, 2024..."**
Back to the boardwalk and pool. Kiki takes a photo; the pool bursts up into a
Paper and grey column with flying rock shapes on "exploded". Kiki steps back,
shocked; Reggie runs in from the left. Then the real NPS photo of the damaged
boardwalk slides in as a framed print (credit: "Photo: National Park Service,
public domain"). Text: "120 to 180 m · no warning on instruments".

**S57 · "...a pressure cooker losing its lid..."**
The photo frame flips into a pressure cooker diagram: water under a lid flashes
to steam; the lid pops on "losing its lid". Small date tags: "June 2026",
"Sept 2026". Reggie points at the boardwalk; a big Aqua Mint arrow: "Stay on the
boardwalk". Kiki steps back onto it, happy.

## 11. Could We Switch It Off? (S58 to S60)

**S58 · "...a NASA engineer, Brian Wilcox..."**
Cutaway: Bo, name tag "Brian Wilcox, NASA JPL", walks in from the right
outside the park line. `x010_drill` rigs rise; slanted wells reach toward the hot
zone; Cobalt water flows in, Tangerine heat comes out to a little power house
whose bulb lights. Text: "≈ $3.46 billion (2017 idea)".

**S59 · "...thousands of years... seal up."**
A calendar flips fast, counter runs into thousands. A drill bit nudges near the
magma; a Flamingo warning flash. The well slowly closes up. Bo, confused, then
thinking.

**S60 · "...watching."**
Montage that slides along: a seismometer, a GPS dish, a satellite crossing the
sky. Stella and Reggie at screens, happy.

## 12. Outro (S61 to S63)

**S61 · "So, is Yellowstone about to blow? No."**
Three answer cards with ticks: "Not overdue", "Mostly solid", "Breathing out".
Ollie reads them, happy. The magma blob breathes calmly below.

**S62 · "...a few steps off the boardwalk."**
Sunset over the boardwalk (Lemon glow on navy). A steaming pool a few steps off it.
The cast walk in from both ends and gather on the boardwalk; Reggie stands guard.

**S63 · "...next time we go back to the year 536..."**
Shared end screen: next-video card (a pale Sun behind haze) and subscribe.
Ollie and Stella wave.

## Sound plan (sparse, varied)

- Chapter cards: soft pad swell. Music ducks under voice, swells only in pauses over 2.5 s.
- At most 3 effects a scene, at least 1.2 s apart, families rotate:
  camera click (S01), low rumble (S02, S36), stamp thud (myth/fact stamps,
  alternating two variants), soft tick (counters), steam hiss (S56), whoosh only
  for the umbrella cloud (S38).
- Silence under S55 (1959 deaths).
