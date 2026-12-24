#!/usr/bin/env bash
# 480p30 DRAFT of one video into ~/Videos/<NNN Title>/ (layout: tools/outputs/layout.py). Safe to run again:
#  1. draft narration (Edge TTS, no enhance, Whisper check) -> voice/vN.flac (+ .srt, whisper check)
#  2. timing.json + narration.wav into the video, make_scenes.py, type check
#  3. each chapter whose scenes, timing, voice or engine code changed -> "chapter K"/vN.mp4 (480p30);
#     unchanged chapters keep their latest version (so a fix in chapter 3 renders only chapter 3)
#  4. if any chapter is new: full/vN.mp4 = latest version of every chapter, soundtrack rendered once
#     for the whole video (gapless), plus full/vN.srt and full/vN-chapters.txt
#  5. checks, PROGRESS.txt, old versions pruned (newest two kept), thumbnails queued
# 1080p60, voice enhance and 8K come only after the user approves the draft (jobs final, render8k).
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
S="$VDIR/narration/script.md"; N="$VDIR/narration/script.narration"
L="python3 tools/outputs/layout.py"
O="$($L dir "$VID")"; log "Output folder $O"; result out="$O"
prog() { $L progress "$VID" "$@"; }

# 1. draft narration (Edge TTS, no enhance, Whisper check): reuse the latest draft run if nothing changed since
RUN="$(readlink -f "$N/draft/latest" 2>/dev/null || true)"
FRESH=0
if [ -n "$RUN" ] && [ -f "$RUN/timing.json" ]; then
  FRESH=1
  for f in "$S" "$VDIR/narration/pronunciation.toml" "$VDIR/narration/voice.toml" tools/narrate/pronunciation.toml; do
    [ -f "$f" ] && [ "$f" -nt "$RUN/timing.json" ] && FRESH=0
  done
fi
if [ "$FRESH" = 0 ]; then
  prog "Now: making the draft narration"
  "$NARRATE" "$S" --whisper || die "draft narration failed"
  RUN="$(readlink -f "$N/draft/latest")"
else log "Reusing draft narration $RUN"; fi
cp "$RUN/timing.json" "$VDIR/narration/timing.json"
mkdir -p "public/$VID"; cp "$RUN/narration.wav" "public/$VID/narration.wav"
VO="$O/voice"; mkdir -p "$VO"
LASTV="$($L latest "$VO" .flac)"
if [ -z "$LASTV" ] || [ "$(cat "$VO/.$(basename "$LASTV" .flac).src" 2>/dev/null)" != "$RUN" ]; then
  n="$($L next "$VO" .flac)"
  ffmpeg -y -loglevel error -i "$RUN/narration.wav" -c:a flac "$VO/.v$n.part.flac" && mv "$VO/.v$n.part.flac" "$VO/v$n.flac" || die "voice copy failed"
  cp "$RUN/subtitles.srt" "$VO/v$n.srt"; [ -f "$RUN/whisper-check.md" ] && cp "$RUN/whisper-check.md" "$VO/v$n-whisper-check.md"
  echo "$RUN" > "$VO/.v$n.src"; LASTV="$VO/v$n.flac"
fi
result narration="$RUN" voice="$LASTV"

# 2. scenes on the draft timing, type check
log "make_scenes.py"; python3 "$VDIR/make_scenes.py" || die "make_scenes failed"
select_video "$VID"
log "Type check"; npx tsc --noEmit -p . || die "type check failed"

# 3. chapters
if [ "$VID" = 001 ]; then ID=BlackHole001; else ID="V$VID"; fi   # 480p30 draft ids (001 keeps its approved ids)
mapfile -t CH < <(comps "^$ID-ch[0-9]+$" | sort -V)
[ "${#CH[@]}" -gt 0 ] || die "no $ID-chNN compositions"
log "${#CH[@]} chapters"
NEW=0; LIST=()
for c in "${CH[@]}"; do
  k=$((10#${c##*-ch})); D="$O/chapter $k"; mkdir -p "$D"
  H="$($L hash "$VID" "$k")" || die "hash for chapter $k failed"
  LAST="$($L latest "$D" .mp4)"
  if [ -n "$LAST" ] && [ "$(cat "$D/.$(basename "$LAST" .mp4).hash" 2>/dev/null)" = "$H" ]; then
    log "chapter $k unchanged: $LAST"
  else
    n="$($L next "$D" .mp4)"
    wait_disk
    prog "Now: rendering chapter $k of ${#CH[@]} (v$n)"
    log "Render $c -> $D/v$n.mp4"; t0=$(date +%s)
    npx remotion render src/index.ts "$c" "$D/.v$n.part.mp4" --codec=h264 --audio-codec=aac --audio-bitrate=192k \
      --jpeg-quality=90 --crf=20 --concurrency="$CONC" --log=error || die "render $c failed"
    mv "$D/.v$n.part.mp4" "$D/v$n.mp4"; echo "$H" > "$D/.v$n.hash"
    log "chapter $k took $(( $(date +%s) - t0 )) s"; LAST="$D/v$n.mp4"; NEW=1
  fi
  LIST+=("$LAST")
done

# 4. full: stitched from the latest version of every chapter, soundtrack rendered once for the whole video
F="$O/full"; mkdir -p "$F"
SRC="$(printf '%s\n' "${LIST[@]}")"
LASTF="$($L latest "$F" .mp4)"
if [ "$NEW" = 0 ] && [ -n "$LASTF" ] && [ "$(cat "$F/.$(basename "$LASTF" .mp4).src" 2>/dev/null)" = "$SRC" ]; then
  log "full unchanged: $LASTF"; FV="$LASTF"
else
  n="$($L next "$F" .mp4)"; FV="$F/v$n.mp4"
  prog "Now: stitching the full video (v$n)"
  wait_disk 3
  log "Soundtrack (audio only, whole video)"
  npx remotion render src/index.ts "$ID" "$TMPDIR/full-$VID.wav" --codec=wav --log=error || die "soundtrack render failed"
  : > "$TMPDIR/list-$VID.txt"; for p in "${LIST[@]}"; do printf "file '%s'\n" "${p//\'/\'\\\'\'}" >> "$TMPDIR/list-$VID.txt"; done
  ffmpeg -y -loglevel error -f concat -safe 0 -i "$TMPDIR/list-$VID.txt" -i "$TMPDIR/full-$VID.wav" -map 0:v -map 1:a \
    -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$F/.v$n.part.mp4" \
    && mv "$F/.v$n.part.mp4" "$FV" || die "stitch failed"
  rm -f "$TMPDIR/full-$VID.wav" "$TMPDIR/list-$VID.txt"
  echo "$SRC" > "$F/.v$n.src"
  cp "$RUN/subtitles.srt" "$F/v$n.srt"
  # YouTube chapter list from the real chapter lengths (cards included), for UPLOAD.md
  python3 - "$VDIR/narration/timing.json" "$F/v$n-chapters.txt" "${LIST[@]}" <<'PY' || log "chapters.txt failed"
import json, re, subprocess, sys
timing, out, parts = sys.argv[1], sys.argv[2], sys.argv[3:]
titles = [re.sub(r'^\d+\.\s*', '', c['title']) for c in json.load(open(timing))['chapters']]
t, lines = 0.0, []
for i, p in enumerate(parts):
    s = int(t); name = titles[i] if i < len(titles) else f'Chapter {i + 1}'
    lines.append(f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d} {name}" if s >= 3600 else f"{s // 60}:{s % 60:02d} {name}")
    t += float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                              capture_output=True, text=True).stdout or 0)
open(out, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
PY
fi
result video="$FV" chapters="${FV%.mp4}-chapters.txt" srt="${FV%.mp4}.srt"

# 5. checks (QA stills stay in the git folder's .tmp, not next to the videos)
DUR="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FV")"
EXP="$(python3 -c "import json;print(json.load(open('$VDIR/narration/timing.json'))['duration'])")"
LOUD="$(ffmpeg -nostats -i "$FV" -filter_complex ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | tr -s ' ' | grep -E 'I:|Peak:' | tr '\n' ' ')"
log "duration $DUR s (expected $EXP), loudness $LOUD"
QA="$REPO/.tmp/qa/$VID/$(basename "$FV" .mp4)"; mkdir -p "$QA"
ffmpeg -y -loglevel error -i "$FV" -vf "fps=1/30,scale=480:-1,tile=6x4" -q:v 4 "$QA/sheet-%02d.jpg" || true
result duration_s="$DUR" expected_s="$EXP" loudness="$LOUD" size="$(du -h "$FV" | cut -f1)" qa_sheets="$QA"
$L prune "$VID"
prog "Done: full video $(basename "$FV") is ready to watch."

# local commit of the video's text files (never pushed)
git add "$VDIR" >/dev/null 2>&1 && git -c user.useConfigOnly=false commit -q -m "Video $VID: draft $(basename "$FV") (draft narration, scenes)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012JBoepYxusAsPTfoq4V8k3" && result commit="$(git rev-parse --short HEAD)" || log "nothing to commit"
# thumbnails come right after (they need the timing and scenes)
if [ -f "$VDIR/thumbs.json" ] && [ "$(python3 -c "import json;print(len(json.load(open('$VDIR/thumbs.json'))))")" != 0 ]; then
  echo "{\"job\":\"thumbs\",\"video\":\"$VID\",\"by\":\"final $VID\",\"priority\":1}" > ".queue/inbox/$(date +%s)-$VID-thumbs.json"
  log "queued thumbs for $VID"
fi
log "Done: $FV"
