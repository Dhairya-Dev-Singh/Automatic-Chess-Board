#!/bin/sh
# Run as the board owner on Raspberry Pi OS, after commissioning.
set -eu
cd "$(dirname "$0")"
root=$PWD
port=${1:?Pass a stable /dev/serial/by-id/ path}
user=$(id -un)
[ "$(id -u)" -ne 0 ] && [ -x .venv/bin/python ] && [ -x /usr/games/stockfish ] && [ -c "$port" ] || {
    echo 'Check user, venv, Stockfish and serial device.' >&2
    exit 1
}
case "$root$port$user" in *[!a-zA-Z0-9_./:+-]*) echo 'Use paths without spaces or shell metacharacters.'; exit 1;; esac
case "$port" in /dev/serial/by-id/*) ;; *) echo 'Use /dev/serial/by-id/...'; exit 1;; esac
sudo tee /etc/systemd/system/gambit.service >/dev/null <<UNIT
[Unit]
Description=Gambit chess controller
After=local-fs.target

[Service]
Type=simple
User=$user
SupplementaryGroups=dialout
WorkingDirectory=$root
RuntimeDirectory=gambit
RuntimeDirectoryMode=0700
ExecStartPre=/usr/bin/test -c $port
ExecStartPre=/usr/bin/mkfifo -m 600 /run/gambit/input
ExecStart=$root/.venv/bin/python -u main.py --engine /usr/games/stockfish --port $port --fifo /run/gambit/input
ExecStopPost=/usr/bin/rm -f /run/gambit/input
Restart=on-failure
RestartSec=15
KillSignal=SIGINT
NoNewPrivileges=yes

[Install]
WantedBy=multi-user.target
UNIT
sudo systemctl daemon-reload
sudo systemctl enable gambit.service
