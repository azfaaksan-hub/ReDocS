@echo off
cd /d "%~dp0"
python -X utf8 engine\run_engine.py %*
