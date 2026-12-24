# Shared helpers for queue job scripts (sourced). Every script gets the video number as $1.
set -uo pipefail
REPO="${REPO:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)}"
cd "$REPO"
[ -f .queue/env.sh ] && . .queue/env.sh          # PATH, node, narrate venv, enhance paths (written by install.sh)
# Temp files on disk, not in /tmp: on the laptop /tmp is a 7.7 GB RAM tmpfs with a per-user quota, and a long
# render's temp files overflow it ("Disk quota exceeded" at the audio merge, seen in 001's 1080p60 render).
export TMPDIR="$REPO/.tmp/queue-tmp"; mkdir -p "$TMPDIR"
VID="${1:-}"
NARRATE="${NARRATE_BIN:-$HOME/.venvs/narrate/bin/narrate}"
CONC="${RENDER_CONCURRENCY:-8}"
log() { printf '\n[%s] %s\n' "$(date +%H:%M:%S)" "$*"; }
die() { log "ERROR: $*"; exit 1; }
vdir() { ls -d "$REPO"/videos/"$1"-* 2>/dev/null | head -1; }
VDIR=""; [ -n "$VID" ] && VDIR="$(vdir "$VID")"
# result file read by the runner (merged into .queue/done/<job>.json)
result() { python3 - "$JOB_RESULT" "$@" <<'PY'
import json, sys, os
path = sys.argv[1]; d = {}
if os.path.exists(path):
    try: d = json.load(open(path))
    except Exception: d = {}
for kv in sys.argv[2:]:
    k, _, v = kv.partition('=')
    d[k] = v
json.dump(d, open(path, 'w'), indent=1)
PY
}
# next free version folder: out/NNN/<prefix>-vK
# Versions are always plain v1, v2, v3 ... (user rule, 2026-12-24): next_version out/NNN -> out/NNN/vK
next_version() { local base="$1" k=1; while [ -e "$base/v$k" ]; do k=$((k+1)); done; echo "$base/v$k"; }
# composition ids of the active video matching a regex
comps() { npx remotion compositions src/index.ts --quiet 2>/dev/null | tail -1 | tr ' ' '\n' | grep -E "$1" || true; }
select_video() { bash tools/video/select.sh "$1" || die "select.sh $1 failed"; }
# Wait (never fail) while the disk is nearly full, so a full disk pauses the queue instead of breaking a render.
# Free space to wait for: MIN_FREE_GB (default 6). Logs once per 30 min while waiting.
free_gb() { df -BG --output=avail "$REPO" | tail -1 | tr -dc 0-9; }
wait_disk() { local need="${1:-${MIN_FREE_GB:-6}}" n=0
  while [ "$(free_gb)" -lt "$need" ]; do
    [ $((n % 6)) = 0 ] && log "WAITING: only $(free_gb) GB free, need $need GB. Free some space and this job continues by itself."
    n=$((n+1)); sleep 300; done; }
