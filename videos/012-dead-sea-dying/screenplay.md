# 012 - Screenplay (scene by scene)

Draft 3, after review passes (see `review-notes.md`). Pairs with `script.md`.
Timings assume about 160 words per minute; final timings come from whisperX.

## Casting for this video

Characters are generic, so these are roles for this video only.

| Role | Character | Look in this video |
|---|---|---|
| The visitor (our eyes on the shore) | **Stella** | Default beanie and bow |
| Geologist and diver | **Tess** | Pointed hat; later a dive mask prop (simple Paper oval) |
| Mineral company worker | **Bo** | Cap (from the hat set) |
| Hotel owner, later a negotiator | **Reggie** | Striped bobble hat |
| Farmer and city water user | **Ollie** | No hat |
| Salt and chemistry explainer | **Kiki** | Bow; tiny Kiki-shaped "crystal" icons are props, not extra characters |
| Water | Small Cobalt circles with eyes (mini Ollie variations, no limbs) | "Drops" crowd, 10 to 40 at a time |
| Crowds (tourists, townspeople, countries) | Mixed cast at 40 to 60% size | Random palette colours |

No realistic humans, no real faces, no logos of the companies. Countries are shown on a flat map with labels only, no flags.

## Visual language for this video

- **Water** is always Cobalt, **salt** always Paper with a faint Lemon edge, **dry ground** a sandy tint mixed from Tangerine toward Deep (derived, so the palette stays locked).
- A **depth gauge** sits on the right edge in chapters 4, 8 and 9: a vertical ruler from 0 m to -600 m with a Cobalt marker. It becomes the visual thread of the video.
- Every number on screen uses the Counter component with fixed-width digits.
- Estimates are labelled on screen with a small "estimate" or "model" tag in Inter 500.

## New visuals this video needs (candidates for `shared/`)

These are not in the brief's component list yet. Each should be built as a reusable component, not inside this folder.

1. **WaterTank** - a cross-section of a lake with animated water level (reusable for any lake, reservoir or ocean topic).
2. **DepthGauge** - vertical ruler with a moving marker and labels.
3. **CrossSection** - layered ground diagram (sediment, salt, groundwater arrows) with a collapse animation.
4. **ParticleFall** - slow falling particles in a band (salt snow here; ash or snow in other videos).

Optional real imagery: NASA satellite images of the Dead Sea from different decades are a strong fit for an ImageScene. Check the licence of each file before use (NASA images are usually public domain, but not always).

---

## Scenes

Format: **ID - time - component** / narration cue / characters and props / visual notes.

### Chapter 1 - Hook (0:00 to 0:40)

**S01 - 0:00 - HookText + WaterTank**
"Every year, the lowest place on Earth gets about one metre lower."
- Stella floats on a Cobalt strip, reading a tiny Paper newspaper, *happy*.
- The water line drops one step with a soft "clunk" sound; Stella drops with it, still reading. Big text: **-1 m / year**.
- Notes: first frame must already show Stella, water and the number. No logo intro.

**S02 - 0:05 - CrossSection (quick version)**
"The ground around it is cracking open into holes deep enough to swallow a house."
- Ollie walks along a shore. The ground in front of him collapses into a dark hole. He freezes, *shocked*, does the **shake** motion.
- A small house icon slides into the hole for scale.

**S03 - 0:10 - ParticleFall + split screen**
"Underwater, it is snowing salt. At one end... flood hotels. ... proof that it has almost vanished once before."
- Three quick panels, about 3 seconds each: (1) Kiki underwater with salt flakes falling on her bow, *amazed*; (2) Reggie in front of a tall hotel block, water creeping toward his sneakers, *worried*; (3) Tess pulling a long drill core out of the ground, a pebble rolls out, *shocked*.

**S04 - 0:22 - HookText**
"This is the Dead Sea. And it is dying."
- Title text in Fredoka on the navy background. The word **dying** sinks down the frame a little.

**S05 - 0:27 - Character close-up**
"But here is the strange part. It will probably never disappear completely..."
- Stella pops up into frame, *confused*, **shrug**. Question mark icon. Cut on "Let's find out."

### Chapter 2 - The strangest lake on the planet (0:40 to 3:00)

**S06 - 0:40 - MapZoom**
"...sitting in a deep crack in the Earth between Jordan, Israel and the West Bank."
- Zoom from a world map to the Levant, then to the lake. Label the three areas in Inter. A thin crack line traces the rift.

**S07 - 0:58 - ScaleCompare + DepthGauge**
"about 440 metres below sea level ... about the height of the Empire State Building, antenna included."
- A sea-level line across the screen. The Dead Sea surface marker slides down to -440 m. A generic skyscraper silhouette (no real landmark detail, just a stepped tower with a spire) of 443 m stands beside it upside down, hanging from sea level, so its tip touches the lake.
- Notes: use a generic tower silhouette, not a traced photo of the real building.

**S08 - 1:15 - Comparison (A vs B)**
"34 percent salt ... ocean about 3.5 percent ... close to ten times saltier."
- Two glasses. Left "Ocean" with a little salt pile; right "Dead Sea" with a pile ten times taller. Kiki stands between them, pointing at each (**point** motion), *excited*.

**S09 - 1:35 - Character scene**
"A litre of it weighs about 1.24 kilograms ... You float, like a cork."
- Stella jumps in and bobs back up like a cork, *excited*. Ollie tries to dive and pops back up feet first, *confused*. Counter: 1.00 kg vs 1.24 kg on two scale icons.

**S10 - 2:00 - Character scene**
"No fish live here. No plants. No crabs."
- Three small icons (fish, plant, crab) appear and get crossed out one by one. Stella looks around, *worried*.

**S11 - 2:15 - WaterTank (inflow and outflow)**
"The Dead Sea has no exit ... the salt stays behind."
- Drops crowd flows in from the left on a blue river. At the top, drops float up and away as faint wavy lines (evaporation). Each departing drop leaves a tiny salt grain behind that sinks.

**S12 - 2:35 - BarChart (bank account)**
"Think of it like a bank account..."
- Two bars labelled **In** and **Out**, wobbling around the same height for "thousands of years" (a fast-running year counter in the corner).

**S13 - 2:50 - Counter + ScaleCompare**
"about 1.3 billion cubic metres ... half a million Olympic swimming pools. ... Today, it carries roughly 100 million."
- Counter rolls to 1,300,000,000 m³. A grid of tiny pool icons fills the screen. Then the counter drops to 100,000,000 and about 92% of the pool grid empties at once.

**S14 - 3:05 - Character scene**
"Imagine your salary dropping from 1,300 a month to 100..."
- Reggie holds a big payslip "1,300". It shrinks to "100". He looks at a rent bill that stays the same size, *sad*.

### Chapter 3 - Who turned off the tap? (3:00 to 6:05)

**S15 - 3:15 - Timeline**
"In the 1950s and 60s, the countries along the river began building big water projects."
- Timeline from 1950 to 1970. Markers: **1959** canal work starts in Jordan, **1964** National Water Carrier opens.

**S16 - 3:30 - MapZoom (river diagram)**
"...King Abdullah Canal ... National Water Carrier ... 1.7 million cubic metres a day."
- Simple schematic of the Jordan River from the Sea of Galilee to the Dead Sea. Two side pipes branch off (east and west). Drops crowd marching down the river splits: most drops turn off into the pipes, few continue south.
- Counter near the western pipe: **1.7 million m³ / day**.

**S17 - 4:00 - Character scene**
"People needed drinking water. Farmers needed to grow food."
- Ollie at a tap filling a glass, *happy*. Next to him a field of simple green rows with a sprinkler. Drops happily jump into the glass and the field.
- Notes: keep the tone neutral. No one is a villain in this scene.

**S18 - 4:25 - WaterTank**
"But all together, they drank most of the Jordan River before it could reach the Dead Sea."
- Zoom out to the river: only a thin trickle of 3 to 4 drops reaches the lake. One drop arrives, looks around the huge empty lake, *worried*.

**S19 - 4:40 - Character scene (factory)**
"...potash, which is used to make fertiliser ... Dead Sea Works ... Arab Potash Company."
- Bo in a cap at a generic pump house (simple shapes, no company logo). Text labels name the two companies in Inter only.

**S20 - 5:00 - WaterTank (ponds)**
"They pump lake water into huge shallow ponds and let the sun do the work."
- Top-down view: a chain of rectangular ponds. Water pumps in, the sun icon pulses, water fades, white mineral crust grows on the floor.

**S21 - 5:15 - BarChart (estimates)**
"One estimate puts it at around 38 percent ... Others put it closer to 14 percent."
- Two bars side by side, both tagged **estimate**. A small "disputed" stamp. Bo shrugs (**shrug**), *thinking*.

**S22 - 5:35 - MapZoom (lake split)**
"Back in the late 1970s, the falling water split the Dead Sea into two parts."
- Outline of the old lake, then the shape pinches in the middle and the southern part dries. Label: **late 1970s**.

**S23 - 5:50 - Character scene (twist)**
"...about 20 centimetres of salt settles on the bottom ... creeps towards the hotels."
- Cross-section of a pond: salt layer thickens with a counter **+20 cm / year**. Water line rises with it. Reggie in front of a hotel block steps back as water reaches his sneakers, *worried*. Bo arrives on a tiny dredger shape scooping salt.

**S24 - 6:00 - Split screen**
"one end is shrinking, and the other end is threatening to flood hotels. Welcome to the Dead Sea."
- Left: northern lake level going down (arrow down). Right: pond level going up (arrow up). Stella in the middle, looking left and right (**look around**), *confused*.

### Chapter 4 - Watching a sea fall (6:05 to 7:35)

**S25 - 6:10 - LineChart + DepthGauge**
"In 1970, the surface was about 395 metres below sea level. Today it is about 440."
- Line chart of lake level: 1930 about -390, 1970 about -395, 1997 about -410, 2008 about -421, 2025 about -440 (sources S1, S8, S10). The depth gauge marker moves with the line. Source tag in the corner.

**S26 - 6:25 - ScaleCompare**
"Picture a building with 15 floors..."
- A 15-floor block next to the water. Water starts at the roof and drains to the pavement. A tiny Stella waves from the roof as the water leaves her behind.

**S27 - 6:45 - MapZoom**
"about a third of its surface area since the 1960s."
- Outline of the 1960s lake in faint Paper, current outline in Cobalt on top. One third of the area highlighted.

**S28 - 6:55 - Character scene**
"In November 2026, swimmers crossed the lake ... about 11 metres."
- A row of small mixed-cast swimmers with simple face-mask ovals crossing left to right. A "2016" ghost row higher up, "2026" row lower down, a bracket between them: **-11 m**.

**S29 - 7:10 - Character scene**
"seven and a half metres of new shoreline every year ... his own observation."
- Bo (as a boat captain, cap stays) on a little boat; his pier gets longer each year as the water moves away. On-screen tag: **one person's observation**.

**S30 - 7:20 - Character scene**
"At Ein Gedi ... broken steps lead down to a long walk ... about 3 kilometres."
- Stella walks down steps that end in mid air, then hops down onto rocky ground and walks a long distance. A distance counter ticks up to **3 km**. She arrives tired, *sad*.

### Chapter 5 - The ground bites back (7:35 to 9:00)

**S31 - 7:40 - Character scene**
"Since the 1980s, holes have been opening up ... room ... half a football field."
- Wide shot of the shore with several dark holes popping open at different sizes. A room icon and half a football pitch icon for scale.

**S32 - 7:55 - Counter**
"Today there are more than 6,000 of them."
- Counter to **6,000+**. Dots appear along a map outline of the shore, many and dense.

**S33 - 8:05 - CrossSection**
"Here is how they form..."
- Ground cut-away. Step 1: salt layer under salty lake water, nothing happens. Step 2: lake retreats, blue fresh groundwater arrows push in from the hills. Step 3: salt layer gets eaten into a cavity. Step 4: the surface "crust" sags and collapses.
- Kiki narrates with a pointer, *thinking*, and gasps at the collapse, *shocked*.
- Notes: this is the most important explainer in the video. Give it time and slow motion.

**S34 - 8:35 - Character scene**
"Mineral Beach ... had to close in 2015 ... a tourist complex stands empty behind a fence."
- A beach sign with a big **CLOSED 2015** board. Then a group of empty buildings behind a fence, tumbleweed-like rolling ball. Reggie stands outside the fence, *sad*.

**S35 - 8:45 - Character scene**
"At least four people have fallen into them ... nature's revenge ... dangerous, but also magnificent."
- Warning sign icon (triangle with a hole symbol). Tess at the edge of a sinkhole, looking in, *amazed*, then steps back carefully.
- Notes: do not animate a character falling in. Keep it respectful.

### Chapter 6 - Stranger things under the surface (9:00 to 11:10)

**S36 - 9:05 - WaterTank (two layers)**
"For a very long time, the Dead Sea had two layers, like a drink with syrup at the bottom."
- A tall glass with a lighter top layer and a darker bottom layer. It turns into the lake cross-section.

**S37 - 9:25 - WaterTank (overturn)**
"in the winter of 1978 to 1979 ... The whole lake turned over and mixed."
- The top layer slowly darkens, then rolls down; the layers mix into one colour. Label **1978-79**.

**S38 - 9:45 - ParticleFall**
"...it snows. Salt snow."
- Under the surface, Kiki floats in a dive mask. Paper flakes drift down past her; she catches one, *amazed*.

**S39 - 10:00 - CrossSection (salt fingers)**
"...thin fingers of salty water slowly cool, sink into the colder layer..."
- Warm top layer in Tangerine tint, cool bottom layer in deeper Cobalt. Thin fingers grow downward from the boundary; where they enter the cool layer, flakes appear and fall.

**S40 - 10:25 - WaterTank (floor)**
"The floor of the Dead Sea is being covered by a growing layer of rock salt, right now."
- Lake floor in close-up with a white layer slowly thickening.

**S41 - 10:40 - Character scene (dive)**
"In 2011, scientists made the first diving expedition ... freshwater springs ... mats of microbes."
- Tess dives down with a mask. Craters on the floor with shimmering upward lines (springs). Around them a fuzzy green-teal carpet made of many tiny dots. Tess waves at them, *excited*.

**S42 - 11:00 - Character scene**
"So the Dead Sea is not completely dead..."
- One tiny microbe dot gets big googly eyes for half a second and blinks.

### Chapter 7 - Has this happened before? (11:10 to 13:10)

**S43 - 11:15 - Timeline (deep time)**
"So let's go back in time."
- Rewind effect: the background grid drifts backward fast, year counter spins back to "27,000 years ago".

**S44 - 11:25 - MapZoom + DepthGauge**
"Lake Lisan ... about 160 metres below sea level ... about 200 kilometres."
- Huge Cobalt lake fills the whole valley on the map, from the Sea of Galilee far to the south. Depth gauge marker jumps up to -160 m. Then the lake shrinks back to the Dead Sea shape.

**S45 - 11:55 - Character scene (drill)**
"In 2010 and 2011, scientists from six countries drilled..."
- A drilling platform on the water (simple shapes). Six small mixed-cast characters on deck. Tess pulls a long striped core out, layer by layer.

**S46 - 12:15 - CrossSection (core)**
"A thick layer of salt, around 45 metres, and on top of it, a layer of rounded pebbles."
- The core laid out horizontally like a ruler. A thick white salt band, then a band of round pebbles. Tess holds up one pebble, *shocked*. Text: **beach pebbles, middle of the lake**.

**S47 - 12:30 - Timeline**
"About 120,000 years ago ... the Dead Sea dried up almost completely ... rainfall ... about a fifth."
- Marker at **120,000 years ago**. A rain cloud icon shrinks to one fifth.

**S48 - 12:50 - Comparison (A vs B)**
"Back then, it was the climate ... Today, the rain still falls ... The water is just taken before it arrives."
- Left: "Then" with a tiny cloud and dry river. Right: "Now" with full rain clouds over the hills, but pipes branching off the river before the lake.
- Closing beat: "Lake Lisan: thousands of years" vs "Today's 45 m drop: about 55 years" as two counters.

### Chapter 8 - So will it disappear? (13:10 to 15:05)

**S49 - 13:15 - HookText**
"...will it eventually vanish completely?"
- Big question text. Stella looks into an empty lake bed, *worried*.

**S50 - 13:25 - Character scene**
"You may have seen headlines saying it could be gone by 2050..."
- A stack of generic headline cards reading "GONE BY 2050?" (no real outlet names). Kiki stamps one with **most research disagrees**.

**S51 - 13:40 - WaterTank (evaporation slows)**
"...the saltier water gets, the harder it is for it to evaporate."
- Drops on the surface try to float up but tiny Kiki-shaped salt icons hold onto them by the hand. Fewer and fewer drops escape.

**S52 - 14:00 - BarChart (balance returns)**
"At some point, the slower evaporation will exactly match the small amount of water that still flows in."
- The In and Out bars from S12 return. Out shrinks until it matches the small In bar. A balance icon clicks level.

**S53 - 14:20 - DepthGauge + Timeline**
"A 1998 study ... another 100 to 150 metres ... around 400 years ... 510 to 560 metres below sea level."
- Gauge marker slides from -440 down to a shaded band -510 to -560, tagged **model**. A time bar runs "1997 to about 2400".

**S54 - 14:35 - DepthGauge**
"A 2000 study ... about 500 metres below sea level."
- A second **model** tick at -500 m.

**S55 - 14:45 - Character scene**
"Not everyone is so sure ... it might go dry much sooner."
- Tess holds up the pebble again, *thinking*. The shaded band on the gauge gets a dotted line extending further down with a question mark.

**S56 - 14:55 - WaterTank (future)**
"...a smaller, deeper-sunk, even saltier lake ... surrounded by an even wider ring of cracked, sinking, dangerous land."
- Final future lake: smaller Cobalt pool deep in the basin, wide ring of dry ground dotted with holes. Stella, Reggie and Ollie stand at the old shoreline far above, *sad*.

### Chapter 9 - Can we save it? (15:05 to 16:55)

**S57 - 15:10 - BarChart**
"...roughly 800 million cubic metres ... only about an eighth of that."
- One long bar labelled "needed" with an eighth filled in Cobalt.

**S58 - 15:20 - MapZoom (pipeline)**
"In 2013 ... desalination plant in Jordan ... more than 160 kilometres north."
- Map from the Red Sea tip at Aqaba to the Dead Sea. A dashed pipeline draws north. Three generic characters (Reggie, Bo, Ollie) shake hands at a round table, labelled only with the three names: Jordan, Israel, Palestinian Authority.

**S59 - 15:40 - Character scene**
"Money problems, political tension ... algae blooms ... gypsum crystals."
- The dashed pipeline stops halfway. Thought bubbles over Tess: a green algae swirl and white crystal shapes, *worried*.

**S60 - 15:55 - Timeline**
"In 2021, Jordan dropped the plan ... Project Prosperity ... froze ... In early 2026 ... expired ... Aqaba ... not signed."
- Timeline 2013 to 2026 with markers: 2013 agreement, 2021 dropped, late 2023 frozen, early 2026 water deal expired. The Aqaba plant appears as an outline only, tagged **planned**.
- Notes: keep this neutral and factual. No blame on screen.

**S61 - 16:30 - Character scene**
"Bringing the Dead Sea back ... probably impossible. The realistic goal is to slow the fall..."
- The depth gauge marker slows, wobbles and stops. Drops crowd returns down the Jordan River in larger numbers. The three negotiator characters sit together again, *thinking*, then *happy*.

### Chapter 10 - The takeaway (16:55 to 17:35)

**S62 - 16:55 - Montage**
"...the water that used to feed it is now in taps, fields and evaporation ponds."
- Three quick shots: Ollie's glass, the green field, Bo's pond. Then all three shrink and line up as a stack labelled "added together".

**S63 - 17:15 - WaterTank**
"...until salt and physics slow it to a stop. ... how much we lose on the way down."
- The lake level slowly lowers to the model band and stops. Around the shore, small icons fade out one by one: beach umbrella, road, hotel, field.

### Chapter 11 - Outro (17:35 to 18:00)

**S64 - 17:35 - Character scene**
"The Dead Sea has nearly disappeared once before..."
- Stella floats once more on the lake, calmer, *neutral*, looking up at the sky.

**S65 - 17:45 - EndScreen**
"...what would you pick? Tell me in the comments."
- Two buttons: "More drinking water" and "Save the lake", with Ollie on one side and Stella on the other. Then the standard end screen layout.
