import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
VENV_PYTHON = BASE_DIR / "venv" / "Scripts" / "python.exe"
APP_ENTRY = BASE_DIR / "app" / "gui.py"

def main():
    subprocess.Popen(
        [str(VENV_PYTHON), str(APP_ENTRY)],
        cwd=str(BASE_DIR),
        shell=False
    )

if __name__ == "__main__":
    main()
