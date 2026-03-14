#!/bin/bash

# InstantOutlook setup script for macOS and Linux
# Run: bash install-unix.sh

set -e  # Exit on error

cd "$(dirname "$0")"

echo ""
echo "============================================"
echo "  InstantOutlook Setup (macOS/Linux)"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3.11 &> /dev/null; then
    echo "[ERROR] Python 3.11 is not installed"
    echo ""
    echo "Installation methods:"
    echo ""
    echo "macOS (using Homebrew):"
    echo "  brew install python@3.11"
    echo ""
    echo "Ubuntu/Debian:"
    echo "  sudo apt-get update"
    echo "  sudo apt-get install python3.11 python3.11-venv python3.11-dev"
    echo ""
    echo "For other systems, visit: https://www.python.org/downloads/"
    echo ""
    exit 1
fi

PYTHON=$(command -v python3.11)
echo "[✓] Python found at:"
echo "    $PYTHON"
echo ""

# Check and install system dependencies for Cartopy
echo "[*] Checking system dependencies for Cartopy..."
echo ""

OS_TYPE="unknown"
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS_TYPE="linux"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    OS_TYPE="macos"
fi

if [ "$OS_TYPE" = "linux" ]; then
    echo "[*] Detected: Linux"
    echo "[*] Installing system dependencies (requires sudo)..."
    echo ""
    
    # Check if user can run sudo without password, otherwise ask
    if ! sudo -n true 2>/dev/null; then
        echo "This script needs to install system packages. Enter your password if prompted:"
    fi
    
    sudo apt-get update
    sudo apt-get install -y libgeos-dev libproj-dev libgdal-dev gfortran libopenblas-dev liblapack-dev
    
elif [ "$OS_TYPE" = "macos" ]; then
    echo "[*] Detected: macOS"
    echo "[*] Checking for Homebrew..."
    
    if ! command -v brew &> /dev/null; then
        echo "[ERROR] Homebrew not found. Install from: https://brew.sh"
        exit 1
    fi
    
    echo "[*] Installing system dependencies via Homebrew (may take a few minutes)..."
    brew install proj geos gdal
    
else
    echo "[!] Warning: Could not auto-detect OS"
    echo "    Please ensure you have installed:"
    echo "    - libgeos-dev, libproj-dev, libgdal-dev (Linux)"
    echo "    - proj, geos, gdal (macOS via Homebrew)"
fi

echo ""
echo "[*] Creating virtual environment..."
cd backend

if [ ! -d ".venv" ]; then
    $PYTHON -m venv .venv
fi

echo "[*] Activating virtual environment..."
source .venv/bin/activate

echo "[*] Upgrading pip..."
python -m pip install --upgrade pip setuptools wheel

echo "[*] Installing dependencies (this may take 5-10 minutes)..."
pip install -e .

if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Failed to install dependencies"
    echo ""
    echo "Troubleshooting:"
    echo "1. For Cartopy issues, try installing via conda:"
    echo "   conda create -n instantoutlook python=3.11"
    echo "   conda activate instantoutlook"
    echo "   conda install cartopy"
    echo ""
    exit 1
fi

cd ..

echo ""
echo "============================================"
echo "  Setup Complete!"
echo "============================================"
echo ""
echo "To start InstantOutlook, run:"
echo "  source backend/.venv/bin/activate"
echo "  python run.py"
echo ""
echo "Or use the convenience script:"
echo "  bash start-instantoutlook.sh"
echo ""
