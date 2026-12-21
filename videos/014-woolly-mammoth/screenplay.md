# Screenplay: Could we bring back the woolly mammoth?

Video 014 · Draft 4 (2026-12-21) · Scene ids match `narration/script.md`.
Rewritten with the lessons from video 001 (`docs/production/LESSONS-FROM-001.md`):
every idea is acted out, the action lands on its word, no empty stage, cast
entrances are motivated, shape-morph transitions, cast are `nokey` from
chapter 2 on, real people are played by cast members with name tags.

## Casting

| Role | Character | Look |
|---|---|---|
| The mammoth, later the mammoth-like calf | **Tess** | Mammoth costume: shaggy chocolate-brown fur poncho (zig-zag hem), cream curved tusks on a headband, short fur trunk over the nose area (smile stays visible), tiny round fur ears |
| Asian elephant | **Kiki** | Elephant costume: big grey ear flaps on a headband, short grey trunk, no fur |
| Ben Lamm (Colossal CEO) | **Bo** | Name tag "Ben Lamm · Colossal CEO", small briefcase |
| George Church; scientists in general | **Reggie** | Lab coat, goggles on forehead; name tag only when a named person speaks |
| Beth Shapiro (Colossal chief science officer) | **Stella** | Lab coat over her beanie, name tag "Beth Shapiro · Colossal" (S47 only if needed) |
| Critics (Tom Gilbert, the IUCN experts) | **Stella** | Clipboard; name tag "Tom Gilbert · geneticist" in S47 |
| The Zimovs (Sergey and Nikita) | **Reggie** and **Ollie** | Fur hats, name tags "Sergey Zimov", "Nikita Zimov" |
| The viewer's stand-in, asks the questions | **Ollie** | No hat |

Name tags: Paper pill under the character, Inter 600, 40 px clear of other text.

## Props (all faceless, flat, light from top-right)

Shared props first (check the STATUS.md catalogue). Video-only props go in
`props.tsx` as `x014_*`:

| Prop | Use |
|---|---|
| `x014_mammothCostume`, `x014_elephantEars` | Costume layers drawn over Tess and Kiki (body shape and face stay untouched) |
| `x014_mouseEars`, `x014_wolfEars` | Small ear headbands (and a golden wig / white tail) for tiny cast extras |
| `x014_dna` | Flat DNA ladder: two Paper rails, palette rungs; rungs flip colour with a soft pop-free scale (0.8 s ease) |
| `x014_scissors` | CRISPR scissors |
| `x014_egg`, `x014_cell` | Egg and cell icons, with nucleus and spindle states |
| `x014_book` | Book that tears into strips, then confetti |
| `x014_chromoglass` | Glossy glass tile with 28 chromosome pairs |
| `x014_permafrost` | Ground cross-section: snow layer (fluffy or packed), frozen soil with dark specks, grey gas puffs |
| `x014_womb` | Outline of a glass tank with a "not built yet" stamp |
| `x014_slider` | "Elephant ↔ Mammoth" slider with tick marks at 20, 100, 1,000 edits |
| `x014_scorecard` | Table that builds line by line with tags FACT, ESTIMATE, UNKNOWN, SPECULATION |
| Map, Timeline, Counter, BarChart, Gauge, DotGrid | Shared scene components |

Real public images: none needed. If the orchestrator's image library has a
licensed photo of a frozen mammoth calf (for example Lyuba) or the Wrangel
Island coast, S18 and S14 could use it with a credit; otherwise draw it.

## Scene list

Format: **id** · picture (what is on stage when the words start) · action on
the word · cast (expression, motion, entrance).

### 1. Hook

- **S01** · Lab bench with a soft lamp already lit · on "golden, woolly hair" three tiny cast extras with mouse ears and golden wigs climb up from behind a beaker and shake their hair · extras happy, bounce.
- **S02** · The mice stay; DNA ladder grows from the bench · on "on purpose" Reggie (lab coat) leans in from the right edge and snips with the scissors; three rungs flip colour · Reggie thinking → excited.
- **S03** · Bench morphs into a moonlit hill · on "dire wolf" three wolf-eared extras trot in from the left; on "Not everyone agrees" Stella peeks out from behind the hill with a raised brow · Stella confused.
- **S04** · Hill morphs into a wide snowy plain · on "thick fur, tiny ears" Tess walks in from the right in the mammoth costume; on "ten billion dollars" a Counter rises behind her to $10,200,000,000 and Bo (Ben Lamm tag) pops up from behind the counter's edge, nodding · Bo excited.
- **S05** · Counter morphs into a calendar page "2028" · on "pushed back" the page slides away and "2030s?" eases in · Ollie walks in from the left, shrugs.
- **S06** · Title card "Could We Bring Back the Mammoth?" built word by word above Ollie and Tess · Ollie looks up at Tess, amazed. Music swell in the pause after.

### 2. Meet the Mammoth

- **S07** · Chapter card already up; Tess stands centre · on "about the size of a modern elephant" a height ruler slides up beside her: "3 to 3.5 m", then "4 to 6 tonnes" · Tess happy, small weight shift.
- **S08** · Kiki walks in from the left in the elephant costume and stands next to Tess · on "closest living relative" a soft family-tree line links them · Kiki neutral, waves.
- **S09** · Close two-shot · on "Kiki's are big" Kiki flaps her ears; on "Tess's are tiny" Tess wiggles hers; on "loses heat" small wavy heat lines leave Kiki's ears, none from Tess · Kiki worried, small shiver.
- **S10** · Tess turns to camera · on "chocolate brown" the fur poncho darkens from a light brown sample to chocolate (0.8 s) · Tess proud.
- **S11** · Two clear tubes with red oxygen dots, labelled Mammoth and Elephant; snowflakes fall · on "in the cold" the Elephant tube's dots slow down while the Mammoth tube keeps flowing · Reggie points, excited.
- **S12** · Map of the Northern Hemisphere with a pale "cold grassland" area · on "Ice Age ended" green forest spreads inward and the pale area shrinks; faceless mammoth silhouettes walk across and thin out · label "Gone from the mainland: ~10,500 years ago".
- **S13** · Balance scale: "Climate" and "Hunting?" · on "main cause" the scale tips toward Climate · Stella and Reggie either side, Stella thinking, Reggie shrug.
- **S14** · Map pushes in slowly to the Arctic Ocean; pin on Wrangel Island · on "survived" three small faceless mammoth silhouettes stay on the island · label "~4,000 years ago: the last ones".
- **S15** · Timeline with two tracks: "Wrangel mammoths" ending ~2000 BC and "Great Pyramid built ~2560 BC"; the overlap glows on "still woolly mammoths alive" · Ollie jumps back, shocked (open mouth).
- **S16** · Ollie walks to centre, tapping his chin · on "why can't we just make one?" a question mark draws above him · Ollie thinking.

### 3. Why We Can't Just Clone One

- **S17** · Generic cinema screen (no film imagery); DNA drops into an egg · on "That's the myth" a "MYTH" badge stamps softly onto the screen · Ollie and Bo watch from seats, Bo excited then confused.
- **S18** · Ground cross-section, a faceless frozen mammoth calf silhouette in blue ice · on "skin, hair and even muscle" three labels arrive one by one.
- **S19** · Three-step diagram "Yuka · 28,000 years" → nucleus → mouse egg · Reggie (lab coat, tag "Kindai University team") carries the nucleus along the path with a pipette · thinking.
- **S20** · Egg close-up · on "signs of life" small sparks; on "structures" a spindle shape grows · Reggie excited.
- **S21** · Counter "cell divisions: 0" · on "Not once" the spindle fades · Reggie sad, takes off goggles.
- **S22** · A book on a stand · on "torn into smaller and smaller pieces" it tears into strips, then on "confetti" into confetti that drifts down · Ollie catches confetti, confused.
- **S23** · Confetti gathers into a molar icon · on "a million years old" Counter rises to 1,000,000+ years · label "Oldest DNA ever read (2021)".
- **S24** · Molar morphs into a skin patch · on "a kind of glass" it turns glossy; on "twenty-eight pairs" the chromosome grid draws in pair by pair · Reggie amazed.
- **S25** · Open book with a mammoth on its cover; arrow to an egg · on "not the same" a soft red cross on the arrow · Ollie nods.
- **S26** · Map pushes in to the Pyrenees; Tess walks in from the left wearing small ibex horns (no mammoth costume) · on "falling branch" she lowers her head, sad; a tiny vial labelled "skin cells" is set down by Reggie.
- **S27** · Timeline "2000 · 2003" · on "A baby ibex was born" a small baby version of Tess appears beside the vial with a gentle grow (no pop); on "died" it fades slowly · music dips; no fall or collapse.
- **S28** · Label "Extinct twice" · on "what are these scientists actually doing?" Ollie and Stella look at each other · Ollie shrug.

### 4. The Trick: Rewrite an Elephant

- **S29** · Kiki in the elephant costume stands on a small stage · on "change it" Reggie raises a giant pencil with an eraser · Kiki curious.
- **S30** · DotGrid of 1,000 squares beside Kiki and Tess · on "ninety-nine point six percent" 996 squares turn Aqua Mint, 4 stay Flamingo.
- **S31** · Push into one Flamingo square: it holds thousands of tiny dots · on "the few that matter" four dots light up with icons (hair, fat, ear, snowflake).
- **S32** · Text card "Colossal Biosciences · 2021 · Texas" · on "Ben Lamm" Bo walks in from the right with the name tag; on "George Church" Reggie walks in from the left with tag "George Church · Harvard".
- **S33** · Five-step track: Compare · Cells · Edit · Embryo · Pregnancy · Reggie in a chef's hat with a whisk (cooking-show joke) · on "compare" two DNA ladders slide side by side and mismatched rungs glow; "AI" chip icon blinks.
- **S34** · Step 2 lights · on "grow into anything" a glowing cell splits into heart, skin and hair shapes · label "2024: first elephant iPS cells".
- **S35** · Step 3 lights · on "tiny scissors" the scissors snip rungs, rungs flip colour one by one.
- **S36** · Step 4 lights · a small ball of cells grows on "embryo".
- **S37** · Step 5 lights · on "twenty-two months" Counter 0 → 22 months; label "Longest pregnancy of any mammal" · Kiki holds her back, tired.
- **S38** · Split: Kiki on the left, the womb tank outline on the right · on "doesn't exist yet" the "not built yet" stamp eases on · Kiki worried.
- **S39** · Tess walks in from the right in the mammoth costume with a tag "Elephant (edited)" · Tess confused, looks at her tag.
- **S40** · A second tag "Mammoth?" flips over the first on "calls it a mammoth" · Stella walks in from the left with crossed arms on "started arguing".

### 5. Woolly Mice and "Dire Wolves"

- **S41** · Lab bench; ten rungs with tiny trait icons · on "edited them" Reggie snips · label "March 2025".
- **S42** · Tiny mouse-eared extras climb out of a nest box; Counter "34 pups" · extras happy, bounce.
- **S43** · Thermometer with "Cold test: not yet" stamp · on "just a fluffy coat?" one mouse shivers while its hair stays fluffy · Stella with clipboard, thinking.
- **S44** · Quote card, word by word: "don't get us any closer to a mammoth" · Bo (Ben Lamm tag) shrugs beside it.
- **S45** · Spotlight on a moonlit hill · on "Romulus, Remus" two wolf-eared extras step into the light, then "Khaleesi"; name tags appear · label "April 2025".
- **S46** · DNA ladder · on "twenty edits" Counter 20; 15 rungs marked "dire wolf DNA", 5 marked "gray wolf versions" (as Colossal described it) · Reggie points with a stick.
- **S47** · Two speech bubbles: Stella (tag "Tom Gilbert · geneticist"): "It's a dog with 20 edits"; then a card "IUCN canid experts: not dire wolves" · Stella angry (low intensity).
- **S48** · Newspaper-style card "Investigation · Dec 2026" (generic, no masthead) · on "just five edits" the counter beside the pups eases from 20 to 5 with a "reported" badge.
- **S49** · Khaleesi extra sits a little apart, a small bandage on her side; on "never announced" an empty soft outline beside her fades · music dips; no graphic detail.
- **S50** · Two cards side by side: "The report: 5 edits, dog DNA" vs "Colossal: 9 to 28 edits" · Bo shakes his head, Stella taps her clipboard · label "Disputed".
- **S51** · The slider "Elephant ↔ Mammoth"; Tess stands on the slider · on "twenty", "a hundred", "a thousand" the handle moves and Tess gains fur in steps; on "no line in nature" the tick marks fade · Ollie thinking. Slow camera push. Key beat.

### 6. The Deadline That Moved

- **S52** · Calendar page "late 2028" with a small calf icon · Bo (Ben Lamm) presents it, happy.
- **S53** · Timeline counting back 22 months from 2028 to "early 2027" · Ollie with a calculator, thinking.
- **S54** · On "early 2030s" the calendar slides to "early 2030s" with an ESTIMATE badge; quote bubble from Bo: "Not 2036, but not 2030 either" · Bo worried, loosening collar.
- **S55** · BarChart: "first: ~60", "then: 65 to 85", "latest: 150+" (ESTIMATE badge) · Reggie unrolls a scroll that runs to the bottom edge and stops 60 px above it · Reggie shocked.
- **S56** · Six trait icons orbit Reggie like juggling balls (ears, tail, fat, metabolism, skin glands, blood flow) · Reggie juggling, worried.
- **S57** · Counter $10.2 billion (Jan 2025) → "$20 billion+?" with "reported, July 2026" · Bo celebrates.
- **S58** · Ollie walks in from the left, looks at the counter, then at Tess · on "hairy elephant" Tess shakes her fur · Ollie confused.

### 7. Why Bring It Back?

- **S59** · Permafrost cross-section already drawn · on "thaws" warm arrows come down; on "greenhouse gases" grey puffs rise from the specks.
- **S60** · Snowy grassland with a wooden park gate · Reggie and Ollie walk in from the right in fur hats with tags "Sergey Zimov", "Nikita Zimov" · both happy.
- **S61** · Cross-section returns · on "blanket" a fluffy snow layer; on "trample the snow flat" faceless horse, bison and reindeer silhouettes walk across and the snow packs down; the soil colour turns colder.
- **S62** · Gauge 0 to 100% · needle eases to 80% on "eighty percent"; ESTIMATE badge.
- **S63** · A "small print" scroll unrolls with three lines: "Computer model", "Horses, bison, reindeer", "~20x today's animals" · Stella reads with a magnifying glass.
- **S64** · Tess alone on a wide plain; on "decades" faceless mammoth silhouettes appear slowly far behind her, one by one · Tess sad, then hopeful.
- **S65** · Small Kiki (young elephant) with a soft shield over her · on "first dose" label "Vaccine trial, 2024" · Reggie happy.
- **S66** · Cards "Northern white rhino" and "Red wolf" ease in · on "flashy headline" Bo shines a spotlight on Tess while Reggie works at a bench in the shadow.

### 8. The Case Against

- **S67** · DotGrid: 100 dots = 100,000 Asian elephants (early 1900s); on "forty to fifty thousand" about 55 dots fade · label "Endangered"; ESTIMATE badge · Kiki worried.
- **S68** · Kiki holds a "22 months" calendar; on "not survive" small embryo icons fade one by one · Stella puts an arm on Kiki's shoulder, sad.
- **S69** · On the left a herd of elephant-costume extras walks off stage; on the right baby Tess (scale 0.5) in a small lab room · baby Tess sad, looks around.
- **S70** · Line chart: below 10 → ~300 → flat → 0, small red marks gather along it · on "same risk" five identical baby Tess copies appear in a row.
- **S71** · Map: the grassland is almost gone; then a balance scale "Mammoth project" vs "Living animals now" tips slowly · Stella bubble "a distraction".

### 9. So, Could We?

- **S72** · Ollie walks to centre; on "No" a big "NO" builds letter by letter; three reasons slide in under it · Ollie shakes his head.
- **S73** · On "Maybe" the "NO" morphs into "MAYBE"; Tess walks in, healthy and happy; "early 2030s" with ESTIMATE badge.
- **S74** · Scorecard builds line by line on each spoken label (FACT Aqua Mint, ESTIMATE Lemon, UNKNOWN Grape, SPECULATION Flamingo) · Ollie ticks each line.
- **S75** · Tess's tag reads "New animal, inspired by the mammoth"; on "headline" a generic headline card "Extinct animal is back!" and Stella's magnifying glass reveals "...mostly a modern animal".

### 10. Outro

- **S76** · Tess lifts off the tusk headband and fur poncho, grins; Kiki takes off her ears · both happy, wave.
- **S77** · Shared outro: next-video card (radio message to aliens) and subscribe button · all six cast wave.

## Checks this screenplay must pass (from 001)

- No stage is empty when the words start; chapter cards carry the first prop.
- Every entrance is a walk-in from a side, a peek from behind a prop, or a climb out of a box. No fade-in mid-stage, no scale pop.
- Big props keep a 60 px margin; text keeps 40 px clear of cast and props.
- Myths (S17) and disputed claims (S48 to S50) carry badges; estimates carry ESTIMATE badges.
- Sad beats (S27, S49, S69) are gentle: fades, no falls.
