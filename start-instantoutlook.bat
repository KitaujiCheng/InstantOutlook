@echo off
REM InstantOutlook launcher for Windows
REM Double-click this file or run from command line to start the application

chcp 65001 >nul
setlocal enabledelayedexpansion

cd /d "%~dp0"

REM Check if venv exists
if not exist "backend\.venv\Scripts\python.exe" (
    echo [ERROR] Virtual environment not found!
    echo.
    echo Please run install-windows.bat first
    echo.
    pause
    exit /b 1
)

REM Activate venv and run the app
echo [*] Starting InstantOutlook...
echo.

cd backend
.venv\Scripts\python.exe -m uvicorn server:app --host 127.0.0.1 --port 8765

REM If we get here, the server stopped
echo.
echo [*] Server stopped
pause
