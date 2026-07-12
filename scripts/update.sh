#!/usr/bin/env bash
set -euo pipefail

if [ "${EUID}" -ne 0 ]; then
  echo "Please run with sudo: sudo bash scripts/update.sh" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="${PANEL_ENV_FILE:-/etc/palworld-panel.env}"

if [ ! -f "$ENV_FILE" ]; then
  echo "Existing installation not found. Run scripts/install.sh instead." >&2
  exit 1
fi
source "$ENV_FILE"
INSTALL_DIR="${PANEL_INSTALL_DIR:-/opt/palworld-panel}"
if [ ! -d "$INSTALL_DIR" ]; then
  echo "Installed panel directory not found: $INSTALL_DIR" >&2
  exit 1
fi

install -m 0755 "$ROOT_DIR/app.py" "$INSTALL_DIR/app.py"
install -m 0644 "$ROOT_DIR/static/index.html" "$INSTALL_DIR/static/index.html"
install -m 0644 "$ROOT_DIR/static/app.css" "$INSTALL_DIR/static/app.css"
install -m 0644 "$ROOT_DIR/static/app.js" "$INSTALL_DIR/static/app.js"
systemctl restart palworld-panel
systemctl is-active --quiet palworld-panel
echo "Palworld Server Panel updated. The game server was not restarted."
