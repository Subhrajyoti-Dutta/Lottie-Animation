#!/usr/bin/env bash
# Thumbnails (designed at 1280x720, saved at 3840x2160 = YouTube's recommended size, checked 2026-12-24) from videos/NNN-*/thumbs.json -> Animation Channel/<NNN Title>/thumbnails/vN/ (newest two kept)
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
L="python3 tools/outputs/layout.py"
select_video "$VID"
mapfile -t TH < <(comps "^V$VID-thumb[0-9]+$" | sort -V)
[ "${#TH[@]}" -gt 0 ] || die "no thumbnails defined (thumbs.json)"
D="$($L dir "$VID")/thumbnails"; mkdir -p "$D"; O="$D/v$($L next "$D")"; mkdir -p "$O.part"
for c in "${TH[@]}"; do npx remotion still src/index.ts "$c" "$O.part/${c##*-}.png" --scale=3 --log=error || die "still $c failed"; done
mv "$O.part" "$O"
$L prune "$VID"; $L progress "$VID"
result folder="$O"
