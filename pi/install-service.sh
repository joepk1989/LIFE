#!/bin/sh
# Start bridge.py by itself every time the Pi starts, and again if it stops.
#
#   ./install-service.sh                                  install and start
#   ./install-service.sh --host life-frame.local --public same, with bridge.py options
#   ./install-service.sh --print [options]                only show the service file
#   ./install-service.sh --remove                         stop it and take it out again
#
# Run it as your normal user, not with sudo; it asks for your password itself.
set -eu

UNIT=/etc/systemd/system/life-bridge.service
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if [ "${1:-}" = "--remove" ]; then
    sudo systemctl disable --now life-bridge.service || true
    sudo rm -f "$UNIT"
    sudo systemctl daemon-reload
    echo "Removed. The bridge no longer starts by itself."
    exit 0
fi

PRINT=no
if [ "${1:-}" = "--print" ]; then PRINT=yes; shift; fi
if [ "$PRINT" = no ] && [ "$(id -u)" = 0 ]; then
    echo "Run this as your normal user, without sudo: the bridge should not run as root." >&2
    exit 1
fi

# Every word goes into the service file on one line, so allow only plain ones.
for word in "$HERE" "$@"; do
    case $word in
        *[!A-Za-z0-9._:/@+-]*|"") echo "Cannot use this in a service file: '$word'" >&2; exit 1 ;;
    esac
done
PYTHON=$(command -v python3) || { echo "python3 was not found" >&2; exit 1; }
"$PYTHON" "$HERE/bridge.py" "$@" --check || exit 1

unit() {
    cat <<END
[Unit]
Description=L.I.F.E. controller and live link to the frame
Wants=network-online.target
After=network-online.target

[Service]
User=$(id -un)
WorkingDirectory=$HERE
ExecStart=$PYTHON $HERE/bridge.py $*
Environment=PYTHONUNBUFFERED=1
Restart=always
RestartSec=5
NoNewPrivileges=yes

[Install]
WantedBy=multi-user.target
END
}

if [ "$PRINT" = yes ]; then unit "$@"; exit 0; fi

unit "$@" | sudo tee "$UNIT" >/dev/null
sudo systemctl daemon-reload
sudo systemctl enable life-bridge.service
sudo systemctl restart life-bridge.service
echo "Installed. Status:  systemctl status life-bridge"
echo "Log:                journalctl -u life-bridge -f"
