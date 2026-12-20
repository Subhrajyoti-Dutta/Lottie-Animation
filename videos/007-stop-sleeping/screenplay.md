# Screenplay: What happens to your body if you stop sleeping?

Scene by scene description of what is on screen. This becomes `scenes.json`
once the Phase 2 to 5 components exist. Times are estimates at about 155
words per minute and will be replaced by whisperX timings.

## Visual rules for this video

- **World:** the locked navy grid background. Nothing in this video changes
  the channel style.
- **Cast only:** Stella, Bo, Reggie, Ollie, Kiki, Tess, plus crowds of mixed
  shapes. No realistic humans, no photos of people.
- **Ollie is "the volunteer"** for the whole video. He is the viewer's
  stand-in, so the audience bonds with one face.
- **Reggie plays Randy Gardner** in the 1963 flashbacks, always with a small
  "1963" tag in the corner so viewers never confuse him with Ollie.
- **The Awake Clock** is this video's signature device: a rounded badge,
  top right, showing `HOURS AWAKE: 00` in Fredoka with fixed-width digits
  (Counter component). It ticks up between chapters and stays on screen
  during Ollie scenes. Hidden during flashbacks and studies.
- **Tiredness as a dial, not new art.** Ollie gets more tired using props
  that already exist on the character: eyelid coverage (0% to 60%), droop
  angle of the lids, slower blink, sagging arm pose. One small new variation
  is needed: soft dark half-moons under the eyes (Deep at 25%) from hour 24
  onwards. Flagged below.
- **Studies get a "Lab card":** a Paper-coloured card that slides in with
  the year, the subject (e.g. "39 people") and the finding as one big number.
  Same layout every time so viewers learn it, but each number is animated
  differently (counter, bar, split) so it never feels templated.
- **Animals** (rats, flies, mice) are shown as tiny simple icons built from
  the palette's shapes, never as cast members, so the cast never "dies" on
  screen. Flagged as new assets.

## New assets this video needs (to approve)

| Asset | Why | Effort |
|---|---|---|
| Under-eye half-moons on characters | Shows tiredness without new expressions | Small, one SVG path per eye |
| Hourglass with falling sand | Explains adenosine "sleep pressure" | Small, reusable in other videos |
| Simple rat, fruit fly and mouse icons | Animal studies | Small, flat icons in palette colours |
| Brain outline with highlightable regions (amygdala, prefrontal, thalamus, hippocampus) | Used 4 times | Medium, reusable in the brain forgetting video too |
| Car icon and road | Drowsy driving | Small |

---

## 0. Cold open (0:00 to 0:57)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 0.1 | "On the twenty-eighth of December, 1963..." | Black frame, a calendar page flips to **28 DEC 1963**. Grid fades in. | Reggie walks in from the left, "1963" tag, striped bobble hat, happy, bounce. | HookText, Character |
| 0.2 | "Eleven days later, he was given a simple test." | Day counter spins from 1 to 11. Reggie's lids drop to 55%, under-eye half-moons, slight sway. | Reggie: worried, droopy lids, motion: slow sway. | Counter, Character |
| 0.3 | "Start at one hundred, and count backwards in sevens..." | Big numbers pop above Reggie one at a time, in Fredoka: 100, 93, 86, 79, 72, 65. Each pop is slower than the last. | Reggie: thinking. | HookText |
| 0.4 | "And then he stopped..." | "65" hangs. A blinking cursor after it. Reggie's face goes blank (neutral, pupils drift off-centre). Hard silence for 0.5 s. | Reggie: confused, gaze drift. | HookText |
| 0.5 | "But when scientists kept rats awake, the rats did not." | Quick cut: a tiny rat icon on a small disc over water; the screen dims to Deep. | Rat icon. | ImageScene (vector) |
| 0.6 | "And there is a real disease..." | A brain outline; the thalamus glows Tangerine, then fades out. | None. | Brain asset |
| 0.7 | "So what actually happens to your body if you stop sleeping?" | **Title card**: WHAT HAPPENS IF YOU STOP SLEEPING? The "O" in STOP is an eye that blinks shut. | Ollie peeks in from the bottom of the frame, wide awake. | HookText |
| 0.8 | "It might be you, on six hours a night." | The camera pulls back from Ollie to a crowd of mixed shapes, all with half-closed lids, a "6 h" badge above the crowd. | Crowd generator, lids 35%. | Crowd |

## 1. The volunteer (0:57 to 2:25)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 1.1 | "Meet Ollie." | Spotlight on Ollie, centre stage. Name tag "OLLIE, VOLUNTEER". | Ollie: excited, wave. | Character |
| 1.2 | "Ollie is fictional. Please do not be Ollie." | A small Paper caption: "Thought experiment. Do not try this." Ollie gives a thumbs up; a Lemon "nope" stamp lands next to it. | Ollie: happy. | HookText (caption) |
| 1.3 | "We'll follow Ollie on the Awake Clock..." | The Awake Clock badge flies in to the top right, reading 00. | Ollie looks up at it. | Counter |
| 1.4 | "First, two forces are fighting over Ollie's brain." | Split screen. Left label PRESSURE, right label BODY CLOCK. | Ollie in the middle, looking left, then right. | Comparison |
| 1.5 | "...adenosine. It builds up..." | Hourglass appears next to Ollie's head; sand trickles into the bottom half. Label "adenosine" in Inter. | Ollie: neutral. | Hourglass asset |
| 1.6 | "Sleep is how your brain tips the hourglass over..." | Ollie lies down (closed lids), the hourglass flips, sand resets. Then Ollie pops back up for the experiment. | Ollie: happy then neutral. | Character |
| 1.7 | "this is how coffee works." | Bo walks in with a mug. Small Cobalt "plugs" on a brain outline get capped by little coffee-bean shapes. The sand keeps falling behind a curtain. | Bo: happy, holding mug. Ollie: thinking. | Brain asset, simple shapes |
| 1.8 | "The second force is your body clock." | A sun and moon wheel slowly rotates behind Ollie; a wavy line (alertness) rises at sunrise. | Ollie: neutral. | LineChart |
| 1.9 | "Pressure only goes up. The clock goes up and down." | Two lines on one chart: pressure, a steady ramp; clock, a wave. | None, chart full screen. | LineChart |
| 1.10 | "Let's start the clock." | Awake Clock starts ticking. Ollie cracks knuckles (glove wiggle). | Ollie: excited. | Counter |

## 2. Hour 17 to 19: drunk without a drink (2:25 to 3:42)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 2.1 | "Ollie wakes up at seven..." | Fast time-lapse: sun crosses, Ollie does day things (walks, eats, waves at Kiki). Clock races 00 to 19. | Ollie, Kiki cameo. | Counter, Character |
| 2.2 | "Ollie is not fine." | Freeze frame. Clock flashes 19. Lids at 20%. | Ollie: neutral, smiling. | Character |
| 2.3 | "In 2000, researchers in Australia tested thirty-nine people..." | Lab card: **2000 · Australia · 39 people**. Crowd of 39 small mixed shapes in rows. | Crowd. | Lab card, Crowd |
| 2.4 | "One time, they kept them awake... Another time, they gave them alcohol." | Two lanes. Left: a crowd under a moon. Right: a crowd with simple drink glasses. A scoreboard between them. | Crowd. | Comparison |
| 2.5 | "...as bad as, or worse than... 0.05 percent." | Big Counter: 0.00% climbs to **0.05%**. A gauge needle lands on "17 to 19 h awake". | None. | Counter |
| 2.6 | "...up to fifty percent slower." | Reaction race: two Ollies press a button when a light turns on; the tired one is half as fast. | Two Ollies: one rested (happy), one tired (lids 30%). | Comparison, Character |
| 2.7 | "...in some ways you were driving like you'd been drinking." | Ollie at a simple car wheel, slightly swaying, lane lines wobbling. Caption: "No drink needed." | Ollie: worried. | Car asset |

## 3. Hour 24: your brain starts sleeping without you (3:42 to 5:56)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 3.1 | "Seven a.m. Day two." | Clock hits 24 with a small bounce. Under-eye half-moons appear. | Ollie: lids 30%. | Counter |
| 3.2 | "Parts of Ollie's brain begin to fall asleep..." | Zoom into Ollie's head: a grid of tiny lights (neurons). A few switch off for a blink, then back on. | Neuron grid (dots). | Simple dot grid |
| 3.3 | "In 2011, scientists recorded single brain cells in rats..." | Lab card: **2011 · Rats**. A rat icon reaching for a sugar pellet. Neuron dots flicker off, and the paw misses. | Rat icon. | Lab card |
| 3.4 | "Then in 2017, a team in Los Angeles..." | Lab card: **2017 · 12 patients**. A brain outline with slow, wide waves rolling across it. | None. | Lab card, Brain asset |
| 3.5 | "...the very act of seeing a pedestrian slows down." | Road scene: Tess steps onto a crossing. The car's "vision cone" fills in slowly, like a loading bar. | Tess: shocked. Ollie in the car: lids 40%. | Car asset |
| 3.6 | "...microsleep. A few seconds where your brain is simply gone..." | Screen cuts to pure black for exactly 2 seconds with only the ticking clock sound. Then back. | None. | Transition |
| 3.7 | "...a hundred kilometres an hour. That's almost thirty metres every second." | Top-down road, a car moves along a ruler; "28 m" marked per second, 3 seconds = a whole block. | None. | ScaleCompare |
| 3.8 | "In 2018, a US road safety foundation..." | Lab card: **2018 · 700+ crashes**. Grid of 100 car icons: 1 to 2 light up (old estimate), then 9.5 light up (dashcam estimate). | None. | PieOrStack (icon grid) |
| 3.9 | "But then, around mid-morning... Ollie feels better." | Sun rises behind Ollie. Lids lift from 40% to 15%. Ollie stretches. | Ollie: happy. | Character |
| 3.10 | "This is the famous second wind." | Chart from 1.9 returns: the clock wave peaks, masking the ramp. A dashed line shows the pressure still climbing. | None. | LineChart |

## 4. Hour 24 to 36: the emotional brain loses its brakes (5:56 to 9:00)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 4.1 | "Ollie has been awake for about thirty hours..." | Clock: 30. A loading spinner above Ollie's laptop; Ollie stomps. | Ollie: angry, stomp. | Character |
| 4.2 | "...the amygdala. Think of it as your emotional alarm." | Brain outline. The amygdala lights up Flamingo as a small alarm bell. The prefrontal area is a calm Cobalt glow labelled "manager". | None. | Brain asset |
| 4.3 | "In 2007, researchers kept a group of young adults awake..." | Lab card: **2007 · 35 hours awake**. Two brains side by side: rested and tired. | None. | Lab card, Comparison |
| 4.4 | "...more than sixty percent more strongly." | Bar chart: rested 100, tired 160+. The tired alarm bell rings and shakes. | None. | BarChart |
| 4.5 | "...the person in charge of turning it down stopped picking up the phone." | Tess as the "manager" at a desk; a phone rings and rings; Tess is asleep on the desk. (Reggie is kept for Randy only.) | Tess: lids 100%, sleepy. | Character |
| 4.6 | "Meanwhile, Ollie is hungry." | Ollie's stomach area glows; food icons orbit (crisps, cake, a sad salad that floats away). | Ollie: excited, staring at food. | Character, simple icons |
| 4.7 | "Leptin says I'm full. Ghrelin says feed me." | Two tiny signs on sticks: "I'M FULL" held by Kiki, "FEED ME" held by Bo. | Kiki: neutral. Bo: excited. | Character |
| 4.8 | "...dropped by eighteen percent... rose by twenty-eight percent." | Kiki shrinks by 18%; Bo grows by 28%. Numbers count on screen. | Kiki: sad. Bo: excited. | Counter, ScaleCompare |
| 4.9 | "...your hormones voted for it." | A ballot box; Bo drops in a "CRISPS" vote. | Bo: happy. | Simple icons |
| 4.10 | "In 2018, scientists at the US National Institutes of Health..." | Lab card: **2018 · 20 people · 1 sleepless night**. Brain outline, hippocampus area tinted with a few small Grape dots (amyloid). | None. | Lab card, Brain asset |
| 4.11 | "...about five percent..." | Counter: +5%. Dots increase slightly, not dramatically. | None. | Counter |
| 4.12 | "So, does one all-nighter give you Alzheimer's? No." | Big "NO" in Fredoka. Small caption: "Small study. Cause unclear." | Stella shakes her head, holding a clipboard. | HookText, Character |
| 4.13 | "In 2013, a famous study in mice..." | Lab card: **2013 · Mice**. Brain cells as circles; during "sleep", gaps widen and blue water flows through, carrying dots away. | Mouse icon. | Lab card |
| 4.14 | "But in 2024, another team... the opposite." | Same animation runs in reverse: flow slows by 30%. A "VS" splits the two. | None. | Comparison |
| 4.15 | "...they're ahead of the science." | Stella and Tess argue gently on either side of the "VS", each holding a paper; a question mark floats between. | Stella: thinking. Tess: confused. | Character |
| 4.16 | "And remember: so far, Ollie has only missed one night." | Back to Ollie. The Awake Clock zooms to centre, reading 35, then a small "NIGHTS MISSED: 1" tag drops under it. Ollie gulps. | Ollie: worried, lids 40%. | Counter, Character |

## 5. Day 2 to 3: the walls start breathing (9:00 to 10:25)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 5.1 | "Night two. Ollie has been awake for forty hours." | Clock: 40. Room is darker (background dims 20%). Ollie's lids 50%, sway. | Ollie: worried. | Counter |
| 5.2 | "In 2018, a team reviewed twenty-one studies..." | Lab card: **2018 · 21 studies · 760 people**. Timeline bar appears: 24 h, 48 h, 72 h, 90 h. | None. | Timeline |
| 5.3 | "...shapes move slightly. Colours seem off." | The grid lines gently ripple. A particle drifts the wrong way. | Ollie: confused, look around. | Background (ripple variant) |
| 5.4 | "...watching themselves from the outside." | A faint, semi-transparent second Ollie floats behind Ollie. | Ollie + ghost Ollie at 30% opacity. | Character |
| 5.5 | "Between about two and four days..." | Timeline marker moves to 48 to 90 h. Small shapes appear at the edges and vanish when Ollie turns to look. | Ollie: shocked. | Timeline, Character |
| 5.6 | "...delusions, beliefs that are clearly not true..." | Timeline marker past 72 h. Ollie points at an empty corner, certain. | Ollie: angry, point. | Character |
| 5.7 | "Ollie might feel a hat on Ollie's head that isn't there." | A dashed outline of a beanie flickers on Ollie's head. Ollie pats his head. | Ollie: confused. | Character (hat prop, dashed) |
| 5.8 | "Might be sure the walls are slowly breathing." | The background grid slowly scales in and out like breathing. (Very slow, low amplitude, to stay calm.) | Ollie: worried, shake. | Background (breathing variant) |
| 5.9 | "Which brings us back to our seventeen-year-old." | Ollie's frame slides out; Reggie with the "1963" tag slides in. | Reggie. | Transition |

## 6. Days 4 to 11: Randy's story (10:25 to 12:18)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 6.1 | "His name was Randy Gardner." | Name card: RANDY GARDNER, 17, SAN DIEGO, 1963. Map pin drops on San Diego. | Reggie: happy. | MapZoom |
| 6.2 | "...a project for the local science fair. Two friends took turns watching him..." | A science-fair board reading "HOW LONG CAN YOU STAY AWAKE?". Bo and Tess stand either side with a stopwatch and a notepad. | Bo: excited. Tess: thinking. | Character |
| 6.3 | "Local reporters... drove down to San Diego to watch." | MapZoom: a dotted line drives from Stanford to San Diego. Stella arrives with a clipboard (playing the scientist). | Stella: excited. | MapZoom, Character |
| 6.4 | "A Navy medical officer, John Ross..." | Kiki enters with a small medical cross badge. | Kiki: neutral. | Character |
| 6.5 | "By day three, Randy felt sick..." | Day badge: DAY 3. Reggie looks queasy: hand on belly, sad face. | Reggie: sad. | Character |
| 6.6 | "...mood swings... paranoia, and hallucinations." | Day badges flip 4, 5, 6, 7. Each day Reggie's expression changes: angry, worried, confused, shocked. | Reggie. | Timeline |
| 6.7 | "Physically, he seemed fine... basketball and pinball." | Reggie and Stella shoot hoops; a pinball machine flashes. Reggie misses most shots but keeps going. | Reggie: tired but happy. Stella: happy. | Character |
| 6.8 | "On day eleven came the counting test." | Callback to 0.3 and 0.4: 100, 93, 86, 79, 72, 65, stop. Same framing as the cold open. | Reggie: confused. | HookText |
| 6.9 | "...after two hundred and sixty-four hours..." | Counter: 264 HOURS. Reggie falls asleep standing up and tips gently onto a cloud-shaped pillow. | Reggie: lids 100%. | Counter, Character |
| 6.10 | "He slept for fourteen hours and forty-six minutes." | A clock spins 14:46. Z letters float up. | Reggie asleep. | Counter |
| 6.11 | "...Guinness World Records stopped accepting attempts..." | A trophy icon with a big Paper "X" over it. Caption: "late 1990s". | None. | Simple icons |
| 6.12 | "...developed insomnia... karmic payback." | Older Reggie (same character, grey woolly hat) lying awake, eyes open, night window. Caption: "Cause unknown." | Reggie: worried. | Character |

## 7. Can you actually die from no sleep? (12:18 to 14:59)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 7.1 | "We can't test this on humans..." | Ollie's Awake Clock appears, then gets covered by a "NOT ALLOWED" label. Ollie looks relieved. | Ollie: happy. | Counter |
| 7.2 | "...researchers in Chicago kept rats completely awake..." | Lab card: **1980s · Chicago · Rats**. Diagram: small disc above water; disc rotates when the rat nods off. | Rat icon. | Lab card |
| 7.3 | "They ate more food... still lost weight." | Two bars: food in (up), body weight (down). | None. | BarChart |
| 7.4 | "...burning energy at about twice the normal rate." | A flame icon doubles in size. Counter: x2. | None. | Counter |
| 7.5 | "...extremely hot spots, in one test over fifty degrees Celsius..." | Thermometer climbs to 50 °C. | Rat icon moves toward the heat. | Simple icons |
| 7.6 | "...within about two to three weeks, they died..." | Calendar: day 14 to 21 shaded. The rat icon fades out quietly. No gore. | None. | Timeline |
| 7.7 | "The scientists never found a clear cause of death." | A big question mark. Stella with a magnifying glass searches, finds nothing. | Stella: confused. | Character |
| 7.8 | "...a team at Harvard tried to solve the mystery, this time in fruit flies." | Lab card: **2020 · Harvard · Fruit flies**. A line chart: survival of tired flies drops from day 10 to 20; normal flies continue to day 40. | Fly icons. | Lab card, LineChart |
| 7.9 | "It was in the gut." | Zoom into a fly's gut (simple shape). Small Tangerine sparks (ROS) build up. | None. | Simple shapes |
| 7.10 | "...fed certain antioxidants, they lived almost normal lifespans." | The tired-fly line on the chart rises back toward normal. | None. | LineChart |
| 7.11 | "Before anyone runs to buy supplements..." | Bo running toward a shop with a basket; Tess holds up a STOP sign. Caption: "Flies and mice only." | Bo: excited. Tess: angry (playful). | Character |
| 7.12 | "...fatal familial insomnia." | Brain outline; thalamus glows Tangerine. Label: "thalamus". Gentle, serious music shift. | None. | Brain asset |
| 7.13 | "First, it becomes hard to fall asleep. Then harder..." | A row of moons, each smaller than the last, until the last one is empty. | None. | Simple shapes |
| 7.14 | "...we cannot say that lack of sleep alone is what kills." | Caption: "The disease damages many parts of the brain." | None. | HookText (caption) |
| 7.15 | "...how long could a healthy human survive with zero sleep? We don't know." | Ollie's Awake Clock showing "??". Ollie shrugs. | Ollie: confused, shrug. | Counter, Character |

## 8. The twist: the slow version (14:59 to 17:06)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 8.1 | "Most of us are never going to stay awake for eleven days." | Reggie's 264 h counter shrinks and slides away. | None. | Transition |
| 8.2 | "In 2003, scientists in Pennsylvania took forty-eight healthy adults..." | Lab card: **2003 · 48 people · 14 days**. Four groups of shapes under signs 8 h, 6 h, 4 h, 0 h (3 nights). | Crowd. | Lab card, Crowd |
| 8.3 | "...as bad as people who had gone up to two full nights..." | The 6 h group walks over and stands next to the "0 h" group. A line chart shows their scores ending at the same level. | Crowd: lids 35%. | LineChart |
| 8.4 | "The six-hour group did not feel that bad." | Two lines: "how tired they felt" goes flat; "how they performed" keeps sinking. The gap between them is shaded and labelled "the trap". | None. | LineChart |
| 8.5 | "You get used to feeling tired. Your brain does not get used to being tired." | Ollie with a big smile but lids at 40% and under-eye half-moons, giving a thumbs up. Very slow push in. | Ollie: happy, tired. | Character |
| 8.6 | "...forty percent longer... blood sugar..." | Lab card: **1999 · 6 nights of 4 h**. A sugar cube icon takes 40% longer to fade. | None. | Lab card, Counter |
| 8.7 | "...over four times more likely to catch a cold..." | Lab card: **2015 · 164 people**. Two rows: sleeping 7 h+, 1 sneezes; under 6 h, about 4 sneeze. | Crowd: some with sad, sneeze pose. | Lab card, Comparison |
| 8.8 | "...on the Monday after the clocks spring forward..." | A clock hand jumps forward 1 hour. Bar chart of weekdays with Monday +25% and the rest of the week slightly lower. Caption: "Same total for the week." | None. | BarChart |
| 8.9 | "...adults need at least seven hours of sleep..." | A US map with states shaded from 30% to 46% (state data from the CDC page in S23). Caption: "Adults sleeping less than 7 h, 2022". | None. | MapZoom |

## 9. The takeaway and outro (17:06 to about 18:45)

| # | Narration (starts) | On screen | Cast and props | Component |
|---|---|---|---|---|
| 9.1 | "So here is what happens to your body if you stop sleeping." | Fast recap montage: Awake Clock flicks 19, 24, 35, 72, 264, each with its icon (drink glass, flickering neurons, alarm bell, breathing grid, rat). | Ollie in each. | Timeline |
| 9.2 | "But there is good news too." | Sunrise. The background brightens slightly. | Reggie wakes up, stretches. | Character |
| 9.3 | "Sleep isn't wasted time... maintenance your body cannot skip." | The hourglass from 1.5 flips and resets. | None. | Hourglass asset |
| 9.4 | "So, Ollie. You can go to bed now." | Ollie falls asleep on the spot, smiling; the Awake Clock resets to 00 and turns off. | Ollie: lids 100%, happy. | Character |
| 9.5 | Outro | End screen with space for two videos and subscribe. Cast stands in a row; Ollie is asleep at the end of the row. | Full cast. | EndScreen |

---

## Thumbnail concepts (for later)

1. **"DAY 11"**: Ollie, extreme close-up, lids at 60%, under-eye half-moons,
   pupils pointing in slightly different directions; a big Awake Clock
   reading 264 h. Text: **DAY 11**.
2. **"NO SLEEP"**: split image. Left: rested Ollie, happy. Right: same
   Ollie, tired, with the breathing grid behind him. Text: **NO SLEEP**.

## Title options (for later)

1. What Happens to Your Body If You Stop Sleeping?
2. What 11 Days Without Sleep Does to You
3. Your Body With Zero Sleep: Hour by Hour

All three match what the video delivers.
