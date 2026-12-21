# 006 screenplay: Why your brain deletes most of your life

Draft 4, rewritten 2026-12-21 with `docs/production/LESSONS-FROM-001.md`.
Goes with `narration/script.md` (scene ids match, S01 to S70). Times come
from the narration timing, not from this file.

## Rules for this video

- **One idea at a time, acted out.** Every scene below names the action and
  the word it lands on (in quotes). No icon just sits there.
- **Real people are played by cast with a name tag** (small Paper pill under
  the character, Inter 500, "as Hermann Ebbinghaus"):
  - Reggie: Hermann Ebbinghaus (ch 2, no hat, small notebook), Henry
    Molaison (ch 6, no hat, cardigan-coloured scarf prop).
  - Bo: Gert Storms (ch 2, his usual woolly hat, name tag), "S" (ch 6, same look, name tag).
    Hats are on or off only (no cap variant), so name tags tell the roles apart.
  - Note (draft 4 build): the animated scenes in make_scenes.py are the final staging;
    where they differ from this page (for example S05 panels, S07 desk, S18 Kiki), make_scenes.py wins.
  - Kiki: "AJ" (ch 6).
  - Tess and Stella: Elizabeth Loftus and John Palmer (ch 7), then Blake
    Richards and Paul Frankland (ch 9).
  - Ollie: himself, our everyday stand-in for the viewer, all video long.
- **Props never get faces:** memory cards, brain, fly, mice, cars, dog,
  doorway, diary, scanner are flat props. The dog and mice are simple
  silhouettes with dot eyes only (no mouths, no expressions).
- **Motif: memory cards.** Every memory is a small Paper card with a tiny
  icon. Forgetting = the card's icon fades, then the card crumbles into
  particles that drift up and join the background particles (never a pop).
  The **TUESDAY card** opens the video and pays off in S66.
- **The brain prop:** one flat Grape brain (inner shade, top-right light)
  with an Aqua Mint seahorse-shaped glow for the hippocampus.
- **Myths and estimates:** "MYTH" stamp (Flamingo) slides in and settles on
  S12; "estimate" badge on S04 and S39.
- **Entrances (motivated, never popped):** walk in from the side the
  character comes from, peek from behind a prop, or ride in on a prop.
  Exits walk off or carry over. Listed per scene where a character enters.
- **Transitions:** one shape morphs into the next scene's key shape, or a
  carry-over glides; everything else leaves one by one. The anchor for each
  scene change is listed as "→ next".
- **Sensitive:** Henry's surgery is shown only as two hippocampus glows
  dimming; no hospital, no tools.

## New props (video-only, `props.tsx`, prefix `x006_`)

`x006_card` (memory card with icon slot and crumble state), `x006_brain`
(flat brain with hippocampus glow level), `x006_curve` (forgetting curve
that draws with points), `x006_diary`, `x006_scanner` (ring scanner),
`x006_mouse`, `x006_fly`, `x006_synapse` (two cell blobs with bridges
whose thickness animates), `x006_sliders` (mixer board), `x006_doorway`,
`x006_car`, `x006_mirrorstar`, `x006_dog`, `x006_filmstrip`. Shared props
from the catalogue are used first where they exist (Counter, BarChart,
LineChart, Timeline, Comparison, HookText, name tag, EndScreen).

---

## 1. Hook

**S01** "What did you do on a Tuesday...". The first heading words are
already on screen as the voice starts: HookText "A Tuesday, 3 years ago?"
builds word by word. A calendar page labelled TUESDAY drifts down from the
top and settles centre-right. → next: calendar page.

**S02** "Ollie is trying". Ollie walks in from the left, stops under the
calendar, looks up. On "really trying": thinking pose, squints, leans in.
On "Nothing": shrug, confused face. The calendar page gently wobbles.

**S03** "Don't worry, Ollie". The calendar page folds into the TUESDAY
memory card (morph). Inside it, four tiny vignettes play in turn on
"woke up", "ate", "talked", "laughed" (alarm clock, bowl, two dots chatting,
laughing face icon). On "gone" the icons fade and the card crumbles upward
into particles. Ollie: shocked, small step back. → next: particles.

**S04** "twenty-nine thousand days". The particles spread into a dot grid
(one dot = one day) as a Counter runs to 29,000 with an "estimate" badge
(arithmetic: 80 years). On "tiny fraction", most dots dim and only a
scattered few stay bright. Ollie at the bottom left looks across them,
worried.

**S05** "a man who couldn't forget...". Three bright dots fly up into three
teaser bubbles, one per phrase: Bo buried in floating word tiles (on "man
who couldn't forget"), Kiki beside a flipping calendar ("remembers almost
every day"), a fly prop under a glowing key ("fruit fly"). Bo and Kiki peek
in from behind the bubble edge rather than appearing.

**S06** "on purpose". The bubbles shrink into the brain prop, centre. On
"delete button" a round button rises out of the top of the brain. On
"presses it every single day", Ollie walks up and presses it: three cards
puff off into particles. On "a lot worse", Ollie turns to camera, happy,
small wave. Chapter title card 2 builds from the button (morph).

## 2. The Great Vanishing

**S07** "In the 1880s". Timeline tag "1880s" slides in top-left. A desk
glides in from the right; Reggie walks in from the right behind it and sits
(name tag "as Hermann Ebbinghaus"). On "Himself", Reggie points at his own
chest.

**S08** "nonsense syllables". Letter tiles "DAX", "BOK", "YAT" drop onto
the desk one by one on each spoken syllable, with a soft bounce. On
"recite it perfectly", Reggie reads them; small tick marks appear.

**S09** "Then he waited". A clock on the wall spins forward; the tiles fade
to half. On "learned the same list again", Reggie re-reads; a two-bar
comparison "first time / second time" grows, the second bar shorter; the
gap is labelled "effort saved".

**S10** "Here's what he found". The bars morph into the first point of the
curve. Each number lands as a point on its word: 58% ("twenty minutes"),
44% ("one hour"), 34% ("a day"), 21% ("a month"). Source caption
"Ebbinghaus 1885; Murre & Dros 2015".

**S11** "forgetting curve". The points join into the curve, drawn left to
right. Reggie stands, steps onto the top of the curve and slides down it
like a playground slide on "drops like a cliff", then strolls the flat part
on "flattens out".

**S12** "Now, a myth". A card "You forget half of everything in an hour"
slides in; on "That's not what he measured" a Flamingo "MYTH" stamp lands
with a soft squash. On "effort saved", the card flips to "Effort saved when
relearning". On "the shape is real", the curve gives a small glow.
Reggie exits right, waving. → next: the curve flattens into the diary's
top edge.

**S13** "But what about real life?". Ollie flicks the last tile away on
"real life". Bo walks in from the left carrying a thick diary under his arm
(name tag "as Gert Storms"). On "twenty-four years", the diary's pages
riffle and a Counter on its cover runs 0 → 24 years. On "2021" Bo opens it;
on "two thousand five hundred events" a stream of small cards flies out and
tiles the screen in a grid.

**S14** "sixty-four percent". 64% of the cards light up; the rest dim (no
crumble yet). PieOrStack ring on the side fills to 64%.

**S15** "more than one in three". The dim cards crumble upward one row at a
time. On "exact date", a small calendar flips with a big "2%". Bo scratches
his head (confused).

**S16** "best predictor". Some surviving cards sprout tiny speech bubbles
and photo icons and glow brighter. Bo pins one to a cork board labelled
"COMES BACK LATER" on "Keep that in mind", and winks. → next: cork board
becomes chapter card.

## 3. The Missing First Chapter

**S17** "all the way back". Ollie walks left across the stage and shrinks
smoothly with each step: kid, toddler, baby size (50%), parallax layers
sliding. A Timeline 0 to 10 years draws along the ground; a fog band covers
0 to 3.5 years; a bright marker lands at "3 to 3.5" on "three and a half".
Baby Ollie toddles into the fog, confused.

**S18** "six thousand six hundred people". A crowd of tiny mixed shapes
(crowd generator, dots at this size) fills from both sides. On "thirty-nine
percent", 39% of them light up. 

**S19** "probably fictional". One card assembles itself from flying pieces
on their words: a photo ("photos"), a speech bubble ("family stories"), a
puzzle piece ("fragments"). It snaps together and glows like a real memory.
Stella walks in from the right with a magnifying glass, finds the seams on
"stitched together", raises an eyebrow (thinking).

**S20** "the big question". The card splits into two boxes: "Never stored?"
(empty) and "Stored, then lost?" (locked). Baby Ollie looks from one to the
other, shrugs.

**S21** "Yale". The locked box morphs into the ring scanner. Timeline tag
"2025". Six baby cast members (50% size, no hats) walk in from the left in
a line; one lies on the scanner bed and glides in on "brain scanner". A
screen beside it shows a face icon, a chair icon, a beach icon on "faces,
objects and places".

**S22** "Later, they showed each picture again". Two pictures side by side.
The baby's pupils drift to the old one on "look longer" and stay. On
"hippocampus", a brain inset appears and the seahorse glow brightens.
Caption "strongest after age 1" on "older than one".

**S23** "So babies do make memories". The locked box returns from the
right, glowing softly: "Still in there?". On "getting them back out", a
small key wiggles in the lock but doesn't open. Babies walk off right.

**S24** "baby mice ... adult mice". Timeline tag "2014". Two mouse props
scurry in from the right: small and big, each with a card above. The baby
mouse's card crumbles on "forget much faster"; the adult's stays. On
"brand new brain cells", tiny branches sprout inside a brain inset.

**S25** "slowed that growth". Branch growth slows; the baby mouse's card
stays. On "run on a wheel", the adult mouse hops onto a wheel and runs; the
branches sprout fast; on "forgot faster" its card crumbles.

**S26** "new roads". The branches morph into a small city map; new roads
draw in quickly on "building new roads"; an old map pin slides off course
on "old maps stop working".

**S27** "One warning". A Paper sign "In mice and other rodents, not in
people" rises from the bottom on "warning". Tess walks in from the right and
taps it twice on "not a proven fact". → next: sign morphs into sand strip.

## 4. The Delete Button

**S28** "footprints in sand". A sand strip (desaturated Lemon) across the
stage. Ollie (normal size again) walks across from the left; footprints
appear behind him, then slowly soften on "wear away".

**S29** "Part of it is active". A small brush sweeps in by itself from the
right on "active" and wipes the footprints. Caption: "Old idea: wear and
tear. New idea: active removal."

**S30** "fruit flies". The brush morphs into the fly prop. A Grape smell
cloud drifts in on "smell", a tiny lightning bolt on "shock". The fly
loops away from the cloud on "avoid". A clock spins; on "it forgets" the fly
drifts back into the cloud.

**S31** "Ron Davis". The fly zooms into a simple fly-brain diagram: Lemon
dopamine dots drip onto an Aqua Mint "memory centre" on "keep releasing".
On "blocked", a Paper bar slides across the drip. BarChart: "normal" vs
"blocked", second bar grows to twice the height on "doubled". Caption
"Davis lab, fruit flies".

**S32** "default state". HookText "Forgetting may be the default".
A conveyor belt of cards rolls in from the left; most drop off the end into
a bin on "deletes by default"; a few get a gold "KEEP" stamp on "earns its
place". Ollie watches, amazed.

**S33** "Tonight". The background dims a little; a moon rises on the right.
Ollie yawns and pulls a woolly hat down.

**S34** "synapses". Camera pushes into two cell blobs joined by many small
bridges (synapses). On "where memories live", the bridges
thicken. On "after a few hours of sleep", the night tint deepens and every
bridge thins; Counter "−18%" on "eighteen percent". Caption "Wisconsin,
2017, mice".

**S35** "turns everything down". The bridges morph into a mixer board of
sliders. Day: sliders rise one by one on "lots of connections get
stronger". On "noisy", they jitter slightly. On "turns everything down",
all slide down by the same amount; the tall ones still stand out.

**S36** "It also protects". Ollie asleep on a cloud (lids closed, slow
breathing). Timeline tag "1924": two bars "forgotten after sleep" vs "after
the same hours awake", sleep bar shorter. HookText "Delete the noise. Save
the signal." builds on those words. → next: the cloud becomes the brain.

## 5. Is Your Brain Full?

**S37** "runs out of space". The brain prop with a red "Storage full" bar.
Ollie walks in from the left, taps it, worried. On "almost certainly
wrong", a big Paper X wipes the bar away.

**S38** "twenty-six different sizes". A staircase of 26 bars rises one by
one, left to right. Caption "rat brain tissue, Salk Institute, 2015".

**S39** "a petabyte". The staircase morphs into a phone; on "million
gigabytes" phones stack upward in a tower that reaches the top margin (stays
inside the frame). "estimate" badge settles beside it on "rough estimate".

**S40** "three thousand pictures". Ollie sits in front of a screen as
object icons flick past (Counter → 3,000, caption "3 seconds each"). On "tested them", two cups
appear: full and half full. Ollie points at the right one on "picked the
right one"; Counter "87%". Ollie jumps, excited.

**S41** "space is not why". The faded TUESDAY card drifts by from the right.
Ollie watches it, thinking. On "let's meet some people", he turns and walks
off right, following it. → next: card becomes word tiles.

## 6. The People Who Can't Forget

**S42** "Alexander Luria". Timeline tag "1920s". Stella walks in from the
left with a notebook (name tag "as Alexander Luria"). Bo walks in from the
right (name tag "as S"). Stella reads; each word becomes a tile that flies
into Bo's head. On "repeat it perfectly", the tiles fly back out in order.
A calendar flips "15 years later" on "fifteen years later"; it works again.

**S43** "But there was a catch". Each new word bursts into colour splashes
and small images around Bo. They pile up on "crowded together" until he's
half buried, worried, then shaking. A simple sentence at the bottom keeps
getting covered on "hard to follow".

**S44** "the year 2000". Timeline tag "2000". Stella and Bo walk off. Kiki
walks in from the left to a laptop (name tag "as AJ"). On "emailed", a
paper plane flies off right to a small map of California with a UC Irvine
marker. On "non-stop", a reel of memory cards streams endlessly in her
thought bubble.

**S45** "Give her a date". A date flips up. On "day of the week", "what she
did", "in the news", three cards pop out in turn (calendar, footprints,
newspaper icons) with soft bounces. Caption "HSAM: highly superior
autobiographical memory".

**S46** "Here's the twist". Kiki faces a word-list test board. Comparison
bars "HSAM (11 people)" and "everyone else" grow to about the same height
on "no better". On "their own lives, and dates", her thought bubble glows
again.

**S47** "false memory tricks". A sneaky card slides into Kiki's deck from
below; she accepts it happily on "fell for them too". On "rebuilt, not
replayed", the card visibly assembles from pieces (callback to S19).

**S48** "Henry Molaison". Timeline tag "1953". Kiki walks off right. Reggie
walks in calmly from the left (no hat, name tag "as Henry Molaison"). The
brain prop beside him; on "removed the hippocampus on both sides", the two
seahorse glows dim gently.

**S49** "permanent present". Reggie sits on a bench. Behind him, the
background seasons cycle slowly (Timeline 1953 → 2008). Cards drift toward
him and gently turn back on "could no longer form new long-term memories".
Neutral, calm face.

**S50** "trace a star". A mirror and a star appear in front of him.
Day 1: a wobbly line draws. Day 2, 3: smoother lines on "got better". A
small LineChart of errors drops. On "no memory of ever doing it before",
a "?" floats over his head each day.

**S51** "different systems". The brain prop opens into three labelled
drawers: Events, Facts, Skills, each lighting on its word (cake, globe,
bicycle icons). Reggie stands, gives a small nod, walks off right.

## 7. Memories That Lie

**S52** "aren't safe either". Ollie hugs a stack of cards. While he looks
away, one card quietly changes its picture. Ollie looks back, worried.

**S53** "Loftus and John Palmer". Timeline tag "1974". Tess and Stella walk
in from the right (name tags "as Elizabeth Loftus", "as John Palmer") and
roll a small screen into place. A crowd of shape students watches. On
"films of car accidents", two flat car props bump gently on the screen.
Tess holds up a question card on "how fast".

**S54** "changed one word". The students split into two groups. A speech
bubble "hit" over the left group, "smashed" over the right (the word
shakes). BarChart: 34 mph (55 km/h) vs 41 mph (66 km/h), each bar on its
number.

**S55** "broken glass". "A week later" tag. A bubble "Broken glass?" The
film replays: no glass. On "said yes", glass shards appear inside the
"smashed" group's memory card only. BarChart 32% vs 14%. Caption "There was
no broken glass".

**S56** "plant a whole event". A shopping-mall outline. A baby-sized Ollie
alone in it, sad, built as a card from pieces (S19 style) on "families
described it". On "2025 reanalysis", a balance scale tips from "Headlines"
to "Harder than claimed". On "small details bend easily", a card's shirt
colour flips blue to red.

**S57** "reconsolidation". Ollie pulls a card out of a drawer; it goes
soft and wobbly like clay on "changeable again"; he puts it back and it
hardens with a slightly different picture on "store it once more". Caption
"shown in rats". → next: drawer becomes doorway.

## 8. The Doorway Effect

**S58** "walk into the kitchen". A doorway prop. Ollie walks through from
the left into a simple kitchen outline, stops on "stop", confused, "?"
floating up.

**S59** "Radvansky". Timeline tag "2011". Bo walks in from the right (name
tag "as Gabriel Radvansky") with a clipboard. Comparison: left, a small
shape carries a box across one room; right, the same distance through a
doorway. On "forgot more", the right-hand shape's card dims more.

**S60** "event boundary". As Ollie passes the doorway again, a book page
flips and the old page slides into a drawer on "files it away". On "the
spoon", a spoon lies forgotten on the counter; Ollie looks at it and
laughs. → next: the page becomes the recap strip.

## 9. Forgetting Is the Feature

**S61** "put it all together". A strip of four small panels slides across,
one per phrase: phone tower ("plenty of space"), delete button ("active
delete"), moon ("clean-up every night"), clay card ("edited").

**S62** "Richards and Paul Frankland". Tess and Stella walk in from the
right (name tags "as Blake Richards", "as Paul Frankland") to a board.
HookText "Memory is for the future" builds. An arrow from a card points to
a road sign ahead on "decisions in the future".

**S63** "every dog you've ever met". Ollie with dozens of dog cards
swirling around him on "every detail". A dog prop trots in from the right
on "a new dog walks in". Ollie freezes, overloaded, on "stuck". The cards
merge into one simple "dog pattern" card on "keeps the pattern"; Ollie
relaxes and waves at the dog on "Probably fine".

**S64** "overfitting". Dots on a chart. A wiggly line threads through every
dot ("learns its examples by heart"), a smooth line through the middle.
A new dot appears on "anything new": the smooth line is closer. Labels
"overfits" and "generalises".

**S65** "In their words". Two quote cards build word by word: "Forgetting
is not necessarily a failure of memory" (Richards & Frankland, 2017),
"Without forgetting, we would have no memory at all" (Oliver Hardt).

**S66** "that Tuesday". The faded TUESDAY card drifts in. Ollie walks to it
and gently lets it go on "let it go"; it dissolves into particles that rise
and become the background stars. Ollie smiles, soft happy.

## 10. Keep What Matters

**S67** "bring memories back". Card "1. Bring it back". Ollie tells a story
to Bo and Kiki, who walk in from either side; the memory card above him
glows brighter on "talked about". Photo and exam icons on their words.

**S68** "Two: sleep". Card "2. Sleep": Ollie asleep, the sliders settle.
Card "3. Write it down": Ollie writes in a small diary on "write it down".

## 11. Outro

**S69** "not a camera". A camera prop morphs into a film strip. On
"cutting room floor", most frames are snipped and drift down as fading
cards; a short glowing reel remains, with Ollie on it.

**S70** "next time". Shared outro: next-video card ("What happens if you
stop sleeping?"), subscribe prompt, all six cast walk in from both sides
and wave. Comment prompt "What's your earliest memory?"
