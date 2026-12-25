# narrate

Free narration pipeline for YouTube voiceovers. It turns a script into a
48 kHz voiceover with real pauses, correct name pronunciation, subtitles and
a timing file for syncing the animation.

```
script.md ──> 1. Edge TTS, one clip per paragraph (names respelled)
          ──> real silences between sentences, paragraphs, chapters
          ──> 2. Resemble Enhance in 6 s chunks (--release only, resumable)
          ──> 3. -16 LUFS, music ducked under the voice, 48 kHz
          ──> narration.wav  mix.wav  subtitles.srt  timing.json  report.json
```

## Install

Needs Python 3.11+ and ffmpeg (with ffprobe) on the PATH.

```bash
cd tools/narrate
python3 -m venv .venv && . .venv/bin/activate
pip install -e .            # add '.[test]' and run `pytest` to run the tests
```

## Use

```bash
narrate SCRIPT_FILE                       # draft: raw Edge audio, fast
narrate SCRIPT_FILE --music bed.mp3       # draft with music ducked under the voice
narrate SCRIPT_FILE --release             # final: adds Resemble Enhance (slow)
narrate SCRIPT_FILE --release --no-enhance
narrate SCRIPT_FILE --dry-run             # show paragraphs + respellings, no audio
narrate --check-enhance                   # check the enhance venv and model
narrate --list-voices
```

Other options: `--out DIR`, `--config voice.toml`, `--pronunciation FILE`,
`--backend NAME`, `--voice NAME`, `--rate -12%`.

Outputs go to `<script folder>/<script name>.narration/` unless you pass
`--out`. Every run makes a new numbered folder, so nothing is overwritten:

```
black-hole.narration/
  draft/v1/  draft/v2/  draft/latest -> v2
  release/v1/
  .cache/    TTS clips and enhance chunks (safe to delete; re-used between runs)
```

Each version folder holds:

| File | What it is |
|---|---|
| `narration.wav` | the voice, -16 LUFS, 48 kHz, 24-bit, stereo (dual mono) |
| `mix.wav` | voice + ducked music (only with `--music`) |
| `subtitles.srt` | real spelling, one cue per sentence (long ones split). Upload separately, never burn in |
| `timing.json` | start/end of every chapter, paragraph and sentence in seconds |
| `report.json` | loudness, true peak, clipped samples, licence note |

All times in `timing.json` and `subtitles.srt` are on the final timeline,
so they match `narration.wav` and `mix.wav` exactly.

Media files stay on your machine. The repo's `.gitignore` keeps
`*.narration/` folders and audio files out of Git.

## Script format

Plain text or Markdown. **One paragraph = one TTS clip** (and one entry in
`timing.json`), so if you want one paragraph per scene, write it that way.

```markdown
# Video title             <- ignored: everything above the first --- line
Cast notes...

---

## 1. Hook                <- a heading starts a new chapter (not read aloud)

Stella has crossed a line [S1]. She didn't feel a thing (estimate).
                          <- [S1] and (estimate) are removed from speech and subtitles
[pause 2]                 <- extra 2 s after the paragraph above

[scene S03]               <- label the next paragraph (shows up in timing.json)
Next paragraph...
```

`<!-- comments -->` and Markdown tables are skipped. Light formatting (bold,
italics, links, bullets) becomes plain text. Set `speak_headings = true` to
have headings read aloud.

## Pauses

Edge leaves almost no gap between paragraphs, so narrate trims each clip and
inserts real silence (seconds, in `voice.toml`):

| Where | Default | Notes |
|---|---|---|
| after a sentence | 0.4 | a minimum: Edge's own gap is often about 0.4 to 0.5 s already, so it is only stretched when shorter |
| after a paragraph | 1.0 | |
| before a new chapter | 2.0 | replaces the paragraph pause |
| start / end | 0.5 / 1.5 | |

Sentence pauses use Edge's word timings to find each sentence boundary, then
insert silence at the quietest point between the two sentences.

## Pronunciation

Edge TTS's free endpoint ignores custom SSML (`<phoneme>`, `<sub>`, lexicons),
so narrate fixes the **text**, not the voice. `pronunciation.toml` maps a real
word to a respelling in plain English sounds. Only the text sent to the voice
changes: the script, subtitles and `timing.json` keep the real spelling.

Two dictionaries are loaded and merged: the shared one in
`tools/narrate/pronunciation.toml` (fixes carry over to every video) and the
video's own `pronunciation.toml` next to its script (its entries win).
Matching is whole-word, any capitals, longest phrases first; possessives work.

```toml
reviewed = ["Stella", "Kiki"]   # checked by ear, fine as written: --scan skips them

[words]                          # any capitals
"spaghettification" = "spa-getti-fih-KAY-shun"
"Schwarzschild" = "SHVARTS-shilt"

[words_exact]                    # only these exact capitals
"Bo" = "Boh"
```

Write one joined word ("Apoffis"), without hyphens or capitals inside: Brian reads
every hyphenated piece as its own word with its own stress, so "uh-poff-iss" came
out as "apaf ISS" (video 002). Test the word as written first; he often says it
well and then it needs no entry. Whisper writing the right name is not proof of the
right stress ("Apophis" as written is said "APP-uh-fiss"). Names: the pronunciation
in the person's own language.

Workflow (needs `pip install -e '.[check]'` for the word list and Whisper):

```bash
narrate SCRIPT --scan                       # list names, coined and rare words, digits
narrate SCRIPT --test-words --whisper       # one clip per flagged word + what Whisper heard
narrate SCRIPT --test-words Gödel           # again after changing a respelling
narrate SCRIPT --whisper                    # generate, then flag spots that differ from the script
narrate --check path/to/draft/v3            # the Whisper check on an earlier run
```

`--scan` writes `<script>.narration/pronunciation-scan.md`. Test clips go to
`<script>.narration/word-tests/vN/`. The Whisper check writes
`whisper-check.md` into the run folder (numbers written as digits are not
counted as errors). Clips are cached by their spoken text, so after a fix only
the paragraphs that use that word are generated again. If a word still breaks,
rephrase the sentence so the hard word is said once and then shortened
("spaghettification, or stretching").

`--dry-run` shows every substitution without making audio.

## Resemble Enhance (release only)

Removes the thin "poor mic" sound, softens the lisp and restores high
frequencies lost at 24 kHz. It runs locally in its own venv.

```bash
tools/narrate/scripts/setup_enhance.sh     # one time; needs git-lfs and uv or python3.11
export NARRATE_ENHANCE_VENV=~/.venvs/resemble-enhance
export NARRATE_ENHANCE_MODEL=~/.cache/narrate/resemble-enhance/enhancer_stage2
narrate --check-enhance
```

How it runs:

- **Full mode** (denoise + enhance) by default. `mode = "denoise"` gives denoise only.
- **Memory:** the stock CLI peaks above 6.6 GB. narrate cuts the audio into
  about 6 s chunks at quiet points, enhances them one at a time in a separate
  process, and crossfades them back (0.25 s). Peak RAM should be around 3.5 GB.
  Silent chunks (long pauses) are skipped.
- **One heavy job at a time:** a lock file makes a second `--release` wait
  for the first one to finish.
- **Resume:** each finished chunk is saved. If it crashes or you press
  Ctrl+C, run the same command again and it carries on from that chunk.
- **Slow:** about 3.5 min per 21 s of speech on a 16 GB laptop CPU, so a
  16 minute video takes roughly 2.5 hours. That is why drafts never enhance.

Settings (`nfe`, `solver`, `lambd`, `tau`, chunk and crossfade length) live
in `[enhance]` in `voice.toml`. Paths live only in the two env vars.

## Mixing

- Two-pass EBU R128 loudnorm to -16 LUFS, true peak -1.5 dBTP, measured as
  stereo (how YouTube measures the upload).
- Music: looped or trimmed to the narration, levelled to -30 LUFS, ducked by
  a sidechain compressor keyed on the voice, faded out over the last 3 s,
  then limited to the true-peak ceiling.
- Every output is checked for loudness, true peak and clipped samples, and
  any problem is printed as a warning and saved in `report.json`.

## TTS backends and licence

The free Edge endpoint (`backend = "edge"`) has **no commercial licence**.
For monetised videos, Azure Speech's paid tier has the same
en-US-BrianNeural voice with a commercial licence. Backends are pluggable:
subclass `narrate.tts.TTSBackend` (return word timings if the service gives
them, or `[]`, in which case narrate makes one clip per sentence and joins
them) and register it in `narrate/tts/__init__.py`.

Edge output format: edge-tts hardcodes 48 kbps. narrate patches the request to
`audio-24khz-96kbitrate-mono-mp3`, the best the free endpoint accepts (48 kHz,
160 kbps and PCM are refused). If a future edge-tts changes how the request is
built, narrate stops with an error rather than silently using 48 kbps. Tested
with edge-tts 7.4.2.

If you are behind a proxy that re-signs TLS, set `SSL_CERT_FILE` to its CA
bundle; the Edge backend adds it to edge-tts's trusted certificates.
