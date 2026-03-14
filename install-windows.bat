@echo off
REM InstantOutlook setup script for Windows
REM This script sets up the virtual environment and installs dependencies

chcp 65001 >nul
setlocal enabledelayedexpansion

cd /d "%~dp0"

echo.
echo ============================================
echo   InstantOutlook Setup (Windows)
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if !errorlevel! neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo.
    echo Please download Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [✓] Python found at:
for /f "delims=" %%i in ('python -c "import sys; print(sys.executable)"') do set "PYTHON_PATH=%%i"
echo     %PYTHON_PATH%
echo.

REM Check Python version
python -c "import sys; exit(0 if sys.version_info >= (3, 11) else 1)"
if !errorlevel! neq 0 (
    echo [ERROR] Python 3.11+ is required
    pause
    exit /b 1
)

REM Navigate to backend directory
cd backend

REM Create virtual environment
if not exist .venv (
    echo [*] Creating virtual environment...
    python -m venv .venv
    if !errorlevel! neq 0 (
        echo [ERROR] Failed to create virtual environment
        cd ..
        pause
        exit /b 1
    )
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Upgrade pip
echo [*] Upgrading pip...
python -m pip install --upgrade pip setuptools wheel

REM Install dependencies
echo [*] Installing dependencies (this may take 5-10 minutes for Cartopy)...
echo     Note: If Cartopy installation fails, see TROUBLESHOOTING.md
pip install -e .

if !errorlevel! neq 0 (
    echo.
    echo [ERROR] Failed to install dependencies
    echo.
    echo For Cartopy installation issues on Windows, try:
    echo   1. Install from conda instead: conda create -n instantoutlook python=3.11
    echo   2. Then: conda install cartopy
    echo.
    pause
    exit /b 1
)

REM Success message
cd ..
echo.
echo ============================================
echo   Setup Complete!
echo ============================================
echo.
echo To start InstantOutlook, run:
echo   python run.py
echo.
echo Or double-click: start-instantoutlook.bat
echo.
pause
