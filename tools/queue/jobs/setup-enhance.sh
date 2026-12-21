#!/usr/bin/env bash
# One-time Resemble Enhance setup (venv + model), then record the paths in .queue/env.sh.
. "$(dirname "$0")/common.sh"
V="$HOME/.venvs/resemble-enhance"; M="$HOME/.cache/narrate/resemble-enhance"
export NARRATE_ENHANCE_VENV="$V" NARRATE_ENHANCE_MODEL="$(ls -d "$M"/enhancer_stage2 2>/dev/null || echo "$M/enhancer_stage2")"
if ! "$NARRATE" --check-enhance; then
  log "Setting up Resemble Enhance"
  bash tools/narrate/scripts/setup_enhance.sh "$V" "$M" || die "setup failed"
  export NARRATE_ENHANCE_MODEL="$(ls -d "$M"/enhancer_stage2 2>/dev/null || find "$M" -maxdepth 3 -type d -name enhancer_stage2 | head -1)"
fi
"$NARRATE" --check-enhance || die "enhance still not ready"
grep -q NARRATE_ENHANCE_VENV .queue/env.sh 2>/dev/null || {
  echo "export NARRATE_ENHANCE_VENV='$NARRATE_ENHANCE_VENV'" >> .queue/env.sh
  echo "export NARRATE_ENHANCE_MODEL='$NARRATE_ENHANCE_MODEL'" >> .queue/env.sh; }
result venv="$NARRATE_ENHANCE_VENV" model="$NARRATE_ENHANCE_MODEL"
