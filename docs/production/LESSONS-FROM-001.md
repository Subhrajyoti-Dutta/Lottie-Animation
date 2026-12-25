# Lessons from video 001 (black hole), for every video

Everything below was learned from the user's feedback on 13 draft versions of
video 001. Each rule is a standing rule for every video. Where a rule says
"user", the user asked for it in words.

## Story and script

1. **Picture before explanation, one idea at a time.** Every idea is ACTED OUT
   by the cast or a prop, and each action lands on the narrator's word
   (user, after ch2 v8: "every idea acted out, not an icon that sits there").
2. **No empty stage.** If a pause opens a scene, the first prop or heading is
   already there when the words begin; nothing waits on a blank screen.
3. **Real people are played by cast members with a name tag** (never portraits,
   never realistic humans, never "name cards only"). Older screenplays say
   "real people are never drawn": that rule is replaced.
4. **Real public images where they fit** (user, 2026-12-21): only with a
   verified licence (public domain, CC BY, CC BY-SA, NASA/ESA/ESO media
   rules), a short on-screen credit, an entry in shared/images/images.json and
   in the video's CREDITS.md. No logos, no film footage, no stock with unclear
   rights. If in doubt, draw it.
5. **Calm, unhurried pacing.** Narration: Edge TTS en-US-BrianNeural. Video 001
   uses rate -15%, sentence pause 0.75 s, paragraph pause 2.2 s, chapter pause
   5.4 s (4.5 s in 001; see 34). Use the same for every video (shared default), so all videos feel the
   same. Target 15 to 20 minutes.
6. **Script format for narration**: `narration/script.md`, one paragraph per
   scene, `[scene Sxx]` before each paragraph, `## N. Title` chapter headings
   in Title Case, source tags and "(estimate)" are stripped automatically.
   Keep sentences short and spoken (contractions are fine).
7. **Pronunciation** (user, 2026-12-21): only the text sent to the voice is
   respelled; script and subtitles keep the real spelling. Shared dictionary
   tools/narrate/pronunciation.toml, per video
   videos/NNN/narration/pronunciation.toml (video wins). First test the word
   as written: Brian often says it well and then it needs no entry. If not,
   respell as ONE joined word in plain sounds ("Apoffis"). No hyphens: he reads
   each piece as its own word ("uh-poff-iss" came out as "apaf ISS", user
   feedback on 002, 2026-12-25). NEVER capital syllables: Brian spells them as
   letters. A transcript with the right name does not prove the right stress.
   Coined words: split into real words ("spaghetti fication"). People's names in their own language. Check every
   rare word with `--test-words --whisper`, then the whole narration with
   `--whisper`.
8. **Myths named and corrected, estimates labelled** (an "estimate" badge on
   screen, "(estimate)" in the script). Honesty beats drama.
9. **Chapters with title cards**, a strong hook, a complete picture by the end,
   and the shared outro (next video + subscribe).

## Animation

10. **Characters always move**: idle weight shift, blinks, gaze, gestures on
    every expression change, a small nod or lean on sentence starts. Never a
    frozen character, never a static floating image (user: v1 "no movement").
11. **Smooth limbs** (user: "hands snap abruptly"): motions blend over 0.7 s,
    poses over 0.8 s, faces over 0.5 s; no |sin| bounce cusps; carried cast
    continue their motion from the last scene, then ease.
12. **Cast entrances must be motivated** (user, 2026-12-21: "natural and
    meaningful, not weird"): a character walks in from the side of the stage
    it comes from, peeks in from behind a prop, rides in on a prop, or floats in
    when in space. Never fade in from nothing in the middle of the stage, never
    scale-pop. Exits are walks or floats off stage, or a carry-over to the next
    scene. The scenekit motion director now does this by default.
13. **Living backgrounds**: twinkling and parallax stars, nebula, slow drift;
    text arrives word by word; props drift and breathe; slow camera moves on
    the video's clock.
14. **Props never get faces.** Only the six cast members have faces.

## Transitions (user style guide, 2026-12-20 23:02)

15. Never hard-cut or crossfade whole scenes. The eye follows one shape that
    changes into the next thing (shape morph), or a carry-over element glides
    to its new place while the rest changes.
16. Non-carried elements leave one by one (staggered by a few frames), never
    all at once. Ease-in-out on everything. Morphs 0.6 to 1.2 s.
17. Big changes happen in pauses; morphs land on the word they illustrate.
18. From chapter 2 on, cast members are `nokey` (never the morph anchor), so a
    character never melts into a flat shape.
19. Camera: only slow pushes and pans, no zoom pops.

## Sound (user, 2026-12-20 22:10 to 23:32)

20. Background music in every version, ducked under the voice. Music swells
    ONLY in pauses longer than 2.5 s, and gently (see 33).
21. Sound effects are attention-grabbing but VARIED and sparse: sound
    families rotate, never the same sound twice in a row, at least 1.2 s
    between effects, at most 3 effects per scene, no swish on every scene
    change (user: "whoosh everywhere is weird"). Chapter card = a soft breath of air with no notes (a chord there sounds
    like a second piece of music over the bed; user, 25 Dec 2026). Sounds that
    are clear notes (mallet, chime) take a note of the chord the bed is playing;
    two beds never play at once: the old one fades out before the next fades in.
22. All sounds are made by tools/sound/make_sounds.py (original, commercially
    safe, logged in shared/audio/LICENSES.md). Add new sound families there
    if a topic needs one; never download unlicensed audio.

## Layout (bugs found in 001 drafts)

23. Nothing cut off at the frame edge (a black hole at x 1720 was cut off).
    Keep big props inside the 1920x1080 frame with a 60 px margin unless they
    deliberately enter or leave.
24. Headings never touch characters or props (Stella's helmet touched a title).
    Leave 40 px clear space around every text.
25. Corner chapter label: no dark box behind it.
26. Nothing slides off the bottom edge by accident.
27. Title Case for every heading (scenekit `tx` does it).

## Production

28. Drafts 480p30 per chapter; finals 1080p60 and 8K60 on a 30 fps base clock
    (shared/engine/time.ts). Never overwrite a version. Name every version plainly v1, v2, v3 (no "final-v1"); keep only the newest two. Outputs go to Animation Channel/<NNN Title>/ on the secondary drive (docs/production/OUTPUTS.md).
29. Renders only on the laptop, one memory-heavy job at a time, at most 12
    cores. Media never goes to GitHub. Commits stay local until the user says
    "push".
30. Before any render: frame-by-frame QA (at least one frame per second, plus
    every transition and every cast entrance frame by frame).
31. Subtitles are never burned in; the .srt from narrate is uploaded.
32. **Feet on the ground, no character shadows** (user, 2026-12-25, video 002).
    The engine draws one solid ground from about y 902 down; stand the cast at
    y 900 to 1000. On a round surface give the character `on={cx, cy, r}` and
    mark the surface `isGround` (it then leaves the scene after the cast).
    Scenes in the air or in space, or with their own landscape: `floor=False`.
    The cast casts no shadows at all (user: "we can remove that"). Signs, telescopes, houses and dishes
    stand on the same ground; keep text clear of the horizon line (y 870 to
    940). Details: shared/engine/ground.tsx. Videos 003 to 015 were laid out
    before this: check every scene in stills before their first draft (seen so
    far: 009 needs `floor=False` in the falling scenes, 012 S17 has cast in the
    air).

## After the full video 002 draft (user, 2026-12-25). All of this is in the shared code

33. **Music waits, then rises slowly.** When the narrator stops, the music holds
    0.7 s, takes 2.4 s to come up, and is back down before the voice returns
    (SoundLayer.tsx).
34. **A breath before each chapter heading.** A chapter's last picture stays
    1.2 s after its last word (0.6 s still, 0.6 s leaving). Needs the 5.4 s
    chapter pause in voice.toml (`CHAPTER_TAIL_SEC`, same value in
    VideoTemplate.tsx and scenekit.py).
35. **Walking**: the lifted foot moves the way the body travels; the engine reads
    the direction from the `x` keyframes. A character that moves between two
    scenes steps there, it never slides.
36. **Orbits go round things**: use `orbit([bodies], x=, y=, r=, flat=)` from
    scenekit. It draws the far half behind and the near half in front. In a
    drawing: `OrbitRing` and `onHalf` in shared/engine/curve.tsx.
37. **Graphs are smooth curves**: a formula drawn with `GraphLine` / `curvePath`
    (curve.tsx), never points joined by straight lines.
38. **Numbers that stay on screen across scenes** use `v` keyframes (from/to
    starts at its end value in the second scene) and `roll=True`, so digits
    roll instead of jumping. `size` can be keyframed too.
39. A cross goes beside the words, never over them.
40. **An abstract shape needs its story.** A cone alone in space says nothing:
    show the thing itself (a cloud of possible rocks), what it is near (Earth)
    and a line that names it.
41. Real things look like themselves: an asteroid has craters and a shaded side,
    a tower has its lattice, a dish sends curved waves and echoes come back.
