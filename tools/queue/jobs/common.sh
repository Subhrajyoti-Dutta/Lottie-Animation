# Shared helpers for queue job scripts (sourced). Every script gets the video number as $1.
set -uo pipefail
REPO="${REPO:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)}"
cd "$REPO"
[ -f .queue/env.sh ] && . .queue/env.sh          # PATH, node, narrate venv, enhance paths (written by install.sh)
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
next_version() { local base="$1" prefix="$2" k=1; while [ -e "$base/$prefix-v$k" ]; do k=$((k+1)); done; echo "$base/$prefix-v$k"; }
# composition ids of the active video matching a regex
comps() { npx remotion compositions src/index.ts --quiet 2>/dev/null | tail -1 | tr ' ' '\n' | grep -E "$1" || true; }
select_video() { bash tools/video/select.sh "$1" || die "select.sh $1 failed"; }
