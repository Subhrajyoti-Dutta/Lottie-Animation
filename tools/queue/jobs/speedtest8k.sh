#!/usr/bin/env bash
# 8K60 speed and size test: 240 frames of chapter 1 at --scale=4 (muted). Writes .queue/8k-speedtest.json.
. "$(dirname "$0")/common.sh"
select_video "$VID"
C="$(comps "^V$VID-60-ch01$")"; [ -n "$C" ] || die "no chapter 1 composition"
T="$TMPDIR/8k-speedtest"; mkdir -p "$T"   # scratch: deleted after measuring, only the numbers are kept
t0=$(date +%s)
npx remotion render src/index.ts "$C" "$T/test.mp4" --scale=4 --frames=0-239 --muted --jpeg-quality=92 --crf=18 \
  --concurrency="${CONC8K:-3}" --log=error || die "8K test render failed"
s=$(( $(date +%s) - t0 )); b=$(stat -c %s "$T/test.mp4")
python3 - "$s" "$b" <<'PY'
import json, sys
s, b = int(sys.argv[1]), int(sys.argv[2])
d = {'frames': 240, 'seconds': s, 'fps': round(240 / s, 3), 'bytes_per_frame': b // 240}
json.dump(d, open('.queue/8k-speedtest.json', 'w'), indent=1); print(d)
PY
rm -rf "$T"
result seconds="$s" bytes="$b"
