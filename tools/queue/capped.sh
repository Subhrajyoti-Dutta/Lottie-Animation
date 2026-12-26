#!/usr/bin/env bash
# Runs a heavy job so that it can never take the laptop down (user, 2026-12-26: it ran out of memory twice).
#   capped.sh 5G command args...
# The job and everything it starts share a hard limit: past it only the job is ended, never the desktop, the apps or
# the virtual machine. It may not push other programs into swap, and it is first in line if memory runs out anyway.
max="$1"; shift
exec systemd-run --user --scope --quiet --collect -p MemoryMax="$max" -p MemorySwapMax=0 -p OOMPolicy=continue \
  bash -c 'echo 900 > /proc/self/oom_score_adj; exec "$@"' capped "$@"
