@echo off
echo Starting Kivy Application in Python 3.13 environment...
".venv_stable\Scripts\python.exe" main.py
if %errorlevel% neq 0 (
    echo.
    echo Application exited with error code %errorlevel%
    pause
)
