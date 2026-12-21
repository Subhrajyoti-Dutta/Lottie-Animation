# QA log: video 007

Cloud QA with `tools/qa/qa.sh 007` (480p30 per chapter, contact sheets at
1 frame per second, pop detector on every frame, strips at every scene change
and flag). Narration: cloud draft (Edge TTS, no Enhance), 19.5 min.

## Round 1 (chapters 1-2)

Checked: 2 chapters of contact sheets, all scene-change strips.
Fixed:
- Remotion crash "inputRange must be strictly monotonically increasing":
  make_scenes.py now nudges tied keyframe times apart (`_monotonic`).
- Hourglass flip popped for one frame when the next scene reset it: the
  prop now keeps `flip=1` and reads sand from its own bottom bulb.
- S09 to S10: the caffeine curtain vanished at the cut: it now fades in
  S10's opening pause.
- Exits placed after a scene's last word never played (clamped): every exit
  moved into the next scene's opening pause.
- Young Randy (Reggie) wears no hat in S01 to S04; S03 heading swap; disc and
  rat sizes in S04.

## Round 2 (chapters 1-6, 25 sheets, 38 strips, 3 flags)

Flags:
- ch03 frame 2010 (S16): buzzer lamps switched off in one frame. Fixed: lamp
  is now a blend (opacity = light), ramps over 0.2 to 0.3 s.
- ch05 frame 1928 (S31 end): salad shot off screen in the last 0.3 s. Fixed:
  it slides away from "And not for" and is gone before the cut.
- ch05 frame 2453 (S32 to S33): the two hormone signs shrank to the ground
  and grew again (the shared sign grows from its own clock, which restarts
  in a new scene). Fixed for all carried props: make_scenes.py marks a prop
  that carries over inside a chapter as already shown (`at=-1`), 63 props.

Sheet review fixes:
- S12 "7 AM", "1 AM", "2 AM" showed as "Am" (Title Case): raw text.
- S14 card alone for 10 s: 39 small figures appear on "thirty-nine people".
- S15 2 s empty stage: gauge enters in the pause; "As Bad As" moved off the
  0.05 mark.
- S17 Ollie hidden by the car: the car window is now a real hole, car 1.2x,
  Ollie sits behind it and is visible through the glass; car enters in the
  pause.
- S19, S20 labels under the rat: moved to the top.
- S21 13 s of card and brain only: 12 patients appear and dim through
  "stayed up all night".
- S24 grid appears on "seven hundred" (was 10 s late).
- S25 heading collided with the Awake Clock: moved left.
- S29 card alone for 9 s: the sleepless brain appears on "awake for".
- S32 5 s of corner-only stage: heading "Two Hunger Hormones" and Kiki walk
  in during the pause.
- S34 heading-only stage: the brain appears on "Ollie's brain".
- S36 "Myth" stamp overlapped the clock: moved under the brain; chips moved
  off the brain edge.
- S37 6 s empty start: heading "How Does Sleep Clean the Brain?" and Stella
  walk in during the pause.
- S38 second study card was hidden under the clock: moved left and narrower;
  "VS" kept upper case.
- S41 to S44 timeline ran under the Awake Clock: shortened (ends at x 1420).

## Round 3 (chapters 3-11, 37 sheets, 55 strips, 2 flags)

Flags:
- ch08 frame 4644 (S62): Awake Clock jumped from "264" to "??" in one frame.
  Fixed: the number and "??" now crossfade with a small slide.
- ch09 frame 2924 (S69): Monday bar turned red in one frame. Fixed: colour
  blends. Same fix for the senses icons (S43), the rat fading to an outline
  and the adenosine pieces hopping off their sockets (S09).

Sheet review fixes:
- "7 AM, Day Two" (S18) and "Watching at 2 AM?" (S74): raw text.
- S14 label clear of the scale; S17 car rolls in during the opening pause.
- S23 car stops clear of corner Ollie; "our calculation" badge moved under
  the speed.
- S24 card in the pause; "official figures" acted out with its sentence (was
  1 s before the cut).
- S29 card in the pause. S36 opening label "Clumps in Alzheimer's Disease"
  (6 s of dim brain only).
- S45 Randy walks in during the pause; S52 Randy stands with his trophy (12 s
  without cast); S53 label off the bed.
- Chapter 8: Ollie now watches every study from the corner (S54 to S61; the
  chapter had no cast for 2.5 min). S57 card and S60 brain arrive in the
  pause (S60 had 4 s of empty stage). S62 clock in the pause; Ollie walks out
  of the corner.
- Chapter 9: Ollie stays in the corner for S64 to S69 instead of leaving;
  cards and charts arrive in the pauses (S64, S65, S66, S68 had 3 to 8 s of
  heading-only or empty stage). S70 crowd no longer runs off both edges.
- Captions for the rat study now say 2002 (the paper in sources.md).

## Round 4 (chapters 3-11, 37 sheets, 1 flag)

- ch09 frame 2924 (S69): Monday bar colour still changed fast (23.4, down
  from 40.9). Fixed: the blend now takes 0.9 s.
- S64: corner Ollie overlapped the fourth sign: signs and groups moved left.

## Round 5 (full pass, all 11 chapters, on main 6708463 engine)

44 contact sheets, 64 scene-change strips, **0 flags**. Every sheet checked.
One fix after it: S05 "6 Hours a Night" sign moved right, off the last crowd
figure. Accepted as is (no pop, only pacing):
- S04, S06: about 1 to 3 s with only a heading while the cast walks in.
- S24: the study card and corner Ollie hold for about 8 s before the 100-car
  grid appears on "seven hundred".
- S66: the empty chart frame shows for about 5 s before the first line draws
  on "Their sleepiness".
