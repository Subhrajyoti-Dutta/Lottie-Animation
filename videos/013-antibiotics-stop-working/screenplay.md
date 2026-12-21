# Screenplay v5: What if antibiotics stopped working tomorrow?

The scene-by-scene direction of record is now `make_scenes.py` (68 scenes, S01 to S70 without
S52 and S56, 11 chapters): every scene there has a one-line summary comment and its actions are
cued to the narrator's words. This file keeps the v4 plan for reference. Changes since v4:
S52 and S56 were cut, S22, S45, S53 and S64 were trimmed (no sepsis count, no mcr-1 percentages
except 1 in 5 farm animals, no regional WHO figures, no zoliflodacin), to bring the narration
under 20 minutes (draft v3: 19:21).

## Standing rules for this video

- **Every idea is acted out** by the cast or a prop, landing on the word in
  quotes (`on "word"` = a `cue()` in make_scenes.py).
- **Real people are played by cast with a name tag** (no portraits).
- **Props never get faces.** Germs, pills, organs and animals are faceless.
- **Entrances are motivated**: walk in from the side the character comes
  from, peek from behind a prop, ride in on a prop. Never fade or pop in
  mid-stage. Exits walk off or carry over.
- **Transitions are shape morphs or carry-overs**, landing in pauses; other
  elements leave one by one. Cast are `nokey` from chapter 2 on.
- **Estimates** get an "Estimate" badge (Lemon). **Myths** get a "Myth"
  stamp that flips to "Fact" when corrected.
- No logos (Netflix, UN, companies, film studios). No gore, no suffering
  faces: sad moments show absence (an empty court, an empty bed).

## Casting

| Role | Cast | Look |
|---|---|---|
| Guide, explains and reacts | Stella | Default |
| "You", lives through Day one and Week one | Ollie | Default; scarf in Week one |
| Surgeon, doctors, Steffanie Strathdee | Kiki | Surgical cap (Paper beanie, no pom-pom) as surgeon; default with bow as Strathdee |
| Calvin Coolidge Jr. (1924), Albert Alexander (1941) | Bo | Cap and racket as Calvin; police helmet as Alexander |
| Alexander Fleming, Tom Patterson | Reggie | Round glasses and white coat as Fleming; sun hat, later hospital gown, as Patterson |
| Nevada patient (2016) | Tess | Grey woolly beanie, no bow, calm |
| President Coolidge, Florey and Chain, crowds | Mixed cast at smaller size, tagged | As needed |

## Recurring props (video-local, `videos/013-antibiotics-stop-working/props.tsx`)

| Element | What it is |
|---|---|
| `x013_germ` | Faceless rounded blob (Aqua Mint circle or Lemon kite), soft wobble, 3 short wiggling tails. Variant `capped`: wears the cap hat = resistant. |
| `x013_pill` | Capsule, Flamingo and Paper halves, inner shade. Variant `dead`: grey, and it bounces off capped germs ("tonk" sound). |
| `x013_plasmid` | Small Paper ring that can hop between germs along a dotted line. |
| `x013_phage` | Lander shape (hexagon head, tail, six legs), Cobalt. |
| `x013_dish` | Petri dish seen from above with a mould patch and a clear ring. |
| `x013_vial` | Glass vial with a level that animates. |
| `x013_net` | Safety net under a trapeze bar. |
| `x013_board` | Departures-style flip board for "ON HOLD" rows. |
| `x013_court` | Flat tennis court with net, White House columns in the far back. |
| `x013_farm` | Faceless cow, sheep, chicken and pig silhouettes. |
| `x013_memory` | History look for 1900 to 1945 scenes: lighter navy, grain particles, a thin Paper frame. Applied as a scene background variant, not a filter, so it renders cheaply. |

Shared props from the catalogue are used first when they fit (timeline,
counters, charts, map, calendar, clock). Any new shared need is requested
from the orchestrator.

---

## 1. Hook

**S01** Memory background. The court is already there when the voice starts.
Bo (Calvin, cap, racket) walks in from the left with a happy bounce and
swings at a ball on "tennis". Name tag "Calvin Coolidge Jr., 1924" types
in. On "without socks" the camera pushes to his sneaker; on "blister" a
small red dot grows on the toe (soft pop sound).

**S02** On "Seven days" a calendar prop flips 7 pages in the top-left. On
"dead" Bo walks off to the left, slowly, and the racket is left lying on
the court. Music drops out. Hold the empty court.

**S03** The White House columns slide forward. A tall Reggie, tagged "The
President", walks in from the right and stops by the racket, sad, head
down. On "blister" the red dot from S01 reappears as a small icon by the
racket.

**S04** The red dot morphs into a circle lens (shape morph). Inside, three
`x013_germ` slip into a red blood lane and split on "blood" (2, 4, 8). On
"Today" the lens splits in two: left "1924" keeps multiplying, right a
`x013_pill` drops in and the germs puff away gently.

**S05** The pill from the right half grows to centre and becomes a row of
12 pills (morph). Hook text builds word by word: "What If Antibiotics
Stopped Working... Tomorrow?" On "stopped working" all pills turn grey
together. Stella peeks in from behind the last pill, shocked, on "All of
them".

## 2. The Rules of the Game

**S06** Chapter card. Stella stays (carried over). A calendar showing
"Tuesday" slides in from the top; on "not going to switch off" Stella
shakes her head and a "Not Overnight" stamp lands on the calendar.

**S07** The calendar shrinks into a row of two icons (morph): a cracked pill
("failing") and a wrench ("doing"). On "sewage" a small phage
icon rides in on a sewer pipe from the bottom edge; Stella does a double
take (confused). It leaves the same way.

**S08** Rule cards flip in one by one from a deck Stella holds, each on its
word: "Antibiotics: Off" (red), "Viruses: Never Affected", "Vaccines: On",
"Soap: On", "Clean Water: On". The last three shrink to the top-right
corner and stay there through chapter 3 (carry-over to S67).

**S09** A big lever prop rises from the floor. Stella pulls it on "switch
them off": every pill on screen goes grey. A small clock appears top-left:
"Day 1, 06:00".

## 3. Day One: The Hospital

**S10** Chapter card. Morph: the lever becomes a hospital doorway. Kiki
(surgeon) walks in from the right, tying her cap. A trolley rolls in from
the left with Ollie on it; a hip X-ray icon floats above him on "hip".

**S11** Kiki holds up a pill on "dose". The word "Prophylaxis" appears, then
morphs into "Prevention" on "It simply means". On "does nothing" the pill
turns grey and rolls off the tray; Kiki watches it, worried.

**S12** A bandage line appears on Ollie on "perfectly". The camera pushes
into the bandage: it becomes a door (morph) that creaks open on "open door".
Germs walk toward it from three signposts on "skin", "noses", "guts".

**S13** The door morphs into a gauge reading 30% on "thirty percent". Stella
walks in from the left beside it, thinking. Counters roll on their words:
"+120,000 Infections" then "+6,300 Deaths", "Per Year, US". Estimate badge.

**S14** On "one hundred" the needle swings slowly to 100% and the gauge
glass cracks. Stella's eyes go wide (shocked), small step back.

**S15** The gauge flips into the `x013_board`. Rows flip one at a time on
their words: "Hip Replacement: On Hold", "Knee Surgery: On Hold",
"Anything That Can Wait: On Hold". Kiki walks past with a clipboard,
shaking her head.

**S16** The board slides away. Two lanes of dots, "Cancer Cells" (Grape) and
"Immune Cells" (Paper). A chemo wave passes on "kills cells"; both lanes
thin out on "so do". Ollie sits in a chair with an IV pole, worried; a
`x013_net` is under him, tagged "Antibiotics". On "one in four" a 4-part
bar fills one part: "Already Resistant (Blood Cancers)".

**S17** On "gamble" the net fades out piece by piece and a die rolls to a
stop next to Ollie.

**S18** Three panels slide up from below, one per word: a kidney with a
small "Immune System Lowered" tag, then a baby bundle ("Caesarean"). Each
gets a grey pill beside it.

**S19** The panels morph into a trapeze rig with the net. Ollie swings on the
bar (excited). On "taken away" the net slides off stage left. On "Until one
goes wrong" Ollie freezes mid-swing, shocked. Cut on the hold, no fall.

## 4. Week One: Ordinary Life

**S20** Chapter card. Clock jumps to "Day 7". A calm street; Ollie (scarf)
walks in from the left, everything looks normal. Too-calm music.

**S21** Tess (child size, no hat) walks in holding her throat, sad. A Lemon
germ tagged "Strep" pops out of a speech-bubble shape on "strep"; a dotted
arrow draws to a heart shape on "heart" and one valve line cracks.

**S22** A large Ollie-shaped outline. Four zones light up in order on their
words: urinary tract, lungs, skin, gut. Arrows converge on "Sepsis"
(Flamingo) on "sepsis". Counter "1.7 Million US Adults a Year" on "1.7".

**S23** Three quick props slide past on their words (knee plaster, glove with
scratch lines, sneaker with a blister). The sneaker morphs into the memory
court from S01, the racket still lying there. Echo of the S01 pop sound.

**S24** A row of 30 mixed-cast silhouettes (small, tagged "1.25 Million TB
Deaths, 2023"). On "400,000" a few germs above them put on caps. On
"Tomorrow" every germ puts on a cap, one after another.

**S25** The silhouettes morph into the `x013_farm` animals. Pills pile up into
a tower beside them, counter "99,500 Tonnes (2020)". Estimate badge.

## 5. We Have Been Here Before

**S26** Chapter card in the memory look. A timeline rolls back from 2026 to
1900 on "remember".

**S27** Three bars grow one by one on their words: Pneumonia, Tuberculosis,
Diarrhoea. A dot grid of 30 appears; on "one in every three" ten dots darken;
on "forty percent" four of those ten shrink to child size.

**S28** Stella walks in from the right, thinking, carrying four cards. She
lays them down on their words: "Clean Water", "Better Food", "Vaccines",
then "Antibiotics" last, with a small nod.

**S29** Kiki, holding a baby bundle, sits by a window; a thermometer prop
rises on "fever". On "mid-1930s" a small bottle tagged "First Antibacterial
Drugs" slides along the timeline and the thermometer falls. A falling line
(no numbers) draws on "fell sharply"; "1950s: Rare" on "rare".

**S30** Hook text "By Accident" on "By accident" (word by word).

**S31** A lab bench rolls in. Reggie (Fleming) walks in from the left with a
suitcase, tag "Alexander Fleming, 1928", sets it down, picks up the
`x013_dish`. On "something odd" the camera pushes into the dish; on "clear
ring" the germs around the mould fade out. Reggie: amazed.

**S32** The dish morphs into a `x013_vial` that fills very slowly on "almost
nobody". Timeline 1928 to 1939. Two small figures walk in from the right,
tags "Howard Florey" and "Ernst Chain", carrying glassware; the vial fills
on "purified".

**S33** Bo walks in from the left in a police helmet, tag "Albert Alexander".
A rose with a thorn rises beside him with a "Myth" stamp on "popular
story". On "bombing raid" the stamp flips to "What Historians Think" and a
faint bomber silhouette crosses the sky far away (no explosion).

**S34** Bo lies in a bed (sad); calendar "12 Feb 1941". On "first dose" one
drip falls; on "fever dropped" his face eases to happy and he sits up and
eats from a bowl.

**S35** The vial level drops on "so little". A small tube machine tagged
"Recovering the Drug" runs. Day counter 1 to 5 on "five days", the vial is
empty on "gone". Bo's face falls to sad, and the bed softly empties: the
police helmet stays folded on the pillow. Calendar "15 Mar 1941".

**S36** Two-line text on the words: "Not Failed." then "Not Enough."

**S37** The memory look warms back to full colour. Big round tanks rise; a
melon with a mould spot rolls in tagged "Peoria, Illinois" on "melon". On
"2.3 million" a counter runs and a crowd of small mixed-cast helmets
marches in from the left (no weapons).

## 6. How Bacteria Fight Back

**S38** Chapter card. Stella stands centre, thinking.

**S39** Reggie (Fleming) walks to a podium from the right, tag "Nobel Lecture,
December 1945". The quote types out phrase by phrase in sync with the
voice; "the ignorant man may easily underdose himself" is highlighted and
stays on screen at least 6 seconds.

**S40** The podium morphs into a crowd of about 300 small germs (one sprite
reused). On "kills almost all" a pill sweeps across and most puff away
gently in a stagger. Three survivors already wear caps; they look around
on "whole place", then split on "multiply" (3, 6, 12, 24); every new germ
wears a cap on "same protection".

**S41** Split: a stopwatch "20 Min" with a germ splitting each lap; a
calendar "Decades" with three Ollies of different sizes (a family) walking
in slowly. Small text "In Ideal Lab Conditions".

**S42** Two germs bump; on "plasmids" a `x013_plasmid` ring hops from one to
the other along a short line, and the receiver gets a cap. On "different
species" a Lemon kite germ receives it too. On "shaking someone's hand"
Stella and Ollie walk in from opposite sides and shake hands; a light bulb
pops up over Ollie (amazed).

**S43** Map push to the Yukon, Canada. A frozen ground layer tagged "30,000
Years"; on "working genes" a core sample slides up and the germs inside
already wear caps. On "fight each other" a mould blob and a germ spar with
tiny gloves. On "We just joined it" Stella steps in late, then shrugs.

**S44** Timeline: "1959 Methicillin" pill appears on "1959"; on "Within about
a year" a germ with a cap tagged "MRSA". On "mid-1940s" a dotted line
draws back along the timeline to a small DNA icon: "The Gene Was Already
There".

**S45** A glass case tagged "Last Resort: Colistin" with one pill inside. Map
push to China, tag "2015". Three small bar meters fill on their words:
"1 in 5 Farm Animals", "15% Raw Meat", "1% Patients". A plasmid ring hops
between the three icons.

**S46** Short acted beats: Ollie throws a pill at a virus icon tagged "Cold"
(it misses), drops half a pill strip, pills pour over the farm. Each beat
gives a nearby germ a cap. Quote card "Misuse and Overuse" with "WHO".

## 7. It Is Already Happening

**S47** Chapter card. Quiet pad. The top-left clock returns, now reading
"August 2016".

**S48** Tess (grey beanie) walks slowly into a hospital room from the left,
tag "Patient, Reno, Nevada, 2016", and sits. Calm face throughout. A
single capped germ tagged "Klebsiella pneumoniae". On "26" a row of 26
pills slides in and each bounces off the germ in turn (soft "tonk", varied
pitch, no more than three sounds); the colistin pill from S45 is last and
highlighted on "colistin". On "She died" Tess is no longer in the chair: an
empty chair and the beanie, window light dims. Hold 2 seconds.

**S49** Stella walks in from the right, stops by the empty chair, worried.

**S50** The chair morphs into a bar chart, 2019: bars grow on their words:
"Resistant Infections 1.27M", "HIV/AIDS 0.86M", "Malaria 0.64M". The
resistant bar grows last and tallest. Estimate badge. A ghost bar to
"4.95M (Played Some Part)".

**S51** The bars morph into a line from 2021 (1.14M) to 2050 (1.91M).
Counter "39 Million Deaths, 2025 to 2050". Estimate badge.

**S52** Two crowds: left children-size cast shrinking by half ("Under 5:
-50%"), right older cast with woolly hats and walking sticks growing ("Over
70: +80%").

**S53** A dot grid of 6; one dot gets a cap on "one in six". A second grid of
3 slides in with one capped on "one in three", tagged "South-East Asia and
Eastern Mediterranean".

**S54** Callback to S05: the row of 12 pills, all coloured. This time they go
grey one at a time from left to right, slowly, a small map dot lighting for
each. Stella looks at the camera on "already living in it". Text "Not
Tomorrow. One at a Time."

## 8. Why Not Just Make New Ones?

**S55** Chapter card. A timeline 1940 to 2000: new-class markers pop up
densely until 1987, then nothing. A tumbleweed line shape rolls across the
empty part on "dried up".

**S56** 13 pill icons slide in; 2 glow and get a "New Family" badge on "only
2".

**S57** Kiki (doctor) locks a shiny new pill in a glass case on "save it". Bo
in a tie walks in from the right looking at a sales chart that stays flat;
confused, then sad on "terrible business".

**S58** Timeline: "June 2018: Approved" with a party popper; "April 2019:
Bankruptcy" as the popper deflates. Company name in plain text, no logo.

## 9. The Fightback

**S59** Chapter card. Music lifts. Stella jumps, excited, on "No".

**S60** Map: Egypt, then Germany, then San Diego (a line draws). Reggie (sun
hat) walks in from the left on "holiday", tag "Tom Patterson". On "coma" he
is in a hospital bed, eyes closed; a calendar flips two months.

**S61** Kiki walks in from the right with a board, tag "Steffanie Strathdee",
determined. On "phages" a `x013_phage` lands on a capped germ and the germ
pops gently. Three labelled boxes send phages on their words: "US Navy Lab",
"Texas A&M", "A Company"; one box has a sewer pipe on "sewage" (callback
to S07).

**S62** On "woke up" Reggie opens his eyes and smiles. Calendar "August 2016:
Home". Small tag "Experimental".

**S63** A friendly rounded computer prop with a single red dot light (a nod,
not the film's design). Counter "100,000,000 Molecules" and "About 3 Days".
On "halicin" one molecule glows. Tag "Not Approved Yet".

**S64** A new pill shape tagged "Zosurabalpin" walks a germ's outer wall and
blocks a small door on "completely new way". Badge "In Trials". Then two
more new pills roll in on their words: "Gepotidacin (2025)" with a bladder
icon, "Zoliflodacin (2025)" next to it, both with a "Approved, US" tag.

**S65** A subscription card: "Fixed Yearly Fee" with a calendar icon;
"Pay Per Pill" crossed out on "not a pay-per-pill". Generic play icon, no
Netflix logo.

**S66** A semicircle of mixed cast at a round table, tag "UN General Assembly,
September 2024". A target board "-10% by 2030" on "ten percent".

## 10. What You Can Do

**S67** Chapter card. The three rule cards from S08 fly back from the corner
(carry-over): Vaccines, Soap, Clean Water. Each blocks a germ with a shield
bubble on its word.

**S68** Ollie acts out each line on its words, while a checklist ticks:
"Take Them Exactly as Prescribed" (holds a pill and a clock), "Not for
Colds or Flu" (pill bounces off a virus), "No Leftovers, No Sharing"
(waves a pill away), "Keep Up With Vaccines" (plaster on arm, happy),
"Wash Your Hands" (soap bubbles, celebrate).

**S69** Timeline across the screen: "1924" (memory racket), "1941" (folded
police helmet), "Today" (Ollie and Stella in full colour walk in from both
sides), and "?" ahead. On "depends a lot on what we do today" a single
coloured pill sits between them; both look at it, then at the camera.

## 11. Outro

**S70** Shared outro. Next-video card: "Can We Bring Back the Woolly
Mammoth?" Subscribe prompt. Stella waves goodbye and walks off to the right.

---

## Notes for the build

- Heaviest scene: S40 (about 300 germs). One germ SVG reused; cap at 300.
- Sound families rotate (pop, tonk, page flip, pad swell, soft chime); at
  most 3 effects per scene, 1.2 s apart.
- Sensitive beats (S02, S35, S48): absence, never suffering.
- New shared needs to request from the orchestrator if the catalogue lacks
  them: memory background variant, flip board, gauge with crack.
