#!/usr/bin/env bash
# Copy a narrate output version into the video: timing.json (text, in Git)
# and narration.wav (media, stays local in public/, ignored by Git).
# Usage: videos/001-black-hole-fall/use_narration.sh <narrate version folder>
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$here/../.." && pwd)"
src="${1:?narrate version folder, e.g. narration/script.narration/draft/latest}"
cp "$src/timing.json" "$here/narration/timing.json"
mkdir -p "$root/public/001"
cp "$src/narration.wav" "$root/public/001/narration.wav"
echo "Using narration from $src"
