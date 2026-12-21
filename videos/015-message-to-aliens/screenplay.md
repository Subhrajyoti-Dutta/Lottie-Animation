# Screenplay: The Message We Sent to Aliens

Video 015 · Version 4 (production) · 2026-12-21
Matches `narration/script.md` scene for scene (S01 to S70). Replaces the
draft 3 screenplay. Follows every rule in `docs/production/LESSONS-FROM-001.md`.

## How this video looks

**Cast roles (this video only)**

| Cast | Plays | Look | Name tag when playing a real person |
|---|---|---|---|
| Stella | The viewer, our guide | Beanie and bow | - |
| Bo | Arecibo staff; Bernard Oliver; Ken Chaffin | Tilted beanie (hard hat in S63) | "Bernard Oliver", "Ken Chaffin" |
| Ollie | Frank Drake, the designer | Pencil prop | "Frank Drake" |
| Reggie | The worriers: Ryle, Lawton, Hawking | Bobble hat | "Martin Ryle", "Tony Lawton", "Stephen Hawking" |
| Kiki, Tess | The aliens who receive it | Antenna headband prop, hats off | - |
| Stella (S61) | Keli Chaffin | Beanie and bow | "Keli Chaffin" |

Name tags use the 001 `name_tag` helper (Ink on Lemon, body font) and stay
on screen at least 3 s. Props never get faces.

**Recurring devices**

1. **The Grid** (`x015_grid`): the real 23 x 73 bit pattern of the message,
   built from the published bit string. Off cells in Grid colour, on cells in
   Paper. Parts light up one by one in palette colours (counting Paper,
   atoms Grape, recipe Aqua Mint, helix Cobalt, human Flamingo, solar system
   Lemon, telescope Tangerine). Drawn as one path per colour layer (light to
   render). It is the main morph anchor of the video.
2. **The Signal Ribbon** (`x015_ribbon`): a line of Paper dots travelling
   through space, with a small Counter riding on it.
3. **The Far Planet**: a Grape horizon with a Lemon ring planet in the sky.
   The aliens (Kiki and Tess) only ever appear here, so they are never
   confused with humans. They always arrive by walking in over the horizon
   curve or rising on a small hover-disc prop.
4. **The Dish** (`x015_dish`): our drawn Arecibo dish (bowl, three towers,
   hanging platform). Lit from the top right like everything else.
5. **Badges**: "estimate" and "our calculation" badges (001 `badge` helper)
   on every estimate and every number we worked out.

**Transitions** follow lessons 15 to 19: each scene hands one shape to the
next (the Grid, the Ribbon, the Dish, a planet dot), the rest leaves one by
one, big changes land in the pauses, cast are `nokey` from chapter 2 on.

**Real images** (only with a verified licence, credit on screen and in
CREDITS.md; requested through the orchestrator, drawn fallback otherwise):
- M13 by Hubble (ESA/Hubble and NASA, CC BY 4.0) in S42.
- "A Sign in Space" decoded image (ESA, check licence) in S61.
- Arecibo aerial photo only if a public-domain NSF/NAIC image is confirmed;
  otherwise the drawn Dish is used everywhere.

**Music beds per chapter** (001 rules: ducked under the voice, swells only in
pauses over 2.5 s): 1 curious pulse; 2 warm wonder; 3 playful puzzle; 4
steady discovery; 5 light comic; 6 vast and slow; 7 tense, low; 8 playful
montage; 9 tense then sad; 10 and 11 warm resolve.

**Sound families** (varied, sparse, max 3 per scene, at least 1.2 s apart):
soft blips for bits, a low radio warble (our own two-tone synth, S03 and
S22), pops for planet dots, a soft thud plus dust for the collapse (S64),
pad swell on chapter cards. A "radio beep" family may need adding to
tools/sound/make_sounds.py (requested through the orchestrator).

---

## 1. Hook

**S01** · "On the 16th of November, 1974..."
Night sky over the Dish. The date types in word by word, top left. On
"message", the platform glows Lemon and the Signal Ribbon leaves the dish
and climbs off the top right. Stella walks in from the left edge, looks up
as the ribbon passes (gaze follows it), *amazed*.

**S02** · "It lasted less than three minutes..."
Carry: the Ribbon. Four dots on the ribbon swell into the four things it
carried, each on its word: a stick human, a twisting double helix, a row of
planet dots, a tiny dish. A Counter "2:48" ticks up quietly in the corner.
Stella points at each one as it appears (gesture on every word).

**S03** · "At the ceremony... walked out."
The four icons shrink back into the ribbon, which morphs into the outline of
a white tent. Inside: rows of mixed small cast (crowd generator) facing a
little stage; a speaker cone pulses with our own warbling two-tone sound.
Stella is in the front row. On "stood up", the crowd stands in a ripple
(back rows first), on "walked out" they walk off through the right side of
the tent, Stella *shocked* at first, then she follows.

**S04** · "Not in protest..."
Slow pan right (camera only). The crowd walks into view outside, lines up
and looks up. The Dish rises into frame from below as the camera tilts up;
on "firing it into space" its beam pulses. Everyone *amazed*, a few hop.

**S05** · "That message is still flying..."
The beam becomes the Ribbon in deep space (morph). Counter on the ribbon:
"52 light-years" + "our calculation" badge. Ahead, a fuzzy ball of dots
(M13) drifts slowly sideways, away from the ribbon's path, on "will have
moved". On "three of the facts", three Tangerine "!" tags drop onto the
ribbon one by one.

**S06** · "So what did we actually say?..."
Four questions arrive word by word, each answered by one cast reaction:
Stella *thinking* (what did we say), Ollie walks in from the right *confused*
(who decided), Bo peeks in from behind the question text *worried* (what did
we get wrong), and on the Far Planet inset Kiki and Tess rise on their
hover-disc *curious* (has anyone answered). On "line by line", the Ribbon
folds itself into the dim Grid. Chapter card 2 follows.

## 2. The Biggest Ear on Earth

**S07** · "To understand the message, start with the machine..."
Carry: the Grid shrinks to a pin on a world map (MapZoom) and lands on
Puerto Rico. Zoom into green hills (Aqua Mint layers, parallax); a sinkhole
opens; the Dish builds itself into it piece by piece (bowl, towers, cables,
platform). Labels on their words: "305 m", "about 1,000 ft", "about 20
acres" (a soft grid of football pitches fades across the bowl).

**S08** · "For about half a century..."
A short horizontal Timeline under the dish: "1963" to "2016" with a Lemon
crown icon riding along it. On "Arecibo", the name writes in big Fredoka
above the dish.

**S09** · "Meet Bo..."
Bo walks in from the control building on the left, headphones on, sits at a
small desk and listens (head bobs). Name tag: none (Bo is "staff"). Three
cards flip up above him, each on its word: a spinning Mercury, a pulsing
star with "neutron star" label, an asteroid with radar arcs bouncing back.
Bo reacts to each: nod, *amazed*, *happy*.

**S10** · "But in 1974, the telescope got a big upgrade..."
A crane arm lowers a new box onto the hanging platform (radar transmitter).
Bo gives a thumbs up. Banner "1974 upgrade". On "send a message to the
stars", Bo looks up, then at camera, *excited*.

**S11** · "Let's be honest about why..."
Quote card slides in from the right edge: "strictly a symbolic event, to
show that we could do it." with "Donald Campbell, Cornell astronomer".
Bo plays Campbell here only through a shrug; no name tag on Bo (Campbell is
quoted, not acting). "Demonstration of power" stamp on "power".

**S12** · "And it was powerful..."
The platform glows; a narrow beam forms on "one narrow beam". Counter "450
kW" counts up beside the beam.

**S13** · "Frank Drake, the astronomer who led the design..."
Ollie walks in from the left carrying a pencil; name tag "Frank Drake"
fades up beside him. Comparison: a small Sun icon on the left with a faint
radio glow, Earth on the right with the thin bright beam. Counter "x
10,000,000" on "ten million". Stella walks in from the right and
shields her eyes, *amazed*.

**S14** · "For under three minutes..."
Pull back: Earth as a tiny lighthouse in a dark galaxy, beam pointing one
way. On "Saying one thing", the beam's tip becomes a single blinking dot.
On "what?", Stella turns to camera, *thinking*. Chapter card 3.

## 3. How to Write to Aliens

**S15** · "Imagine you have to write a letter..."
Stella sits at a desk with an envelope. Split screen: the Far Planet slides
in on the right; Kiki and Tess walk in over the horizon. Over them, three
icons pop softly and are crossed out on their words: an alphabet block
("language"), "ABC" ("alphabet"), an eye ("eyes"). The aliens look at each
other, *confused*.

**S16** · "Meet Ollie..."
Ollie walks in from the left; name tag "Frank Drake". He writes "1 2 3 5 7
11 13" in the air with his pencil; on "prime numbers" the primes glow Lemon
and the others fade.

**S17** · "He had tested this idea before. In 1961..."
Timeline marker "1961". Ollie drops envelopes into five mailboxes; five
small cast scientists walk in from the right, open them, scratch their
heads (*confused*), one by one. The last one is Bo, name tag "Bernard
Oliver": his eyes widen, *excited*, motion *jump* on "cracked it".

**S18** · "And Oliver reportedly answered..."
Bo writes back on a tiny pixel grid; the pixels fill into a martini glass
with an olive, on "olive". "reportedly" badge. Ollie laughs (*happy*).

**S19** · "In 1974, Drake built a new puzzle..."
Ollie at a desk with graph paper. Two small helper cast walk in with notes;
a caption "with help from students and colleagues, including Carl Sagan"
writes in word by word (Sagan is named, not drawn).

**S20** · "Here's the trick..."
A long single line of dots streams in from the left; Counter "1,679". On
"23 times 73", the equation builds "1,679 = 23 x 73", and both numbers get
a "prime" tag.

**S21** · "So if you're an alien..."
Carry: the line of dots flies to the Far Planet, where Tess and Kiki stand
beside two empty frames. Tess stacks the dots 73 across: static, she droops
(*confused*), antennae sag. Kiki stacks them 23 across: a faint picture
appears; both *excited*, motion *jump*. (2 s music beat in the paragraph
pause.)

**S22** · "The ones and zeros were sent by switching..."
A simple two-level wave (high = 1, low = 0) scrolls across; our own
two-tone warble plays softly; a metronome dot ticks "10 per second".

**S23** · "And here's the surprise..."
ScaleCompare: a phone outline with one text bubble labelled "140 bytes",
next to the message bar "210 bytes", which equals one and a half bubbles.
"Our calculation" badge. Stella laughs, *happy*. The bar morphs into the
dim Grid. Chapter card 4.

## 4. Reading the Message

Layout for the chapter: the Grid on the left third (tall), the explainer on
the right, Kiki and Tess at the bottom right on a strip of Far Planet
ground, reading along. Each part stays lit once explained.

**S24** · "The colourful version..."
The coloured Grid flashes in, then drains back to plain Paper on navy on
"just on and off". Kiki and Tess rise in on their hover-disc and settle at
the bottom right. On "seven parts", seven small brackets appear down the
Grid's side.

**S25** · "Part one: counting..."
Top rows light Paper. Explainer: ten columns of bits; each turns into a
digit 1 to 10 as its marker dot blinks. 8, 9 and 10 visibly overflow into a
second column. Tess counts on her glove fingers, *thinking*.

**S26** · "Part two: the atoms of life..."
Rows light Grape. "1 6 7 8 15" turn into element tiles H, C, N, O, P on
their words, then the tiles gather around a small DNA icon. Kiki *amazed*.

**S27** · "Part three: the recipe..."
Rows light Aqua Mint. Twelve small formula tiles snap together into ladder
pieces: sugar, phosphate, then four base tiles A, T, G, C on "four
letters".

**S28** · "Part four: the double helix..."
Centre lights Cobalt; the two curves twist slowly. A number counts up the
middle to "4,294,441,822" ("about 4.3 billion"). On "Remember that
number", a Lemon pin with "remember this" sticks to it.

**S29** · "Part five: us..."
The figure lights Flamingo. Stella walks in from the right edge of the
explainer and copies the figure's pose. On "four point two nine billion",
the population Counter on the right of the figure counts up, "(1974)".

**S30** · "To its left is a much smaller number: fourteen..."
"14" glows left of the figure. "Not metres" and "Not feet" cross out. A
ruler builds itself from 14 radio-wave squiggles beside Stella, each
labelled "12.6 cm" as it stacks. Total "about 1.76 m". Stella stands up
straight against it, then shrugs, *happy*.

**S31** · "The message uses its own signal as a ruler..."
Kiki pulls a measuring tape made of waves out of the signal itself and
holds it up, *excited*. Tess claps.

**S32** · "Part six: our address..."
Row lights Lemon: one big dot and nine small ones pop in left to right
(soft pops, varied). On "the third one is lifted up", the third dot hops up
to touch the figure. Tess points, motion *point*.

**S33** · "Part seven: the sender..."
Bottom lights Tangerine: the dish shape. Explainer: our drawn Dish with
"2,430 waves" stacking under it and "about 306 m".

**S34** · "So in about two hundred bytes..."
The full coloured Grid glides to the centre (carry). Seven short captions
appear one by one beside their parts on the narrator's words. Kiki and Tess
hold up the printout, *happy*. On "not perfect", the population number
flickers. Chapter card 5.

## 5. What We Got Wrong

**S35** · "The message is more than fifty years old..."
Carry: the Grid; the "remember this" pin wiggles and flies to a BarChart:
"1974 message: 4.3 billion" vs "today: about 3 billion". Bo walks in with a
clipboard, *worried*, on "Human Genome Project".

**S36** · "Then there's the solar system..."
The ninth dot on the Grid turns grey; a tag "dwarf planet (2006)" hangs from
it. Stella walks over and pats it, *sad*, then *happy* again.

**S37** · "Next, the population..."
Dot-grid crowd: 43 dots for 1974 (each dot 100 million), then it grows to 82
dots, row by row. Counter "4.3 bn" to "8 bn+". Caption "only about half of
us" + "our calculation" badge.

**S38** · "And some choices were just guesses..."
Far Planet: Tess flips the Grid upside down and swaps on and off; it turns
to noise. Both *confused*, Kiki shrugs.

**S39** · "Now, there was one moment..."
Top-down golden wheat field (Lemon stripes) beside a small dish
("Chilbolton"). The crop pattern draws itself in, row by row, matching the
Grid shape. Stella and Bo stand at the field edge, *amazed*.

**S40** · "But it had been changed..."
Side by side: the real Grid and the crop version. Four differences ring in
one by one on their words: "Si" tile, the changed helix, a big-headed figure,
a circle where the dish was.

**S41** · "It was a fun idea..."
Quote card: "highly improbable" (SETI Institute). Behind the field, a small
crowd extra tiptoes off with a rake, *happy*. On "flattening some wheat", a
Far Planet inset slides in at the top right: Kiki and Tess look at a photo
of the field, then at each other, *confused*.
Chapter card 6.

## 6. Where Is It Going?

**S42** · "So where did we send it?..."
Star map: Hercules as simple dots and lines; a slow push into M13. Real
Hubble image of M13 (ESA/Hubble and NASA, CC BY 4.0) fades in over the
drawn dots with its credit; drawn fallback if not available. Caption
"100,000+ stars · about 25,000 light-years".

**S43** · "M13 is about twenty-five thousand light-years away..."
Timeline: "1974" to "about 26,974 (arrival)" to "about 51,974 (earliest
reply)". Stella walks onto the timeline with a lunch box and sits down to
wait, *sad*, swinging her legs.

**S44** · "But there's a bigger problem..."
Top-down galaxy disc (slow swirl). The Sun dot and M13 each move along
their orbits. The Ribbon heads to a dashed ghost circle where M13 *was*.

**S45** · "How much will we miss by?..."
Two speech panels, side by side, on their words: "still reaches near the
centre" / "most stars drift out of the beam". Bo and Stella each take one
side; Bo shrugs. "Astronomers don't agree" heading.

**S46** · "Right now, after fifty-two years..."
Carry: the Ribbon, Counter "52 ly" + "our calculation". A single star ahead
labelled "first star in path, about 395 ly"; Counter "about 340 years to
go" + "estimate" badge.

**S47** · "And even if it reaches someone..."
Far Planet: Kiki holds a tiny dish to her ear, listening. Heading "Could
they hear us?" arrives word by word.

**S48** · "Our mobile phone signals fade..."
BarChart (horizontal, linear, so the phone bar is a thin sliver on
purpose): "mobile phones: about 4 ly", then "planetary radar: about 12,000
ly" grows on its word.

**S49** · "That sounds huge. But M13 is twice as far..."
A third bar "M13: about 25,000 ly" grows past the radar bar; a Lemon
bracket "twice as far". Then a stopwatch: "1 hour" vs "under 3 minutes".
On "exactly the right three minutes", the Ribbon zips past just above
Kiki's head; she turns too late, *shocked*. Chapter card 7.

## 7. Should We Be Shouting?

**S50** · "Not everyone was happy... Meet Reggie..."
Reggie walks in from the right, wringing his hands, *worried*. Name tag
"Martin Ryle". Quote card "malevolent or hungry" + "reportedly" badge. On
"ban future messages", Reggie holds up a stop sign.

**S51** · "In the science journal Nature..."
Name tag changes to "Tony Lawton". Quote card "a very nasty precedent".
Behind him, small dishes pop up one by one around a globe, each firing a
beam. On "A little warning", Reggie raises a finger.

**S52** · "Decades later, the physicist Stephen Hawking..."
Name tag changes to "Stephen Hawking". Quote card with his words, arriving
word by word. Reggie looks up at the sky, *worried*. No wheelchair, no
likeness: the cast character only.

**S53** · "In 2015, a group of scientists and writers..."
A scroll unrolls with many signature squiggles. The last line enlarges: "it
is prudent to listen before we shout." Reggie puts a finger to his lips.

**S54** · "On the other side..."
Comparison layout: "Risk" (Reggie, *worried*) vs "Tiny chance, and we leak
anyway" (Bo walks in from the left, *neutral*, motion *shrug*). A balance
scale wobbles and settles level. "Nobody knows" lands as the last heading;
Stella between them, *confused*. Chapter card 8.

## 8. We Kept Shouting Anyway

Format: a Timeline across the top (1962 to 2017). Each message drops a card
onto it and draws its own beam from Earth to a small labelled star.

**S55** · "Here's the thing... In 1962..."
Card "1962". A dish sends dots and dashes to Venus, which bounce back, then
a faint copy keeps going outward. Text: "Mir · Lenin · USSR" with "peace /
world" under Mir.

**S56** · "In 2008, NASA beamed the Beatles song..."
Card "2008". Music-note icons ride a beam to Polaris ("about 431 ly").
Quote card: "Send my love to the aliens." (Paul McCartney). No song audio,
no Beatles imagery.

**S57** · "That same year... Doritos..."
Card "2008". A plain unbranded snack-bag icon rides a beam to "47 UMa · 42
ly". On the Far Planet, Tess catches a tiny TV, watches, *confused*, then
*happy*. Badge "about 2050 · our calculation". No logo.

**S58** · "In 2009, an Australian project..."
Card "2009". A swarm of text bubbles flies out (Counter "25,880"). It
reaches a planet labelled "Gliese 581d", which fades to a dashed outline
with "?" on "probably does not exist". Stella facepalms, *sad*.

**S59** · "And in 2017, a project called Sónar Calling..."
Card "2017". Music notes and a maths sheet go to "GJ 273 · about 12 ly". A
return arrow lands on "early 2040s: earliest reply" + "our calculation".
Stella circles the date on a calendar, *excited*. Chapter card 9.

## 9. The Sender Is Gone

**S60** · "Now flip it around..."
Mars with a small orbiter drifts in from the top right; a beam points back
at Earth. Caption "A Sign in Space (2023)".

**S61** · "About five thousand people worked on it..."
A big crowd of tiny cast at laptops (crowd generator). Counter "about
5,000", "signal found in 10 days". Calendar flips to "June 2024". Bo and
Stella step forward from the crowd with name tags "Ken Chaffin" and "Keli
Chaffin" and hold up the picture: five clusters of dots (real ESA image if
licensed, drawn otherwise), caption "five amino acids".

**S62** · "Think about that..."
Heading "about a year to decode" arrives word by word. Stella *thinking*.

**S63** · "And Arecibo?..."
Our Dish at dusk. "August 2020": an auxiliary cable snaps and swings,
leaving a gash across the bowl. "November 2020": a main cable snaps. Bo in
a hard hat looks up, *worried*. A notice board slides in: "too dangerous to
repair".

**S64** · "And just before eight in the morning..."
"1 December 2020, just before 8 a.m.". The platform drops into the dish
(eased fall, soft thud, dust puff). Calm, no exaggeration. On "Nobody was
hurt", Bo and a small crowd stand outside, safe, *sad*.

**S65** · "A team of students had already won..."
An envelope "Last Arecibo Message" sits on a desk, unsent. Carry: back to
the Grid; the Tangerine telescope at the bottom slowly turns to a dashed
outline while the Ribbon keeps flying. Quiet. Chapter card 10.

## 10. What It Really Said

**S66** · "So what did humanity's most famous message..."
The full Grid, lit part by part again on each phrase. The whole cast walks
in from both sides and stands in a row below it, each holding the colour
card of one part.

**S67** · "Some of it is out of date..."
The three Tangerine "!" tags reappear on their parts; the Ribbon drifts
past M13's ghost circle. Ollie (Drake) nods slowly.

**S68** · "But maybe aliens were never the real audience..."
Slow pull back from the Grid to Earth, then to the cast sitting on a hill
looking up at the stars. Stella turns to camera, *thinking*. Chapter card 11.

## 11. Outro

**S69** · "So now it's your turn..."
An empty 23 x 73 grid with a blinking cursor. Heading "1,679 bits. What
would you send?". Ollie hands Stella the pencil.

**S70** · "If you enjoyed this..."
Shared outro and end screen (next video tile: the Wow! signal; subscribe).
Kiki and Tess wave from the Far Planet corner.

---

## Props needed

Own props (`videos/015-message-to-aliens/props.tsx`, prefixed `x015_`):
`x015_grid` (the bit grid, part colouring, flicker, dashed part),
`x015_ribbon` (signal dots + riding counter), `x015_dish` (Arecibo dish,
cable snap, platform fall), `x015_farplanet` (horizon and ring planet),
`x015_hoverdisc`, `x015_antenna` (headband accessory for Kiki and Tess),
`x015_wave` (two-level bit wave), `x015_wheat` (crop field).

Shared props to reuse first (catalogue in STATUS.md when ready): world map,
timeline, counter, bar chart, comparison, quote card, badges, planets,
crowd generator, calendar.
