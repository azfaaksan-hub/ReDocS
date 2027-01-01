"""Launcher for Report Document Skill (ReDocS) Engine — smart single-instance, port-fallback & Android LAN/PWA host."""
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

if sys.version_info < (3, 10):
    raise SystemExit(
        f"Report Document Skill (ReDocS) requires Python 3.10+ (3.10 - latest), found {sys.version.split()[0]}."
    )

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


def detect_lan_ip() -> str:
    """Detect active local Wi-Fi/LAN IPv4 without sending external network packets."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("10.255.255.255", 1))
            ip = sock.getsockname()[0]
            if ip and not ip.startswith("127."):
                return ip
    except Exception:
        pass
    try:
        ip = socket.gethostbyname(socket.gethostname())
        if ip:
            return ip
    except Exception:
        pass
    return "127.0.0.1"


def is_redocs_already_running(host: str, port: int) -> bool:
    """Return True if an existing ReDocS Engine instance is already responding on host:port."""
    probe_host = "127.0.0.1" if host in ("0.0.0.0", "::") else host
    try:
        with urllib.request.urlopen(f"http://{probe_host}:{port}/api/health", timeout=0.6) as resp:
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


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Launch Report Document Skill (ReDocS) Engine (--app Desktop & Android LAN/PWA Host)"
    )
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765, help="Preferred starting TCP port (default: 8765)")
    parser.add_argument(
        "--lan",
        action="store_true",
        help="Bind to 0.0.0.0 and print Wi-Fi LAN URL for Android / mobile PWA access",
    )
    parser.add_argument("--no-browser", action="store_true", help="Run API/UI server without opening a local window")
    return parser


def main() -> None:
    args = build_arg_parser().parse_args()
    bind_host = "0.0.0.0" if args.lan else args.host
    local_host = "127.0.0.1" if bind_host in ("0.0.0.0", "::") else bind_host

    # Single-instance guard: if ReDocS Engine is already running on the requested port, just open the window cleanly
    if not args.lan and is_redocs_already_running(local_host, args.port):
        url = f"http://{local_host}:{args.port}"
        if sys.stdout is not None:
            print(f"Report Document Skill (ReDocS) Engine already running at {url} — focusing window.")
        if not args.no_browser:
            launch_app_window(url)
        sys.exit(0)

    port = find_available_port(bind_host, start_port=args.port, max_tries=21)
    local_url = f"http://{local_host}:{port}"
    if sys.stdout is not None:
        print(f"=== Report Document Skill (ReDocS) Engine v1.3.0 -> {local_url} ===")
        if args.lan or bind_host == "0.0.0.0":
            lan_ip = detect_lan_ip()
            print(f"=== Android / Mobile PWA (Same Wi-Fi) -> http://{lan_ip}:{port} (Chrome -> Add to Home Screen) ===")
        print("REMINDER: Keep your active AI/CLI or Web AI session open to receive the compiled Master Prompt.")

    if not args.no_browser:
        threading.Thread(target=launch_app_window, args=(local_url,), daemon=True).start()

    # Pass log_config=None when frozen with --noconsole so Uvicorn never crashes on sys.stdout=None
    uvicorn.run(
        create_app(),
        host=bind_host,
        port=port,
        log_level="warning",
        log_config=None if sys.stdout is None else uvicorn.config.LOGGING_CONFIG,
    )


if __name__ == "__main__":
    main()
