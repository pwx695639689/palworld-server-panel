#!/usr/bin/env bash
set -euo pipefail

if [ "${EUID}" -ne 0 ]; then
  echo "Please run with sudo: sudo bash scripts/uninstall.sh" >&2
  exit 1
fi

ENV_FILE="${PANEL_ENV_FILE:-/etc/palworld-panel.env}"
INSTALL_DIR="/opt/palworld-panel"
if [ -f "$ENV_FILE" ]; then
  source "$ENV_FILE"
  INSTALL_DIR="${PANEL_INSTALL_DIR:-$INSTALL_DIR}"
fi

systemctl disable --now palworld-panel 2>/dev/null || true
rm -f /etc/systemd/system/palworld-panel.service
systemctl daemon-reload
rm -rf "$INSTALL_DIR"
rm -f "$ENV_FILE"

echo "Palworld Server Panel removed."
echo "Game configuration and panel-created backups were preserved."
