#!/usr/bin/env bash
set -euo pipefail

if [ "${EUID}" -ne 0 ]; then
  echo "Please run with sudo: sudo bash scripts/install.sh" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="${PANEL_ENV_FILE:-/etc/palworld-panel.env}"
UNIT_FILE="/etc/systemd/system/palworld-panel.service"

existing_value() {
  local key="$1"
  if [ -f "$ENV_FILE" ]; then
    sed -n "s/^${key}=//p" "$ENV_FILE" | head -n 1
  fi
}

INSTALL_DIR="${PANEL_INSTALL_DIR:-$(existing_value PANEL_INSTALL_DIR)}"
INSTALL_DIR="${INSTALL_DIR:-/opt/palworld-panel}"
PALWORLD_CONFIG="${PALWORLD_CONFIG:-$(existing_value PALWORLD_CONFIG)}"
PALWORLD_CONFIG="${PALWORLD_CONFIG:-/opt/palworld/server/Pal/Saved/Config/LinuxServer/PalWorldSettings.ini}"
PALWORLD_SERVICE="${PALWORLD_SERVICE:-$(existing_value PALWORLD_SERVICE)}"
PALWORLD_SERVICE="${PALWORLD_SERVICE:-palworld}"
PALWORLD_SERVICE="${PALWORLD_SERVICE%.service}"
PALWORLD_GAME_PORT="${PALWORLD_GAME_PORT:-$(existing_value PALWORLD_GAME_PORT)}"
PALWORLD_GAME_PORT="${PALWORLD_GAME_PORT:-8211}"
BACKUP_DIR="${PALWORLD_BACKUP_DIR:-$(existing_value PALWORLD_BACKUP_DIR)}"
BACKUP_DIR="${BACKUP_DIR:-/opt/palworld/config-backups}"
PANEL_USER="${PANEL_USER:-$(existing_value PANEL_USER)}"
PANEL_USER="${PANEL_USER:-admin}"
PANEL_PORT="${PANEL_PORT:-$(existing_value PANEL_PORT)}"
PANEL_PORT="${PANEL_PORT:-8080}"

for value in "$INSTALL_DIR" "$ENV_FILE" "$PALWORLD_CONFIG" "$PALWORLD_SERVICE" "$BACKUP_DIR" "$PANEL_USER"; do
  if [[ "$value" =~ [[:space:]] ]]; then
    echo "Paths, service names, and usernames cannot contain whitespace: $value" >&2
    exit 1
  fi
done

if [ ! -f "$PALWORLD_CONFIG" ]; then
  echo "Palworld configuration not found: $PALWORLD_CONFIG" >&2
  echo "Set PALWORLD_CONFIG to the correct PalWorldSettings.ini path." >&2
  exit 1
fi

if ! systemctl cat "$PALWORLD_SERVICE" >/dev/null 2>&1; then
  echo "systemd service not found: $PALWORLD_SERVICE" >&2
  echo "Set PALWORLD_SERVICE to your dedicated-server service name." >&2
  exit 1
fi

missing_packages=()
command -v python3 >/dev/null 2>&1 || missing_packages+=(python3)
command -v curl >/dev/null 2>&1 || missing_packages+=(curl)
command -v openssl >/dev/null 2>&1 || missing_packages+=(openssl)
if [ "${#missing_packages[@]}" -gt 0 ]; then
  if ! command -v apt-get >/dev/null 2>&1; then
    echo "Missing commands: ${missing_packages[*]}" >&2
    exit 1
  fi
  apt-get update
  apt-get install -y "${missing_packages[@]}"
fi

existing_password="$(existing_value PANEL_PASSWORD)"
PANEL_PASSWORD="${PANEL_PASSWORD:-${existing_password:-$(openssl rand -hex 12)}}"

install -d -m 0755 "$INSTALL_DIR/static"
install -m 0755 "$ROOT_DIR/app.py" "$INSTALL_DIR/app.py"
install -m 0644 "$ROOT_DIR/static/index.html" "$INSTALL_DIR/static/index.html"
install -m 0644 "$ROOT_DIR/static/app.css" "$INSTALL_DIR/static/app.css"
install -m 0644 "$ROOT_DIR/static/app.js" "$INSTALL_DIR/static/app.js"
install -d -m 0750 "$BACKUP_DIR"

install -m 0600 /dev/null "$ENV_FILE"
cat > "$ENV_FILE" <<EOF
PANEL_USER=$PANEL_USER
PANEL_PASSWORD=$PANEL_PASSWORD
PANEL_HOST=127.0.0.1
PANEL_PORT=$PANEL_PORT
PANEL_INSTALL_DIR=$INSTALL_DIR
PALWORLD_CONFIG=$PALWORLD_CONFIG
PALWORLD_BACKUP_DIR=$BACKUP_DIR
PALWORLD_SERVICE=$PALWORLD_SERVICE
PALWORLD_GAME_PORT=$PALWORLD_GAME_PORT
EOF

config_dir="$(dirname "$PALWORLD_CONFIG")"
cat > "$UNIT_FILE" <<EOF
[Unit]
Description=Palworld Web Control Panel
Wants=network-online.target
After=network-online.target ${PALWORLD_SERVICE}.service

[Service]
Type=simple
User=root
Group=root
WorkingDirectory=$INSTALL_DIR
EnvironmentFile=$ENV_FILE
ExecStart=/usr/bin/python3 $INSTALL_DIR/app.py
Restart=on-failure
RestartSec=5
NoNewPrivileges=true
PrivateTmp=true
PrivateDevices=true
ProtectHome=true
ProtectSystem=strict
RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6
ReadWritePaths=$config_dir $BACKUP_DIR /run/systemd

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable --now palworld-panel

for _ in 1 2 3 4 5; do
  if curl -fsS -u "$PANEL_USER:$PANEL_PASSWORD" "http://127.0.0.1:$PANEL_PORT/api/status" >/dev/null 2>&1; then
    break
  fi
  sleep 1
done

if ! curl -fsS -u "$PANEL_USER:$PANEL_PASSWORD" "http://127.0.0.1:$PANEL_PORT/api/status" >/dev/null; then
  systemctl --no-pager --full status palworld-panel || true
  exit 1
fi

echo
echo "Palworld Server Panel installed."
echo "Panel user: $PANEL_USER"
echo "Panel password: $PANEL_PASSWORD"
echo "Panel endpoint: http://127.0.0.1:$PANEL_PORT"
echo
echo "From your computer, create an SSH tunnel:"
echo "ssh -N -L 18080:127.0.0.1:$PANEL_PORT -o ServerAliveInterval=30 -o ServerAliveCountMax=3 USER@SERVER_IP"
echo "Then open: http://127.0.0.1:18080"
