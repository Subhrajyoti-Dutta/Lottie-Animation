#!/usr/bin/env bash
# 8K60 for one video, after its 1080p60 final exists. Skips cleanly (exit 3) when the estimated size
# would leave less than 10 GB free. Resumable per chapter. Audio is copied from the 1080p60 file.
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
SLUG="$(basename "$VDIR")"
# newest final folder that holds a finished 1080p60 file (the queue's, or one made by another session)
F1=""
for d in $(ls -d out/$VID/final-v* 2>/dev/null | sort -rV); do
  f="$(ls "$d"/*1080p60*.mp4 2>/dev/null | grep -v '\.part' | head -1)"
  if [ -n "$f" ] && { [ -f "$d/.complete" ] || [ ! -f "$d/.queue-made" ]; }; then F1="$f"; OUT="$d"; break; fi
done
[ -n "$F1" ] || die "no finished 1080p60 final for $VID"
F8="${F1/1080p60/8k60}"; [ "$F8" != "$F1" ] || F8="$OUT/$SLUG-8k60.mp4"
log "1080p60 source $F1"
[ -f "$F8" ] && { log "already done: $F8"; result video="$F8"; exit 0; }
[ -f out/8k-speedtest.json ] || die "run speedtest8k first"
DUR="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F1")"
read EST_GB EST_H < <(python3 -c "
import json; t=json.load(open('out/8k-speedtest.json')); d=float('$DUR')
print(round(t['bytes_per_frame']*d*60/1e9,1), round(d*60/t['fps']/3600,1))")
FREE="$(df --output=avail -B1G "$REPO" | tail -1 | tr -d ' ')"
log "estimate ${EST_GB} GB, ${EST_H} h; free ${FREE} GB"
result estimate_gb="$EST_GB" estimate_hours="$EST_H" free_gb="$FREE"
if python3 -c "import sys; sys.exit(0 if $FREE - $EST_GB*1.3 >= 10 else 1)"; then :; else
  log "SKIP: not enough disk for 8K (keeps 10 GB free)"; result skipped="disk"; exit 3; fi
select_video "$VID"
if [ "$VID" = 001 ]; then mapfile -t CH < <(comps "^BlackHole001-60-ch[0-9]+$" | sort -V)  # same ids as 001's own 1080p60
else mapfile -t CH < <(comps "^V$VID-60-ch[0-9]+$" | sort -V); fi
[ "${#CH[@]}" -gt 0 ] || die "no chapter compositions for $VID"
P="$OUT/8k-parts"; mkdir -p "$P"; : > "$P/list.txt"
for c in "${CH[@]}"; do
  p="$P/${c##*-}.mp4"
  if [ ! -f "$p.done" ]; then
    FREE="$(df --output=avail -B1G "$REPO" | tail -1 | tr -d ' ')"
    [ "$FREE" -ge 10 ] || { log "SKIP: disk fell below 10 GB free"; result skipped="disk-during"; exit 3; }
    log "Render 8K $c"; t0=$(date +%s)
    npx remotion render src/index.ts "$c" "$p" --scale=4 --muted --jpeg-quality=92 --crf=18 \
      --concurrency="${CONC8K:-3}" --log=error || die "8K render $c failed"
    echo "$(( $(date +%s) - t0 ))" > "$p.done"
  fi
  echo "file '$(readlink -f "$p")'" >> "$P/list.txt"
done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$P/list.txt" -i "$F1" -map 0:v -map 1:a -c copy -movflags +faststart "$F8.part.mp4" \
  && mv "$F8.part.mp4" "$F8" || die "8K join failed"
result video="$F8" size="$(du -h "$F8" | cut -f1)" duration_s="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F8")"
