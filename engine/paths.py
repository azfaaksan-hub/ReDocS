"""PyInstaller-safe runtime resource path resolution for ReDocS Engine App."""
from __future__ import annotations

import sys
from pathlib import Path


def get_resource_root() -> Path:
    """Return bundle root (sys._MEIPASS when compiled as .exe, else repository root)."""
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        return Path(meipass).resolve()
    return Path(__file__).resolve().parents[1]


def engine_assets_dir() -> Path:
    return get_resource_root() / "engine" / "assets"


def engine_static_dir() -> Path:
    return get_resource_root() / "engine" / "static"


def redocs_skill_dir() -> Path:
    return get_resource_root() / "skills" / "redocs"


def redocs_scripts_dir() -> Path:
    return redocs_skill_dir() / "scripts"


def redocs_assets_dir() -> Path:
    return redocs_skill_dir() / "assets"
