# Screenplay: The Wow! signal

Scene-by-scene visual plan for `script.md`. Draft 2 (revised in review pass 3,
see `notes.md`). Timings are estimates from word count at 150 words per
minute plus pauses; final timing comes from the real voice track (whisperX).

## Casting

Only the locked cast and simple variations of it. Real people are played by
cast members with a small name tag (Inter 500, Paper on a Navy pill), never
drawn as humans. No photos of real people.

| Role | Played by | Look for this video | Why |
|---|---|---|---|
| Kiki, our curious guide (audience stand-in) | Kiki | Default bow | Asks the viewer's questions in thought bubbles; links acts together |
| "The Believer" (running gag) | Stella | Default beanie, swaps to a toy antenna headband when she says "aliens" | Comic voice of hope; never mocked, just rushed |
| "The Skeptic" (running gag) | Tess | Default pointy hat, tiny clipboard | Calm voice of doubt; she is right often, but not always |
| Jerry Ehman | Ollie | No hat, red pen prop, name tag | Finds the signal |
| Robert Gray | Reggie | Striped bobble hat, fishing rod prop in S21, small backpack | The man who would not give up |
| Abel Méndez and the Arecibo team | Bo + 2 small crowd shapes | Bo with tilted beanie and a laptop | The twist |
| Cocconi and Morrison, Frank Drake, Simon Ellingsen, David Kipping, Alberto Caballero | Small crowd shapes (cast variations at 60% size, random palette) with name tags | No hats | Brief cameos only |
| Big Ear | Drawn object, not a character | Flat grey-blue reflector, Paper highlights, inner shade bottom-left | |

Stella and Tess appear together as a pair at key turns (S03, S15, S27, S36).
Their exchange is visual only (expressions, props, short bubbles), never
spoken, so the narration stays one voice.

## New visual pieces this video needs

All are generic and should be built in `shared/scenes/` (repo rule 2), not
inside this video folder. Each is reusable by other videos.

| Piece | Used in | Reuse potential |
|---|---|---|
| `PrintoutScroll`: dot-matrix paper strip that scrolls, with a highlight ring | S02, S07 to S09, S38 | Any "old data" story |
| `SkyDrift`: star field drifting behind a fixed window, with a beam outline | S05, S09, S16, S17 | Any telescope or orbit scene |
| `SignalMeter`: bar that rises and falls with a value, plus a sparkline | S01, S09 | Any intensity or loudness |
| `RadioDial`: horizontal frequency dial with a marker and a glowing band | S10 to S14, S32 | Frequencies, spectra |
| `SuspectBoard`: cork-board style line-up with stamps (RULED OUT, UNLIKELY, OPEN) | S24 to S27 | Any mystery video |
| `QuoteCard`: quote text with name and role, no portrait | S19, S21, S27, S34, S35 | Every video |

Existing planned components used: HookText, Counter, LineChart, ScaleCompare,
MapZoom, Timeline, Comparison, Subtitles, Transitions, EndScreen.

## Colour use for this video

- The Wow! signal itself is always **Lemon** (#FFCB2E), so viewers learn to
  spot it. Noise is Paper at 25%.
- Hydrogen and the hydrogen line are **Aqua Mint**.
- Red pen circle: Flamingo (closest palette colour; no new red added).
- Magnetar flash: Grape core with a Paper ring.

---

## Scenes

Format: **id · title · estimated time** then Visual, Characters, On-screen
text, Motion and sound. Text on screen is kept short (B2 viewers, mobile).

### COLD OPEN

**S01 · Seventy-two seconds · 0:00 to 0:15**
- Visual: black screen fades into the navy grid. A thin Paper noise line runs across the middle. A `SignalMeter` bar (Lemon) suddenly climbs to 30x and a big "72" `Counter` ticks down from 72 to 0 in the corner. At "silent", the bar collapses and the whole frame holds still for one beat.
- Characters: none (pure tension).
- On-screen text: "72 SECONDS" (HookText), then "Never heard again".
- Motion and sound: static hiss, a single rising tone that cuts out hard at "silent".

**S02 · The red pen · 0:15 to 0:42**
- Visual: night field, a small silhouette of Big Ear, a lit window. Inside, a `PrintoutScroll` feeding out of a printer. Cut to a few days later: the paper on a desk, a Flamingo pen circle drawing itself around a column, then "Wow!" written in the margin in a hand-drawn style.
- Characters: Ollie (as Jerry Ehman) seen from behind, leaning over the paper, then turning with an **amazed** face on "Wow!".
- On-screen text: "Aug 15, 1977 · Ohio", name tag "Jerry Ehman".
- Motion and sound: printer chatter loop, pen squeak, music sting on "Wow!".

**S03 · The question · 0:42 to 1:20**
- Visual: `RadioDial` sweeps, the marker snaps near 1420 with an Aqua Mint glow. Then the Believer and Skeptic pair: Stella pops in **excited** wearing the antenna headband, Tess beside her **thinking**, tapping her clipboard. On "December 2026", a journal cover card (generic, our own design: "The Astrophysical Journal, Dec 2026", no logo) slides in. Three quick icons on "dead star, cold gas, box of old data".
- Characters: Stella (excited, jump), Tess (thinking, eyebrow), Kiki enters last, **confused**, a "?" bubble.
- On-screen text: "Was it aliens?" then title card "THE WOW! SIGNAL".
- Motion and sound: title transition; channel sting.

### ACT 1 · THE EAR IN THE FIELD

**S04 · Meet Big Ear · 1:20 to 2:00**
- Visual: wide drawn landscape: green-navy field, Big Ear as a long flat metal plane tilted up, a curved wall at the far end. A radio-wave line bounces flat reflector, curved wall, receiver (animated path). Then `ScaleCompare`: Big Ear's area next to 8 small tennis courts outlined in Paper.
- Characters: Kiki walks onto the reflector, tiny, looks around (**amazed**).
- On-screen text: "Big Ear · Ohio State University", "≈ 2,200 m²", "> 8 tennis courts".
- Motion and sound: camera pans along the reflector (parallax layers); wind ambience.

**S05 · Let the Earth do the work · 2:00 to 2:32**
- Visual: split view. Left: Earth spinning slowly with Big Ear as a dot. Right: `SkyDrift`: stars slide through a fixed rectangular window (the beam). A star enters, crosses, leaves; a stopwatch shows 0 to 72 s.
- Characters: Kiki sits on a train-seat-shaped box looking out of a "window" as stars pass, like scenery.
- On-screen text: "72 seconds per point" (keep on screen as a callback chip in the corner for S09).
- Motion and sound: soft train rhythm under the music for the window gag.

**S06 · The first full-time alien listener · 2:32 to 2:50**
- Visual: `Timeline` chip "1973: first full-time SETI observatory". Montage of nights: moon arcs, printout grows longer and longer, all ones and blanks.
- Characters: Ollie yawning at a desk, a coffee mug, then **sad** shrug at "Nothing. Just noise."
- On-screen text: "SETI = Search for Extraterrestrial Intelligence".
- Motion and sound: clock ticks speeding up, then silence for "Until that night".

### ACT 2 · 6EQUJ5

**S07 · The printout · 2:50 to 3:19**
- Visual: empty control room, printer running, clock reads 11:16 pm. Cut to desk: `PrintoutScroll` close-up, columns of 1, 2, blanks. The camera slows on one column; characters 6 E Q U J 5 light up in Lemon one by one with the narration.
- Characters: Ollie (Ehman), **neutral** then **shocked** as the column lights.
- On-screen text: "11:16 pm", then big "6EQUJ5".
- Motion and sound: printer, then everything drops out except a heartbeat thump per letter.

**S08 · It is not a message · 3:19 to 3:47**
- Visual: Stella holds "6EQUJ5" like a secret message, antenna headband on. A red "X" (Flamingo) stamps it. The letters slide into a `SignalMeter` legend: blank = 0, 1 to 9, then A = 10, B = 11 ... arranged as a ruler.
- Characters: Stella (**excited**, then **confused**), Tess hands her a ruler (**happy**, small smile).
- On-screen text: "Not a code. A volume meter." Legend ruler.
- Motion and sound: a soft "boop" on the X.

**S09 · Reading the volume meter · 3:47 to 4:32**
- Visual: `LineChart` builds point by point: 6, 14, 26, 30, 19, 5 over a 72 s axis, Lemon line with dots, each letter label above its dot. Then the curve is overlaid on the beam-shape curve from `SkyDrift`: they match. A small plane icon crossing too fast and a ground tower icon get greyed out.
- Characters: Kiki traces the curve with her glove (**thinking**), then **amazed** on the overlay.
- On-screen text: "Peak: 30x the noise", "72 s, same as one beam crossing".
- Motion and sound: one soft chime per point; a tension pad under "not even the most exciting part".

### ACT 3 · THE MAGIC NUMBER

**S10 · 1959: which channel would aliens use? · 4:32 to 4:59**
- Visual: `Timeline` jumps back to 1959. A generic journal page card "Nature, 1959" (our own design). Two small crowd shapes with tags "Cocconi" and "Morrison" scratch their heads. Then a huge `RadioDial` stretches off-screen in both directions with thousands of ticks; a lost Kiki wanders a top-down city map (MapZoom with a made-up city grid, not a real city).
- Characters: two crowd shapes (cameo), Kiki (**worried**, lost).
- On-screen text: "Which channel?", "Billions of options".
- Motion and sound: dial whirr.

**S11 · The hydrogen line · 4:59 to 5:34**
- Visual: a hydrogen atom as two simple dots (Aqua Mint), the small dot flips, a ripple of radio wave goes out labelled "1420 MHz". Back to the city map: one tall tower rises in the middle, labelled "1420 MHz", Kiki and a second shape both walk to it and wave.
- Characters: Kiki (**happy**), a crowd shape meeting her (wave).
- On-screen text: "Hydrogen: most common element", "1420 MHz = the meeting point".
- Motion and sound: gentle "ping" for the flip.

**S12 · The search begins · 5:34 to 5:57**
- Visual: `Timeline` 1960. A small dish (drawn) pointing at two stars labelled "Tau Ceti" and "Epsilon Eridani". A Lemon blip appears; zoom out reveals a small plane flying past.
- Characters: crowd shape tagged "Frank Drake" (**excited** then **sad**); Tess in the corner nods knowingly.
- On-screen text: "Lesson 1: it's usually us".
- Motion and sound: comedic deflate tone, soft.

**S13 · Wow ticks every box · 5:57 to 6:20**
- Visual: back to 1977. `RadioDial`: the Lemon Wow! marker lands next to the Aqua Mint 1420 tower. The band around it gets a "PROTECTED" fence with a small "no transmitting" sign.
- Characters: Ollie (Ehman) holding the printout, **amazed**.
- On-screen text: "Protected band: no transmitters".

**S14 · One clear whistle · 6:20 to 6:51**
- Visual: 50 narrow channel bars side by side; only channel 2 lights Lemon. Then `Comparison` A vs B: left "Natural" = wide smear across many bars with a crowd of small shapes shouting; right "Narrow" = one bar, Ollie whistling a single music note.
- Characters: crowd shapes (shouting, open mouths), Ollie (whistle pose).
- On-screen text: "50 channels → 1", "Nature: wide · Machines: narrow".

**S15 · The checklist · 6:51 to 7:05**
- Visual: a checklist card: Strong, Narrow, Hydrogen line, Protected band, Moves with the stars. Five ticks pop one per beat. Ehman's red pen circle returns.
- Characters: Stella (**excited**, celebrate), Tess (raises one finger: "wait").
- On-screen text: the five ticks.
- Motion and sound: five ticks on the beat, music lifts, then cuts on Tess's finger.

### ACT 4 · THE PROBLEM

**S16 · Two horns · 7:05 to 7:35**
- Visual: top-down diagram of Big Ear's two horns as two side-by-side beam windows (`SkyDrift`) labelled "Horn 1" and "Horn 2". A Lemon star drifts through Horn 1 (meter lights), then drifts into Horn 2: nothing lights.
- Characters: Kiki watching both windows, **confused**.
- On-screen text: "Expected: 2 detections", "Seen: 1".
- Motion and sound: one beep, then an empty beat where the second should be.

**S17 · It switched off · 7:35 to 8:02**
- Visual: `MapZoom` on a simple star chart: zoom to Sagittarius (constellation lines drawn by us), then to two small side-by-side boxes south of a cluster labelled "Chi Sagittarii". Each box has a "?".
- Characters: Ollie with a magnifying glass, **worried**.
- On-screen text: "Which horn? Not recorded.", "Sagittarius".

**S18 · A scientist's nightmare · 8:02 to 8:17**
- Visual: a "TEST AGAIN" button that a character presses; nothing happens. Fade through a slow star field.
- Characters: Tess presses the button (**sad**).
- On-screen text: none.
- Transition: act card "THE HUNT".

### ACT 5 · THE HUNT

**S19 · Back to the same spot · 8:17 to 8:39**
- Visual: Big Ear at night, repeated: a tally counter climbs 1, 2, 3 ... to 50, then a second `Counter` to "≈ 100". `QuoteCard` for the Ehman quote.
- Characters: Ollie, **worried**, mug count growing.
- On-screen text: QuoteCard: "We should have seen it again when we looked for it fifty times." · Jerry Ehman, 1994.

**S20 · The man who would not give up · 8:39 to 9:18**
- Visual: three quick vignettes, each ending in a "Nothing" stamp: (1) Reggie in a backyard with a small dish and a "SWAP MEET" price tag; (2) a bigger dish in Massachusetts tagged "Harvard project"; (3) the VLA as a field of drawn dishes in New Mexico, a few grey blobs appear and get labelled "natural".
- Characters: Reggie as Robert Gray (name tag), **thinking**, then **happy** as he packs for the next try.
- On-screen text: "12-ft dish", "25 m dish", "Very Large Array · 1995, 1996".

**S21 · All the way to Tasmania · 9:18 to 9:51**
- Visual: `MapZoom` world map: a dotted line from North America to Tasmania. Night sky over Tasmania: the Wow! patch stays up a long arc; clock 0 to 14 h. A faint Lemon flicker labelled "not quite identical", then gone. Reggie sits with a fishing rod; the line tugs once, then goes slack.
- Characters: Reggie (Gray), small crowd shape tagged "Simon Ellingsen".
- On-screen text: QuoteCard: "a pretty strong tug on the cosmic fishing line" · Robert Gray.
- Motion and sound: reel click; keep the setting in space (it is a metaphor, no water).

**S22 · A star with a name · 9:51 to 10:14**
- Visual: zoom into one of the two boxes; one star gets a Lemon ring and a label "Sun-like star · ~1,800 light-years". Two drawn telescopes (generic dish shapes) with flags "West Virginia" and "California" point at it. Result card: "No signs of technology".
- Characters: crowd shape tagged "Alberto Caballero" (cameo); Stella (**excited**, antenna), then **sad**.

**S23 · A lighthouse that blinks at random · 10:14 to 10:42**
- Visual: a cartoon lighthouse in space whose beam swings at random times; a calendar fills "62 more days". Then a quiet beat: Reggie's hat resting on the backyard dish, the fishing rod leaning against it.
- Characters: crowd shape tagged "David Kipping" with Reggie at a chalkboard; final shot no character, only the hat.
- On-screen text: "Random repeater? Not ruled out.", "Robert Gray (died before the paper was finished)" in small Inter.
- Motion and sound: music drops to a single soft piano-like note. Hold 1 extra second.

### ACT 6 · THE SUSPECTS

**S24 · The usual suspects · 10:42 to 11:08**
- Visual: `SuspectBoard` with six cards in a row. The first four (Planet, Asteroid, Plane, Satellite or spacecraft) flip up and get stamped "UNLIKELY" in quick rhythm.
- Characters: Tess as detective (clipboard), **thinking**, stamping.
- On-screen text: suspect names and stamps.

**S25 · Our own echo · 11:08 to 11:34**
- Visual: Earth sends a radio wave up; it bounces off a tumbling piece of space junk back down to Big Ear. Card 5 "Human interference" is stamped "STILL POSSIBLE" (Aqua Mint, not red).
- Characters: Tess (**happy**, nods), Stella (**worried**).
- On-screen text: "Many astronomers' top suspect".

**S26 · Comets · 11:34 to 12:08**
- Visual: two fuzzy comets drift through the beam windows; newspaper-style headline card "MYSTERY SOLVED?" (our own made-up masthead, no real paper). Three reasons appear as icons: clock (wrong time), dim bulb (no bright glow seen), big fuzzy cloud that cannot vanish between horns. Stamp: "REJECTED".
- Characters: Ollie (Ehman) shaking his head; crowd shape tagged "Antonio Paris" (cameo, **neutral**).
- On-screen text: "2017: comets?", three short reasons.

**S27 · Aliens · 12:08 to 12:31**
- Visual: last card flips: a simple alien-ish silhouette made of Stella's antenna headband on a "?" shape. Stamp: "NOT RULED OUT" (Lemon). `QuoteCard`. Then a dusty box labelled "OHIO DATA" and "ARECIBO 2020" slides in, lid closed.
- Characters: Stella and Tess face each other: Stella **excited**, Tess **thinking**; Kiki between them, **confused**. Both turn to the box.
- On-screen text: QuoteCard: "...vast conclusions from half-vast data" · Jerry Ehman.
- Transition: act card "THE TWIST".

### ACT 7 · THE TWIST

**S28 · A lab in Puerto Rico · 12:31 to 13:02**
- Visual: `MapZoom` to Puerto Rico. Drawn Arecibo dish in the hills (flat 2D, our drawing, not traced from a photo). Timeline chip "Dec 2020": the platform falls (simple 2D drop and dust puff, no debris physics). Rewind effect to "Feb to May 2020": dish scanning.
- Characters: Bo as Abel Méndez (name tag "Abel Méndez · PHL, UPR Arecibo"), **sad** at the collapse, then **thinking**.
- On-screen text: "Arecibo · 305 m", "Collapsed Dec 2020".

**S29 · Little Wows · 13:02 to 13:35**
- Visual: Bo opens the data box; small Lemon signals float out like fireflies, each about 1/100 the brightness of the big Wow! (shown as a size comparison: tiny spark vs big Lemon star). Each spark is traced back to a small Aqua Mint cloud.
- Characters: Bo (**amazed**), two small crowd shapes as team members at laptops.
- On-screen text: "~100x fainter", "Source: cold hydrogen clouds".
- Motion and sound: soft sparkle per signal.

**S30 · The dead star · 13:35 to 14:01**
- Visual: a small, dense Grape sphere with field lines looping out; Paper label "Magnetar (neutron star)". `ScaleCompare`: Earth's magnet vs magnetar, with a "×1,000,000,000,000+" `Counter`. A burst flash with a "1979: Sun's output for 1,000 years" card.
- Characters: Kiki hides behind a rock, **shocked**.
- On-screen text: as above.

**S31 · A choir, all at once · 14:01 to 14:51**
- Visual: the cold cloud as many small Aqua Mint dots, each blinking randomly (crowd humming). A Grape flash sweeps across; all dots sync and blink together, producing one big Lemon pulse that travels to Earth. Then the S15 checklist reappears and four ticks re-appear for the new idea. Final card: generic journal cover "The Astrophysical Journal · 14 Dec 2026".
- Characters: a crowd of tiny mixed cast shapes as a choir, first each humming with small mouths at different times, then all singing the same note (open mouths, no teeth). Bo conducts.
- On-screen text: "Superradiance (proposed)".
- Motion and sound: random soft hums, then one clear chord on the sync.

**S32 · The original data, rescued · 14:51 to 15:44**
- Visual: an old tape reel and printout scanned into a modern laptop. The `LineChart` from S09 redraws taller: old peak vs new peak, "×4+". `RadioDial`: Wow! marker shifts slightly right. Sky boxes shift slightly. A dotted "old search" beam misses the new box by a little. Then a filing drawer labelled "1980" opens: an Aqua Mint cloud icon inside.
- Characters: Bo (**excited**), Ollie (Ehman) peeking over his shoulder, **amazed** (a respectful "passing the torch" moment, not a claim they met).
- On-screen text: "Stronger than thought", "Frequency: a bit higher", "Position: shifted", "Preprint (not yet in a journal)".

### ACT 8 · CASE CLOSED?

**S33 · Not so fast · 15:44 to 16:10**
- Visual: a "CASE CLOSED" stamp swings down and stops mid-air. Two warning cards: "Never confirmed in space" and "No flare recorded that night".
- Characters: Tess catches the stamp (**thinking**); Bo nods (**neutral**, honest).
- On-screen text: two cards.

**S34 · What other scientists say · 16:10 to 16:33**
- Visual: two `QuoteCard`s, text only, no portraits: Michael Garrett (International Academy of Astronautics) "feels a bit contrived"; Yvette Cendes "has promise, but the details are still pretty scant".
- Characters: Kiki reading the cards (**thinking**).

**S35 · Nothing is ruled out · 16:33 to 16:54**
- Visual: three doors labelled "Interference", "Other natural signal", "Alien transmitter", all left ajar with light spilling out. `QuoteCard`: "No, I don't think so." · Abel Méndez.
- Characters: Bo shrugs gently (**neutral**, small smile).

### ACT 9 · THE ANSWER

**S36 · So, was it aliens? · 16:54 to 17:16**
- Visual: a simple probability-style bar (not numbers): "Probably not" fills most, a thin sliver stays labelled "Not definitely not". The printout's Wow! circle glows.
- Characters: Stella takes off her antenna headband and holds it (**sad**, then small smile); Tess pats her shoulder (**happy**). Kiki between them.
- On-screen text: "Probably not." / "Not proven."
- Note: the bar is a visual metaphor, no percentages (we have no data for a number).

**S37 · Why it still matters · 17:16 to 17:50**
- Visual: a checklist for future alien hunters gets a new line "Check for cold hydrogen clouds" with a tick. A telescope icon, a red pen, an Aqua Mint cloud icon.
- Characters: Kiki (**excited**), Stella puts the antenna headband back on, now with a "checker" sticker.
- On-screen text: "New false alarm to check".

**S38 · The ear is gone, the data is not · 17:50 to 18:19**
- Visual: Big Ear field fades to a golf flag on grass; Arecibo dish fades out; Reggie's hat on the dish from S23 (brief callback). Then the `PrintoutScroll` stretches into a long glowing river of tiny marks: "tens of thousands of signals". One mark far down the river gets a faint pen circle with "?".
- Characters: none until the end; then Kiki walks toward the glowing river.
- On-screen text: "1998: Big Ear dismantled", "Tens of thousands of signals unexplored".
- Motion and sound: music swells softly.

### ENDING

**S39 · Ending · 18:19 to 18:44**
- Visual: whole cast lined up (Kiki, Stella, Tess, Ollie, Reggie, Bo) in front of the printout. "72 s · 49 years · 1 good answer" recap. Comment prompt card with a red pen icon. `EndScreen` with space for two video tiles and subscribe.
- Characters: all six, **happy**, wave.
- On-screen text: "What would YOU write in the margin?", channel name.
- Motion and sound: channel ending sting.

---

## Thumbnail-safe key frames

For the thumbnail team (later): S02 (red pen circle on "6EQUJ5"),
S15 (checklist), S31 (choir sync, Lemon pulse), S36 (Stella holding the
antenna headband).
