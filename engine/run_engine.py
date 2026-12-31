"""Launcher for ReDocS Engine App — smart single-instance & port-fallback desktop launcher (--app)."""
from __future__ import annotations

import argparse
import json
import shutil
import socket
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


def is_redocs_already_running(host: str, port: int) -> bool:
    """Return True if an existing ReDocS Engine instance is already responding on host:port."""
    try:
        with urllib.request.urlopen(f"http://{host}:{port}/api/health", timeout=0.6) as resp:
            if resp.status == 200:
                payload = json.loads(resp.read().decode("utf-8"))
                return payload.get("status") == "ok" and ("pdf_engine" in payload)
    except Exception:
        return False
    return False


def find_available_port(host: str = "127.0.0.1", start_port: int = 8765, max_tries: int = 21) -> int:
    """Find the first free TCP port in [start_port, start_port + max_tries)."""
    for port in range(start_port, start_port + max_tries):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind((host, port))
                return port
            except OSError:
                continue
    raise RuntimeError(f"No free local TCP port found between {start_port} and {start_port + max_tries - 1}.")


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

    # Single-instance guard: if ReDocS Engine is already running on the requested port, just open the window cleanly
    if is_redocs_already_running(args.host, args.port):
        url = f"http://{args.host}:{args.port}"
        if sys.stdout is not None:
            print(f"ReDocS Engine already running at {url} — focusing window.")
        if not args.no_browser:
            launch_app_window(url)
        sys.exit(0)

    port = find_available_port(args.host, start_port=args.port, max_tries=21)
    url = f"http://{args.host}:{port}"
    if sys.stdout is not None:
        print(f"=== ReDocS Engine App v1.2.0 -> {url} ===")
        print("REMINDER: Keep your active AI/CLI or Web AI session open to receive the compiled Master Prompt.")

    if not args.no_browser:
        threading.Thread(target=launch_app_window, args=(url,), daemon=True).start()

    # Pass log_config=None when frozen with --noconsole so Uvicorn never crashes on sys.stdout=None
    uvicorn.run(
        create_app(),
        host=args.host,
        port=port,
        log_level="warning",
        log_config=None if sys.stdout is None else uvicorn.config.LOGGING_CONFIG,
    )


if __name__ == "__main__":
    main()
