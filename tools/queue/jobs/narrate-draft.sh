#!/usr/bin/env bash
# Draft narration on the laptop (Edge TTS, no enhance): word scan, word tests with Whisper,
# full draft with a Whisper check. Copies timing.json into the video's narration/ folder.
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
S="$VDIR/narration/script.md"; [ -f "$S" ] || die "missing $S"
N="$VDIR/narration/script.narration"
log "Scan rare words"; "$NARRATE" "$S" --scan || log "scan failed (continuing)"
log "Word tests with Whisper"; "$NARRATE" "$S" --test-words --whisper || log "word tests failed (continuing)"
log "Draft narration with Whisper check"; "$NARRATE" "$S" --whisper || die "draft narration failed"
RUN="$(readlink -f "$N/draft/latest")"
cp "$RUN/timing.json" "$VDIR/narration/timing.json"
mkdir -p "public/$VID" && cp "$RUN/narration.wav" "public/$VID/narration.wav"
WT="$(ls -d "$N"/word-tests/v* 2>/dev/null | sort -V | tail -1)"
python3 - "$RUN/timing.json" <<'PY'
import json,sys; t=json.load(open(sys.argv[1])); print(f"duration {t['duration']/60:.2f} min, {len(t['paragraphs'])} paragraphs, {len(t['chapters'])} chapters")
PY
result run="$RUN" timing="$VDIR/narration/timing.json" scan="$N/pronunciation-scan.md" word_tests="$WT" whisper_check="$RUN/whisper-check.md" \
  duration_min="$(python3 -c "import json;print(round(json.load(open('$RUN/timing.json'))['duration']/60,2))")"
