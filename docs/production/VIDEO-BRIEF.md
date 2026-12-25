# Brief for each video thread (002 to 015), 2026-12-21

## Goal

The user is away for one day. When they return, every one of the 15 videos
should be a finished, upload-ready video: improved script, final narration,
amazing animation checked frame by frame, a 1080p60 render, and a full upload
kit. Video 001 (black hole) is the model: read
`docs/production/LESSONS-FROM-001.md` first. Every rule there applies.

You own ONE video. The coordinating thread ("orchestrator") owns the shared
engine, the laptop render queue, video 001, and the 8K renders.

## The user's quality bar (their words, condensed)

- The animation should be amazing.
- Check every video frame by frame, at least one frame for every second.
- No jump discontinuities: nothing pops or snaps when it appears or moves.
- No transition feels sudden.
- Every cast entrance feels natural and meaningful, with great animation.
- Run as many improvement rounds of your own as you like.

## Where things are

- Laptop repo (source of truth): `/home/subhrajyotidutta/Code/Lottie-Animation`
  (in `device_bash`: `~/mnt/Lottie-Animation`). Branch `main`.
- Your folder: `videos/NNN-name/` (script.md, screenplay.md, sources.md,
  review notes already exist from draft 3).
- Never put files in the cloud project folder (`/mnt/project-files/`).
- Status of the shared pieces: `docs/production/STATUS.md` (read it often).

## Ownership rules (important, 15 threads share one folder)

- Write ONLY inside your own `videos/NNN-name/` folder, plus
  `.queue/inbox/` (job requests). Your own props go in
  `videos/NNN-name/props.tsx` with element types prefixed `xNNN_` (for
  example `x002_rock`), registered with `registerElement` (see STATUS.md).
- Do NOT edit `shared/`, `src/`, `tools/`, `docs/` or another video. If you
  need an engine change, a new shared prop, a new sound family or a shared
  pronunciation entry, message the orchestrator thread with the exact change
  (you may attach a patch). Video-only pronunciation goes in your own
  `narration/pronunciation.toml`.
- No git commands on the laptop (the VM cannot remove git lock files). The
  queue commits for you. Never push. Never delete files (the VM cannot, and
  the user wants a list first); write new versions instead.
- Never run a render or any heavy job on the laptop yourself. All laptop work
  goes through the queue (below). Rendering QA frames in your OWN cloud
  container is fine; those are checks, never deliverables.

## Getting the code into your cloud container

In `device_bash`:
`cd ~/mnt/Lottie-Animation && mkdir -p .tmp/sync && git bundle create .tmp/sync/NNN.bundle main`
then `device_stage_files` that file and in your container
`git clone <staged bundle> Lottie-Animation && cd Lottie-Animation && npm ci`.
Remotion in the cloud needs
`--browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`
(check the folder name with `ls /opt/pw-browsers`).
To send files back, write them with `device_bash` (a heredoc, or for many
files a `base64 -d | tar x` heredoc; keep each call under about 60 KB and
check a sha256 after writing).

## Steps, in order

### A. Improve the script (start now)

1. Read LESSONS-FROM-001.md, your script, screenplay, sources and review
   notes, and 001's `narration/script.md` + `make_scenes.py` as the model.
2. Regenerate the script where the lessons need it: one idea at a time,
   picture before explanation, acted-out beats, real people played by cast
   with name tags (old "never drawn / name card only" rules are replaced),
   myths and estimates labelled, Title Case chapter titles, strong hook,
   shared outro. Re-check fast-changing facts your notes flag (web search).
   Keep 15 to 20 minutes (about 2,500 to 2,900 spoken words at the 001
   pacing). Do not add new claims without a source.
3. Write `narration/script.md` in the 001 format (one paragraph per scene,
   `[scene Sxx]` labels, `## N. Title` chapters), `narration/voice.toml`
   copied from 001's (rate -15%, pauses 0.75 / 2.2, chapter pause 5.4), and
   `narration/pronunciation.toml` (names in their own language, one joined
   lowercase word per respelling, no hyphens, never capital syllables). Update screenplay.md to match
   (scene ids must match).

### B. Narration with pronunciation checks (laptop queue)

4. Request `narrate-draft` for your video (see Queue). It runs `--scan`,
   `--test-words --whisper` and a full `--whisper` draft on the laptop and
   copies `timing.json` into your `narration/`. Read the scan, the word-test
   transcripts and `whisper-check.md` (paths in the job result). Fix
   respellings and re-request until clean. Leave a short list of words the
   user should listen to in your review notes.

### C. Animate (when STATUS.md says the engine kit is READY)

5. Write `make_scenes.py` with `tools/scenekit/scenekit.py` (helpers from
   001: `ch`, `tx`, `cue`, `real`, `scene`, motion director with motivated
   entrances). Every scene acted out and timed to the words with `cue()`.
   Reuse shared props first (catalogue in STATUS.md); add your own in
   `props.tsx`. Music beds per chapter and sound cues follow the 001 rules.
   Real public images: only with a verified licence; request downloads via the
   orchestrator (add entries to your `CREDITS.md`).
6. QA in your cloud container with `tools/qa/qa.sh NNN` (480p30 render per
   chapter, contact sheets at 1 frame per second, a pop/snap detector on
   every frame, strips around every scene change and cast entrance). Look at
   EVERY contact sheet and every flagged spot. Fix and repeat until clean.
   Keep a QA log in `videos/NNN-name/qa-log.md` (round, what you checked,
   what you fixed).

### D. Hand-off and upload kit

7. Write your final files to the laptop, then request `final` for your
   video. The queue regenerates the release narration (Resemble Enhance),
   re-runs make_scenes.py on the release timing, type-checks, renders
   1080p60 per chapter, joins, measures loudness, copies the .srt, commits
   locally, and writes a report. Output folder:
   `Animation Channel/<NNN Title>/` on the secondary drive (draft: "chapter K"/vN.mp4 and full/vN.mp4 at 480p30; final/ only after the user approves; see docs/production/OUTPUTS.md). Read the report;
   fix and re-request if anything is off.
8. Upload kit in `videos/NNN-name/UPLOAD.md`: 3 to 5 title options with a
   pick, description with chapter timestamps (from the release timing.json),
   sources, image credits and music/SFX note, tags, captions file path, and a
   YouTube settings checklist. Thumbnails: 2 to 3 entries in
   `videos/NNN-name/thumbs.json` (scene, moment, big title text), rendered by
   the `thumbs` job in channel style (Fredoka, navy world, cast faces).

## Queue (laptop, one job at a time, never stops)

Request a job by writing one JSON file into `.queue/inbox/` with
`device_bash`, for example:
`echo '{"job":"narrate-draft","video":"002","by":"002 thread"}' > ~/mnt/Lottie-Animation/.queue/inbox/$(date +%s)-002-narrate-draft.json`
Jobs: `narrate-draft`, `pron-test` (add `"words":["Apep","Tholen"]`),
`final`, `thumbs`. Light jobs run before heavy ones. Results land in
`.queue/done/<same name>.json` (status, log path, outputs) and logs in
`.queue/logs/`. The live state is `.queue/heartbeat.json`. Never request the
same job twice while one is waiting.

## Reporting

- Post short progress only at milestones (script done, narration clean,
  animation QA clean, final rendered). The user is away; write for when they
  return: outcome first, full plain paths to files.
- Update `videos/NNN-name/STATUS.md` (one screen: phase, version, open
  issues) so the orchestrator can track you.
- When you finish, end with a short result summary: what you produced, the
  key findings, the files (full paths), anything you could not do, and any
  decision the user needs to make.
