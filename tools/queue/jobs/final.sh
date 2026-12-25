#!/usr/bin/env bash
# FINAL 1080p60 of one video, only after the user has approved its 480p draft. Makes Animation Channel/<NNN Title>/final/:
#   <slug>-1080p60-vN.mp4, <slug>-vN.srt, youtube-upload/ (UPLOAD.md, chapters.txt, .srt, thumbnails)
# N = the approved draft's full version number. Steps:
#  1. release narration with Resemble Enhance (falls back to no enhance if it fails, and says so) -> voice/vM.flac
#  2. timing + narration into the video, make_scenes.py on the release timing, type check
#  3. every chapter at 1080p60 (H.264 + PCM in MKV scratch parts, so the join is gapless), join, AAC once
#  4. checks (length, loudness, a still every 30 s), PROGRESS.txt. Scratch parts are removed after the join.
# The 8K is a separate job (render8k), run only when the user asks for it.
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
S="$VDIR/narration/script.md"; N="$VDIR/narration/script.narration"
SLUG="$(basename "$VDIR")"; SLUG="${SLUG#"$VID"-}"
L="python3 tools/outputs/layout.py"
O="$($L dir "$VID")"; FIN="$O/final"; mkdir -p "$FIN"
prog() { $L progress "$VID" "$@"; }
FD="$($L latest "$O/full" .mp4)"
n=1; [ -n "$FD" ] && { n="$(basename "$FD" .mp4)"; n="${n#v}"; }
F="$FIN/$SLUG-1080p60-v$n.mp4"
log "Final folder $FIN (from draft ${FD:-none})"; result out="$FIN"
[ -f "$F" ] && { log "already done: $F"; result video="$F"; exit 0; }

# 1. release narration: reuse the latest release run if the queue made it and nothing changed since
RUN="$(readlink -f "$N/release/latest" 2>/dev/null || true)"
FRESH=0
if [ -n "$RUN" ] && [ -f "$RUN/.queue-ok" ]; then
  FRESH=1
  for f in "$S" "$VDIR/narration/pronunciation.toml" "$VDIR/narration/voice.toml" tools/narrate/pronunciation.toml; do
    [ -f "$f" ] && [ "$f" -nt "$RUN/.queue-ok" ] && FRESH=0
  done
fi
if [ "$FRESH" = 0 ]; then
  prog "Now: final, making the release narration (voice enhance takes about 1.5 to 2 hours)"
  bash "$(dirname "$0")/narrate-release.sh" "$VID" || die "release narration failed"
  RUN="$(readlink -f "$N/release/latest")"
else log "Reusing release narration $RUN"; fi
cp "$RUN/timing.json" "$VDIR/narration/timing.json"
mkdir -p "public/$VID"; cp "$RUN/narration.wav" "public/$VID/narration.wav"
VO="$O/voice"; mkdir -p "$VO"; LASTV="$($L latest "$VO" .flac)"
if [ -z "$LASTV" ] || [ "$(cat "$VO/.$(basename "$LASTV" .flac).src" 2>/dev/null)" != "$RUN" ]; then
  m="$($L next "$VO" .flac)"
  ffmpeg -y -loglevel error -i "$RUN/narration.wav" -c:a flac "$VO/.v$m.part.flac" && mv "$VO/.v$m.part.flac" "$VO/v$m.flac"
  cp "$RUN/subtitles.srt" "$VO/v$m.srt"; [ -f "$RUN/whisper-check.md" ] && cp "$RUN/whisper-check.md" "$VO/v$m-whisper-check.md"
  echo "$RUN" > "$VO/.v$m.src"
fi
result narration="$RUN" enhanced="$(cat "$RUN/.queue-ok" 2>/dev/null)"

# 2. scenes on the release timing, type check
log "make_scenes.py"; python3 "$VDIR/make_scenes.py" || die "make_scenes failed"
select_video "$VID"
log "Type check"; npx tsc --noEmit -p . || die "type check failed"

# 3. chapters at 1080p60 into scratch parts (resumable), then join
if [ "$VID" = 001 ]; then ID=BlackHole001-60; else ID="V$VID-60"; fi
mapfile -t CH < <(comps "^$ID-ch[0-9]+$" | sort -V)
[ "${#CH[@]}" -gt 0 ] || die "no $ID-chNN compositions"
P="$FIN/.parts-v$n"; mkdir -p "$P"; : > "$P/list.txt"
for c in "${CH[@]}"; do
  p="$P/${c##*-}.mkv"
  if [ ! -f "$p.done" ]; then
    wait_disk
    prog "Now: final 1080p60, chapter ${c##*-ch} of ${#CH[@]}"
    log "Render $c"; t0=$(date +%s)
    npx remotion render src/index.ts "$c" "$p" --codec=h264-mkv --audio-codec=pcm-16 --jpeg-quality=95 --crf=18 \
      --concurrency="$CONC" --log=error || die "render $c failed"
    echo "$(( $(date +%s) - t0 ))" > "$p.done"
  fi
  echo "file '$p'" >> "$P/list.txt"
done
wait_disk "$(( $(du -sBG "$P" | tr -dc 0-9) + 2 ))"
log "Join"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$P/list.txt" -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart "$FIN/.part.mp4" \
  && mv "$FIN/.part.mp4" "$F" || die "join failed"
cp "$RUN/subtitles.srt" "$FIN/$SLUG-v$n.srt"
U="$FIN/youtube-upload"; mkdir -p "$U"
python3 - "$VDIR/narration/timing.json" "$U/chapters.txt" $(sed -n "s/^file '\(.*\)'$/\1/p" "$P/list.txt") <<'PY' || log "chapters.txt failed"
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
RT=$(cat "$P"/*.done | paste -sd+ | bc)
rm -rf "$P"   # scratch parts of this job, now inside the joined file
cp "$VDIR/UPLOAD.md" "$U/" 2>/dev/null; [ -d "$VDIR/upload" ] && cp "$VDIR"/upload/*.txt "$U/"  # title, description, tags...
cp "$FIN/$SLUG-v$n.srt" "$U/$SLUG.srt"
TH="$($L latest "$O/thumbnails")"; [ -n "$TH" ] && cp "$TH"/*.png "$U/" 2>/dev/null

# 4. checks (QA stills go to .tmp on the secondary drive)
DUR="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")"
EXP="$(python3 -c "import json;print(json.load(open('$VDIR/narration/timing.json'))['duration'])")"
LOUD="$(ffmpeg -nostats -i "$F" -filter_complex ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | tr -s ' ' | grep -E 'I:|Peak:' | tr '\n' ' ')"
log "duration $DUR s (expected $EXP), loudness $LOUD"
QA="$REPO/.tmp/qa/$VID/final-1080p60-v$n"; mkdir -p "$QA"
ffmpeg -y -loglevel error -i "$F" -vf "fps=1/30,scale=480:-1,tile=6x4" -q:v 4 "$QA/sheet-%02d.jpg" || true
result video="$F" duration_s="$DUR" expected_s="$EXP" loudness="$LOUD" render_seconds="$RT" size="$(du -h "$F" | cut -f1)" \
  chapters="$U/chapters.txt" srt="$FIN/$SLUG-v$n.srt" qa_sheets="$QA"
$L prune "$VID"; prog "Done: final $(basename "$F")"
git add "$VDIR" >/dev/null 2>&1 && git -c user.useConfigOnly=false commit -q -m "Video $VID: final 1080p60 v$n (release narration, scenes)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012JBoepYxusAsPTfoq4V8k3" && result commit="$(git rev-parse --short HEAD)" || log "nothing to commit"
log "Done: $F"
