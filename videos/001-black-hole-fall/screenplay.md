# 001 screenplay: What happens if you fall into a black hole?

Draft 3 (after three review passes, see `review.md`). Goes with `script.md`.
This is the human-readable plan that `scenes.json` will be generated from in
Phase 5. Times are planning estimates (about 150 words per minute plus
short visual pauses). Real times will come from the narration audio.

## Visual rules for this video

- Everything follows the locked style guide: navy world, light from the
  top-right, flat shapes, no outlines, no blur, no 3D.
- **The black hole** is a prop, not a character: a flat Ink-black disc
  (`#070B1C`) with an accretion ring made of 3 to 4 flat concentric bands
  (Lemon, Tangerine, Paper) at falling opacity. "Glow" is faked with
  stacked flat rings, never blur. The near side of the ring is brighter
  than the far side (a fixed, static gradient, the one shortcut allowed).
- **Lensing look:** an extra thin arc of the ring drawn over the top of the
  disc and a fainter one under it, so the ring looks "folded". Static
  shapes that scale up as the camera nears. Background stars near the
  disc are pushed outward and stretched into short arcs.
- **The ship** (Bo's home) is a simple rounded capsule in Grape shade with
  one round window. Bo is seen through the window, from the chest up.
- **Stella's suit:** her usual look plus a round Paper helmet outline
  (a clear bubble, 30% opacity fill). Her bow stays visible.
- **Redshift effect:** a Tangerine-to-Flamingo-to-deep-red colour overlay
  on Stella, with opacity falling to 0. Shown only from Bo's point of view.
- **Spaghettification:** squash-and-stretch pushed to the extreme
  (scaleY up to 4, scaleX down to 0.25), face stays readable and amazed,
  never pained. No gore, no tearing apart on screen.
- **Two-clock motif:** whenever time differs, two clocks appear: Bo's (Grape
  rim) and Stella's (Flamingo rim). Used in scenes 5 and 6.
- **On-screen text** uses Fredoka 600 for numbers and labels, Inter for
  source captions. Each sourced number shows a small source caption in the
  bottom-left (for example "NASA, 2024") for 3 seconds.
- **Estimate badge:** any number we calculated ourselves gets a small
  "estimate" tag next to it, so viewers know it is not a quoted figure.

## New shared pieces this video needs (built in later phases)

| Piece | Type | Reusable for |
|---|---|---|
| `BlackHole` (disc, ring, lensing arcs, size prop) | Object | Any space video |
| `Ship` (capsule with window slot for a character) | Object | Space videos |
| `Helmet` (bubble prop on any character) | Prop | Space, underwater |
| `stretch` motion (extreme squash and stretch) | Motion | Gravity, physics |
| `redshiftFade` effect (tint plus fade over time) | Effect | Light, space |
| `DualClock` (two clocks running at different speeds) | Scene | Relativity, time |
| `Starfield` with lensing distortion | Background variant | Space videos |

The rest uses components already planned in the brief: HookText, Counter,
ScaleCompare, Timeline, Comparison, ImageScene, Subtitles, EndScreen.

## Scene list

Format: **ID, time, narration cue**, then component, cast, and what we see.

### Act 1: Hook (0:00 to 0:40)

**S01 · 0:00-0:08 · "Stella has just crossed an invisible line..."**
Cold open, no title. Close-up: Stella in her helmet, drifting downward,
happy and curious, gently waving at camera. Behind her the sky is
squeezed into a bright circle above, the black below. A faint dashed line
passes upward behind her as the camera moves down (the horizon she just
crossed). Text: none. Low hum.

**S02 · 0:08-0:14 · "...in about twelve seconds, she will be gone."**
HookText: a big Fredoka counter "12.8" in the top-right starts ticking
down, then freezes at 12.0 as the scene cuts. Stella keeps smiling,
unaware. Sharp silence on the cut.

**S03 · 0:14-0:26 · "Her best friend Bo is watching..."**
Wide shot. The Ship far away on the left, Bo at the window, worried, hands
pressed on the glass. The BlackHole on the right, tiny Stella next to the
ring, frozen mid-wave and slightly red.

**S04 · 0:26-0:34 · "Two friends. One fall. Two completely different stories."**
Comparison split screen. Left half "BO'S STORY": Stella frozen and fading.
Right half "STELLA'S STORY": Stella falling smoothly. A Paper divider line
draws down the middle.

**S05 · 0:34-0:40 · "...Let's follow Stella all the way down."**
Title card: "WHAT HAPPENS IF YOU FALL INTO A BLACK HOLE?" in Fredoka.
Stella dives off the bottom of the title. Whoosh.

### Act 2: What a black hole is (0:40 to 3:30)

**S06 · 0:40-0:55 · "A black hole is not a hole..."**
Reggie on stage with a pointer. Three crossed-out icons pop in beside him
one by one: a hole in the ground, a tunnel, a vacuum cleaner. Reggie
shakes his head at each (confused to amused).

**S07 · 0:55-1:20 · "Meet Ollie. Today, Ollie is playing the Sun."**
ScaleCompare. Ollie in a Lemon "Sun costume" (a ring of flat triangle rays
around him), big and happy. Label "1.4 million km". Reggie pushes a giant
press down on him; Ollie shrinks to a dot labelled "6 km". The dot turns
black, Ollie's eyes still visible inside, shocked. Source caption: NASA,
Swinburne.

**S08 · 1:20-1:35 · "Its mass stays the same. But its gravity..."**
Icons of a rocket, a radio wave and a light ray try to fly away from the
dot and curl back in. Ollie (as the black dot) looks apologetic.

**S09 · 1:35-1:55 · "Want to make the Earth into a black hole?"**
Ollie now in a blue-and-green "Earth" costume. Press again. He becomes a
marble next to a real-scale marble icon. Counter: "12,742 km" rolls down
to "under 2 cm". Kiki in the corner, mouth open (amazed).

**S10 · 1:55-2:20 · "The edge of this 'no escape' zone... event horizon."**
Diagram. The BlackHole with a dashed Paper circle around it, labelled
"EVENT HORIZON". Reggie walks up to the dashed line, waves his hand
through it (nothing there). Two arrows: outside green "can escape",
inside red "can't".

**S11 · 2:20-2:45 · "In 1916, a German astronomer called Karl Schwarzschild..."**
Timeline begins: a horizontal line with a marker at 1916. A notebook and
pencil icon with "the maths" scribbled. No portrait of Schwarzschild
(brief: no realistic people). Reggie reads the notebook, thinking.

**S12 · 2:45-3:00 · "For decades after that, nobody knew..."**
Timeline scrolls forward. A big question mark hangs over 1916 to 2015.

**S13 · 3:00-3:15 · "In 2015, detectors on Earth felt a tiny shiver..."**
Timeline marker 2015. Two small black discs spiral together and merge; a
ripple expands across the grid (the background grid bends outward in a
ring, a one-off effect). Labels "29 Suns" and "36 Suns". Caption: LIGO.

**S14 · 3:15-3:25 · "In 2019... M87. And in 2022..."**
ImageScene with the two real EHT images (M87* and Sgr A*), slow zoom,
each with its credit. Timeline markers 2019 and 2022. Credit caption:
"EHT Collaboration". Licence: check the licence on each image's ESO or
EHT page before use and add it to LICENSES.md. Fallback if unclear: our
own flat drawing of a glowing ring.

**S15 · 3:25-3:30 · "The closest black hole we know... Gaia BH21..."**
Simple map: Earth dot on the left, Gaia BH21 dot far right, a dotted line
"650 light-years". Bo waves "phew". Stella appears in her helmet with a
thumbs up: "on purpose".

### Act 3: Choose your black hole (3:30 to 6:30)

**S16 · 3:30-3:50 · "Before Stella jumps, she has to make a choice."**
Stella at a "menu board" like a food stand, with two options: SMALL and
GIANT. She taps her chin (thinking).

**S17 · 3:50-4:20 · "Small ones, called stellar black holes..."**
ScaleCompare. A small BlackHole next to a city skyline silhouette made of
flat rectangles; the horizon matches the width of the city. Label "about
60 km (estimate)".

**S18 · 4:20-4:55 · "Giant ones... Sagittarius A star... 18 Suns..."**
Camera pulls back fast. 18 Lemon circles (Suns) line up across a much
bigger BlackHole. Counter: "4,000,000 Suns". Labels "25 million km
across" and "18 Suns (estimate)".

**S19 · 4:55-5:10 · "And the black hole in M87?"**
Pull back again. The solar system's orbits (thin Paper circles, Neptune
outermost) sit comfortably inside the M87 horizon circle. Tiny Ollie
(Earth) is a speck. Label "6.5 billion Suns".

**S20 · 5:10-5:25 · "Take a second and guess..."**
Two buttons: SMALL and GIANT. A cursor hovers. Stella looks at the viewer,
shrugging. 2 second pause with a ticking sound.

**S21 · 5:25-5:55 · "Kiki and Tess are holding hands..."**
Kiki (closer to a black hole on the left) and Tess hold hands, floating.
Arrows on each show pull; Kiki's arrow is longer. They drift apart, arms
stretching like noodles, both worried then laughing. Label "TIDAL FORCE".

**S22 · 5:55-6:05 · "...the Moon has on Earth's oceans..."**
Mini insert: Earth with a water bulge facing the Moon. 4 seconds.

**S23 · 6:05-6:20 · "Near a small black hole... spaghettification."**
Stella near the small black hole. Big arrow on her feet, small on her
head, side arrows squeezing in. She stretches into a long noodle with an
amazed face. A plate-of-spaghetti icon pops up with the word
"SPAGHETTIFICATION" in Fredoka. Comic boing sound. Caption: NASA.

**S24 · 6:20-6:30 · "Near a giant black hole... hardly feel a thing."**
Same setup next to the giant one. Arrows almost equal. Stella stays
normal, thumbs up. Then she ticks GIANT on the menu board.

### Act 4: The approach (6:30 to 9:00)

**S25 · 6:30-6:50 · "In 2024, NASA scientist Jeremy Schnittman..."**
A supercomputer drawn as a wall of flat server racks with blinking dots.
Counter: "10 TB". A laptop icon next to it with a speech-bubble "10+
years". Caption: NASA, 2024. Optional: 3 to 4 seconds of NASA's own
visualization as an ImageScene, credited "NASA's Goddard Space Flight
Center / J. Schnittman and B. Powell" (NASA media is generally free to
use; check the SVS page's usage notes).

**S26 · 6:50-7:05 · "Stella starts about 640 million kilometres away."**
Stella leaves the Ship. Bo waves from the window. Distance bar: "640
million km = 4.3 x Earth to Sun".

**S27 · 7:05-7:30 · "At first, the black hole looks like a black disc..."**
Stella's view. The BlackHole small in the distance with its ring. A
"water around a drain" mini insert: a sink drain swirl icon, 3 seconds.

**S28 · 7:30-8:10 · "As Stella gets closer, things start to look very wrong."**
The lensing build. The disc grows. The extra ring arc appears over the
top and fainter underneath. Background stars slide outward and stretch.
Stella's eyes go wide (amazed). Slow, eerie music swell.

**S29 · 8:10-8:40 · "In the NASA simulation, the fall... three hours..."**
Top-down diagram. A spiral path circling the hole about twice, with a
little Stella icon riding it. A clock in the corner spins through 3
hours.

**S30 · 8:40-9:00 · "And all this time, back on the ship, Bo is watching."**
Cut to Bo at the window with a telescope, focused.

### Act 5: Bo's story (9:00 to 11:30)

**S31 · 9:00-9:25 · "Einstein showed that time does not tick at the same speed..."**
DualClock introduced. Bo's clock (Grape rim) ticks normally. Stella's
clock (Flamingo rim) ticks slower as a "gravity" meter beside it rises.

**S32 · 9:25-10:00 · "NASA's team also simulated a second trip..."**
Tess plays the orbiting astronaut (helmet on). She loops close to the
hole and back to the Ship. Reggie and Ollie on board wait, then grow
little grey "older" eyebrows when she returns. Counter "6 hours" for
Tess, and a badge "36 minutes younger". Caption: NASA.

**S33 · 10:00-10:10 · "...like the one in the movie Interstellar... years."**
Text only: "Fast spin: years" over the BlackHole, which spins faster
(ring texture rotates). No film imagery (copyright).

**S34 · 10:10-10:45 · "To Bo, Stella's movements start to slow down."**
Bo's point of view through the telescope (circular mask). Stella waves,
and the wave slows to a crawl. The redshiftFade effect starts: her
colours slide towards red and she dims. Bo's face goes from worried to
sad.

**S35 · 10:45-11:00 · "...scientists called these objects 'frozen stars'."**
Text "FROZEN STAR" appears in Paper over the frozen, red, faint Stella,
with a thin frost-crystal texture on the letters.

**S36 · 11:00-11:20 · "But... stays frozen there forever... That part is a myth."**
A big MYTH stamp slams onto "FOREVER". Stella's red image fades to nothing
over 3 seconds. Small labels: "giant black hole: minutes (estimate)",
"small black hole: a fraction of a second".

**S37 · 11:20-11:30 · "And that is Bo's story."**
Bo alone at the window, hand on the glass. A quiet beat with no music.

### Act 6: Stella's story (11:30 to 14:00)

**S38 · 11:30-11:50 · "For Stella, time feels completely normal."**
Back to Stella in full colour. Her own clock ticks normally on her wrist.
A small heartbeat line beats steadily.

**S39 · 11:50-12:15 · "And when she crosses the event horizon... nothing happens."**
The dashed horizon line slides up past her. Stella keeps humming along,
looking around. A "POINT OF NO RETURN" sign appears only for the viewer,
not for her. Silence for one full second.

**S40 · 12:15-12:40 · "The centre... is not a place any more. It is a moment in your future."**
Diagram: on the left, outside, arrows point in every direction. On the
right, inside, every arrow bends to point at the centre. Transition: the
centre dot morphs into a calendar page reading "TOMORROW".

**S41 · 12:40-13:00 · "Firing her rockets would not save her."**
Stella fires little backpack thrusters (Paper puff shapes). She still
drifts inward. A small "+ a few seconds" badge appears. Caption:
"Lewis and Kwan, 2007".

**S42 · 13:00-13:25 · "...just 12.8 seconds later..."**
The 12.8 counter from the hook returns, now ticking for real. Callback to
S02 with the same frame layout. Caption: NASA.

**S43 · 13:25-13:40 · "For one like M87... up to about a day."**
Counter "12.8 s" morphs to "about 1 day" with an "estimate" badge.

**S44 · 13:40-14:00 · "...see the whole future of the universe flash before your eyes."**
Stella looks back over her shoulder: a fast-forward montage of galaxies
spinning (thought bubble) gets a MYTH stamp. Then her real view: the stars
behind her, bent into a bright warped circle.

### Act 7: The centre (14:00 to 15:30)

**S45 · 14:00-14:25 · "At the centre... singularity."**
Diagram: a dot with an "infinity" sign above it. Reggie at a whiteboard
writes an equation that ends in "= infinity". The marker squeaks.

**S46 · 14:25-14:45 · "...it usually means the equation has stopped working."**
The whiteboard equation cracks and a small "ERROR" banner falls off.
Reggie confused.

**S47 · 14:45-15:15 · "...most real black holes spin... Pancake instead of spaghetti."**
Split: left, Stella as a noodle (non-spinning). Right, the BlackHole spins
and Stella squashes into a flat pancake shape (scaleY 0.3, scaleX 2), face
still amazed. Caption: JILA, CU Boulder.

**S48 · 15:15-15:30 · "...nobody knows. Not yet."**
Full cast on stage, all shrugging together.

### Act 8: The unsolved mystery (15:30 to 17:30)

**S49 · 15:30-16:00 · "In 1974, Stephen Hawking showed..."**
Timeline marker 1974. Tiny Paper dots drift off the BlackHole's edge; the
disc shrinks very slightly. Counter "far longer than the age of the
universe". Label "never observed". No portrait of Hawking.

**S50 · 16:00-16:30 · "Quantum physics has a rule: information is never truly destroyed."**
A book (with "STELLA" on the cover) burns into flat smoke puffs and ash
shapes; small letters swirl inside the smoke, showing the information is
scrambled, not gone.

**S51 · 16:30-16:50 · "So what happens to the information about Stella..."**
The BlackHole shrinks to nothing. A big question mark where it was. Labels
"lost?" and "escaped?". Bo and Reggie face each other, each holding one
label.

**S52 · 16:50-17:10 · "In 2012, a group of four physicists... firewall."**
The dashed horizon line turns into a crackling Tangerine wall of flat
flame shapes. Stella approaches, worried. Caption: Scientific American.

**S53 · 17:10-17:30 · "Important: the firewall is an idea, not a discovery."**
Big label "IDEA, NOT DISCOVERY" stamps across the screen. The firewall
fades back to the dashed line. Reggie and Bo shrug.

### Act 9: Takeaway (17:30 to 18:40)

**S54 · 17:30-18:00 · "So let's put Stella's story back together."**
Comparison split screen again, mirroring S04. Left: Bo's story replays in
4 quick panels (slow, red, faint, gone). Right: Stella's story in 4 panels
(cross, normal clock, 12.8, end).

**S55 · 18:00-18:20 · "...our two best theories... stop agreeing."**
Two big puzzle pieces labelled "GRAVITY" and "QUANTUM" fail to click
together over the BlackHole. They shake and bounce apart.

**S56 · 18:20-18:40 · "...the only way to find out for sure would be to jump in."**
Slow push in on the BlackHole until the screen is black.

### Act 10: Keep asking (the ending, 18:40 to 19:00)

**S57 · 18:40-18:50 · "Don't worry about Stella. She is a cartoon. She is fine."**
Lights up. Stella pops back on stage in one piece, waving, helmet under her
arm. Bo runs in and hugs her.

**S58 · end screen · "...more big questions waiting in the other videos on this channel. Subscribe... keep asking the big questions."**
End screen for YouTube's elements (last 20 s): "Thanks for Watching", then "Keep Asking the Big
Questions" at the top left; a subscribe circle on the left with Stella and Bo pointing at it; two
empty 16:9 frames on the right for two video elements. No "Outro" on screen and no named next
video (creator's note, 24 Dec 2026: the posting order is open).
