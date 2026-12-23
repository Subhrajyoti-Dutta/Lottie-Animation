#!/usr/bin/env bash
# Final 1080p60 for one video. Resumable: a restart keeps finished chapter parts.
#  1. release narration (Resemble Enhance; falls back to no enhance if it fails, and says so)
#  2. timing.json + narration.wav into the video, make_scenes.py on the release timing
#  3. type check, render every chapter (H.264 + PCM audio in MKV parts), join, encode AAC once
#  4. loudness, duration check, a still every 30 s, .srt next to the video, local git commit
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
S="$VDIR/narration/script.md"; N="$VDIR/narration/script.narration"
SLUG="$(basename "$VDIR")"
# reuse an unfinished final folder that the queue made (resume), else the next free version.
# Folders made by anyone else (no .queue-made) are never touched.
OUT="$(ls -d out/$VID/final-v* 2>/dev/null | sort -V | while read d; do [ -f "$d/.queue-made" ] && [ ! -f "$d/.complete" ] && echo "$d"; done | head -1)"
[ -n "$OUT" ] || { OUT="$(next_version "out/$VID" final)"; mkdir -p "$OUT"; touch "$OUT/.queue-made"; }
mkdir -p "$OUT/parts" "$OUT/qa"; log "Output folder $OUT"
result out="$OUT"

# 1. release narration: reuse the latest release run if the queue made it and nothing changed since
if [ ! -f "$OUT/.narration-done" ]; then
  RUN="$(readlink -f "$N/release/latest" 2>/dev/null || true)"
  FRESH=0
  if [ -n "$RUN" ] && [ -f "$RUN/.queue-ok" ]; then
    FRESH=1
    for f in "$S" "$VDIR/narration/pronunciation.toml" "$VDIR/narration/voice.toml" tools/narrate/pronunciation.toml; do
      [ -f "$f" ] && [ "$f" -nt "$RUN/.queue-ok" ] && FRESH=0
    done
  fi
  if [ "$FRESH" = 0 ]; then
    bash "$(dirname "$0")/narrate-release.sh" "$VID" || die "release narration failed"
    RUN="$(readlink -f "$N/release/latest")"
  else log "Reusing release narration $RUN"; fi
  cp "$RUN/timing.json" "$VDIR/narration/timing.json"
  mkdir -p "public/$VID"; cp "$RUN/narration.wav" "public/$VID/narration.wav"
  cp "$RUN/subtitles.srt" "$OUT/$SLUG.srt"
  echo "$RUN" > "$OUT/.narration-done"; cat "$RUN/.queue-ok" > "$OUT/.enhanced"
fi
RUN="$(cat "$OUT/.narration-done")"; result narration="$RUN" enhanced="$(cat "$OUT/.enhanced")" srt="$OUT/$SLUG.srt"

# 2. scenes on the release timing, 3. type check
log "make_scenes.py"; python3 "$VDIR/make_scenes.py" || die "make_scenes failed"
select_video "$VID"
log "Type check"; npx tsc --noEmit -p . || die "type check failed"

# 3. render chapters (h264 in MKV with PCM audio, so the join is gapless), then join and encode AAC once
if [ "$VID" = 001 ]; then mapfile -t CH < <(comps "^BlackHole001-60-ch[0-9]+$" | sort -V)  # 001 keeps its approved ids
else mapfile -t CH < <(comps "^V$VID-60-ch[0-9]+$" | sort -V); fi
[ "${#CH[@]}" -gt 0 ] || die "no V$VID-60-chNN compositions"
log "${#CH[@]} chapters"
: > "$OUT/parts/list.txt"
for c in "${CH[@]}"; do
  p="$OUT/parts/${c##*-}.mkv"
  if [ ! -f "$p.done" ]; then
    wait_disk
    log "Render $c"; t0=$(date +%s)
    npx remotion render src/index.ts "$c" "$p" --codec=h264-mkv --audio-codec=pcm-16 --jpeg-quality=95 --crf=18 \
      --concurrency="$CONC" --log=error || die "render $c failed"
    echo "$(( $(date +%s) - t0 ))" > "$p.done"
  fi
  echo "file '$(readlink -f "$p")'" >> "$OUT/parts/list.txt"
done
F="$OUT/$SLUG-1080p60.mp4"
wait_disk "$(( $(du -sBG "$OUT/parts" | tr -dc 0-9) + 2 ))"
log "Join"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$OUT/parts/list.txt" -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart "$F.part.mp4" \
  && mv "$F.part.mp4" "$F" || die "join failed"

# YouTube chapter list from the real chapter part lengths (cards included), for UPLOAD.md
python3 - "$OUT" "$VDIR/narration/timing.json" <<'PY' || log "chapters.txt failed"
import json, re, subprocess, sys
out, timing = sys.argv[1], sys.argv[2]
parts = [l.split("'")[1] for l in open(out + '/parts/list.txt') if l.startswith('file')]
titles = [re.sub(r'^\d+\.\s*', '', c['title']) for c in json.load(open(timing))['chapters']]
t, lines = 0.0, []
for i, p in enumerate(parts):
    s = int(t)
    lines.append(f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d} {titles[i] if i < len(titles) else 'Chapter ' + str(i + 1)}" if s >= 3600
                 else f"{s // 60}:{s % 60:02d} {titles[i] if i < len(titles) else 'Chapter ' + str(i + 1)}")
    t += float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                              capture_output=True, text=True).stdout or 0)
open(out + '/chapters.txt', 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
PY
result chapters="$OUT/chapters.txt"

# 4. checks
DUR="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")"
EXP="$(python3 -c "import json;print(json.load(open('$VDIR/narration/timing.json'))['duration'])")"
LOUD="$(ffmpeg -nostats -i "$F" -filter_complex ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | tr -s ' ' | grep -E 'I:|Peak:' | tr '\n' ' ')"
log "duration $DUR s (expected $EXP), loudness $LOUD"
ffmpeg -y -loglevel error -i "$F" -vf "fps=1/30,scale=480:-1,tile=6x4" -q:v 4 "$OUT/qa/sheet-%02d.jpg" || true
RT=$(cat "$OUT"/parts/*.done | paste -sd+ | bc)
SIZE="$(du -h "$F" | cut -f1)"
touch "$OUT/.complete"
result video="$F" duration_s="$DUR" expected_s="$EXP" loudness="$LOUD" render_seconds="$RT" size="$SIZE" qa_sheets="$OUT/qa"

# local commit of the video's text files (never pushed)
git add "$VDIR" >/dev/null 2>&1 && git -c user.useConfigOnly=false commit -q -m "Video $VID: final render $(basename "$OUT") (release narration, scenes)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012JBoepYxusAsPTfoq4V8k3" && result commit="$(git rev-parse --short HEAD)" || log "nothing to commit"
# thumbnails come right after the final (they need the release timing and scenes)
if [ -f "$VDIR/thumbs.json" ] && [ "$(python3 -c "import json;print(len(json.load(open('$VDIR/thumbs.json'))))")" != 0 ]; then
  echo "{\"job\":\"thumbs\",\"video\":\"$VID\",\"by\":\"final $VID\",\"priority\":1}" > ".queue/inbox/$(date +%s)-$VID-thumbs.json"
  log "queued thumbs for $VID"
fi
log "Done: $F"
