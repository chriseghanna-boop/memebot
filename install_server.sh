#!/bin/bash
# One-time setup on a fresh Ubuntu server (DigitalOcean etc.). Run from inside the bot folder:
#   bash install_server.sh
# It installs Python, asks for your Helius link and Bot wallet key (typed or pasted HERE, on the server,
# never in any chat), checks the wallet, and starts the bot as a service that restarts by itself.
set -e
cd "$(dirname "$0")"
DIR="$(pwd)"

echo "== 1/5 Installing Python (a minute or two) =="
export DEBIAN_FRONTEND=noninteractive
dpkg --configure -a >/dev/null 2>&1 || true   # finish any install cut off by a disconnect
apt-get -o DPkg::Lock::Timeout=600 update -qq
apt-get -o DPkg::Lock::Timeout=600 install -y -qq python3-venv python3-pip git >/dev/null
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
echo "done"

echo "== 2/5 Your secrets (stored only in $DIR/.env on this server) =="
# Each answer is saved straight away, so if the phone disconnects you can run this again
# and it carries on from the question you were on.
touch .env; chmod 600 .env
if grep -q '^RPC_URL=http' .env; then
  echo "Helius link already saved"
else
  read -r -p "Paste your Helius RPC URL and press Enter: " RPC
  RPC="$(echo "$RPC" | tr -d '[:space:]')"
  case "$RPC" in http*) ;; *) echo "That doesn't start with https - run 'bash install_server.sh' again"; exit 1;; esac
  sed -i '/^RPC_URL=/d' .env; echo "RPC_URL=$RPC" >> .env; unset RPC
  echo "Helius link saved"
fi
if grep -q '^PRIVATE_KEY=[1-9A-HJ-NP-Za-km-z]\{40,\}' .env; then
  echo "Wallet key already saved"
else
  echo "Paste your BOT wallet private key and press Enter (it won't show),"
  read -r -s -p "or type NEW and press Enter to make a brand-new wallet here: " KEY; echo
  KEY="$(echo "$KEY" | tr -d '[:space:]')"
  if [ "$KEY" = "NEW" ] || [ "$KEY" = "new" ]; then
    KEY="$(.venv/bin/python -c 'from solders.keypair import Keypair; print(Keypair())')"
    NEWWALLET=1
  fi
  if [ ${#KEY} -lt 40 ]; then echo "That key looks too short - run 'bash install_server.sh' again"; unset KEY; exit 1; fi
  sed -i '/^PRIVATE_KEY=/d' .env; echo "PRIVATE_KEY=$KEY" >> .env; unset KEY
  echo "Wallet key saved"
fi
if [ -n "$NEWWALLET" ] || [ "$1" = "address" ]; then
  ADDR="$(.venv/bin/python -c 'import re;from solders.keypair import Keypair;k=re.search(r"^PRIVATE_KEY=(.*)$",open(".env").read(),re.M).group(1);print(Keypair.from_base58_string(k).pubkey())')"
  echo
  echo "=================================================================="
  echo " Your bot wallet address (send SOL here from Phantom):"
  echo
  echo "   $ADDR"
  echo
  echo " To see this address again later:  bash install_server.sh address"
  echo "=================================================================="
  echo
  if [ -n "$NEWWALLET" ]; then
    read -r -p "Send the SOL from Phantom now, then press Enter to continue... " _
  fi
  [ "$1" = "address" ] && exit 0
fi
grep -q '^JUPITER_API_KEY=' .env || echo "JUPITER_API_KEY=" >> .env

echo "== 3/5 Server trading hours: 9pm to 6pm UK time (skips 6pm-9pm) =="
sed -i 's/^TRADING_HOURS_UTC = .*/TRADING_HOURS_UTC = [21, 18]   # server: 9pm-6pm UK winter time, skips 6pm-9pm/' settings.py

echo "== 4/5 Checking the wallet (no trading) =="
.venv/bin/python bot.py --check

echo
echo "== 5/5 Paper or real money? =="
echo "Type LIVE to trade real money from the Bot wallet, or just press Enter to run in paper mode first."
read -r -p "> " ANSWER
CONFIRM=""
if [ "$ANSWER" = "LIVE" ]; then
  sed -i 's/^MODE = .*/MODE = "live"/' settings.py
  CONFIRM="Environment=MEMEBOT_CONFIRM=LIVE"
  echo "REAL MONEY mode."
else
  sed -i 's/^MODE = .*/MODE = "paper"/' settings.py
  echo "Paper mode (fake money). Run this script again later and type LIVE to switch."
fi

cat > /etc/systemd/system/memebot.service <<EOF
[Unit]
Description=Meme coin bot
After=network-online.target
Wants=network-online.target

[Service]
WorkingDirectory=$DIR
ExecStart=$DIR/.venv/bin/python -u bot.py
$CONFIRM
Restart=always
RestartSec=15

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable memebot >/dev/null 2>&1
systemctl restart memebot
sleep 5
echo
systemctl --no-pager --lines=5 status memebot || true
echo
echo "The bot is running and restarts by itself (even after a server reboot)."
echo "  See what it's doing:   tail -f $DIR/data/bot.log     (Ctrl+C to stop watching)"
echo "  Stop the bot:          systemctl stop memebot"
echo "  Start it again:        systemctl start memebot"
