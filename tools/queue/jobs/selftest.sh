#!/usr/bin/env bash
. "$(dirname "$0")/common.sh"
log "Self test"
echo "repo: $REPO"; uname -a; nproc; free -g; df -h "$REPO" | tail -1
command -v node && node --version; command -v npx; command -v ffmpeg && ffmpeg -version | head -1
command -v taskset systemd-inhibit
[ -x "$NARRATE" ] && "$NARRATE" --version || echo "narrate missing at $NARRATE"
"$NARRATE" --check-enhance || echo "enhance not ready"
git -C "$REPO" log --oneline -3
result node="$(node --version 2>/dev/null)" narrate="$([ -x "$NARRATE" ] && echo ok || echo missing)"
