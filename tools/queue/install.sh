#!/usr/bin/env bash
# Installs and starts the laptop job queue as a systemd user service that
#  - restarts itself if it ever stops (Restart=always),
#  - keeps the laptop from sleeping while it runs (systemd-inhibit),
#  - survives the Claude session that started it ending or pausing.
# Run once from the repo root: bash tools/queue/install.sh
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
mkdir -p "$REPO/.queue"/{inbox,running,done,logs,results}
# Remember this shell's PATH (node/npx from nvm etc.) for the service
{
  echo "export PATH='$PATH'"
  [ -x "$HOME/.venvs/narrate/bin/narrate" ] && echo "export NARRATE_BIN='$HOME/.venvs/narrate/bin/narrate'"
  [ -n "${NARRATE_ENHANCE_VENV:-}" ] && echo "export NARRATE_ENHANCE_VENV='$NARRATE_ENHANCE_VENV'"
  [ -n "${NARRATE_ENHANCE_MODEL:-}" ] && echo "export NARRATE_ENHANCE_MODEL='$NARRATE_ENHANCE_MODEL'"
  if [ -d "$HOME/.venvs/resemble-enhance" ] && [ -z "${NARRATE_ENHANCE_VENV:-}" ]; then
    echo "export NARRATE_ENHANCE_VENV='$HOME/.venvs/resemble-enhance'"
    m="$(find "$HOME/.cache/narrate" -maxdepth 4 -type d -name enhancer_stage2 2>/dev/null | head -1)"
    [ -n "$m" ] && echo "export NARRATE_ENHANCE_MODEL='$m'"
  fi
} > "$REPO/.queue/env.sh"
UNIT="$HOME/.config/systemd/user/btq-queue.service"
mkdir -p "$(dirname "$UNIT")"
cat > "$UNIT" <<UNITEOF
[Unit]
Description=Behind the Questions render queue (one job at a time)
After=network-online.target

[Service]
Type=simple
WorkingDirectory=$REPO
EnvironmentFile=-$REPO/.queue/systemd.env
ExecStart=/usr/bin/systemd-inhibit --what=sleep:idle --who=btq-queue --why="Rendering videos" --mode=block /usr/bin/python3 -u $REPO/tools/queue/runner.py
Restart=always
RestartSec=20
StandardOutput=append:$REPO/.queue/runner.log
StandardError=append:$REPO/.queue/runner.log
KillMode=control-group
TimeoutStopSec=60

[Install]
WantedBy=default.target
UNITEOF
systemctl --user daemon-reload
systemctl --user enable --now btq-queue.service
loginctl enable-linger "$USER" 2>/dev/null || echo "note: could not enable linger (service still runs while you are logged in)"
sleep 3
systemctl --user --no-pager status btq-queue.service | head -12
systemd-inhibit --list --no-pager 2>/dev/null | grep -i btq || echo "WARNING: sleep inhibitor not listed"
