@echo off
cd /d "%~dp0"
echo Starting Report Document Skill (ReDocS) Engine in Android / Mobile Wi-Fi LAN Mode...
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -X utf8 engine\run_engine.py --lan %*
  goto :eof
)
where python >nul 2>&1
if %errorlevel%==0 (
  python -X utf8 engine\run_engine.py --lan %*
  goto :eof
)
where py >nul 2>&1
if %errorlevel%==0 (
  py -3 -X utf8 engine\run_engine.py --lan %*
  goto :eof
)
echo [ReDocS] Python 3.10+ (3.10 - latest) tidak ditemukan di PATH.
echo Install dari https://www.python.org/downloads/ lalu centang "Add python.exe to PATH".
pause
