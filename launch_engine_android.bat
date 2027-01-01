@echo off
cd /d "%~dp0"
echo Starting Report Document Skill (ReDocS) Engine in Android / Mobile Wi-Fi LAN Mode...
python -X utf8 engine\run_engine.py --lan %*
