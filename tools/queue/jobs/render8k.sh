#!/usr/bin/env bash
# 8K60 for one video, ONLY when the user asks for it. Makes Animation Channel/<NNN Title>/final/:
#   <slug>-8k60-vN.mp4 next to the final <slug>-1080p60-vN.mp4 it is made from (audio copied from it). Skips cleanly (exit 3) when the estimated size would leave less than
# 10 GB free. Resumable per chapter (8K chapter parts are scratch in final/.8k-parts-vN, removed after the join).
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
SLUG="$(basename "$VDIR")"; SLUG="${SLUG#"$VID"-}"
L="python3 tools/outputs/layout.py"
O="$($L dir "$VID")"
FIN="$O/final"
FV="$(ls "$FIN"/"$SLUG"-1080p60-v*.mp4 2>/dev/null | sort -V | tail -1)"
[ -n "$FV" ] || die "no final 1080p60 yet for $VID (run final first, after the draft is approved)"
F8="${FV/-1080p60-/-8k60-}"; n="${FV##*-v}"; n="${n%.mp4}"
log "source $FV"
[ -f "$F8" ] && { log "already done: $F8"; result video="$F8"; exit 0; }
[ -f .queue/8k-speedtest.json ] || die "run speedtest8k first"
DUR="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FV")"
read EST_GB EST_H < <(python3 -c "
import json; t=json.load(open('.queue/8k-speedtest.json')); d=float('$DUR')
print(round(t['bytes_per_frame']*d*60/1e9,1), round(d*60/t['fps']/3600,1))")
FREE="$(free_gb)"
log "estimate ${EST_GB} GB, ${EST_H} h; free ${FREE} GB"
result estimate_gb="$EST_GB" estimate_hours="$EST_H" free_gb="$FREE"
if python3 -c "import sys; sys.exit(0 if $FREE - $EST_GB*1.3 >= 10 else 1)"; then :; else
  log "SKIP: not enough disk for 8K (keeps 10 GB free)"; result skipped="disk"; exit 3; fi
select_video "$VID"
if [ "$VID" = 001 ]; then ID=BlackHole001-60; else ID="V$VID-60"; fi
mapfile -t CH < <(comps "^$ID-ch[0-9]+$" | sort -V)
[ "${#CH[@]}" -gt 0 ] || die "no chapter compositions for $VID"
P="$FIN/.8k-parts-v$n"; mkdir -p "$P"; : > "$P/list.txt"
for c in "${CH[@]}"; do
  p="$P/${c##*-}.mp4"
  if [ ! -f "$p.done" ]; then
    [ "$(free_gb)" -ge 10 ] || { log "SKIP: disk fell below 10 GB free"; result skipped="disk-during"; exit 3; }
    $L progress "$VID" "Now: 8K render, chapter ${c##*-ch} of ${#CH[@]}"
    log "Render 8K $c"; t0=$(date +%s)
    npx remotion render src/index.ts "$c" "$p" --scale=4 --muted --jpeg-quality=92 --crf=18 \
      --concurrency="${CONC8K:-3}" --log=error || die "8K render $c failed"
    echo "$(( $(date +%s) - t0 ))" > "$p.done"
  fi
  echo "file '$p'" >> "$P/list.txt"
done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$P/list.txt" -i "$FV" -map 0:v -map 1:a -c copy -movflags +faststart "$FIN/.part.mp4" \
  && mv "$FIN/.part.mp4" "$F8" || die "8K join failed"
rm -rf "$P"   # scratch parts of this job, now inside the joined file
$L prune "$VID"; $L progress "$VID" "Done: 8K final $(basename "$F8")"
result video="$F8" size="$(du -h "$F8" | cut -f1)" duration_s="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F8")"
