#!/bin/bash

# InstantOutlook launcher for macOS and Linux
# Usage: bash start-instantoutlook.sh

cd "$(dirname "$0")"

# Check if venv exists
if [ ! -d "backend/.venv" ]; then
    echo "[ERROR] Virtual environment not found!"
    echo ""
    echo "Please run install-unix.sh first:"
    echo "  bash install-unix.sh"
    echo ""
    exit 1
fi

# Activate venv and run the app
echo "[*] Starting InstantOutlook..."
echo ""

source backend/.venv/bin/activate
cd backend
python -m uvicorn server:app --host 127.0.0.1 --port 8765

# If we get here, the server stopped
echo ""
echo "[*] Server stopped"
