#!/usr/bin/env bash
# Thumbnails (1280x720 PNG) from videos/NNN-*/thumbs.json, never overwriting: out/NNN/thumbs/vK/
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
select_video "$VID"
O="$(next_version "out/$VID/thumbs")"; mkdir -p "$O"
mapfile -t TH < <(comps "^V$VID-thumb[0-9]+$" | sort -V)
[ "${#TH[@]}" -gt 0 ] || die "no thumbnails defined (thumbs.json)"
for c in "${TH[@]}"; do npx remotion still src/index.ts "$c" "$O/${c##*-}.png" --log=error || die "still $c failed"; done
result folder="$O"
