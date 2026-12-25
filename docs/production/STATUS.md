# Shared production status (orchestrator updates this)

Last update: 2026-12-21 15:15 UTC

## Where things stand
- All 14 videos 002-015 are FINAL-READY on main (scenes built, cloud QA clean on the newest engine,
  thumbs.json, UPLOAD.md, CREDITS.md in each folder). 001 is handled by its own thread.
- Nothing has rendered on the laptop yet: it has been offline (asleep) since about 07:48 UTC.
- The laptop render queue (tools/queue, systemd user service btq-queue) is NOT installed yet.

## Runbook when the laptop is back (one job at a time, cores 0-11)
1. `cd ~/Code/Lottie-Animation && git stash -u` only if `git pull` refuses; then `git pull --no-rebase origin main`.
   Video folders on main are newer than the laptop copies (scripts, pronunciation files): main wins.
2. `bash tools/queue/install.sh` (keeps the laptop awake while jobs run, restarts after crashes).
3. Remove the old narrate-draft requests from `.queue/inbox/` (finals make their own release narration).
4. Queue, in this order (each line is one file in `.queue/inbox/`, `{"job": ..., "video": ..., "by": "orchestrator"}`):
   - selftest, fetch-images, (setup-enhance if `narrate --check-enhance` fails), speedtest8k 001
   - final + thumbs for: 003, 002, 010, 006, 004, 014, 005, 015, 013, 009, 012, 007, 008, 011
   - then render8k one video at a time while at least 10 GB stays free (user's choice: 1080p60 for all first).
5. Outputs live outside the git folder, in `Animation Channel/<NNN Title>/` on the secondary drive (see docs/production/OUTPUTS.md). A draft job writes 480p30 chapter versions and a stitched `full/vN.mp4`; after the user approves, `final` writes `final/<slug>-1080p60-vN.mp4`, `.srt`, `youtube-upload/chapters.txt` (YouTube chapter times),
   QA sheets every 30 s. Update each UPLOAD.md chapter list from chapters.txt (008: `python3 videos/008-*/chapters.py`).

## Listen-checks for the release narration (names and words flagged by the video threads)
- 006: Molaison. 007: ghrelin, leptin, amygdala, adenosine, beta-amyloid, Dement, Marciano, McAllister.
- 010: "23rd", Schmandt. 011: see its qa-log.md. 002: Whisper check not run yet.

## Engine changes today (all on main)
Sleepy faces + el.lid (e617c79), morphKey (53af86a), carried elements keep their clock (3fbcb08),
two-layer scene hand-over (a6c971c, c46c412, 169c205), title_case after full stops (04d09ba),
same-type ident pairing (274897b), chapters.txt in final (6708463).
