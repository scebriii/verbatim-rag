@echo off
cd /d "%~dp0"

echo Iniciando DocIA...
start "" http://localhost:8000
uvicorn scripts.main:app --reload --host 0.0.0.0 --port 8000
