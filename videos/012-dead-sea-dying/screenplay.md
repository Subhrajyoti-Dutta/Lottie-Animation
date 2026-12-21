# 012 - Screenplay v2 (matches narration/script.md, scenes S01 to S71)

Rewritten 2026-12-21 with every rule in `docs/production/LESSONS-FROM-001.md`.
Format per scene: **picture** (what is on stage when the words start), **acts**
(each action and the word it lands on, in quotes), **in/out** (how cast enter and
leave), **morph** (the shape that carries the eye into the next scene).

## Casting

| Role | Cast | Notes |
|---|---|---|
| Visitor, our eyes on the lake | Stella | Beanie and bow |
| Diver, drill scientist, Steven Goldstein (name tag), Emi Ito (name tag) | Tess | Pointed hat; dive mask prop |
| Potash worker, Jake Ben Zaken (boat captain, name tag) | Bo | Cap |
| Hotel owner, payslip, Gidon Bromberg (name tag), Peleg Gottdiener (name tag) | Reggie | Striped bobble hat |
| Water user, Ollie the diver who can't sink, Zvi Ben-Avraham (name tag), Danny Ionescu (name tag), Eran Halfi (name tag) | Ollie | No hat |
| Salt explainer, Yael Kiro (name tag), Nadav Lensky (name tag), Ittai Gavrieli (name tag) | Kiki | Bow |
| Crowds (swimmers, tourists, drill crew of six) | Mixed cast at 40 to 60% | Random palette colours |

- Real people are played by a cast member wearing a small Paper name tag (name + role in Inter 500). The tag appears on the word of their name and leaves with them.
- **Props never get faces**: water drops, salt crystals, microbes, the sun, the lake are all faceless.
- No company logos, no flags, no real portraits. Countries on maps are labels only.

## Visual language

- Water Cobalt; salt Paper with a faint Lemon edge; dry ground a sandy tone derived from Tangerine toward Deep; groundwater a lighter Cobalt.
- **Depth gauge** (right edge, 0 to -600 m) is the visual thread: S08, S27, S54, S59, S61, S69.
- **Bank account bars** (In and Out) return in S13, S15, S58, S62.
- Estimates get the shared "estimate" badge (S23, S31 as "one person's view", S59).
- Living background: navy grid, slow particles; heat shimmer lines above the lake in chapters 1 to 4; underwater caustic ripples in chapter 6.

## Props needed (reuse shared first; else `props.tsx` as `x012_*`)

`x012_lakeSection` (cross-section with animated level and layers), `x012_depthGauge`,
`x012_groundSection` (sediment, salt layer, groundwater arrows, cavity, collapse),
`x012_saltSnow` (falling flakes in a band), `x012_ponds` (top-down evaporation ponds),
`x012_riverMap` (Jordan schematic with side pipes), `x012_drillCore`,
`x012_glass`, `x012_payslip`, `x012_hotel`, `x012_steps`, `x012_sinkhole`, `x012_boat`.
Final list depends on the shared catalogue in STATUS.md.

## Image candidates (only with a verified licence, via the orchestrator)

NASA Earth Observatory or Landsat views of the Dead Sea from different decades (S29). Draw it if the licence is unclear.

---

## 1. Hook

**S01** picture: lake surface across the lower third, heat shimmer, Stella already floating on her back, reading. acts: "floating" gentle bob; "can't sink" she tries to push down and pops back; "drops by about one metre" the whole water strip lowers one step and Stella drops with it, still reading; big number "-1 m / year" builds word by word. in: Stella is on stage from frame 1. morph: the water line becomes the shore line of S02.
**S02** picture: dry shore, Ollie walking right to left. acts: "opening into holes" ground cracks ahead of him, then a dark hole opens with a slow sag (no pop); "swallow a house" small house outline sits beside for scale; Ollie stops, shocked, shakes. in: Ollie walks in from the right edge. out: Ollie backs away off left. morph: the hole's dark ellipse shrinks into a flake for S03.
**S03** picture: underwater, caustic ripples. acts: "snowing" flakes start falling; "Salt" one flake grows and turns into a salt cube outline. in: Kiki swims down from the top, amazed, catches a flake.
**S04** picture: tall hotel on the left, pond water on the right. acts: "flood hotels" water line rises toward Reggie's sneakers, he steps back, worried; "proof" camera slow-pans down below the floor to a long core; "almost vanished" a pebble rolls out. in: Reggie walks out of the hotel door. morph: the pebble becomes the period of the title in S05.
**S05** picture: title text area, lake below. acts: "This is the Dead Sea" title builds word by word; "ten thousand years" a slow calm counter; "dying" the word sinks a little. Stella (carried from S01 frame position via the lake) floats in the lower right.
**S06** acts: "never disappear completely" Stella sits up, confused; "why is it dying" shrug; "Let's find out" she paddles off right. morph: the lake strip becomes the map outline in S07.

## 2. The Strangest Lake on Earth

Chapter card: soft pad swell.
**S07** picture: map already zoomed to the Levant. acts: "deep crack" a rift line draws along the valley; "Jordan, Israel and the West Bank" three labels fade in word by word.
**S08** picture: sea-level line across the screen, depth gauge on the right. acts: "440 metres" marker slides down; "Empire State Building" a generic stepped tower silhouette hangs upside down from sea level, tip to the lake; "lowest dry land" a pin drops on the shore; "close to 300 metres" the gauge extends below the surface.
**S09** picture: two glasses on a table. acts: "three and a half percent" small salt pile in the left glass; "thirty-four percent" right glass pile grows tall; "ten times" a ×10 tag. in: Kiki walks in from the left, points at each glass in turn.
**S10** picture: water tank side view and a kitchen scale. acts: "1.24 kilograms" scale counter 1.00 to 1.24; "tries to dive" Ollie jumps from the edge, goes under, "pops back up" feet first, confused. in: Ollie walks in from the right to the edge.
**S11** picture: the lake. acts: "No fish" fish outline, crossed; "No plants" plant, crossed; "No crabs" crab, crossed; "secret" a faint glow pulses once deep down (pays off in S46).
**S12** picture: lake cross-section. acts: "Rivers flow in" a stream of drops (faceless) enters left; "nothing flows out" right side wall, an X; "up" drops rise as wavy lines; "salt stays behind" tiny grains sink.
**S13** picture: In and Out bars. acts: "income" In bar fills Cobalt; "spending" Out bar fills; "balanced" both wobble at the same height while a year counter runs.
**S14** picture: river schematic, counter. acts: "1.3 billion" counter rolls; "half a million Olympic swimming pools" a grid of tiny pool icons fills row by row.
**S15** acts: "100 million" counter rolls down and about 92% of the pools drain away in a wave, staggered; the In bar shrinks.
**S16** picture: Reggie at a table with a payslip. acts: "1,300" payslip shows 1,300; "100" it shrinks; "rent stays the same" a rent bill stays big; "go broke" Reggie slumps, sad. in: Reggie walks in from the left and sits.

## 3. Who Turned Off the Tap?

**S17** picture: river schematic from S14 (carried). acts: "People needed it" small mixed crowd at both banks; "1950s and 60s" timeline ribbon starts at the top.
**S18** acts: "1959" timeline marker; "110-kilometre canal" a pipe draws on the east side from the Yarmouk; drops turn into it; "farms" green field rows grow.
**S19** acts: "1964" marker; "Sea of Galilee" lake at the top glows; "sends it south" a pipe draws west and south; "1.7 million cubic metres a day" counter beside it.
**S20** acts: "Other dams and pumps" small extra pipes; "Ollie needs drinking water" Ollie fills a glass from a tap, happy; "Farmers" field; "drank most of the river" only three drops reach the lake. in: Ollie walks in from the left to the tap.
**S21** picture: south end of the lake. acts: "potash" a fertiliser sack prop; "two companies" two labelled plant buildings (no logos); "two million tonnes" counter beside the Jordanian plant.
**S22** picture: top-down ponds. acts: "Pump" Bo pulls a lever, water flows in; "sun" sun prop pulses (faceless); "evaporates" water fades; "minerals stay" white crust grows. in: Bo walks in from behind the pump house.
**S23** picture: two bars, both with estimate badges. acts: "thirty-eight" left bar; "fourteen" right bar; "dispute" a "disputed" stamp; Bo shrugs, thinking; "main cause" river icon grows bigger than both.
**S24** picture: lake outline. acts: "late 1970s" label; "split the lake in two" the waist pinches; "dried out" south half turns sandy; "industrial ponds" pond rectangles draw in; "pumped from the north" arrow.
**S25** picture: pond cross-section, hotel on the shore. acts: "twenty centimetres" salt layer thickens with "+20 cm / year"; "the water rises" level rises; "creeps towards the hotels" Reggie steps back; "scoops the salt away" a small dredger prop scoops. in: Reggie (carried from S16 via a walk-on from the left).
**S26** picture: split screen. acts: "One end is shrinking" left level falls with a down arrow; "could flood hotels" right level rises; Stella walks in between, looks left then right, confused; "Welcome" she shrugs.

## 4. Watching a Sea Fall

**S27** picture: empty line chart, depth gauge. acts: each year lands on its word: "1930", "1970", "1997", "2008", "today"; "falling faster" the line's slope is highlighted; "45 metres" bracket.
**S28** picture: a 15-floor block beside the water. acts: "reach the roof" water at the roof, Stella waving from it; "pavement" water drains floor by floor.
**S29** picture: map. acts: "a third" old outline faint, new outline Cobalt, the lost third tinted.
**S30** picture: lake from above. acts: "swimmers" a row of small mixed-cast swimmers with mask ovals crosses; "Ten years earlier" a faint ghost row higher; "eleven metres" bracket between rows.
**S31** picture: shoreline with a pier. acts: "Jake Ben Zaken" Bo steers in on a small boat (rides in), name tag appears; "seven and a half metres" the pier extends as the water moves away; "one man's view" badge.
**S32** picture: steps. acts: "steps down to the water" water at the bottom step; "broken steps" steps crack, water gone; "long walk" Stella hops down and walks; "three kilometres" distance counter. in: Stella walks in from the top of the steps.
**S33** acts: "isn't safe" a crack runs across the ground in front of Stella; she freezes. morph: the crack becomes the first sinkhole of S34.

## 5. The Ground Bites Back

**S34** picture: wide shore. acts: "holes" several dark ellipses sag open one by one (staggered); "size of a room" room outline; "half a football field" pitch outline; "little warning" one opens quietly behind Stella, she turns, shocked.
**S35** acts: "six thousand" counter; dots spread along a shoreline map.
**S36** picture: ground cross-section. acts: "layers of salt" white band in the ground; "salty lake water sat on top" Cobalt above; "can't dissolve" a small X on arrows.
**S37** acts: "Yael Kiro" Kiki walks in from the right with a pointer, name tag; "fresh groundwater" light-blue arrows push in from the hills; "eats salt fast" the salt band thins into a cavity; "crust over a hollow pie" a pie prop with a hollow; "collapses" the surface sags slowly into the cavity (ease-in-out, 1 s, no snap).
**S38** picture: beach sign. acts: "Mineral Beach" sign; "close in 2015" a CLOSED board slides down; "Jake's boat tours" Bo walks past with an oar, sad; "tourist complex" fenced empty buildings.
**S39** acts: "roads and buildings" a road cracks; "tourism" a beach umbrella folds; "four people" a warning sign, no one falls.
**S40** acts: "Gidon Bromberg" Reggie walks in, name tag; "nature's revenge" quote text; "Ittai Gavrieli" Kiki walks in from the other side, name tag; "dangerous, but magnificent" she looks into a sinkhole, amazed, then steps back.

## 6. It Snows Salt

**S41** picture: a tall glass with two layers. acts: "two layers" light top, dark bottom; "never mixed" a ripple bounces off the boundary. morph: glass becomes the lake cross-section.
**S42** acts: "saltier and heavier" the top darkens; "sank" it rolls down; "turned over and mixed" one colour; label "1978-79".
**S43** acts: "can't hold all of it" grains appear in the water; "it snows" flakes start.
**S44** picture: warm top layer (Tangerine tint), cool bottom (deep Cobalt). acts: "heat escapes faster" small heat arrows leave the fingers; "Thin fingers" fingers grow down; "tiny crystals" flakes form where fingers meet cold water; "In winter" the whole tank tints cold and flakes fall everywhere.
**S45** acts: "Nadav Lensky" Kiki (carried) gets his name tag; "rock salt is growing" the floor layer thickens; "watch it happen" Kiki watches flakes land, amazed.
**S46** picture: lake floor, dim. acts: "divers" Tess swims down from the surface with a mask (enters from the top); "craters" floor craters; "fresh water bubbling up" shimmer columns rise; "Danny Ionescu" Ollie swims in beside her with a name tag; "carpets of microbes" a fuzzy teal carpet spreads (faceless dots).
**S47** acts: "very, very small" camera pushes slowly into the carpet; Tess waves at it, happy.

## 7. It Almost Died Before

**S48** acts: "go back in time" background grid drifts backward faster, a year counter spins back.
**S49** picture: valley map. acts: "much bigger lake" Cobalt fills the valley; "160 metres" depth gauge marker rises; "200 kilometres" length bracket; "shrank" lake retreats to today's shape.
**S50** picture: a drilling rig on the water. acts: "six countries" a crew of six small mixed-cast walks on deck; "forty days" day counter; "400 metres" the drill string lengthens.
**S51** picture: core laid out like a ruler. acts: "Tess finds" Tess walks along it; "45 metres thick" white band; "rounded pebbles" pebble band; "Beach pebbles" she holds one up, shocked; "Steven Goldstein" her name tag appears.
**S52** acts: "120,000 years ago" timeline marker; "dried up" the lake drains; "a beach" sandy floor; "a fifth" a rain cloud shrinks to one fifth.
**S53** picture: then and now comparison. acts: "the climate" left: tiny cloud, dry river; "rain still falls" right: full clouds; "taken before it arrives" pipes branch off; "Zvi Ben-Avraham" Ollie walks in with a name tag; "caused by people" text builds.
**S54** acts: "thousands of years" a long bar; "55 years" a short bar of the same height; depth gauge marker flickers between them.

## 8. Will It Disappear?

**S55** picture: three icons from earlier (tap, pond, sinkhole) line up as a recap. acts: each icon pulses on its word; "big question" they slide away one by one; Stella looks into an empty lake bed, worried.
**S56** acts: "myth" a "myth" badge; "gone by 2050" a generic headline card; "most research disagrees" Kiki stamps it.
**S57** picture: lake surface. acts: "Salt holds on to water" faceless drops try to rise and salt grains hold them back; "more and more slowly" fewer wavy lines rise.
**S58** acts: In and Out bars return; "match" Out shrinks to equal In; a balance icon levels.
**S59** picture: depth gauge large. acts: "1998 study" estimate badge; "100 to 150 metres" band shades -510 to -560; "400 years" time bar; "2000 study" second tick at -500.
**S60** acts: "Emi Ito" Tess walks in with a name tag, thinking; "much sooner" a dotted line extends below the band with a question mark.
**S61** picture: future lake cross-section. acts: "smaller, saltier lake" small pool deep down; "ring of cracked and sinking land" holes dot the ring; "won't" beach, road, farm and hotel icons fade one by one at the old shore; Stella, Reggie and Ollie stand at the old shore, sad.

## 9. Can It Be Saved?

**S62** acts: "800 million" a long bar; "an eighth" one eighth filled.
**S63** picture: map from the Red Sea to the Dead Sea. acts: "2013" marker; "Jordan, Israel and the Palestinian Authority" three labelled seats at a table, Reggie, Bo and Ollie walk in and sit; "piped north" a dashed pipe draws.
**S64** acts: "stalled" the pipe stops halfway; "algae blooms" thought bubble with a green swirl over Kiki; "gypsum crystals" white crystal shapes; "2021" marker, the pipe fades; "Eran Halfi" Ollie gets a name tag; "slow the drop, not stop it" two arrows.
**S65** acts: "Project Prosperity" a sun panel prop and a water drop prop trade places across a line; "late 2023" marker, both freeze (desaturate slowly); "expired" a document fades.
**S66** picture: Aqaba coast. acts: "November 2026" marker; "broke ground" a plant outline builds piece by piece; "end of 2030" label; "300 million" counter; "people's taps, not to refill the lake" arrow to a tap, a crossed arrow to the lake.
**S67** acts: "Peleg Gottdiener" Reggie with a name tag; "treasure" sparkle on the lake; "no sense of urgency" a clock that barely moves; "slow the fall" depth gauge marker slows and wobbles to a stop; "work together" the three characters stand together, happy.

## 10. Down, but Not Gone

**S68** acts: "taps, fields and evaporation ponds" three small scenes slide in, one by one; "Together" they stack; "drained a sea" the lake beneath them lowers.
**S69** acts: "sink for centuries" lake level slowly lowers to the model band and stops; "how much we lose" icons at the shore fade.

## 11. Outro (shared outro)

**S70** picture: Stella floating again, calm. acts: "nearly disappeared once" faint ghost of the dry ancient lake; "up to us" she looks at the viewer; "more drinking water / saving a famous lake" two choice cards, Ollie behind one, Stella behind the other.
**S71** shared outro: next video card "What if antibiotics stopped working tomorrow?", subscribe button, standard end screen.
