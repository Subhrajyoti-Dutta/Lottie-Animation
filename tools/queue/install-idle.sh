#!/usr/bin/env bash
# Installs the idle draft runner (tools/queue/idle.py) as a user service, so it goes on after a Claude session
# pauses and after a restart. It does not keep the laptop awake. Remove: bash tools/queue/install-idle.sh remove
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"; U=edge-idle-drafts.service; D="$HOME/.config/systemd/user"
if [ "${1:-}" = remove ]; then systemctl --user disable --now $U; rm -f "$D/$U"; systemctl --user daemon-reload; exit 0; fi
mkdir -p "$D" "$REPO/.queue/idle"
cat > "$D/$U" <<UNIT
[Unit]
Description=Edge of Why: 480p drafts while the laptop is idle

[Service]
WorkingDirectory=$REPO
Environment=PATH=$HOME/.local/node/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin
ExecStart=/usr/bin/python3 -u $REPO/tools/queue/idle.py run
Restart=always
RestartSec=20
StandardOutput=append:$REPO/.queue/idle/runner.log
StandardError=append:$REPO/.queue/idle/runner.log
TimeoutStopSec=30
Nice=10

[Install]
WantedBy=default.target
UNIT
systemctl --user daemon-reload
systemctl --user enable --now $U
