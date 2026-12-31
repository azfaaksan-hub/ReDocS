"""ReDocS Intake — Environment probe & first-time user profile manager."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "redocs"
PROFILE_PATH = CONFIG_DIR / "profile.json"

DEFAULT_PROFILE = {
    "language": "id",
    "doc_type": "laprak",
    "fallback_template": "academic-standard",
    "citation_rule": "bibliography-only",
    "caption_style": "bold-prefix-only",
    "author_name": "",
    "author_id": "",
    "institution": "",
}


def detect_pdf_engine() -> dict[str, str | None]:
    wc_candidates = [
        shutil.which("wordcraft-cli"),
        r"C:\Program Files\ArtCraft\WordCraft\wordcraft-cli.exe",
    ]
    wc = next((p for p in wc_candidates if p and Path(p).exists()), None)

    lo_candidates = [
        shutil.which("soffice"),
        shutil.which("libreoffice"),
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
        "/Applications/LibreOffice.app/Contents/MacOS/soffice",
    ]
    lo = next((p for p in lo_candidates if p and Path(p).exists()), None)

    has_docx2pdf = False
    try:
        import docx2pdf  # noqa: F401
        has_docx2pdf = True
    except ImportError:
        pass

    return {
        "wordcraft_cli": wc,
        "libreoffice": lo,
        "docx2pdf": "installed" if has_docx2pdf else None,
        "preferred": "wordcraft_cli" if wc else ("libreoffice" if lo else ("docx2pdf" if has_docx2pdf else None)),
    }


def detect_environment() -> dict:
    pkgs = {}
    for mod in ("docx", "fitz", "matplotlib", "PIL", "numpy"):
        try:
            __import__(mod)
            pkgs[mod] = True
        except ImportError:
            pkgs[mod] = False
    return {
        "python": sys.version.split()[0],
        "packages": pkgs,
        "pdf_engine": detect_pdf_engine(),
        "ffmpeg": shutil.which("ffmpeg"),
        "profile_exists": PROFILE_PATH.exists(),
        "profile_path": str(PROFILE_PATH),
    }


def cmd_status() -> int:
    env = detect_environment()
    profile = json.loads(PROFILE_PATH.read_text(encoding="utf-8")) if PROFILE_PATH.exists() else None
    print(json.dumps({"environment": env, "profile": profile}, indent=2, ensure_ascii=False))
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    profile = dict(DEFAULT_PROFILE)
    if PROFILE_PATH.exists():
        profile.update(json.loads(PROFILE_PATH.read_text(encoding="utf-8")))

    if args.non_interactive:
        if args.language:
            profile["language"] = args.language
        if args.doc_type:
            profile["doc_type"] = args.doc_type
        if args.template:
            profile["fallback_template"] = args.template
        if args.citation:
            profile["citation_rule"] = args.citation
    else:
        print("=== ReDocS First-Time User Profile (press Enter to keep default) ===")
        prompts = [
            ("language", "Default language [id / en / bilingual]"),
            ("doc_type", "Default document type [laprak / kti / project]"),
            ("fallback_template", "Fallback template [academic-standard / compact-engineering / kti-paper]"),
            ("citation_rule", "Citation rule [bibliography-only / inline-ieee / inline-apa]"),
            ("author_name", "Default author name (optional, stored locally outside Git)"),
            ("author_id", "Default student/researcher ID (optional)"),
            ("institution", "Default university/institution (optional)"),
        ]
        for key, label in prompts:
            cur = profile.get(key, "")
            val = input(f"  {label} ({cur or 'empty'}): ").strip()
            if val:
                profile[key] = val

    PROFILE_PATH.write_text(json.dumps(profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved ReDocS user profile to: {PROFILE_PATH}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS environment & profile manager")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", help="Inspect Python deps, PDF engine, ffmpeg, and saved profile")

    p_init = sub.add_parser("init", help="Create or update ~/.config/redocs/profile.json")
    p_init.add_argument("--non-interactive", action="store_true")
    p_init.add_argument("--language", default=None)
    p_init.add_argument("--doc-type", default=None)
    p_init.add_argument("--template", default=None)
    p_init.add_argument("--citation", default=None)

    args = parser.parse_args()
    if args.cmd == "status":
        sys.exit(cmd_status())
    elif args.cmd == "init":
        sys.exit(cmd_init(args))


if __name__ == "__main__":
    main()
