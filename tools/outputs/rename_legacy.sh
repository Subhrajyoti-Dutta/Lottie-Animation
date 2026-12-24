#!/usr/bin/env bash
# One-off: rename old out/NNN/final-vK folders to the next plain vK (user rule 2026-12-24: only v1, v2, v3 ...).
# Renames only (nothing is deleted). Prints each move. Oldest final first, so the order is kept.
cd "$(dirname "$0")/../.." || exit 1
for d in $(ls -d out/[0-9][0-9][0-9]/final-v* 2>/dev/null | sort -V); do
  base="$(dirname "$d")"; k=1; while [ -e "$base/v$k" ]; do k=$((k+1)); done
  mv -n "$d" "$base/v$k" && echo "$d -> $base/v$k"
done
