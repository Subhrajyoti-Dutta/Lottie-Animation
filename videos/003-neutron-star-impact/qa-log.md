# QA log: video 003

All rounds ran in the cloud container with `bash tools/qa/qa.sh 003` (480p30,
contact sheet at 1 frame per second, pop/snap detector on every frame, strips
at every scene change). Timing: the cloud draft narration (17.8 min).

## Round 1 (chapters 1 to 5; the run stopped at chapter 6)

Checked every contact sheet of chapters 1 to 5.

| Where | Problem | Fix |
|---|---|---|
| S04, S39, S48 | Earth "egg" drawn as a thin vertical sliver: my prop used the field name `stretch`, which the engine also reads as a shape squash | Renamed the field to `egg` (and `pull` on the Moon orbit) |
| S01 | Ollie on Earth too small to read | Bigger Earth and Ollie |
| S08 | Stage looked empty while the core collapses | Core drawn bigger, with an aqua ring and a small flash on "less than a second" |
| S12 | "Not Aliens" stamp stayed on top of the pulsar | Stamp leaves when the pulsar appears |
| S14 | Reggie hidden inside the car | Raised so his head shows above the roof |
| S15 | Empty table for 2 s | Sugar cube is there from the start |
| S21, S22, S27 | Only a heading on stage for 3 to 4 s | Neutron star / pulsar field / a first heading present from the start |
| S31 | Countdown chip alone with "?" | Heading "We Count Down to One Moment" until "zero hour" |
| S35 | Night hill invisible (deep on navy) | Hill drawn in grape |
| Chapter 6 | Render crashed: two keyframes at the same time (both cues clamped to the scene end) | make_scenes.py now nudges equal keyframe times apart for every element |

## Round 2 (chapters 6 to 11)

Checked every sheet; 2 pop/snap flags.

| Where | Problem | Fix |
|---|---|---|
| S46 (flag 11:03) | Volcano appeared in one frame | Volcano grows up out of the ground with the puff |
| S62 (flag 15:23) | Galaxy faded in again at the scene change | Engine fix on main (3fbcb08: carried elements keep their clock), merged |
| S43 | Outcome chips under the tide meter | Moved below the heading |
| S49 to S55 | Zero hour too small to read (Earth r 56, band 200 to 340) | Everything scaled up: Earth r 90, band 240 to 400, neutron star r 60, thicker stream |
| S55 | "10^41" shown with a caret | Real superscripts (10⁴¹, 10²³); checked in a still |
| S55 | Labels on top of the neutron star | Moved below and above it |
| S60 | 5 s with nothing new | Neutron star flies past and Earth's orbit wobbles on "missed us" |
| S13, S11, S25, S61 | "Nicer", "Lgm", "Rx", "Sgr" (title case ate the capitals) | Kept as NICER, LGM, RX, SGR |
| S67 | "Maybe" sign covered Bo's face | Sign moved beside him |
| All, from S31 | Countdown chip overlapped the chapter label in the corner | Chip moved down |
| All | Neutron star had no morph shape | `morphKey` (circle) added |

## Round 3

Full re-render of all 11 chapters after the fixes above: see below.

Round 3 result: all 11 chapters re-rendered, 1 flag (0:18.7, S02 to S03: the
neutron star shrank in one frame at the scene change, because a carried prop
of our own keeps its position but not its size). Fix: make_scenes.py now eases
every changed setting of a carried x003 prop (size, beams, field, level...)
from its old value over the first second of the new scene (S03, S09, S19).
Also from the sheets: S51 Earth now starts clearly outside the Roche band and
visibly crosses it; S52 Earth stretches like gum towards the neutron star
before the stream forms; the band stays on screen through S54.

## Round 4 (chapters 1, 2, 3, 8)

Re-rendered the chapters with changes: 0 flags. Checked the sheets and four
1080p stills of S51 to S53 after the last gum tweak (core colour now fades in
instead of showing at once).

Accepted as is: the S08 supernova shell reads as a dark blob for a moment
before it fades; S14 to S15 and S21 to S22 hand-overs use the engine's flat
morph shape.
