#!/usr/bin/env bash
# Local commit of shared code (orchestrator only). {"job":"commit","video":"000","paths":[...],"message":"..."}
. "$(dirname "$0")/common.sh"
python3 - <<'PY' > /tmp/commit-args.$$
import json, os; d = json.load(open(os.environ['JOB_FILE']))
print('\0'.join(d.get('paths', [])), end='')
PY
MSG="$(python3 -c "import json,os;print(json.load(open(os.environ['JOB_FILE'])).get('message','Update'))")"
xargs -0 -a /tmp/commit-args.$$ git add -- || die "git add failed"
rm -f /tmp/commit-args.$$
git -c user.useConfigOnly=false commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012JBoepYxusAsPTfoq4V8k3" || { log "nothing to commit"; exit 0; }
result commit="$(git rev-parse --short HEAD)"
