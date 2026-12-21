#!/usr/bin/env bash
# Choose which video the Remotion bundle contains: tools/video/select.sh 002
set -euo pipefail
cd "$(dirname "$0")/../.."
d="$(ls -d videos/"$1"-* 2>/dev/null | head -1)"
[ -n "$d" ] && [ -f "$d/index.ts" ] || { echo "no videos/$1-*/index.ts" >&2; exit 1; }
printf "// Written by tools/video/select.sh (not in Git).\nexport { video } from '../%s/index';\n" "$d" > src/active.generated.ts
echo "active video: $d"
