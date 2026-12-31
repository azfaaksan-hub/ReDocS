"""Launcher for ReDocS Engine App — starts local FastAPI server and opens Desktop App Window (--app)."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

import uvicorn

# Support both `python engine/run_engine.py` and frozen PyInstaller `ReDocS-Engine.exe`
if getattr(sys, "frozen", False):
    BUNDLE_ROOT = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent)).resolve()
else:
    BUNDLE_ROOT = Path(__file__).resolve().parents[1]

if str(BUNDLE_ROOT) not in sys.path:
    sys.path.insert(0, str(BUNDLE_ROOT))

from engine.app import create_app


def _find_chromium_binary() -> str | None:
    candidates = [
        shutil.which("msedge"),
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    return next((c for c in candidates if c and Path(c).exists()), None)


def launch_app_window(url: str) -> None:
    """Wait briefly for local server readiness, then open borderless --app window (or default browser tab)."""
    for _ in range(35):
        try:
            with urllib.request.urlopen(f"{url}/api/health", timeout=0.5) as r:
                if r.status == 200:
                    break
        except Exception:
            time.sleep(0.15)

    browser_bin = _find_chromium_binary()
    if browser_bin:
        try:
            subprocess.Popen(
                [browser_bin, f"--app={url}", "--window-size=1380,900"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return
        except Exception:
            pass
    webbrowser.open(url)


def main() -> None:
    parser = argparse.ArgumentParser(description="Launch ReDocS Engine App (--app Desktop Window Mode)")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true", help="Run API/UI server without opening a window")
    args = parser.parse_args()

    url = f"http://{args.host}:{args.port}"
    if sys.stdout is not None:
        print(f"=== ReDocS Engine App v1.2.0 -> {url} ===")
        print("REMINDER: Keep your active AI/CLI or Web AI session open to receive the compiled Master Prompt.")

    if not args.no_browser:
        threading.Thread(target=launch_app_window, args=(url,), daemon=True).start()

    # Pass log_config=None when frozen with --noconsole so Uvicorn never crashes on sys.stdout=None
    uvicorn.run(
        create_app(),
        host=args.host,
        port=args.port,
        log_level="warning",
        log_config=None if sys.stdout is None else uvicorn.config.LOGGING_CONFIG,
    )


if __name__ == "__main__":
    main()
