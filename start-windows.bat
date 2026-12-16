@echo off
REM Double-click this file on Windows to start the bot.
cd /d "%~dp0"
if not exist .venv (
  echo First run: installing ^(takes a minute^)...
  py -m venv .venv || (echo Python not found. See README. & pause & exit /b)
  .venv\Scripts\pip install -q -r requirements.txt
)
.venv\Scripts\python bot.py
pause
