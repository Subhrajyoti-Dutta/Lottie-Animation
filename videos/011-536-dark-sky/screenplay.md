# Screenplay: The Year the Sun Went Dim (536 AD)

Video 011, Behind the Questions. **Version 4 (2026-12-21)**: rebuilt on the lessons from video 001
(`docs/production/LESSONS-FROM-001.md`). Scene ids match `narration/script.md` (S01 to S77).
Version 3 (shot list by timestamp) is replaced; its ideas are kept inside the scenes below.

## Rules for this video (from 001, plus this topic)

- **Acted out, picture first.** Every idea is an action by a cast member or a prop, landing on the word in quotes in the "Cue" column (the `cue()` word in make_scenes.py).
- **Real people are played by the cast with a name tag**: Reggie = Procopius, Bo = Cassiodorus, Stella = Michael Sigl (S42 only, tag "Michael Sigl, ice scientist"), Ollie = Michael McCormick (S05 only, tag "Michael McCormick, historian"). Michael the Syrian is shown as a book, not a person.
- **Recurring roles**: Ollie = detective host (magnifying glass), Tess = "Hold on!" fact-checker with a CHECKED stamp, Stella = ice scientist (lab coat, beanie), Kiki = tree-ring scientist (clipboard) and the farmer's daughter, Bo = Cassiodorus and the farmer (straw hat), Reggie = Procopius (tunic, scroll).
- **Props never get faces**: Sun, volcanoes, trees, ice, germs, coins, comet.
- **The dim-Sun look**: a flat Deep (`#070B1C`) overlay at 35% plus a pale, Cobalt-tinted Sun. It eases in over 2 s, never pops. On in the "536 years" scenes (ch 1 to 4, 8, 10 Scandinavia), off in labs, ice, modern scenes. It lifts slowly in S67 (the 640s) and fully in S77.
- **Living world**: navy grid drifts, dust particles float, the Sun disc breathes (scale 1.00 to 1.02 over 6 s), text arrives word by word.
- **Badges**: "estimate", "myth", "not proven", "debated", "idea" badges in Lemon with Ink text appear on the word.
- **No gore**: plague shown with map dots, a thermometer and worried faces only.
- **Transitions**: one shape morphs into the next, or a carried element glides on while the rest leave one by one. From chapter 2, cast are never the morph anchor.
- **Entrances are motivated**: walk in from the side they come from, peek from behind a prop, or ride in on a prop. Never fade in mid-stage, never scale-pop.

## Recurring devices

1. **Evidence Board** (own prop `x011_board`): cork-style flat panel, Paper pins, Flamingo string. Cards: WITNESSES (S18), TREES (S34), ICE (S43), WEAPON: VOLCANO (S45), SUSPECTS (S52), PLAGUE (S61), and the recap (S74). It is the anchor shape that many chapters morph from and into.
2. **Hold on!**: Tess walks in, raises a hand, a speech bubble "Hold on!" (text only, the narrator stays the only voice), then stamps CHECKED / NOT A MATCH / DISMISSED / NOT PROVEN.
3. **Timeline ribbon** (`x011_timeline`): thin ribbon along the bottom, 430 to 1820 with zoomable spans; a marker glides on it.
4. **Map** (`x011_map`): flat simplified Europe, Mediterranean and Asia; pins drop with a small settle (ease, no bounce cusp).

## Props needed (own `props.tsx`, prefix `x011_`, unless the shared catalogue has them)

`x011_sun` (normal/dim), `x011_scroll`, `x011_magnifier`, `x011_stamp`, `x011_board`, `x011_card`, `x011_map`, `x011_timeline`, `x011_icecore` (layered cylinder with a glowing band), `x011_drill`, `x011_treering` (rings draw outward), `x011_oak`, `x011_wheat` (green/gold), `x011_grainjar` (level animates), `x011_volcano` (3 sizes, plume), `x011_haze` (dot layer), `x011_sunbeam` (arrows that bounce), `x011_glass` (shards, 3 colours), `x011_comet`, `x011_scale` (balance), `x011_germ`, `x011_thermo`, `x011_coin` (gold flips to silver), `x011_furnace`, `x011_book`, `x011_die`, `x011_calendar`, `x011_lineup` (height-line wall), `x011_satellite`. Costumes: tunic, toga drape, straw hat, lab coat (reuse shared if present).

---

## 1. Hook (S01 to S06)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S01 | "steps outside" | A simple door frame stands at left; Ollie opens it and steps out into a navy field, stretching | Ollie walks out through the door (motivated) | Door slides off left; Ollie stays |
| S02 | "wrong", "Moon", "shadow" | Sun rises top-right, dim look eases in on "wrong". Ollie shades his eyes, lowers his hand and stares. A Moon outline glides next to the Sun and matches it on "Moon". His ground shadow fades from 75% to 15% on "shadow" | Ollie: neutral to confused | Moon outline glides away |
| S03 | "tomorrow", "next month", "about a year" | A calendar beside Ollie flips one page on "tomorrow", then months riffle on "next month", landing on a 12-page stack on "about a year". Ollie sits down on the grass | Ollie: confused to worried | Calendar morphs into a big "536" |
| S04 | "536", "Italy", "China", "failure of bread" | "536" in Fredoka shrinks to a corner label; the map unrolls under it. Pins drop on Italy and Constantinople (scroll icons), China (snowflake falls on a tiny field on "snow"), Ireland. On "failure of bread" an empty basket tips over and the words write in | none on stage (Ollie peeks in from the map's right edge on "Ireland") | Map pins fold into one pin, which grows into a quote frame |
| S05 | "worst year" | Quote card writes in word by word. Ollie, now with a small name tag "Michael McCormick, historian" and a book under his arm, nods on "worst year" | Ollie walks to the quote from the right | Name tag peels off Ollie; quote frame morphs into the Evidence Board |
| S06 | "detectives", "letters", "trees", "ice" | Evidence Board, empty with a big "?". Ollie pulls a magnifying glass from behind his back on "detectives". Three blank cards pin themselves on "letters", "trees", "ice" with tiny icons | Ollie: thinking to excited | Board stays (carried); cards fade one by one |

## 2. The Witnesses (S07 to S18)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S07 | "witnesses" | Ollie pins a card WITNESSES on the board | Ollie (carried) | Board slides left and shrinks to a corner |
| S08 | "Procopius", "Constantinople" | A road of little marching flags (the army as flags, not soldiers) crosses the stage; Reggie walks with them in a tunic, scroll under arm. Name tag "Procopius (6th century historian)" swings on. Map inset: Eastern Roman Empire tints Grape, a pin on Constantinople | Reggie walks in from the left with the flags | Flags march off right |
| S09 | "tenth year", "536" | A counter ticks 527 to 536 in fixed-width digits above Reggie's head on "tenth year", lands on "536" | Reggie: neutral, looks up at it | Counter shrinks into a corner label |
| S10 | "without brightness", "eclipse" | Reggie unrolls the scroll; the quote writes in. The Sun behind him dims further on "without brightness"; a soft eclipse disc slides partly across on "eclipse" and away | Reggie: worried | Scroll rolls back up |
| S11 | "movie trailer", "death" | Letterbox bars slide in; the quote appears in trailer type. Reggie's eyes go wide | Reggie: shocked | Bars slide out; Reggie walks off left |
| S12 | "exaggerate", "Cassiodorus" | Tess peeks in from the right edge with one eyebrow up on "exaggerate". Then Bo walks in from the right in a toga drape to a writing desk; tag "Cassiodorus (Roman official in Italy)". Map inset: Italy | Tess peeks and slips back out; Bo walks in | Desk stays |
| S13 | "bluish", "no shadows", "summer without heat" | Bo looks out a window: dim bluish Sun. His shadow is a thin wisp on "no shadows". Three small panels slide up one by one on each phrase: winter with no storm cloud, spring bud that won't open, summer Sun with a thermometer stuck low | Bo: confused | Panels slide down one by one |
| S14 | "Frost", "stored food", "same strange Sun" | Golden wheat in a window box gets a frost coat on "Frost". Bo opens a grain jar and pours bowls on "stored food". Split: Reggie walks back in on the left, both look up at the same Sun on "same strange Sun" | Reggie walks in from the left | Both walk off their sides |
| S15 | "China", "yellow dust" | Map glides back and pans east; frost and hail icons settle on China; yellow dots drift down on "yellow dust" | none | Map pans west |
| S16 | "Ireland", "539" | Map settles on Ireland; an old book opens; "failure of bread" glows; a second book stacks on it showing "536 to 539" | none | Books stack and close |
| S17 | "eighteen months", "fruit" | A thicker book labelled "Michael the Syrian, 1100s" opens: a dim Sun and a small clock showing a few hours; a hard green apple on "fruit" | none | Books glide to the four map pins |
| S18 | "pattern" | Map zooms out; Flamingo string joins the four pins. The string pattern lifts off the map and lands on the Evidence Board as the WITNESSES card | Ollie walks in from the right, amazed | Board carried |

## 3. Dimmed, Not Dark (S19 to S23)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S19 | "completely dark", "Tess" | A phone frame shows a generic headline (no real outlet): "SKY WENT BLACK FOR 18 MONTHS!" with a Myth badge. Tess walks in from the right, hand up, bubble "Hold on!" on "Tess" | Tess walks in | Phone slides away |
| S20 | "switch off", "dimmed", "veil" | Two skies side by side: left fully black labelled "Pitch black", right the dim Sun labelled "Dimmed". Tess crosses out the left on "switch off"; a thin veil slides over a bright Sun on "veil" | Tess: thinking | Left sky folds away |
| S21 | "wildfire smoke", "doesn't blow away" | Flat smoke bands drift across the Sun; a little wind icon puffs but the bands stay | Tess: worried | Smoke bands thin into a bar |
| S22 | "this whole year", "centuries later", "a year and a half" | The bar becomes two bars: "1 year (eyewitness)" and "18 months (written centuries later)". They merge into a shaded range on "a year and a half"; Tess stamps CHECKED: "About 1 to 1.5 years" | Tess stamps | Range bar morphs into a Sun icon |
| S23 | "sunlight", "plants", "people" | Chain builds left to right on each word: Sun → wheat → bread → Ollie eating (Ollie walks in from the right with a bread roll) | Ollie walks in; Tess walks off left | Wheat carried |

## 4. A Summer Without Heat (S24 to S30)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S24 | "colder" | The wheat stands in a field; a big thermometer grows up out of the ground beside it; its line drops on "colder" | Ollie (carried) shivers | Thermometer carried |
| S25 | "one and a half to two and a half", "jacket" | A bracket on the thermometer with "-1.5 to -2.5 °C, Europe, summer 536" and an Estimate badge. Ollie swaps a light jacket for a puffy one on "jacket", then shrugs | Ollie: confused | Jacket falls off; thermometer shrinks |
| S26 | "whole summer", "green", "hard", "fails" | A row of 90 small day squares cools one by one; wheat grows but stays green on "green"; apples stay small on "hard"; the field greys on "fails" | Ollie: worried | Field shrinks into a hemisphere |
| S27 | "more than two degrees", "two thousand three hundred" | A flat Northern Hemisphere disc tints Cobalt; Stella, with a tablet, walks in from the right; Estimate badge. Then a bar chart of decades: one bar drops far below the rest on "two thousand three hundred" | Stella walks in | Stella walks off; chart folds away |
| S28 | "farmer", "daughter", "supermarket", "grow" | A small hut and field. Bo walks out of the hut in a straw hat on "farmer"; Kiki follows on "daughter". A shop icon appears and gets crossed out on "supermarket"; Bo pats the soil on "grow" | Bo and Kiki walk out of the hut | Hut stays |
| S29 | "stored grain", "not better" | Bo opens the grain jar; its level drops. A calendar flips 536 to 537 on "not better"; the Sun stays dim; Kiki leans on Bo | Bo: sad, Kiki: worried | Grain jar morphs into a "?" |
| S30 | "What could dim the Sun" | The "?" lifts up to the Sun; Ollie walks in with the magnifying glass and squints at it | Ollie walks in from the left | "?" glides to the Evidence Board corner |

## 5. The Trees Remember (S31 to S34)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S31 | "spooky omen", "went cold", "Trees" | An old book closes with a flat dust puff; a "Case closed?" stamp hovers on "went cold". On "Trees" an oak grows up through the frame | Ollie: sad, then amazed | Oak carried |
| S32 | "tree ring scientist", "wide", "thin" | Kiki walks out from behind the oak with a clipboard; the trunk turns into a ring slice; a wide ring draws with a sun icon on "wide", a thin ring with a snowflake on "thin" | Kiki peeks from behind the oak | Slice carried |
| S33 | "year by year", "screaming", "542" | Rings draw outward fast with year ticks; the 536 ring is a hairline, zoom in on "screaming"; a smaller dip at 542 | Kiki: shocked | Slice glides to a map |
| S34 | "Alps", "Central Asia", "don't exaggerate", "who did it" | Ring icons pop softly onto the Alps and Central Asia. Kiki pins a TREES card next to WITNESSES. On "who did it" a silhouette card with a "?" pins itself | Kiki, Ollie happy; Ollie walks in from the right | Silhouette card grows into a snowy plateau |

## 6. The Ice Remembers (S35 to S45)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S35 | "time machine", "ice", "Stella" | Dim look lifts. A snowy plateau; an ice drill rises up; Stella walks in from the right in a lab coat and beanie on "Stella" and pats the drill | Stella walks in | Drill carried |
| S36 | "never melts", "squashed", "Drill down" | Cut-away of the ground: snow layers stack year by year and press into thin ice bands on "squashed"; the drill spins down and pulls up a long core on "Drill down" | Stella: excited | Core glides horizontal like a ruler |
| S37 | "Dust", "Pollution", "Sulfur" | Tiny icons appear inside the core on each word; one band glows Lemon with "S" on "Sulfur" | Stella: amazed | Band lifts out and becomes a plume |
| S38 | "erupts", "far above the weather", "droplets" | A volcano rises from the horizon, erupts; the plume climbs past a cloud line to a labelled band "upper atmosphere"; the plume breaks into dots on "droplets" | Ollie walks in at bottom right, watching | Dots spread into a haze layer |
| S39 | "bounces", "pale", "cools" | Sunbeam arrows hit the haze; most bounce back up on "bounces"; the Sun dims on "pale"; the ground tint cools to blue on "cools"; Ollie shivers | Ollie: worried | Haze dots fall |
| S40 | "fall out", "fingerprint" | Dots drift down onto an ice sheet; a new layer forms with a Lemon band on "fingerprint" | none | Layer becomes the timeline ribbon |
| S41 | "529", "near miss" | Timeline ribbon: a sulfur marker at 529 and a witness marker at 536 with a gap arrow between | Ollie: confused | Ribbon carried |
| S42 | "Michael Sigl", "774", "same time" | Stella walks back in wearing a tag "Michael Sigl, ice scientist (team leader)". A starburst crosses the sky on "774" and leaves a mark on a tree-ring slice and an ice core at once (dotted line between) on "same time" | Stella walks in; Kiki peeks from the right with the slice | Kiki and Stella high-five |
| S43 | "drifted", "536", "crime scene" | The core slides sideways until its 774 mark meets the tree's; the sulfur marker slides 529 → 536 and clicks onto the witness marker. Stella pins ICE on the board on "crime scene" | Stella, Kiki: excited | Ribbon carried |
| S44 | "540", "fifteen of the sixteen" | A second sulfur marker drops at 540. Then a grid of 16 snowflake squares; 15 light up with a tiny volcano on "fifteen" | Stella: amazed | Grid folds into the board |
| S45 | "Swiss Alps", "glass", "Volcanoes", "which volcano" | Map pin on the Swiss Alps; zoom into ice; tiny glass shards glint (flat Paper shapes). Board card "WEAPON: VOLCANO" on "Volcanoes". Ollie taps the "?" on "which volcano" | Ollie walks in from the left | Board morphs into a police-lineup wall |

## 7. The Suspects (S46 to S52)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S46 | "suspect keeps changing" | Lineup wall with height lines and three empty spots; Ollie paces in front with the magnifier | Ollie (carried) | Spot 1 lights |
| S47 | "Iceland", "close to Europe", "headlines" | A volcano slides into spot 1 on a little cart, tag "ICELAND (2018)". Map inset: Iceland next to Europe. A generic headline card "ICELAND VOLCANO BLAMED" | none new | Map inset closes |
| S48 | "moved again", "did not match" | Tess walks in from the right, "Hold on!". Stella walks in from the left with two glass shards under a magnifier; the shards turn to show they do not line up on "did not match". Tess stamps NOT A MATCH on Iceland, which rolls out | Tess and Stella walk in | Shards carried |
| S49 | "three", "Alaska", "eastern California", "not confirmed" | Shards sort into three coloured piles on "three"; map: dashed (not solid) pins in Alaska and eastern California; "Not confirmed" badge | Stella: amazed | Piles glide to spot 2 |
| S50 | "Ilopango", "431", "dismissed" | Volcano rolls into spot 2, tag "ILOPANGO, El Salvador (for 540?)". The timeline ribbon zooms out under it; its marker slides to 431 far left of 540 on "431". Tess stamps DISMISSED | Tess stamps | Volcano rolls out |
| S51 | "comet", "fun idea", "much stronger" | A small comet streaks into spot 3. A balance scale: the comet on one pan, stacked cards ICE + GLASS + TREES on the other; the scale tips slowly to the cards on "much stronger" | Ollie: thinking | Scale folds into the board |
| S52 | "in the north", "tropics", "Still unknown", "still working" | The board recaps: "536: north, outside the tropics, maybe several eruptions", "540: probably tropical". The silhouette card flips to "UNSOLVED" on "Still unknown". Stella and Kiki go back to microscopes on "still working" | Stella and Kiki walk off to the microscopes at the edges | Board carried |

## 8. The Second Punch (S53 to S55)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S53 | "footnote", "540", "547", "bounce back" | The board shrinks to a tiny footnote line labelled 536 on "footnote". The timeline returns: volcano icons at 536, 540, 547 (the last with a "possibly" badge); a temperature line drops at each one before it can recover | Ollie: shocked | Line carried |
| S54 | "fifteen years", "660", "Late Antique Little Ice Age", "agrees" | The line stays low across a 15-year bracket; three small icons join (wave, ice floe, a paler Sun); the bracket stretches to 660 with a "debated" badge on "agrees" | Kiki walks in from the right, thinking | Bracket shrinks |
| S55 | "kid", "worse" | Kiki and Bo as small kids in woolly hats under the dim Sun, growing a little taller over three slow dissolves of the background only; on "worse" the music drops and the scene darkens one step | Bo walks in beside Kiki | Kids walk off; the Sun glides into a map |

## 9. Then Came the Plague (S56 to S61)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S56 | "Pelusium", "Constantinople" | Map: a red dot at Pelusium on "Pelusium"; small ship icons carry dots along sea routes to Constantinople on "Constantinople" | none | Constantinople pin grows into a city outline |
| S57 | "Procopius", "fever", "buried", "ten thousand", "exaggerated" | Reggie (tag "Procopius") walks in with his scroll. A thermometer icon on "fever"; a "FULL" sign on a cemetery gate on "buried" (no bodies); a counter climbs to 10,000 on "ten thousand"; "His estimate" badge on "exaggerated" | Reggie walks in from the left | Counter morphs into a DNA helix |
| S58 | "DNA", "Yersinia pestis", "Britain to Spain to Germany" | Stella at a sequencer, the helix spins slowly; the germ (faceless) appears labelled *Yersinia pestis*; pins on Britain, Spain, Germany on each name | Stella walks in from the right | Germ carried |
| S59 | "Black Death", "two hundred years", "750" | An arrow from the germ to a label "Black Death, 1300s"; the timeline shows wave bumps from 541 to 750 | Ollie: shocked (walks in) | Timeline carried |
| S60 | "slow down", "hunger", "proven" | Tess walks in: "Hold on!". Two cards COLD ⇢ PLAGUE with a dotted arrow; an empty grain jar beside it on "hunger"; Tess stamps NOT PROVEN on "proven" | Tess walks in | Cards carried |
| S61 | "a third to half", "2019 study", "arguing" | Two bars: "Older books: 1/3 to 1/2" and "2019 study: much less damage found" with small icons (pollen, coin, simple grave marker, scroll); "debated" badge on "arguing". Board pins PLAGUE | Kiki with clipboard walks in | Board carried |

## 10. Ripples Across the World (S62 to S67)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S62 | "shake", "one extra pressure" | Map with empires as flat colour blobs that tremble gently on "shake"; one small weight icon presses down on "one extra pressure" | none | Map carried |
| S63 | each list item, "not proven" | Each item lights its place on the map as it is said: Eastern Roman Empire, Sasanian Empire, Asian steppe, Arabian Peninsula, Slavic-speaking lands, China. "Possible link" badge on "not proven" | Kiki points | Map carried |
| S64 | "blame", "lots of reasons" | Tess walks in: a weather icon gets a sticky note "not the only cause"; a cluster of cause icons (money, war, politics, disease, weather) circles one empire on "lots of reasons" | Tess walks in | Map pans north |
| S65 | "Scandinavia", "abandoned", "on the move" | Dim look back on. A snowy northern farm with no chimney smoke; footprints walk away from it on "on the move" | Ollie walks in from the left, worried | Footprints carried |
| S66 | "Fimbulwinter", "three winters", "only an idea" | Reggie as a storyteller opens a storybook: three snowy panels labelled Winter, Winter, Winter, no summer panel between; "idea" badge on "only an idea" | Reggie walks in with the book | Book closes into a coin |
| S67 | "640", "silver", "gold to silver", "busier" | Dim look begins to lift. The Alpine ice core returns; a lead line climbs at 640. A small furnace: ore in, silver bar and grey puff out on "silver". A gold coin flips to silver on "gold to silver". Coins multiply into a tiny market where Bo and Kiki trade on "busier" | Stella walks in to the core; Bo and Kiki walk in to the market | Coin carried |

## 11. Could It Happen Again? (S68 to S73)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S68 | "today" | The coin morphs into a modern globe with a satellite drifting around it | Ollie walks in, worried | Globe turns to Indonesia |
| S69 | "Tambora", "seventy thousand" | A volcano erupts on an island; a counter "70,000+" on "seventy thousand" (muted, respectful) | Ollie: sad | Plume becomes a calendar |
| S70 | "1816", "frosts", "Ireland" | Calendar "1816: the year without a summer"; frost creeps over a barn on "frosts"; a map pin on Ireland "40,000+" on "Ireland" | none | Calendar becomes a die |
| S71 | "one in six" | A six-sided die (dots, no face) tumbles slowly and settles with one side lit; "estimate" badge | Tess walks in, shocked | Die carried |
| S72 | "good news", "measure", "move food", "woefully underprepared" | Split: left 536 (scroll, grain jar), right today (satellite, thermometer chart, cargo ship) building item by item; then a quote card "woefully underprepared" with the source line | Stella walks in to the right side | Split closes |
| S73 | "warning label" | A warning sticker slaps gently (ease, no bounce) onto a "536" card | Ollie: thinking | Card glides to the board |

## 12. The Case So Far (S74 to S75)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S74 | "Witnesses", "Trees", "ice", "second eruption", "plague" | The full Evidence Board; a slow pan lights each card on its word | Ollie walks along the board with the magnifier | Pan ends on the UNSOLVED card |
| S75 | "several volcanoes", "still open" | The UNSOLVED card with three faint volcano outlines; Ollie turns to camera on "still open" | Ollie: thinking | Board recedes |

## 13. Outro (S76 to S77)

| Scene | Cue | Acted picture | Cast and entrance | Leaves into next |
|---|---|---|---|---|
| S76 | "what would you do first", "comments" | All six walk in one by one from both sides and stand in a row under the dim Sun, each holding an idea prop (grain jar, woolly hat, map, scroll, candle, notebook); a comment bubble bobs on "comments" | Cast walk in, staggered | Props lowered |
| S77 | "salty", "Subscribe", "keep asking" | The dim Sun brightens to full Lemon (dim look lifts completely); a small preview: a wave of the Dead Sea with Ollie floating on his back on "salty". Subscribe prompt on "Subscribe"; everyone waves on "keep asking" (shared outro) | Ollie floats in on the water | End card |
