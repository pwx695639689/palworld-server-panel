#!/usr/bin/env bash
set -euo pipefail

ENV_FILE="${PANEL_ENV_FILE:-/etc/palworld-panel.env}"
if [ ! -r "$ENV_FILE" ]; then
  echo "Cannot read $ENV_FILE. Run with sudo." >&2
  exit 1
fi

source "$ENV_FILE"
AUTH="$PANEL_USER:$PANEL_PASSWORD"
BASE_URL="http://127.0.0.1:$PANEL_PORT"

systemctl is-active palworld-panel
systemctl is-enabled palworld-panel
systemctl is-active "$PALWORLD_SERVICE"
curl -fsS -u "$AUTH" "$BASE_URL/api/status"
echo
ss -ltn | grep "127.0.0.1:$PANEL_PORT"
ss -lun | grep ":$PALWORLD_GAME_PORT"
