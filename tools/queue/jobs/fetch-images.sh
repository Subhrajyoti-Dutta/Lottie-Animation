#!/usr/bin/env bash
# Downloads every real picture in shared/images/images.json that is missing from public/img/.
. "$(dirname "$0")/common.sh"
python3 tools/images/fetch_images.py || die "image download failed"
result images="$(ls public/img 2>/dev/null | tr '\n' ' ')"
