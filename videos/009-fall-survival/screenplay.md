# Screenplay - 009 Why you could survive the worst fall, but die from a tiny one

Status: draft v3 (after three self-review passes, see `review-notes.md`).
Pairs with `script.md` (scene ids `SC##` match). Durations are estimated
from word count at 160 words per minute and will be replaced by whisperX
timings once narration is recorded. Total: about 18 minutes.

This is the human-readable plan. When the Phase 5 pipeline exists, it
becomes `scenes.json` (one entry per row below).

## Cast for this video

All characters are the locked cast. Costume props are small, flat
additions; nobody gets teeth, outlines or realistic features. Real people
are played by cast members and always get a name card.

| Character | Role here | Props / variation |
|---|---|---|
| Tess (orange triangle) | Host and explainer | Small round glasses, pointer, no hat |
| Ollie (blue circle) | "You", the everyman who trips | Default look |
| Grandpa Ollie | Older version of Ollie for Part 4 and 5 | Glasses, grey woolly beanie, small cane |
| Stella (pink star) | Vesna Vulović | Small navy flight-attendant cap instead of beanie, keeps yellow bow |
| Bo (purple square) | Nicholas Alkemade; also skydiver and paratrooper | Leather flying helmet and goggles (paratrooper: round helmet). No insignia |
| Reggie (teal rectangle) | Alan Magee; John Paul Stapp; the "falling plank" | Soft cap (Magee), white helmet (Stapp), no hat (plank). No insignia |
| Kiki (yellow kite) | Juliane Koepcke; car passenger; helper in Part 5 | Round glasses (lost in SC32), later a lab coat |
| Crowds | Statistics, interrogators, forest workers | Mixed small shapes in palette colours; grey generic shapes for officials |

Natasha Richardson (SC62) is **not** played by a cast member. She is
shown as a small plain icon with a name card, out of respect, and the
fall is not animated.

## Visual rules for this video

- No blood, no gore, no impact frames on people. Cut away or use a sound
  effect at the moment of impact. Injuries are icons: bandages, a sling,
  X-ray style bones with a thin crack line.
- Medical diagrams are flat and diagrammatic (lens shape, crescent), in
  Tangerine/Flamingo tones, never realistic anatomy.
- Every estimate shows a small "Estimate" tag; SC73 shows "Our opinion".
- Every statistic shows a one-line source label (e.g. "WHO 2023") in Inter.
- No real logos (Guinness, RAF, USAAF, airline). Use plain ribbons and
  generic aircraft shapes.
- Night scenes (SC22 to SC26) use a deeper navy and stars; still flat.
- Recurring motifs: the speed gauge (capped at 200), the spring icon
  ("something gave way"), the hard floor line ("short stop"). They tie
  the chapters together and pay off in SC68 and SC74.

## Components needed

Existing plan (section 6 of the brief): HookText, Counter, BarChart,
LineChart, PieOrStack, ScaleCompare, MapZoom, Timeline, Comparison,
Transitions, EndScreen.

New, to be built as reusable shared components (not inside this folder):
- **SkyFall**: the background in vertical-pan mode, clouds or stars
  passing upward on the parallax layers, character tumbling in place.
  Cheap: it is the existing background moving on Y.
- **SpeedGauge**: a dial with needle and label. Reusable for any speed,
  pressure or level.
- **PhysicsDemo**: simple objects dropped onto surfaces with a
  stopping-distance bar and a force bar.
- **MedicalDiagram**: flat cross-section shapes (head, bone) with a
  growing highlight.
- **Fact-check card**: stamp plus two compared claims; useful in many
  videos.
- Set pieces (assets, not components): living room, mine shaft, station
  roof, rocket sled, rainforest map.

## Scenes


### Cold open (0:00 to 1:13)

| Scene | Time | Narration starts | Component | Characters | Visual notes |
|---|---|---|---|---|---|
| SC01 | 0:00 (6s) | "A woman falls more than ten kilometres out of..." | SkyFall (new) | Stella as Vesna (flight cap, yellow bow), expression amazed | Open on clouds rushing UP past camera (parallax layers in vertical mode). Stella tumbles slowly into frame, arms out. Big HookText slams in: "10,160 m". Small "No parachute" tag under it. Altitude Counter in corner ticks down fast. |
| SC02 | 0:06 (1s) | "And she lives...." | HookText | Stella, shocked then relieved | Hard cut to silence and a white flash. Stella sits up on a snowy slope (simple white hill shape, 3 dark pine triangles), blinks twice. Text: "She lived." Hold 1 s of quiet before the next line. |
| SC03 | 0:07 (15s) | "Her name was Vesna Vulović, a flight attendant whose..." | MapZoom + name card | Stella (small, corner) | Map of central Europe, zoom to a pin at Srbská Kamenice, label "Czechoslovakia, 26 Jan 1972". Simple plane icon splits in two with a puff (no fire, no debris). Name card: "Vesna Vulović, flight attendant". Guinness-style record ribbon (plain, no Guinness logo): "Highest fall survived without a parachute". |
| SC04 | 0:22 (11s) | "Now picture something else. Someone stands up from the..." | Living room set (new asset) | Ollie as "You" (no hat), neutral to shocked | Warm cosy room: sofa, lamp, rug with a curled corner (all flat shapes). Ollie stands up, toe catches the rug corner, freeze-frame mid-trip at a 30 degree tilt. A height ruler slides in beside him: "about 1.7 m". No impact shown. |
| SC05 | 0:33 (18s) | "Every year, falls kill around eight hundred and forty..." | Counter + PieOrStack | Crowd of mixed small shapes (random palette colours) | Counter rolls 0 to 842,000 with label "fall deaths per year, worldwide" [WHO]. Below, a dot grid of tiny shape people; a small slice of dots light up with a tiny plane icon ("from planes: almost none"), then the large majority glow and tilt like Ollie ("mostly older people, mostly on flat ground"). Source line bottom-left in Inter: "WHO 2023". |
| SC06 | 0:51 (18s) | "So how can a human survive a fall from..." | Comparison | Stella (left, sky), Ollie (right, rug) | Split screen: left Stella falling past clouds, right Ollie frozen mid-trip. Labels "10 km: survived" vs "1.7 m: deadly?". A big "?" between them, then the word "PHYSICS" stamps over the question mark. |
| SC07 | 1:09 (2s) | "This is Behind the Questions...." | Title card / logo sting | All six cast members peek in | Channel title "Behind the Questions" in Fredoka. Episode title appears beneath: "Why you could survive the worst fall, but die from a tiny one". 2 s music sting. |

### Part 1. Falling has a speed limit (1:13 to 3:54)

| Scene | Time | Narration starts | Component | Characters | Visual notes |
|---|---|---|---|---|---|
| SC08 | 1:11 (2s) | "Let's start with the scary part...." | Chapter card | Tess (host, small round glasses, pointer) | Chapter card "1. Falling has a speed limit". Tess walks on, taps the card with her pointer. |
| SC09 | 1:13 (18s) | "If you step off a high ledge, gravity speeds..." | SkyFall + SpeedGauge (new) | Ollie falling, worried | Ollie steps off a ledge (flat cliff edge). Speedometer dial in the corner jumps in steps: 35, 70, 106 km/h, each with a small icon: racing bike, car on a country road, car on a motorway. One step per second of narration. |
| SC10 | 1:31 (8s) | "If that kept going, a fall from ten kilometres..." | LineChart | Tess | Simple chart: speed vs time, a straight line shooting up off the top of the chart. Label "no air: over 1,500 km/h" and a small sound-wave icon "faster than sound". Tag: Estimate. |
| SC11 | 1:40 (7s) | "But it does not keep going. Because you are..." | SkyFall | Ollie | The straight line bends; camera returns to Ollie falling. Soft wavy air lines appear around him. |
| SC12 | 1:47 (11s) | "Stick your hand out of a car window on..." | Car window gag | Bo (driver, no hat), Kiki (passenger, hand out of window) | Side view of a simple car on a road. Kiki's gloved hand out of the window gets pushed back by air lines. A label "2x speed = 4x push" with two arrows, the second four times longer. |
| SC13 | 1:58 (9s) | "So as you fall faster, the air pushes harder,..." | Force arrows over SkyFall | Ollie, worried to calm | Two arrows on Ollie: down arrow "gravity" (fixed), up arrow "air" growing until equal. When equal, they flash and the speedometer needle stops. |
| SC14 | 2:07 (11s) | "That top speed is called terminal velocity. For a..." | SpeedGauge + HookText | Ollie, belly-to-earth pose, arms and legs spread | Needle locks at 200 km/h. HookText: "Terminal velocity: about 200 km/h (120 mph)". Ollie's expression goes from scared to slightly relaxed. |
| SC15 | 2:19 (17s) | "And you get there surprisingly fast. In a simple..." | LineChart | Tess | Speed-time curve that rises then flattens. Markers: "5.6 s: 75%" and "12 s, about 450 m: 97%". Tag on the second marker: Estimate. |
| SC16 | 2:35 (14s) | "So after the first few hundred metres, extra height..." | ScaleCompare | Two Ollies at different heights | Two tall columns: 1 km and 10 km, each with a falling Ollie. Both speed gauges read the same 200. The 10 km Ollie has a little thought bubble with a clock in it ("more time to think"). |
| SC17 | 2:49 (9s) | "Of course, hitting the ground at two hundred kilometres..." | SkyFall | Ollie, worried | Ground rushes up. Cut away to black before contact with a soft thud sound effect. Text: "Still almost always fatal." |
| SC18 | 2:58 (7s) | "But it changes the question. Not "how high did..." | HookText | Tess | Text swaps: "How high?" gets crossed out, replaced with "What happened in the last split second?" Tess points at it. |
| SC19 | 3:05 (21s) | "And size matters here too. In 1926, the British..." | Mine shaft gag | Generic mouse, rat, horse drawn in house style (shape bodies, same eyes, no outlines); a shape person for "man" is Reggie | Vertical mine shaft cut-away. Animals drop one by one (camera stays at top). Result shown only as small text icons at the bottom: mouse "walks away" (mouse waves), rat "x", Reggie "broken" (bandage icon), horse "splash" (comic splash word, no gore). Quote card: "J. B. S. Haldane, 1926". |
| SC20 | 3:26 (19s) | "The reason is size. Make an animal ten times..." | ScaleCompare | Big cube vs small cube with eyes | A big cube and a cube 10x smaller. Counters: weight "1,000x less", surface "100x less". Small cube floats down like a leaf; big one drops fast. |
| SC21 | 3:45 (14s) | "We are big, heavy animals. So surviving a high..." | Lineup transition | Bo, Reggie, Kiki, Stella in costume | Four survivors step into a lineup, each with a name card and year. Camera zooms on their shoes and a ground line, hinting "watch the landing". Wipe transition. |

### Part 2. The people who fell from the sky (3:54 to 8:24)

| Scene | Time | Narration starts | Component | Characters | Visual notes |
|---|---|---|---|---|---|
| SC22 | 3:59 (13s) | "March 1944. Night. A British bomber is on fire..." | Chapter card + night sky | Bo as Nicholas Alkemade (leather flying helmet, goggles), worried | Chapter card "2. The people who fell from the sky". Night sky, dark navy deeper than usual, a simple bomber silhouette with an orange glow on one side (flat shape, no flames detail). Bo inside a round turret window. Name card "Nicholas Alkemade, rear gunner, March 1944". |
| SC23 | 4:12 (8s) | "He has a choice: burn, or jump. He jumps...." | Choice card | Bo, shocked then determined | Two signs pop up: "Burn" and "Jump". Bo picks "Jump" and rolls out. Altitude label "about 18,000 ft (5.5 km)". |
| SC24 | 4:20 (12s) | "He falls for a long time. Long enough to..." | SkyFall (night) + forest landing | Bo | Bo falls past stars; speed gauge locks at 200. Below: pine triangles. He hits branches (each branch bends and snaps with a small line effect) and sinks into a white snow drift. Label "45 cm of snow". |
| SC25 | 4:32 (10s) | "He wakes up in the snow. His injuries from..." | Injury card | Bo, dazed then happy | Bo sits up in the snow, socks showing (boots gone, two boot icons fly off-screen). Injury checklist: "twisted knee", "bruises", "broken bones: none" with a tick. |
| SC26 | 4:42 (27s) | "When he was captured, the German interrogators did not..." | Interrogation room | Bo; two interrogators as generic grey square crowd-shapes (no uniforms or insignia) | Bare room, a lamp. Interrogators shake heads ("liar?"). Cut to a magnifying-glass montage: harness in the snow, burnt parachute pack with ripcord in the wreck. Final: a paper certificate with three signature squiggles slides in; Bo smiles. |
| SC27 | 5:09 (16s) | "Fourteen months earlier, in January 1943, an American gunner..." | MapZoom | Reggie as Alan Magee (soft cap, no insignia) | Map of France, pin at Saint-Nazaire, "3 Jan 1943". Bomber icon hit (puff). Reggie falls. Altitude "about 22,000 ft (6.7 km)". |
| SC28 | 5:25 (10s) | "He did not land in a forest. He crashed..." | Station roof landing | Reggie, shocked | Side view of a railway station with a glass roof (light blue panels). Reggie crashes through: panels crack and fall away as simple shards, he slows visibly (speed gauge drops in steps). Cut before floor contact. |
| SC29 | 5:34 (10s) | "He was very badly hurt, with broken bones, a..." | Injury card + Timeline | Reggie with bandages and arm sling | Reggie with bandage icons and sling. Mini timeline: 1943 fall, 1945 freed, 2003 died aged 84. No graphic detail. |
| SC30 | 5:45 (12s) | "Our third survivor was seventeen years old. On Christmas..." | MapZoom | Kiki as Juliane Koepcke (round glasses, bow), happy; small generic shape for her mother next to her | Map of Peru, zoom to the rainforest. Plane icon with a lightning bolt, splits apart. Name card "Juliane Koepcke, 17, 24 Dec 1971". |
| SC31 | 5:57 (15s) | "Juliane fell about three thousand metres, still strapped into..." | SkyFall (day) + seat row | Kiki strapped in a row of three seats | Kiki falls in a row of seats that spins slowly like a maple seed (a maple seed icon appears beside it for comparison). Altitude "about 3,000 m". Canopy of round green tree tops rushes up; she sinks into it. |
| SC32 | 6:12 (19s) | "She woke up on the forest floor with a..." | Forest floor | Kiki, dazed then worried | Kiki on the forest floor with bandage icons on arm and collarbone. Her glasses and one sandal icon fly away (poof). Camera pulls back to show huge, endless green canopy; she is tiny. |
| SC33 | 6:31 (24s) | "Her parents were biologists who worked in the jungle,..." | Map path | Kiki walking (walk-hop motion) | Top-down map: a thin blue creek, then a stream, then a river; a dotted path follows it. Day counter 1 to 11 ticks along. At the end, a simple hut and two generic forest workers (Paper-coloured crowd shapes) wave. Rule card: "Lost? Follow water downstream." |
| SC34 | 6:55 (6s) | "Her mother did not survive the crash. Juliane later..." | Quiet beat + Timeline | Kiki, sad then gentle smile | Soft music. Kiki holds a small framed heart icon for her mother. Then she reappears older (same character, a lab coat prop), a bat icon flies past. Text: "Later: a biologist studying bats". |
| SC35 | 7:01 (17s) | "And then there is Vesna. Remember her? The record..." | Fuselage section landing | Stella as Vesna | Back to Stella. A plane section (tube shape) with a catering trolley inside pinning her. The section falls and hits a snowy, wooded slope at an angle, sliding and slowing. Label: "What investigators believed". |
| SC36 | 7:18 (12s) | "She had a fractured skull, two broken legs, three..." | Injury card | Stella in bandages, then walking | X-ray style bone icons (skull, legs, spine, pelvis) each get a small crack line. Then Stella in a wheelchair icon, then standing and taking steps. |
| SC37 | 7:29 (29s) | "But here is something most videos leave out. In..." | Fact-check card (new style) | Tess with magnifying glass | "Fact check" stamp. Two altitude bars: "Official: 10,160 m" and "2009 claim: about 800 m". Notes appear: "Czech aviation authority: conspiracy theory", "Journalists: evidence only circumstantial", "Vesna: no memory of the fall". Guinness-style ribbon: "Record still stands". |
| SC38 | 7:58 (15s) | "And here is the fun part. Even if the..." | LineChart | Tess | Reuse the speed curve from SC15. A dotted line at 800 m sits well past the "full speed" marker at 450 m. Text: "Either way: full speed". |
| SC39 | 8:14 (14s) | "Put the four stories side by side. A pine..." | Four-up grid | Bo, Reggie, Kiki, Stella | Four panels side by side replaying each landing in 1 s loops: snow and trees, glass roof, canopy, snowy slope. Each panel gets the same small icon: a spring. |
| SC40 | 8:28 (2s) | "That is the secret...." | HookText | - | Text: "Something gave way first." The four springs merge into one big spring icon. |

### Part 3. It's not the fall. It's the stop. (8:24 to 11:01)

| Scene | Time | Narration starts | Component | Characters | Visual notes |
|---|---|---|---|---|---|
| SC41 | 8:29 (10s) | "There is an old joke: it's not the fall..." | Chapter card | Tess | Chapter card "3. It's not the fall. It's the stop." Tess holds a sign with the joke. |
| SC42 | 8:40 (13s) | "Falling itself does not hurt. Skydivers fall at close..." | Skydivers | Ollie and Bo in belly-to-earth pose, relaxed, holding hands | Two characters calmly fall in a formation, giving a thumbs up. Speed gauge reads 200. Then a big red "STOP" line (the ground) slides in below them. |
| SC43 | 8:53 (8s) | "And the key word is not speed. It is..." | HookText | Tess | Text: "Not speed. DISTANCE." A ruler icon with "stopping distance". |
| SC44 | 9:00 (19s) | "Picture two eggs falling at the same speed. One..." | PhysicsDemo (new) | Two eggs with house-style eyes | Two eggs fall side by side. Left hits stone (stops in 1 frame, crack line, egg is shocked, no yolk). Right sinks into a pillow over several frames, smiles. A small distance bar shows how far each travelled while stopping. |
| SC45 | 9:19 (5s) | "The rule is simple: halve the stopping distance, and..." | PhysicsDemo | - | Bar chart: stopping distance halves, force bar doubles. Two clean steps. |
| SC46 | 9:24 (31s) | "Let's put numbers on it. These are rough estimates,..." | BarChart | Bo (small) beside chart | Bars labelled "3 m of trees and snow: about 50 g", "1 m: about 150 g", "a few cm of frozen ground: thousands" (bar runs off the top of the frame). Tag: Estimate. Small "g = times the force of gravity" note. |
| SC47 | 9:55 (27s) | "Can a human survive fifty times the force of..." | Rocket sled | Reggie as John Paul Stapp (white helmet, no insignia), excited then shocked | Desert track, a simple rocket sled with Reggie strapped in. Speedometer to 1,017 km/h, then a water-brake splash and a stop. Text "40+ g, 1.4 s". Reggie with tiny bandage and swirly eyes, then thumbs up. End beat: a seat belt icon clicks shut, "helped lead to seat belts". |
| SC48 | 10:22 (14s) | "Trees, snow, glass, a spinning seat row, a slope...." | Montage | - | Quick icons: trees, snow, glass, spinning seats, slope, each turning into the same spring icon. Then a slope demo: a ball hits a slope and slides, speed gauge falling gradually. |
| SC49 | 10:37 (21s) | "Soldiers who parachute are trained to use the same..." | PLF demo | Bo as a paratrooper (round helmet, no insignia) | Slow-motion side view: Bo lands and rolls; five body points light up in order with numbers 1 to 5: balls of feet, calf, thigh, hip, back. |
| SC50 | 10:57 (10s) | "Now flip it around. If a long, soft stop..." | Transition | Ollie | Camera flips upside down and lands back in the living room. Text: "What if the stop is very short?" |

### Part 4. The tiny fall (11:01 to 16:19)

| Scene | Time | Narration starts | Component | Characters | Visual notes |
|---|---|---|---|---|---|
| SC51 | 11:07 (4s) | "Let's go back to the living room. Someone trips..." | Chapter card + living room | Ollie as "You" | Chapter card "4. The tiny fall". Back to the SC04 living room, Ollie mid-trip, freeze. |
| SC52 | 11:11 (20s) | "It feels like a small fall. The head starts..." | Falling tree demo | Reggie (no hat) as a stiff plank; a small stone icon | Reggie stands next to a stone held at head height. Both are released: the stone drops straight and lands first; Reggie starts slowly, then tips over like a tree. Speed labels at the floor line show his head arriving faster than the stone did ("7 m/s vs 5.6 m/s"). |
| SC53 | 11:32 (18s) | "In a simple model, where the body tips over..." | SpeedGauge | Reggie | Gauge shows "about 25 km/h" for the head. Tag: Estimate. Small ghost of the 200 km/h gauge beside it for scale. |
| SC54 | 11:50 (20s) | "A hard floor does not bend. The scalp and..." | PhysicsDemo | - | Close-up cross-section diagram: head circle meets floor line, a tiny 1 cm stopping distance bar. Force bar shoots up to "a few hundred g" for "3 thousandths of a second". Tag: Estimate. Clean and diagrammatic, no injury shown. |
| SC55 | 12:10 (14s) | "Alkemade's whole body, stopping in trees and snow, felt..." | Comparison | Bo in snow (left), Reggie on floor line (right) | Left: "Whole body in trees and snow: about 50 g". Right: "Head on a hard floor: a few hundred g, very briefly". The right bar is taller. |
| SC56 | 12:24 (17s) | "To be fair, the two are not the same...." | Caveat card | Tess | Tess with a small "to be fair" sign. Two notes: "shorter hit is different", "a head is not a whole body". Then the takeaway line: "It is how suddenly you stop." |
| SC57 | 12:41 (18s) | "And here is what the numbers say. Worldwide, falls..." | Counter + BarChart | Crowd of mixed shapes | Counter 842,000 again [WHO]. Bar chart of injury deaths: road injuries (1st), falls (2nd). Then a dot grid where 71% of dots get grey woolly hats ("aged 60+"). |
| SC58 | 12:59 (27s) | "In the United States in 2023, about forty one..." | MapZoom + BarChart | - | Map of the USA: "41,400 deaths, aged 65+, 2023" [CDC]. A rising line chart of the death rate. Then Australia map: a 5x1 row of icons, 3 of 5 lit, "fell on flat ground" [AIHW]. |
| SC59 | 13:26 (12s) | "One large study looked at more than fifty seven..." | Comparison | Grandpa Ollie (glasses, grey beanie, cane) vs Ollie | Two groups of icons: under 70 vs 70 and over. Mortality bars 1.5% vs 4.5%, label "about 3x". |
| SC60 | 13:38 (4s) | "Why are tiny falls so dangerous for older people?..." | List card | Tess | Three numbered cards: "1 Head", "2 Bones", "3 Falling more". |
| SC61 | 13:42 (26s) | "Reason one: the head. A hard knock can tear..." | Medical diagram (new) | Grandpa Ollie | Simple cross-section: skull outline, a red-orange lens shape slowly grows between skull and brain (flat, diagrammatic, not gory). Next to it Grandpa Ollie chats and waves ("I'm fine!"), then a clock spins and he slumps sideways (no impact shown). Text: "Talk and die". |
| SC62 | 14:08 (22s) | "In 2009, the actress Natasha Richardson fell on a..." | Respectful case card | No cast character. A small Paper-coloured icon person on a white ski slope | Calm music. Simple slope with a "beginners" sign. Name card: "Natasha Richardson, 2009". Small clock icons: "fell, joked, walked to hotel", "about 2 hours: ambulance", "2 days later: died". Age "45" shown. No animation of the fall itself. |
| SC63 | 14:30 (11s) | "With fast surgery, most people with this kind of..." | Emergency card | Tess | Three warning icons: headache, sleepiness, confusion. Text: "After a head knock = emergency". Hospital icon with a tick: "fast surgery: most recover well". |
| SC64 | 14:41 (32s) | "Another kind of bleed, a subdural haematoma, can build..." | Medical diagram | Grandpa Ollie; pill bottle icon | Beat 1: a slow-growing thin crescent (subdural) with a calendar flipping weeks. Beat 2: two head diagrams, young vs older; the older brain is slightly smaller, leaving a visible gap. Beat 3: blood-thinner pill bottle; bar "about 40x" [study]. Beat 4: text "Falls: no. 1 cause of brain injury in older adults" [CDC]. |
| SC65 | 15:13 (14s) | "Reason two: bones. With age, bones can lose density..." | Bone diagram | Grandpa Ollie | Two bone cross-sections: dense honeycomb vs sparse honeycomb (osteoporosis). Grandpa Ollie's stick-figure-style hip icon gets a crack line from a standing-height fall arrow. No pain shown, just the diagram. |
| SC66 | 15:27 (26s) | "And a hip fracture is much more dangerous than..." | Stat card + icons | Grandpa Ollie in a hospital bed (simple bed shape) | "About 1 in 5 die within a year" with a 5-icon row, 1 dimmed [review of 36 countries]. Small icons orbit the bed: heart, other illnesses, surgery, calendar. Gentle tone. |
| SC67 | 15:53 (18s) | "Reason three: falling itself gets more likely. Weaker muscles,..." | Risk icons | Grandpa Ollie | Four icons light up around him: weak leg muscle, wobbly balance line, blurry eye chart, pill with a dizzy swirl [CDC]. A counter of "falls per year" ticks up. |
| SC68 | 16:11 (14s) | "So, the survivors fell from kilometres, but their stop..." | Comparison (callback) | Stella falling (left), Grandpa Ollie (right) | Callback to SC06 split screen. Left: "long stop" with the spring icon. Right: "short stop + fragile body" with a hard floor line. The "?" from SC06 flips to a tick: "Paradox solved". |

### Part 5. The danger we don't see (16:19 to 17:17)

| Scene | Time | Narration starts | Component | Characters | Visual notes |
|---|---|---|---|---|---|
| SC69 | 16:25 (3s) | "Which means we are scared of the wrong falls...." | Chapter card | Tess | Chapter card "5. The danger we don't see". |
| SC70 | 16:28 (17s) | "A fall from a plane is a news story...." | Newspaper gag | Crowd of mixed shapes | A big newspaper icon with headline shapes and a plane picture; crowd gathers around it. A tiny bathroom icon in the corner with nobody looking. Then a scale tips the other way: floors heavier than heights. |
| SC71 | 16:45 (11s) | "The good news: unlike a plane breaking apart, many..." | Checklist intro | Tess, Grandpa Ollie | Tess hands Grandpa Ollie a clipboard titled "Boring but it helps" [CDC]. |
| SC72 | 16:56 (18s) | "Strength and balance exercise, like Tai Chi. A doctor..." | Home makeover | Grandpa Ollie, Kiki helping | Fast before/after of the living room and a bathroom: rug removed, grab bars appear, rails on both sides of the stairs, lights brighten. Side icons: Tai Chi pose (Grandpa Ollie does a slow pose), pill bottle with a doctor's tick, eye chart, bone scan icon. |
| SC73 | 17:15 (10s) | "None of this makes a dramatic video. But a..." | Opinion card | Grandpa Ollie with a grab bar, proud | Grab bar gets a small medal. On-screen label: "Our opinion". |

### Outro (17:17 to 18:05)

| Scene | Time | Narration starts | Component | Characters | Visual notes |
|---|---|---|---|---|---|
| SC74 | 17:25 (15s) | "So, can you survive the worst fall? Very rarely,..." | Recap | Stella | Stella falling, speed gauge capped at 200, then landing into a spring icon. Text: "Long stop = survival (rarely)". |
| SC75 | 17:39 (15s) | "And can a tiny fall kill you? Yes. And..." | Recap | Grandpa Ollie | Grandpa Ollie and a hard floor line. Text: "Short stop + fragile body". |
| SC76 | 17:55 (5s) | "So maybe call your grandparents this week. Ask about..." | Phone call | Ollie calling Grandpa Ollie | Ollie on a phone (simple rectangle), Grandpa Ollie answers, then points at a rug and they both laugh. Warm ending. |
| SC77 | 18:00 (13s) | "And if you want a fall where the stop..." | EndScreen | All six cast members | Teaser of the black hole video: a dark circle with an endless stretched fall line. Then EndScreen with space for two video slots and subscribe button. Cast waves. |

Total estimated runtime: 18:13 plus about 15 s of music beats (SC02, SC07, SC34, SC62).
