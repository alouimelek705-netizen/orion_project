@echo off
cd /d "%~dp0"

tasklist /FI "IMAGENAME eq ollama.exe" 2>NUL | find /I "ollama.exe" >NUL
if errorlevel 1 (
    echo Starting Ollama...
    start /MIN "" ollama serve
    timeout /t 3 /nobreak >NUL
)

"%~dp0venv\Scripts\python.exe" "%~dp0main.py"
pause