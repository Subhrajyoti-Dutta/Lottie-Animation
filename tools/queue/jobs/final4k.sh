#!/usr/bin/env bash
# FINAL in 4K60 plus a 1080p60 copy, only after the user has approved the draft and asked for 4K.
# Keeps the narration of the approved draft exactly as it is (no Resemble Enhance: user rule, Dec 2026).
# Makes Animation Channel/<NNN Title>/final/: <slug>-2160p60-vN.mp4, <slug>-1080p60-vN.mp4, <slug>-vN.srt
#   final4k.sh NNN N       N = version number of the final (the next number after the drafts)
# Everything renders from one bundle made at the start, so edits in the folder cannot get into a half-finished final.
# Resumable per chapter; one render at a time; waits while the laptop is on battery or another render is running.
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
n="${2:?version number}"
SLUG="$(basename "$VDIR")"; SLUG="${SLUG#"$VID"-}"
L="python3 tools/outputs/layout.py"; O="$($L dir "$VID")"; FIN="$O/final"; mkdir -p "$FIN"
F4="$FIN/$SLUG-2160p60-v$n.mp4"; F1="$FIN/$SLUG-1080p60-v$n.mp4"
W="$REPO/.tmp/final-$VID-v$n"; P="$W/parts"; B="$W/bundle"; mkdir -p "$P"
prog() { $L progress "$VID" "$@"; }
others() { pgrep -af "remotion.* render |manim render" | grep -v "$W" | grep -q .; }
hold() { local k=0
  while [ "$(cat /sys/class/power_supply/A*/online 2>/dev/null | head -1)" = 0 ] || others; do
    [ $((k % 30)) = 0 ] && log "WAITING: on battery, or another render is running"; k=$((k+1)); sleep 20; done; }
RUN="$(readlink -f "$VDIR/narration/script.narration/draft/latest")"
cmp -s "$RUN/timing.json" "$VDIR/narration/timing.json" || die "timing.json is not the one of the latest draft narration"
cmp -s "$RUN/narration.wav" "public/$VID/narration.wav" || die "public/$VID/narration.wav is not the latest draft narration"

if [ ! -f "$B.done" ]; then
  python3 "$VDIR/make_scenes.py" || die "make_scenes failed"
  select_video "$VID"
  npx tsc --noEmit -p . || die "type check failed"
  mkdir -p "$W/public"
  npx remotion bundle src/index.ts --out-dir="$B" --public-dir="$W/public" --log=error || die "bundle failed"
  mkdir -p "$B/public"
  for d in "$VID" music sfx; do ln -sfn "$(readlink -f "public/$d")" "$B/public/$d"; done
  touch "$B.done"
fi
ID="V$VID-60"
# Memory guard (the laptop ran out of memory during a 4K render on 25 Dec 2026 and restarted). A render starts only with
# MEM_START MB free, and is stopped cleanly when less than MEM_STOP MB is free; it then waits and starts that step again.
MEM_START="${MEM_START:-3500}"; MEM_STOP="${MEM_STOP:-1200}"
avail() { awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo; }
guarded() { local pid low k ok rc try=0
  while :; do
    hold; k=0
    while [ "$(avail)" -lt "$MEM_START" ]; do [ $((k % 30)) = 0 ] && log "WAITING: only $(avail) MB of memory free, need $MEM_START"; k=$((k+1)); sleep 20; done
    setsid "$@" & pid=$!; low=0; ok=1
    while kill -0 "$pid" 2>/dev/null; do
      if [ "$(avail)" -lt "$MEM_STOP" ]; then low=$((low+1)); else low=0; fi
      if [ "$low" -ge 2 ]; then ok=0; log "MEMORY LOW ($(avail) MB free): stopping this step, it starts again when there is room"
        kill -TERM -- "-$pid" 2>/dev/null; sleep 4; kill -KILL -- "-$pid" 2>/dev/null; fi
      sleep 2
    done
    wait "$pid"; rc=$?
    [ "$ok" = 1 ] && [ "$rc" = 0 ] && return 0
    [ "$ok" = 1 ] && { try=$((try+1)); log "step failed ($rc), try $try"; [ "$try" -ge 3 ] && return 1; }
    sleep 30
  done; }
trap 'kill -TERM -- $(jobs -p | sed "s/^/-/") 2>/dev/null' EXIT
mapfile -t CH < <(npx remotion compositions "$B" --quiet 2>/dev/null | tail -1 | tr ' ' '\n' | grep -E "^$ID-ch[0-9]+$" | sort -V)
[ "${#CH[@]}" -gt 0 ] || die "no $ID-chNN compositions"
: > "$P/list.txt"
for c in "${CH[@]}"; do
  p="$P/${c##*-}.mp4"
  if [ ! -f "$p.done" ]; then
    wait_disk 15; prog "Now: final 4K, chapter ${c##*-ch} of ${#CH[@]}"
    log "Render 4K $c"; t0=$(date +%s)
    guarded npx remotion render "$B" "$c" "$p" --config=tools/queue/lowmem.config.ts --scale=2 --muted --codec=h264 --crf="${CRF:-10}" --jpeg-quality=98 --color-space=bt709 \
      --concurrency="${CONC4K:-3}" --log=error || die "4K render $c failed"
    echo "$(( $(date +%s) - t0 ))" > "$p.done"; log "$c took $(cat "$p.done") s, $(du -h "$p" | cut -f1)"
  fi
  echo "file '$p'" >> "$P/list.txt"
done
if [ ! -f "$W/sound.wav.done" ]; then
  log "Soundtrack (whole video in one piece)"
  guarded npx remotion render "$B" "$ID" "$W/sound.wav" --codec=wav --concurrency=2 --log=error || die "soundtrack failed"; touch "$W/sound.wav.done"
fi
if [ ! -f "$F4" ]; then
  log "Join 4K"
  ffmpeg -y -loglevel error -f concat -safe 0 -i "$P/list.txt" -i "$W/sound.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 384k -ar 48000 \
    -movflags +faststart "$FIN/.part4k.mp4" && mv "$FIN/.part4k.mp4" "$F4" || die "4K join failed"
fi
if [ ! -f "$F1" ]; then
  prog "Now: 1080p60 copy"; log "1080p60 copy"
  guarded nice ffmpeg -nostdin -y -loglevel error -threads 4 -i "$F4" -vf scale=1920:1080:flags=lanczos -c:v libx264 -threads 6 -preset slow -crf 16 -profile:v high -pix_fmt yuv420p \
    -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart "$FIN/.part1080.mp4" \
    && mv "$FIN/.part1080.mp4" "$F1" || die "1080p60 copy failed"
fi
cp "$RUN/subtitles.srt" "$FIN/$SLUG-v$n.srt"
prog "Done: final $(basename "$F4") and $(basename "$F1")"
result video="$F4" copy="$F1" srt="$FIN/$SLUG-v$n.srt"
log "Done: $F4"
