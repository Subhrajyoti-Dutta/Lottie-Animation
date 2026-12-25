# Audio licences

Every sound used by the channel must be listed here with its source and licence.
Only sounds that allow commercial use on YouTube (monetised) may be added.

## Built in-house (current library)

| Files | Source | Licence | Commercial use |
|---|---|---|---|
| public/sfx/*.wav (whoosh, whoosh_long, swish, pop, pop_soft, boing, boing_small, thud, boom, rumble_loop, riser, sparkle, ding, tick, slide, slide_down, wobble, step, stretch, zap, air, bloop, click, card_air, and one mallet and one chime per note of the scale) | Synthesised from sine waves and noise by `tools/sound/make_sounds.py` (this repo). No samples or recordings used. | Original work owned by the channel | Yes |
| public/music/*.wav (wonder, tension, mystery, outro, journey, voyage) | Composed and synthesised by `tools/sound/make_sounds.py` (this repo). Chord progressions are common, uncopyrightable building blocks; no melodies copied. | Original work owned by the channel | Yes |

The WAVs are not stored in Git (media rule). Rebuild them on the laptop with:

    python3 tools/sound/make_sounds.py

## Adding outside sounds later

Add one row per file: file name, where it came from (URL), author, licence name and link,
and the date checked. Accept CC0 / public domain, or royalty-free licences that clearly allow
monetised YouTube use. Do not use CC BY-NC, "personal use only", or anything with unclear terms.
Note: ElevenLabs sound effects need a paid plan for commercial rights (free plan has none).
