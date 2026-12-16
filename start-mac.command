#!/bin/bash
# Double-click this file on a Mac to start the bot.
cd "$(dirname "$0")"
if [ ! -d .venv ]; then
  echo "First run: installing (takes a minute)..."
  python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt || { echo "Install failed. Is Python installed? See README."; read; exit 1; }
fi
.venv/bin/python bot.py
read -p "Press Enter to close"
