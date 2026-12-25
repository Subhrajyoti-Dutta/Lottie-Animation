#!/usr/bin/env bash
# Frame-by-frame QA in a CLOUD container (never on the laptop): renders the video's 480p30 chapters,
# then makes contact sheets (one frame per second, labelled with time and scene), runs the pop/snap
# detector on EVERY frame, and makes frame strips around every scene change and every flagged spot.
#   tools/qa/qa.sh 002            all chapters
#   tools/qa/qa.sh 002 3 4        chapters 3 and 4 only
# Output: .qa/NNN/rK/ (report.md, sheets/, strips/). Look at every sheet and every strip.
set -euo pipefail
cd "$(dirname "$0")/../.."
VID="$1"; shift || true
python3 tools/storage/storage.py ensure --lenient >/dev/null   # on the laptop big files go to the secondary drive; a cloud container has no links
BX="${BX:-$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | head -1)}"
bash tools/video/select.sh "$VID" >/dev/null
# media are not in Git: make the sound library, and a silent narration if the real one is not here
[ -f public/music/wonder.wav ] || python3 tools/sound/make_sounds.py >/dev/null
if [ ! -f "public/$VID/narration.wav" ]; then
  mkdir -p "public/$VID"
  D="$(python3 -c "import json,glob;print(json.load(open(glob.glob('videos/$VID-*/narration/timing.json')[0]))['duration'])")"
  ffmpeg -v error -f lavfi -i anullsrc=r=48000:cl=stereo -t "$D" "public/$VID/narration.wav"
fi
k=1; while [ -e ".qa/$VID/r$k" ]; do k=$((k+1)); done; R=".qa/$VID/r$k"; mkdir -p "$R"
ALL="$(npx remotion compositions src/index.ts --quiet --browser-executable="$BX" 2>/dev/null | tail -1 | tr ' ' '\n' | grep -E "^V$VID-ch[0-9]+$" | sort -V)"
if [ $# -gt 0 ]; then SEL=""; for c in "$@"; do SEL="$SEL $(printf 'V%s-ch%02d' "$VID" "$c")"; done; else SEL="$ALL"; fi
for c in $SEL; do
  echo "render $c"
  npx remotion render src/index.ts "$c" "$R/${c##*-}.mp4" --muted --concurrency="${QA_CONC:-4}" --jpeg-quality=80 \
    --browser-executable="$BX" --log=error
done
python3 tools/qa/analyze.py "$VID" "$R"
echo "QA report: $R/report.md"
