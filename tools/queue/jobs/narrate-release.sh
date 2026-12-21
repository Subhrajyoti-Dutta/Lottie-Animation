#!/usr/bin/env bash
# Release narration (Resemble Enhance; falls back to no enhance if it cannot run, and says so).
# Leaves a marker in the run folder so `final` reuses it while script and pronunciation are unchanged.
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
S="$VDIR/narration/script.md"; N="$VDIR/narration/script.narration"
ENH=1
if "$NARRATE" --check-enhance >/dev/null 2>&1; then
  log "Release narration with Resemble Enhance"; t0=$(date +%s)
  timeout "${ENHANCE_TIMEOUT:-10800}" "$NARRATE" "$S" --release --whisper || ENH=0
  log "enhance run took $(( $(date +%s) - t0 )) s"
else ENH=0; log "Resemble Enhance is not set up"; fi
if [ "$ENH" = 0 ]; then
  log "FALLBACK: release narration without enhance"
  "$NARRATE" "$S" --release --no-enhance --whisper || die "release narration failed"
fi
RUN="$(readlink -f "$N/release/latest")"
echo "$ENH" > "$RUN/.queue-ok"
result run="$RUN" enhanced="$ENH" whisper_check="$RUN/whisper-check.md" duration_min="$(python3 -c "import json;print(round(json.load(open('$RUN/timing.json'))['duration']/60,2))")"
