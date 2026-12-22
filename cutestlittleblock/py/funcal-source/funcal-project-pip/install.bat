@echo off
chcp 65001 >nul
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
    echo [X] Python is not installed. Please install Python 3.8+:
    echo     https://www.python.org/downloads/
    echo     Please make sure to check the box "Add Python to PATH" during installation.
    pause
    exit /b 1
)
echo [1/2] Finding Python:
python --version
echo [2/2] Installing fancal:
python -m pip install .
if errorlevel 1 (
    echo [X] Failed to install funcal. Please check the error messages and send them to the developer.
)else (
    echo [✓] funcal installed successfully.
)
pause