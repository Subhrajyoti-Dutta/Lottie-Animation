# Screenplay: What happens to your body if you stop sleeping? (v2, 2026-12-21)

Rewritten for the lessons from video 001 (docs/production/LESSONS-FROM-001.md).
Scene ids match `narration/script.md` (S01 to S75). Each scene is one idea,
acted out, with the action landing on the word in **bold**. `make_scenes.py`
follows this table.

## Standing choices for this video

- **Ollie is the volunteer** for the whole story. Tiredness is shown with
  what the character already has: eyelid coverage (0 to 60%), slower blinks,
  heavier idle sway, droopier arm pose, plus soft under-eye shadows
  (`x007_eyebags`, a Deep 25% crescent prop placed under the eyes) from
  hour 24.
- **The Awake Clock** (`counter`, top right, "Hours Awake") stays on screen in
  every Ollie scene. It glides (carry-over) between scenes; it never pops.
- **Real people are played by the cast with lemon name tags:** Randy Gardner
  (Reggie, "1963" tag), Bruce McAllister (Bo), Joe Marciano (Tess), William
  Dement (Stella, clipboard), John Ross (Kiki, medical cross badge). The cast
  is generic per the character sheet, so the gender of the actor does not
  need to match.
- **Animals are props, not cast** (no faces): `x007_rat`, `x007_fly`,
  `x007_mouse`. They never "die" on screen; they fade to a dimmed outline.
- **Studies get a lab card** (rounded Paper card with year, who and one big
  number), each animated differently (counter, bar, split, icon grid).
- **Estimate badge** on: the Awake Clock times (S07) and the 28 m per second
  calculation (S23). **Myth stamps** on: "coffee gives you energy" (S09),
  "the second wind means you recovered" (S26), "one all-nighter gives you
  Alzheimer's" (S36).
- **Entrances:** every cast member walks in from the side they come from,
  peeks out from behind a prop, or rides in on one. No fades in mid-stage,
  no scale pops. Exits are walks off or carry-overs.
- **Transitions:** shape morphs or carry-overs (the hourglass, the clock, the
  brain outline and the car are the main carry-over shapes). From chapter 2,
  cast are `nokey`.
- **Music:** chapter beds; calm for 1 to 3, tense pulse for 4 to 6, warm
  "story" bed for 7, low and serious for 8, hopeful for 9 to 11.

## New props for `props.tsx` (prefix x007_)

| Prop | Use |
|---|---|
| `x007_hourglass` | Sleep pressure. Sand level is a 0..1 prop; can flip. |
| `x007_brain` | Side-view brain outline with regions that light up: amygdala, front (prefrontal), thalamus, hippocampus; optional neuron dots and slow-wave overlay. |
| `x007_rat`, `x007_fly`, `x007_mouse` | Animal study icons, flat, palette colours, no faces. |
| `x007_disc` | Rat disc over a shallow water tray, rotates. |
| `x007_eyebags` | Under-eye shadow crescents for tired cast. |
| `x007_food` | Crisps bag, cake slice, salad bowl icons. |
| `x007_hat_ghost` | Dashed outline of a beanie (hallucination). |

Shared props hoped for from the catalogue: car, road, map of the US, phone,
desk, trophy, basketball hoop, calendar page, thermometer. Anything missing
will be drawn in `props.tsx`.

---

## 1. Hook (S01 to S05)

| Scene | Action (word it lands on) | Cast | Props / notes |
|---|---|---|---|
| S01 | A calendar page on stage reads 28 Dec 1963 when the words begin. Reggie walks in from the left on "**seventeen-year-old**", name tag "Randy Gardner, 1963" slides up on "**San Diego**". He stretches, wide awake. | Reggie happy, walk then idle | Calendar, map pin "San Diego". |
| S02 | Calendar pages flip 1 to 11 (morph from S01's page). Reggie's lids drop, sway grows. Numbers rise above him one by one, each on its spoken word, each slower: 100, 93, 86, 79, 72, 65. | Reggie thinking, tired | Number text, word by word. |
| S03 | On "**stopped**" the 65 hangs with a blinking cursor; Reggie's gaze drifts off, slow confused shrug on "**forgotten**". Music drops out for half a second. | Reggie confused | Cursor. |
| S04 | The "65" morphs into a small disc over water; `x007_rat` on it, dims on "**did not**". The disc morphs into the brain outline; the thalamus glows Tangerine on "**disease**". | none | x007_disc, x007_rat, x007_brain. |
| S05 | Brain outline shrinks into the "O" of the title "What Happens If You Stop Sleeping?" (word by word). On "**six hours a night**" the camera pulls back from the title to a crowd of mixed shapes with half-lowered lids under a "6 h" sign. | Crowd, lids 35% | Title text, crowd. |

## 2. Meet the Volunteer (S06 to S11)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S06 | Chapter card. Ollie runs in from the right on "**Meet Ollie**", skids to centre, waves. On "**cartoon**" a small caption "Thought experiment. Don't try this." slides in under him; Ollie gives a thumbs up and Tess leans in from the left edge shaking her head on "**do not be Ollie**". | Ollie excited, Tess (peek) | Caption. |
| S07 | The Awake Clock rolls in from the top right edge on "**Awake Clock**" reading 00; estimate badge beside it on "**rough**". Ollie looks up at it. | Ollie neutral | Counter + estimate badge. |
| S08 | Split stage: left "Pressure", right "Body Clock". The hourglass rises from the floor on the left beside Ollie's head on "**pressure**"; sand trickles on "**piles up**"; Ollie lies down and the hourglass flips on "**resets**", then Ollie hops up. | Ollie neutral, lie down, hop | x007_hourglass. |
| S09 | Bo walks in from the left carrying a mug. Small plug shapes on a mini brain get capped by bean shapes on "**blocks**"; a curtain slides over the hourglass but the sand keeps falling behind it on "**still piling up**". Myth stamp "Coffee = Energy?" crossed out on "**It doesn't**". | Bo happy, Ollie thinking | Mug, mini brain, curtain, myth stamp. |
| S10 | The right half wakes: a sun and moon wheel turns slowly behind Ollie; on "**morning**" the sun rises and Ollie's lids lift. | Ollie happy | Sun/moon wheel. |
| S11 | Both forces become two lines on one chart (hourglass morphs into the rising line, the wheel into the wave). On "**start the clock**" the Awake Clock ticks for the first time; Ollie cracks his gloved knuckles. | Ollie excited | LineChart, counter. |

## 3. Drunk Without a Drink (S12 to S17)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S12 | Time-lapse: the sun crosses the sky, Ollie waves at Kiki who walks past, eats, reads; the clock races 00 to 19 in step with "**Midnight. One. Two.**" Ollie shrugs "fine". | Ollie, Kiki (walks through) | Sky, clock. |
| S13 | Freeze. Clock flashes 19. A slow push in on Ollie's smile; lids at 20%. | Ollie neutral | Camera push. |
| S14 | Lab card "2000 · Australia · 39 people". Two lanes: moon lane (crowd yawning) on "**awake**", glass lane on "**alcohol**", scoreboard between on "**compared**". | Crowd | Lab card, icons. |
| S15 | A gauge sweeps 0.00% to **0.05%** on "**0.05 percent**", label "17 to 19 h awake". A plain caption "EC recommended max for drivers". | none | Counter/gauge. |
| S16 | Reaction race: two Ollies at buzzers; the light turns on; tired Ollie presses later on "**fifty percent slower**". Gauge creeps to 0.1% on "**0.1 percent**". | Two Ollies (rested / tired) | Buzzers. |
| S17 | Ollie at a car wheel (car rolls in from the left with Ollie in it), lane lines wobble gently on "**driving like you'd been drinking**". Caption "No drink needed". | Ollie worried | Car, road. |

## 4. Your Brain Naps Without You (S18 to S26)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S18 | Clock hits 24 with a soft bounce on "**twenty-four hours**". Eye shadows fade in. Camera pushes into Ollie's head; the head shape morphs into the brain outline with a grid of neuron dots. A few dots blink off on "**fall asleep**". | Ollie tired | x007_brain dots, x007_eyebags. |
| S19 | The brain shrinks to a corner; `x007_rat` walks in from the right toward a pellet. Lab card "2011 · Rats". On "**switching off**" a cluster of dots goes dark. | none | Rat, pellet, dots. |
| S20 | The rat reaches; dots switch off; the paw misses on "**miss**". Repeats faster. | none | Rat. |
| S21 | Lab card "2017 · 12 patients". Slow waves roll across the brain on "**slowly**". Then a road: Tess steps onto a crossing from the right; the car's vision cone fills like a slow loading bar on "**seeing a pedestrian**". | Tess shocked, Ollie in car lids 40% | Car, crossing, vision cone. |
| S22 | On "**gone**" the frame dims to Deep for 2 seconds (smooth 0.4 s ease in and out, never a hard black), only the clock ticking. | none | Dim overlay. |
| S23 | Top-down road with a ruler; a car glides 28 m per second, three seconds cover a block; estimate badge "our calculation". | none | Ruler, car. |
| S24 | Lab card "2018 · 700+ crashes". Grid of 100 car icons: 9.5 glow Tangerine on "**nine and a half**", then 1 to 2 get a Paper outline on "**one to two percent**". | none | Icon grid. |
| S25 | Sun rises behind Ollie on "**mid-morning**"; lids lift from 40% to 15%; Ollie stretches on "**feels better**". The chart from S11 slides in from the right. | Ollie happy | Chart. |
| S26 | On the chart, the clock wave peaks and hides the rising pressure line; a dashed line shows pressure still climbing on "**still piling up**". Myth stamp "Second wind = recovered?" crossed out on "**You haven't**". | Ollie happy then worried | Chart, myth stamp. |

## 5. The Alarm Without Brakes (S27 to S39)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S27 | Clock 30. A loading spinner over Ollie's laptop; Ollie stomps on "**personal attack**". | Ollie angry | Laptop, spinner. |
| S28 | Ollie's head morphs into the brain outline; the amygdala lights Flamingo as a little bell on "**alarm**"; the front lights calm Cobalt on "**calm manager**". | none | x007_brain. |
| S29 | Lab card "2007 · 35 hours awake". Two brains side by side; the tired one's bell grows; bar chart 100 vs 160+ on "**sixty percent**"; the link line between bell and front fades on "**weakened**". | none | Bars. |
| S30 | Tess at a desk as "the manager" (walks in from the right, sits); a phone rings; Tess's head drops onto the desk on "**stopped picking up**". | Tess sleepy | Desk, phone. |
| S31 | Back to Ollie; food icons orbit his stomach; the salad drifts away on "**not for salad**". | Ollie excited | x007_food. |
| S32 | Kiki walks in from the left holding a sign "I'm Full", Bo from the right with "Feed Me", each raising it on their hormone's name. | Kiki neutral, Bo excited | Signs. |
| S33 | Kiki shrinks 18%, Bo grows 28%, counters on each word; on "**voted for it**" Bo drops a "Crisps" ballot into a box. | Kiki sad, Bo happy | Counters, ballot box. |
| S34 | Lab card "2018 · 20 people · 1 sleepless night". Brain outline returns (carry-over from S28). | none | Lab card. |
| S35 | Hippocampus tints; a few Grape dots appear, counter +5% on "**five percent**". Restrained, not dramatic. | none | Dots, counter. |
| S36 | Stella walks in from the left with a clipboard; myth stamp "One all-nighter = Alzheimer's?" crossed out on "**myth**"; caption "Small study. Cause unclear." | Stella thinking, head shake | Myth stamp. |
| S37 | Lab card "2013 · Mice". Brain cells as circles; gaps widen and blue water flows through, carrying dots away on "**flushed out**". | none | Mouse icon. |
| S38 | A "VS" splits the stage; the same animation on the right runs slower on "**opposite**". Stella and Tess on either side hold papers, a question mark floats between on "**still being fought over**". | Stella, Tess confused | VS. |
| S39 | The VS morphs into the Awake Clock, which grows to centre (35) with a tag "Nights missed: 1" on "**one night**". Ollie gulps. | Ollie worried | Clock carry-over. |

## 6. The Walls Start Breathing (S40 to S44)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S40 | Clock 40. Background dims 20%; Ollie's lids 50%, heavy sway; the sun/moon wheel shows the moon at the bottom on "**lowest point**". | Ollie worried | Wheel. |
| S41 | Lab card "2018 · 21 studies · 760 people". A timeline bar unrolls: 24 h, 48 h, 72 h, 90 h. | none | Timeline. |
| S42 | Marker at 24 to 48 h. The grid lines ripple very gently on "**seem to move**"; a faint second Ollie (30% opacity) drifts behind him on "**from the outside**". | Ollie confused, look around | Background ripple. |
| S43 | Marker slides to 48 to 90 h. Small shapes appear at the edge and slide away when Ollie turns on "**hallucinations**"; three icons (eye, ear, hand) light on "**sight, sound, and touch**". | Ollie shocked | Icons. |
| S44 | A dashed beanie flickers on Ollie's head on "**hat**"; he pats it. A voice-bubble "Ollie?" in an empty corner on "**call his name**". The grid slowly breathes on "**breathing**" (slow, small). Marker past 72 h. | Ollie worried | x007_hat_ghost. |

## 7. The Boy Who Stayed Awake (S45 to S53)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S45 | Ollie walks off right; Reggie walks in from the left (1963 tag). Name tag "Randy Gardner" on "**Randy Gardner**". A map pin drops on San Diego; a science fair board slides up on "**science fair**". | Reggie happy | Map, board. |
| S46 | Bo walks in from the left with a stopwatch, Tess from the right with a notepad, name tags on their names. Newspaper pages flutter in on "**reporters**". | Bo, Tess | Stopwatch, notepad, papers. |
| S47 | Map: a dotted line drives from Stanford to San Diego on "**drove down**"; Stella arrives in the little car (rides in), name tag "William Dement". Kiki walks in with a cross badge, tag "John Ross". | Stella excited, Kiki neutral | Map, car. |
| S48 | Day badges flip 3, 4, 5, 6, 7; Reggie's face changes on each named symptom (sad, angry, confused, scared). | Reggie | Day badge. |
| S49 | Reggie and Stella shoot hoops on "**basketball**"; Reggie misses but keeps going; a pinball machine flashes on "**pinball**". | Reggie tired-happy, Stella happy | Hoop, pinball. |
| S50 | Callback to S02: numbers rise and stop at 65, same framing. | Reggie confused | Numbers. |
| S51 | Counter "264 hours" on "**two hundred and sixty-four**". Reggie tips gently onto a cloud pillow on "**sleep**"; clock 14:46 spins; z's drift up. | Reggie sleeping | Pillow, counter. |
| S52 | A trophy on a stand; on "**stopped accepting**" a "Closed" sign swings onto it. Caption "late 1990s". | none | Trophy, sign. |
| S53 | Older Reggie (grey woolly hat, same character) awake in bed by a night window on "**insomnia**"; caption "Cause unknown". On "**kept going?**" the window's moon morphs into a question mark. | Reggie worried | Bed, window. |

## 8. Can No Sleep Kill You? (S54 to S62)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S54 | The question mark morphs into the disc; the water tray slides in under it; `x007_rat` walks onto it. Lab card "1980s · Chicago · Rats". The disc turns on "**turned**" and the rat walks. | none | x007_disc, rat. |
| S55 | Two bars: food up, weight down on "**lost weight**"; a flame doubles on "**twice**"; a thermometer climbs to 50 °C and the rat walks toward it on "**very hot spots**". | none | Bars, flame, thermometer. |
| S56 | Calendar shading days 14 to 21; the rat dims to an outline (no gore). Stella walks in with a magnifying glass, searches, finds a question mark on "**never found**". | Stella confused | Calendar, magnifier. |
| S57 | Lab card "2020 · Harvard · Fruit flies". Survival lines: tired flies drop from day 10 to 20, normal flies run to 40, drawn on "**ten days**" and "**twenty**". | none | LineChart, x007_fly. |
| S58 | Zoom into a fly outline; small Tangerine sparks build in the gut on "**gut**"; on "**antioxidants**" the tired line rises back toward normal. A mouse icon appears with the same sparks on "**Mice**". | none | Fly, mouse. |
| S59 | Bo jogs in from the left with a shopping basket; Tess steps in from the right and holds up a stop sign on "**Before anyone buys**". Caption "Flies and mice only". | Bo excited, Tess firm | Stop sign. |
| S60 | Brain outline; thalamus glows Tangerine on "**thalamus**". A row of moons, each smaller, the last empty, appears on "**harder**" and "**can't sleep at all**". Music goes low. | none | Brain, moons. |
| S61 | Caption "No treatment" on "**no treatment**", then "Damages many parts of the brain" on "**many ways**". | none | Captions. |
| S62 | The Awake Clock returns showing "??" on "**we don't know**"; Ollie walks in and shrugs. | Ollie confused, shrug | Clock. |

## 9. The Slow Version (S63 to S70)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S63 | Reggie's 264 counter shrinks and slides away; Ollie turns to camera on "**promised you**". | Ollie neutral | Counter exit. |
| S64 | Lab card "2003 · 48 people · 14 days". Four groups of small shapes walk in under signs 8 h, 6 h, 4 h, "3 nights awake", each sign on its word. | Crowd | Signs. |
| S65 | The 6 h group walks over to stand beside the "3 nights" group on "**as bad as**"; their score lines end level. | Crowd lids 35% | LineChart. |
| S66 | Two lines: "how tired they felt" goes flat on "**barely changed**"; "how they scored" keeps sinking; the gap shades in as "The trap" on "**didn't notice**". | none | LineChart. |
| S67 | Ollie, big smile, lids 40%, eye shadows, thumbs up; very slow push in. | Ollie happy, tired | Camera. |
| S68 | Lab card "1999 · 6 nights of 4 h": a sugar cube takes 40% longer to fade on "**forty percent**". Then "2015 · 164 people": two rows, one sneeze vs about four sneezes on "**four times**". | Crowd, sneeze | Cards. |
| S69 | A clock hand jumps forward one hour on "**spring forward**"; weekday bars with Monday +25%, the rest slightly lower; caption "Same total for the week" on "**didn't change**". | none | BarChart. |
| S70 | Ten small shapes in a row; three of them get half-closed lids on "**three in ten**". | Crowd | Icon row. |

## 10. Sleep Is Maintenance (S71 to S73)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S71 | Recap: the Awake Clock flicks 19, 24, 35, 72, 264 with its icon (glass, dots, bell, breathing grid, rat outline), each on its phrase. | Ollie in each | Clock. |
| S72 | Sunrise; the background brightens a touch; Reggie wakes and stretches on "**bounced back**". | Reggie happy | Sky. |
| S73 | The hourglass returns and flips on "**maintenance**". On "**go to bed now**" Ollie yawns, lies down and falls asleep smiling; the clock resets to 00 and slides away. | Ollie sleepy | Hourglass, clock. |

## 11. Outro (S74 to S75)

| Scene | Action | Cast | Props / notes |
|---|---|---|---|
| S74 | Sleeping Ollie; a phone screen shows 2:00 AM; the phone screen dims on "**go to sleep**". | Ollie asleep | Phone. |
| S75 | Shared outro: end screen with two video slots and subscribe; the cast walks in from both sides and lines up, Ollie still asleep at the end of the row. A teaser card for 008 (a faceless parasite prop) on "**next time**". | Full cast | EndScreen. |
