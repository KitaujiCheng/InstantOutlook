#!/usr/bin/env python3
"""启动 InstantOutlook：后端 + 自动打开浏览器。"""

import subprocess
import sys
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / "backend"
VENV_PYTHON = BACKEND / ".venv" / "bin" / "python"
PORT = 8765
URL = f"http://localhost:{PORT}"


def main():
    python = str(VENV_PYTHON) if VENV_PYTHON.exists() else sys.executable
    cmd = [python, "-m", "uvicorn", "server:app",
           "--host", "127.0.0.1", "--port", str(PORT), "--reload"]

    print(f"Starting InstantOutlook on {URL}")
    proc = subprocess.Popen(cmd, cwd=str(BACKEND))

    # 等待服务就绪后打开浏览器
    time.sleep(2)
    webbrowser.open(URL)

    try:
        proc.wait()
    except KeyboardInterrupt:
        print("\nShutting down...")
        proc.terminate()
        proc.wait(timeout=5)


if __name__ == "__main__":
    main()
