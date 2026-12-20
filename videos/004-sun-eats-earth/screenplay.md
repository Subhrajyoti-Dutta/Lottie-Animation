# 004 - The Sun Will Eat Earth: screenplay

Status: draft v3 (after three self-review passes, see `review-notes.md`).
Scene ids (SC01 to SC42) match the cues in `script.md`. Durations are
estimates at 155 words per minute; whisperX timings will replace them.
This file becomes `scenes.json` in Phase 5.

## Big idea: the Time Elevator

The whole video is one ride in an elevator through the future. Every floor
is a point in time. This gives the video its own structure (not reused by
any other video), a repeating "Ding" beat that resets attention every one
to four minutes, and a very cheap set to animate.

**The elevator set (built once, reused in every floor scene)**
- Two sliding doors in Grape with an inner shade, closing from the sides.
- Above the doors, a floor panel: a `Counter` in Fredoka reading
  "YEARS FROM NOW: 0" and rolling up to each floor's number.
- Inside: a handrail and a single round call button in Lemon.
- "Ding": the panel light flashes Paper, doors slide open in 12 frames,
  and the scene behind them is the "window".
- Going up: doors close, the panel counter rolls, a gentle vertical
  shake (2 px) for 1 second. No 3D, no blur.

## Cast and props

| Who | Role in this video | Default expression |
|---|---|---|
| Ollie (blue circle) | The rider. Our stand-in viewer, curious, rides every floor | neutral, amazed |
| Bo (purple square) | The worrier. Reacts to bad news, asks "wait, really?" in bubbles | worried, shocked |
| Reggie (teal rectangle) | The scientist. Clipboard, points at charts, flags estimates | thinking |
| Kiki (yellow kite) | The optimist. Plans an escape to Titan | excited |
| Tess (orange triangle) | Elevator operator with a tiny cap. Presses the button | happy |
| Stella (pink star) | "I'm a star too!" Feels a bit too connected to the Sun | worried, sad, amazed |

Props (drawn in the channel style: flat, inner shade bottom-left, light from
top-right, no outlines):
- **The Sun:** a big flat circle prop with NO face (channel rule: only
  the cast have faces). Its colour shows its age: Lemon (today), Lemon
  mixed toward Paper (hottest), then Tangerine and finally Flamingo-red as
  a red giant. Size and colour do the acting; the cast react to it.
- **Earth:** a faceless globe, Cobalt with Aqua Mint continents and Paper
  cloud blobs. States: blue, browning, dry tan, glowing orange.
- **Moon:** small Paper circle with Grid-colour craters.
- **Uncertainty tag:** a small Paper label "ESTIMATE" or "MODEL" in Inter
  600, shown whenever the narration flags a rough number.
- **Source chip:** bottom-left, Inter 400, e.g. "ESA Gaia, 2022". Shown
  for every numbered claim (matches `sources.md`).

People are never drawn as humans. Crowds are mixed cast shapes.

## Scenes

Format: **id - duration - component** / characters / visual notes.

### 1. Hook

**SC01 - 0:23 - HookText + ImageScene**
- The Sun (red giant, Flamingo-red, huge, half off-screen right), Earth tiny.
- Text slams in: "7.5 BILLION YEARS". The Sun's edge slowly bulges toward
  Earth. Bo, small in the corner, covers his eyes.
- On "nothing left alive", Earth is already tan and dry: freeze-frame,
  then text "THE REAL DEADLINE IS CLOSER" with a record-scratch pop.

**SC02 - 0:43 - Elevator set**
- Ollie steps into the elevator (walk-hop). Tess in a little cap at the
  panel, waves (wave). Panel reads "YEARS FROM NOW: 0".
- On "a real star eating a real planet": a tiny preview window flashes the
  SC32 visual for 1 second (open loop).
- On "some numbers are rough": Reggie leans in from the side with the
  "ESTIMATE" tag, nods (bounce).

**SC03 - 0:06 - Channel sting**
- Standard "Behind the Questions" sting (shared component).

### 2. Ground floor: today

**SC04 - 0:15 - Elevator doors open, ImageScene**
- Ding. Doors open onto a calm blue Earth below and the Sun (Lemon) in
  the sky. Counter: "0 - TODAY".
- Text: "4.57 BILLION YEARS OLD". Source chip: ESA Gaia.
- On "It is neither": Ollie, who was leaning on the handrail
  relaxed, slowly straightens up (look around). Comic beat.

**SC05 - 0:34 - Counter + ScaleCompare**
- Cut-away diagram of the Sun: core in Paper, layers in Lemon/Tangerine.
- Counter 1: "600,000,000 TONNES OF HYDROGEN / SECOND".
- Counter 2: "4,000,000 TONNES TURN INTO ENERGY / SECOND".
- On "every second you've been watching": a running counter in the
  corner starts at 0 and climbs 4 million per second, kept on screen
  until SC08 as a running gag.

**SC06 - 0:24 - LineChart**
- Line chart "SUN'S BRIGHTNESS", y-axis relative to today = 100%.
- Line rises gently: +10% per billion years. Label "ABOUT +10% PER BILLION
  YEARS". Campfire icon fades in, then gets crossed out on "the opposite".
- Reggie points at the line (point).

**SC07 - 0:39 - LineChart (rewind) + characters**
- Chart scrolls left into the past: "4 BILLION YEARS AGO: ~75%".
- Young Earth appears as an icy white ball with a few blue patches.
- Bo, shivering in a woolly hat (shake), says in a bubble: "brrr?".
- Text: "FAINT YOUNG SUN PARADOX". Reggie shrugs (shrug) on "still arguing".

**SC08 - 0:01 - Elevator set**
- Doors close. Tess presses the button. "Going up." Counter rolls.

### 3. Floor one: one billion years

**SC09 - 0:22 - Elevator doors open**
- Ding. Counter lands on "1,000,000,000". The Sun is slightly bigger and brighter
  (Lemon mixed 15% toward Paper).
- Earth looks normal. Ollie looks around, then shrugs: "fine?".
- On "Rocks.": hard cut to a single grey rock with a dramatic zoom. Comic
  beat.

**SC10 - 0:41 - Diagram (thermostat loop)**
- Simple loop diagram with 3 arrows: "CO2 IN AIR" -> "RAIN" -> "LOCKED IN
  ROCK". A thermostat dial icon in the middle.
- On "planet warms up": a thermometer rises, the loop arrows spin faster,
  the thermometer drops back. Two cycles.
- On "every thermostat has a limit": the dial hits its end stop with a
  clunk; CO2 icon count in the air shrinks to 2 tiny dots.

**SC11 - 0:36 - Comparison (two studies)**
- A plant made of simple leaf shapes droops as CO2 dots vanish.
- Comparison layout: left "OLDER MODELS: ~1 BILLION YEARS", right "2024
  STUDY: UP TO ~1.6 TO 1.9 BILLION". A range bar between them labelled
  "SCIENTISTS DISAGREE". Tag: "MODEL".
- Reggie between the two panels, holding up the clipboard (thinking).

**SC12 - 0:51 - BarChart / dot run + LineChart**
- 400,000 tiny dots (drawn as a static dense grid that fills in quickly,
  not individual animations) with label "400,000 MODEL RUNS".
- Line chart "OXYGEN IN THE AIR": flat, flat, flat, then a cliff drop at
  "~1 BILLION YEARS (+/- 140 MILLION)". Tag: "MODEL".
- After the drop: a sky icon turns hazy orange-brown, the ozone layer
  (thin Paper arc) fades out. Text: "A WORLD OF ANAEROBIC LIFE".
- Bo, wearing a tiny snorkel prop, looks worried, then gives up (sad).

**SC13 - 0:34 - Diagram (feedback loop) + Earth**
- Earth ocean surface with wavy Paper steam lines rising.
- Feedback loop: "WARMER" -> "MORE VAPOUR" -> "TRAPS HEAT" -> back to
  "WARMER". Loop spins faster each cycle (3 cycles).
- Then: a water molecule icon floats up, splits into pieces at the top of
  the frame. Earth's blue shrinks slightly with each split.

**SC14 - 0:27 - HookText**
- Elevator interior. Ollie and Bo face camera.
- Text in stages: "THE SUN WON'T EAT US FOR BILLIONS OF YEARS" ->
  "BUT LIFE ENDS MUCH SOONER" -> "~1 TO 2 BILLION YEARS".
- On "turn up the heat a little": the Sun through the window pulses
  one shade brighter. Bo shocked.

**SC15 - 0:22 - ScaleCompare**
- Timeline bar. A tiny sliver at the left labelled "HOMO SAPIENS: ~300,000
  YEARS". The full bar "1,000,000,000 YEARS" extends off-screen, camera
  pans along it (parallax background).
- Text: "MORE THAN 3,000 TIMES LONGER".
- Crowd of mixed cast shapes on the sliver, waving. Doors close.

### 4. Floor two: three and a half billion years

**SC16 - 0:18 - Elevator doors open**
- Ding. Counter: "3,500,000,000". Earth is dry tan with cracked-ground
  pattern, no clouds. Tag: "ESTIMATE".
- Ollie's eyes go wide (amazed). Bo hides behind the handrail (shake).

**SC17 - 0:22 - LineChart (Sun temperature)**
- The Sun is at its whitest-yellow. Kiki puts on sunglasses (fun prop).
- Line chart "SUN'S SURFACE TEMPERATURE" rising to a peak at "SUN AGE ~8
  BILLION YEARS" then dipping. Source chip: ESA Gaia, 2022.

**SC18 - 0:39 - MapZoom-style diagram (Earth and Moon)**
- Earth on the left, Moon on the right. A tiny laser line bounces between
  them (one Paper line, 4 frames each way). Label "3.8 CM PER YEAR".
- Distance bar stretches. Label "+ ~130,000 KM (ROUGH)". Tag: "ESTIMATE".
- Reggie taps the "ROUGH" label twice (point).

**SC19 - 0:42 - Comparison + ImageScene**
- Two galaxy spirals (simple flat swirls in Grape and Cobalt, no photos
  needed). Old text "COLLISION CERTAIN?" gets crossed out.
- New text: "~50% WITHIN 10 BILLION YEARS" and "~2% HEAD-ON IN 4 TO 5
  BILLION". A coin flips (2D squash) and lands.
- Kiki catches the coin, celebrates (celebrate). Then on "Our Sun is a
  different story", the Sun behind her swells a little. Kiki freezes. Doors close.

### 5. Floor three: five to six and a half billion years

**SC20 - 0:15 - Elevator doors open**
- Ding. Counter rolls with a range: "5,000,000,000 TO 6,500,000,000".
- The Sun's colour starts to shift toward Tangerine and it flickers
  slightly, like a tired light bulb.

**SC21 - 0:33 - Diagram (core and shell)**
- Cut-away of the Sun: core fills with grey "ash" dots (helium), a bright
  Paper ring (hydrogen shell) moves outward.
- On "They puff up": the outer layers inflate with squash and stretch.
- Stella watches, hand on chest (worried): bubble "is that... normal?".

**SC22 - 0:31 - Comparison + Counter**
- Left "TODAY: ~6,000 K" (Lemon), right "RED GIANT: ~2,600 K"
  (Flamingo-red). The Sun swells while turning red.
- Counter: "x 2,700 BRIGHTER". Tag: "MODEL".

**SC23 - 0:29 - ImageScene (view from Earth)**
- Ground-level view on a cracked, glowing Earth. The red Sun fills half
  the sky, like a wall. Heat shimmer done as a slow wavy line overlay
  (cheap, no blur).
- Text: "HOT ENOUGH TO MELT ROCK". Tag: "ROUGH CALCULATION".
- Inside the elevator, everyone takes one step back. Doors close.

### 6. Floor four: the great escape attempt

**SC24 - 0:21 - Diagram (mass loss)**
- Ding. Counter rolls on (no number change needed, label "RED GIANT").
- The Sun puffs out rings of particles (Paper dots at 20% opacity drifting
  outward). A mass gauge on the side drops from "100%" to "~67%".

**SC25 - 0:22 - Diagram (orbits)**
- Top-down solar system: the Sun in the centre, orbit rings in Grid colour.
- As the gauge drops, Earth's ring grows to "UP TO 1.5x". Earth gets a
  tiny pair of running legs (comic) as it drifts outward.
- Bo cheers (jump). Bubble: "we're escaping!".

**SC26 - 0:27 - MapZoom (outer solar system)**
- Camera pans out past Jupiter and Saturn to Neptune ("30x EARTH'S
  DISTANCE"). A green band (habitable zone) races outward to "50 TO 70x".
- Small icy bodies in the band lose their frost (Paper sparkle fades).

**SC27 - 0:31 - ImageScene (Titan)**
- Titan: an orange hazy ball. Kiki arrives in a tiny rocket, plants a flag
  (celebrate), puts on swim goggles. Text: "WATER + AMMONIA COULD MELT".
- Tag: "SPECULATION". Reggie, small in the corner, shakes his head with a
  smile. On "the escape plan has a problem": Kiki pauses, looks back.

### 7. Floor five: seven and a half billion years

**SC28 - 0:30 - Diagram (tides)**
- Ding. Counter: "7,590,000,000". Tag: "MODEL".
- The Sun is huge and red with a bulge on one side that points at Earth. A
  dashed arrow pulls Earth backward. Earth's running legs slow, then it
  starts sliding inward along a spiral path.
- Bo's celebration freezes mid-jump (shocked).

**SC29 - 0:09 - Timeline**
- Mini timeline across the bottom: "MERCURY: -3.8 MILLION YEARS",
  "VENUS: -1 MILLION YEARS", "EARTH".
- Mercury (small grey) and Venus (pale yellow) slide into the Sun's edge
  one after the other with a soft "plop" and a little flare.

**SC30 - 0:23 - ScaleCompare**
- The Sun's edge reaches Earth's original orbit ring. Text: "~250x WIDER THAN
  TODAY". A tiny today-Sun icon next to the giant one for scale.
- Earth touches the glowing edge.

**SC31 - 0:29 - ImageScene (inside the red giant)**
- Earth drifts into a thick red fog of dots (particles, 30% opacity), slows
  down (drag lines behind it), glows orange, then white, then breaks into
  a few flat pieces that fade into the red.
- Elevator interior: all six characters silent, hats off (sad). Stella
  holds her bow. Hold 2 seconds of silence before the next line.

### 8. We've watched it happen

**SC32 - 0:34 - ImageScene + Counter**
- A star field. Text: "2023: CAUGHT IN THE ACT". A small Sun-like star and
  a Jupiter-like ball. The ball falls in, the star flashes, a counter
  "x100 BRIGHTER IN ~10 DAYS", then a dusty glow lingers.
- Label: "~12,000 LIGHT-YEARS AWAY". Source chip: MIT / Caltech, Nature.
- Optional: a licensed NASA/JPL illustration via ImageScene (check
  licence; NASA media is generally free to use with credit).

**SC33 - 0:11 - HookText**
- Quote card: "A similar fate will befall the Earth." Ollie looks straight
  at camera, gulps.

### 9. Or does it?

**SC34 - 0:24 - Diagram (survival line)**
- Orbit diagram with a dashed line "SAFE BEYOND ~1.15x" and Earth sitting
  at "1x". A small gap highlighted. Tag: "MODEL".
- Reggie measures the gap with a little ruler prop (thinking).

**SC35 - 0:31 - ImageScene (Halla)**
- A red giant star that shrinks back down, with a Jupiter-like planet still
  orbiting. Text: "HALLA: THE PLANET THAT SHOULDN'T EXIST".
- Two thought bubbles: "TWO STARS MERGED?" and "A BRAND NEW PLANET?".
  Big "?" at the end. Bo and Kiki each hold one bubble.

**SC36 - 0:20 - ImageScene (white dwarf + planet)**
- A tiny white dot (white dwarf) with a large banded planet orbiting at a
  distance. Label "3x EARTH-SUN DISTANCE".
- Split screen: our Jupiter labelled "PROBABLY SURVIVES" (green tick),
  Earth labelled "MOST LIKELY NOT" (Flamingo cross).

### 10. Top floor: after the meal

**SC37 - 0:29 - Diagram (helium flash)**
- Ding. Counter: "TOP FLOOR".
- The Sun's core flashes Paper ("HELIUM FLASH"), then the Sun shrinks to a
  medium orange ball, then swells again a bit less.
- Tess, at the panel, does a small "phew" shrug.

**SC38 - 0:32 - ImageScene (planetary nebula)**
- The Sun's outer layers drift away as soft concentric rings in Aqua Mint,
  Grape and Flamingo at low opacity, a glowing ring around a bright dot.
- Label: "GLOWS FOR ~10,000 YEARS". Second label (smaller): "OR A FAINTER
  SHELL? MODELS DISAGREE".
- Stella looks up at it, amazed, then smiles softly. Bubble: "pretty".

**SC39 - 0:16 - ScaleCompare**
- The white dwarf next to an Earth outline of the same size. Text: "HALF
  THE SUN'S MASS. EARTH-SIZED." Slowly dims over the scene.

### 11. The whole ride

**SC40 - 0:35 - Timeline**
- Doors open onto a full horizontal timeline. Ollie walks along it
  (walk-hop) as each milestone pops in with its year and an icon:
  today, oxygen crash and plants (range bar 1 to 2 billion), hottest Sun
  (~3.5 billion), red giant (5 to 6.5 billion), Mercury, Venus, Earth
  (~7.59 billion), white dwarf. Uncertain items carry the range bars.

**SC41 - 0:21 - Elevator set**
- Back to ground floor. Counter rolls all the way down to "0".
- The whole cast stands on a blue Earth under a friendly Lemon Sun.
- Text: "~1,000,000,000 YEARS OF LIVABLE EARTH LEFT". On "Let's not waste it",
  everyone celebrates (celebrate).

### 12. Outro

**SC42 - 0:19 - EndScreen**
- Elevator panel with floor buttons labelled with the floors from the
  video; text "WHICH FLOOR WOULD YOU VISIT?". Space for YouTube end
  elements on the right. Tess waves.

## New shared pieces this video needs

All are generic enough to live in `shared/`, not in the video folder:
- `ElevatorSet` (doors, panel with `Counter`, ding flash). Reusable as a
  "time travel" device in other videos, but use sparingly so videos do not
  look templated.
- `Sun` prop with age states, `Planet` prop (Earth, Mercury, Venus, Titan,
  gas giant), `OrbitDiagram`, `LoopDiagram` (feedback loops),
  `UncertaintyTag`, `SourceChip`.
- Small hand props: clipboard, ruler, sunglasses, snorkel, goggles, flag,
  rocket, operator cap.

## Footage and assets

- No stock footage needed. Everything is drawn.
- If a real image is wanted (SC32, SC35), use NASA/JPL or ESA images and
  check each file's licence. Credit them in the description.
