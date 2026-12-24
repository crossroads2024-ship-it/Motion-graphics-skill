@echo off
cd /d "%~dp0"
py -3 jo_voice_finisher.py
if errorlevel 1 (
  echo.
  echo Could not start JO Voice Finisher. Check Python and FFmpeg installation.
  pause
)
