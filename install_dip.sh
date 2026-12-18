#!/bin/bash
# Switch the server from the old meme-coin sniper to the DIP BOT (established coins only).
#   bash install_dip.sh          paper mode (fake money, real prices) - the default
#   bash install_dip.sh LIVE     real money from the Bot wallet
# Needs install_server.sh to have been run once before (it set up Python and the .env with your wallet key).
set -e
cd "$(dirname "$0")"
DIR="$(pwd)"
[ -x .venv/bin/python ] || { echo "Run 'bash install_server.sh' first"; exit 1; }
.venv/bin/pip install -q -r requirements.txt

echo "== Stopping the old meme-coin bot (it lost money in every honest test) =="
systemctl stop memebot 2>/dev/null || true
systemctl disable memebot 2>/dev/null || true

echo "== Testing the dip bot (no internet, no money) =="
.venv/bin/python test_dip.py | tail -1

CONFIRM=""
if [ "$1" = "LIVE" ]; then
  sed -i 's/^MODE = .*/MODE = "live"            # set by install_dip.sh LIVE/' dip_settings.py
  CONFIRM="Environment=MEMEBOT_CONFIRM=LIVE"
  .venv/bin/python dipbot.py --check
  echo "REAL MONEY mode."
else
  sed -i 's/^MODE = .*/MODE = "paper"           # set by install_dip.sh/' dip_settings.py
  echo "PAPER mode (fake money, real Jupiter prices)."
fi

cat > /etc/systemd/system/dipbot.service <<UNIT
[Unit]
Description=Dip bot (established Solana coins)
After=network-online.target
Wants=network-online.target

[Service]
WorkingDirectory=$DIR
ExecStart=$DIR/.venv/bin/python -u dipbot.py
Restart=always
RestartSec=30
$CONFIRM

[Install]
WantedBy=multi-user.target
UNIT
systemctl daemon-reload
systemctl enable dipbot >/dev/null 2>&1
systemctl restart dipbot
sleep 3
echo
echo "Dip bot is running. Useful commands:"
echo "  tail -f $DIR/dip.log                       watch it live (Ctrl+C to stop watching)"
echo "  cd $DIR && .venv/bin/python dipbot.py --report   results so far"
echo "  systemctl stop dipbot                       stop it"
