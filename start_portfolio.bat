@echo off
cd /d "%~dp0"
start "" http://localhost:8000
python -m http.server 8000 --bind 127.0.0.1 --directory docs
if errorlevel 1 echo Could not start. Install Python from python.org, or check port 8000.
pause
