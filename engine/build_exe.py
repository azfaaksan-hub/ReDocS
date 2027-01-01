"""PyInstaller (--onedir) + Inno Setup Windows Installer & SHA-256 generator for Report Document Skill (ReDocS)."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PNG = REPO_ROOT / "engine" / "assets" / "emblem-redocs-p3r.png"
DEFAULT_ICO = REPO_ROOT / "engine" / "assets" / "emblem-redocs-p3r.ico"
APP_VERSION = "1.2.3"


def convert_png_to_ico(png_path: Path = DEFAULT_PNG, ico_out: Path = DEFAULT_ICO) -> Path:
    ico_out.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(png_path) as im:
        rgba = im.convert("RGBA")
        rgba.save(
            ico_out,
            format="ICO",
            sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
        )
    return ico_out


def generate_inno_script(
    dist_app_dir: Path,
    ico_path: Path,
    iss_out: Path,
    output_dir: Path,
    setup_base_name: str = "ReDocS-Engine-Setup-Windows-x64",
    version: str = APP_VERSION,
) -> Path:
    """Emit a per-user (no-UAC) Inno Setup script wrapping the --onedir folder cleanly."""
    iss_out.parent.mkdir(parents=True, exist_ok=True)
    license_file = REPO_ROOT / "LICENSE"
    iss_content = f"""[Setup]
AppId={{{{7B4F0E5A-92D1-4A1E-B8A0-3C7D5E2F1200}}}}
AppName=Report Document Skill (ReDocS) Engine
AppVersion={version}
AppPublisher=Report Document Skill (ReDocS) Open-Source Project
AppPublisherURL=https://github.com/azfaaksan-hub/ReDocS
DefaultDirName={{autopf}}\\ReDocS-Engine
DefaultGroupName=ReDocS Engine
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
LicenseFile={license_file}
SetupIconFile={ico_path}
OutputDir={output_dir}
OutputBaseFilename={setup_base_name}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={{app}}\\ReDocS-Engine.exe

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Files]
Source: "{dist_app_dir}\\*"; DestDir: "{{app}}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{{group}}\\ReDocS Engine"; Filename: "{{app}}\\ReDocS-Engine.exe"
Name: "{{group}}\\ReDocS Engine (Android Wi-Fi Mode)"; Filename: "{{app}}\\ReDocS-Engine.exe"; Parameters: "--lan"
Name: "{{autodesktop}}\\ReDocS Engine"; Filename: "{{app}}\\ReDocS-Engine.exe"; Tasks: desktopicon

[Run]
Filename: "{{app}}\\ReDocS-Engine.exe"; Description: "Launch ReDocS Engine now"; Flags: nowait postinstall skipifsilent
"""
    iss_out.write_text(iss_content, encoding="utf-8")
    return iss_out


def write_sha256sums(file_paths: list[Path], out_file: Path) -> Path:
    lines = []
    for p in file_paths:
        if p.is_file():
            h = hashlib.sha256()
            with p.open("rb") as f:
                for chunk in iter(lambda: f.read(65536), b""):
                    h.update(chunk)
            lines.append(f"{h.hexdigest()}  {p.name}")
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return out_file


def prepare_exe_build(
    ico_out: Path | None = None,
    iss_out: Path | None = None,
    name: str = "ReDocS-Engine",
    mode: str = "onedir",
    dry_run: bool = False,
) -> dict:
    """Build --onedir (antivirus-friendly, instant start) PyInstaller bundle + Inno Setup .iss script."""
    ico_path = convert_png_to_ico(DEFAULT_PNG, ico_out or DEFAULT_ICO)
    sep = os.pathsep
    dist_app_dir = REPO_ROOT / "dist" / name
    iss_path = generate_inno_script(
        dist_app_dir=dist_app_dir,
        ico_path=ico_path,
        iss_out=iss_out or (REPO_ROOT / "build" / "ReDocS-Engine.iss"),
        output_dir=REPO_ROOT / "dist" / "installer",
        setup_base_name=f"{name}-Setup-Windows-x64",
    )

    data_mounts = [
        (REPO_ROOT / "engine" / "assets", "engine/assets"),
        (REPO_ROOT / "engine" / "static", "engine/static"),
        (REPO_ROOT / "skills" / "redocs" / "SKILL.md", "skills/redocs"),
        (REPO_ROOT / "skills" / "redocs" / "references", "skills/redocs/references"),
        (REPO_ROOT / "skills" / "redocs" / "assets", "skills/redocs/assets"),
        (REPO_ROOT / "skills" / "redocs" / "scripts", "skills/redocs/scripts"),
        (REPO_ROOT / "docs" / "verified_topics.json", "docs"),
    ]

    scripts_dir = REPO_ROOT / "skills" / "redocs" / "scripts"
    bundle_flag = "--onedir" if mode == "onedir" else "--onefile"
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--clean",
        bundle_flag,
        "--noconsole",
        "--name",
        name,
        "--icon",
        str(ico_path),
        "--paths",
        str(scripts_dir),
        "--collect-data",
        "docx",
    ]
    for src, dst in data_mounts:
        if src.exists():
            cmd.extend(["--add-data", f"{src}{sep}{dst}"])

    for hidden in (
        "uvicorn.logging",
        "uvicorn.loops.auto",
        "uvicorn.protocols.http.auto",
        "uvicorn.protocols.websockets.auto",
        "uvicorn.lifespan.on",
        "multipart",
        "docx",
        "lxml",
        "lxml.etree",
        "lxml._elementpath",
        "fitz",
        "PIL",
        "PIL.Image",
        "tkinter",
        "tkinter.filedialog",
        "redocs_citations",
        "redocs_docforge",
        "redocs_evidence",
        "redocs_gdocs",
        "redocs_hygiene",
        "redocs_latex",
        "redocs_qa",
        "redocs_revision",
        "redocs_setup",
        "redocs_stats",
    ):
        cmd.extend(["--hidden-import", hidden])

    cmd.append(str(REPO_ROOT / "engine" / "run_engine.py"))

    has_pyinstaller = importlib.util.find_spec("PyInstaller") is not None
    iscc_bin = shutil.which("iscc") or (
        r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
        if Path(r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe").exists()
        else None
    )

    info = {
        "status": "dry_run" if dry_run else ("ready" if has_pyinstaller else "missing_pyinstaller"),
        "mode": mode,
        "name": name,
        "ico_path": str(ico_path),
        "iss_path": str(iss_path),
        "pyinstaller_installed": has_pyinstaller,
        "inno_setup_iscc": iscc_bin,
        "pyinstaller_cmd": cmd,
        "expected_exe": str(dist_app_dir / f"{name}.exe") if mode == "onedir" else str(REPO_ROOT / "dist" / f"{name}.exe"),
    }

    if dry_run:
        return info

    if not has_pyinstaller:
        raise RuntimeError(
            "PyInstaller is not installed in this Python environment. Install it first with:\n"
            "  python -m pip install pyinstaller"
        )

    subprocess.run(cmd, cwd=str(REPO_ROOT), check=True)
    artifacts: list[Path] = []

    if mode == "onedir" and dist_app_dir.is_dir():
        portable_zip = Path(shutil.make_archive(str(REPO_ROOT / "dist" / f"{name}-Portable-Windows-x64"), "zip", str(dist_app_dir)))
        artifacts.append(portable_zip)
        info["portable_zip"] = str(portable_zip)
        if iscc_bin:
            subprocess.run([iscc_bin, str(iss_path)], cwd=str(REPO_ROOT), check=True)
            setup_exe = REPO_ROOT / "dist" / "installer" / f"{name}-Setup-Windows-x64.exe"
            if setup_exe.exists():
                artifacts.append(setup_exe)
                info["installer_exe"] = str(setup_exe)
    else:
        single_exe = REPO_ROOT / "dist" / f"{name}.exe"
        if single_exe.exists():
            artifacts.append(single_exe)

    if artifacts:
        sums_file = write_sha256sums(artifacts, REPO_ROOT / "dist" / "SHA256SUMS.txt")
        info["sha256sums"] = str(sums_file)

    info["status"] = "built"
    return info


def main() -> None:
    parser = argparse.ArgumentParser(description="Build antivirus-friendly --onedir ReDocS-Engine + Inno Setup Installer")
    parser.add_argument("--name", default="ReDocS-Engine", help="Executable output base name")
    parser.add_argument("--mode", choices=("onedir", "onefile"), default="onedir")
    parser.add_argument("--ico-out", default=None, help="Optional custom .ico output path")
    parser.add_argument("--iss-out", default=None, help="Optional custom .iss output path")
    parser.add_argument("--dry-run", action="store_true", help="Generate .ico & .iss and print PyInstaller command without compiling")
    args = parser.parse_args()

    try:
        res = prepare_exe_build(
            ico_out=Path(args.ico_out).resolve() if args.ico_out else None,
            iss_out=Path(args.iss_out).resolve() if args.iss_out else None,
            name=args.name,
            mode=args.mode,
            dry_run=args.dry_run,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
