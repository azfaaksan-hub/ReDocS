"""ReDocS Intake — Environment probe & first-time user profile manager."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

if sys.version_info < (3, 10):
    raise SystemExit(
        f"Report Document Skill (ReDocS) requires Python 3.10+ (3.10 - latest), found {sys.version.split()[0]}."
    )

CONFIG_DIR = Path.home() / ".config" / "redocs"
PROFILE_PATH = CONFIG_DIR / "profile.json"

VALID_WORKFLOW_MODES = ("skill-only", "engine-app")
VALID_OUTPUTS = ("docx", "pdf", "latex")

DEFAULT_PROFILE = {
    "workflow_mode": "skill-only",
    "default_outputs": ["docx", "pdf"],
    "language": "id",
    "doc_type": "laprak",
    "fallback_template": "academic-standard",
    "citation_rule": "bibliography-only",
    "caption_style": "bold-prefix-only",
    "share_verified_topics": False,
    "onboarding_completed": False,
    "author_name": "",
    "author_id": "",
    "institution": "",
}


def _parse_bool(val: bool | str | None) -> bool | None:
    if val is None or isinstance(val, bool):
        return val
    low = str(val).strip().lower()
    if low in ("1", "true", "yes", "y", "on"):
        return True
    if low in ("0", "false", "no", "n", "off"):
        return False
    raise ValueError(f"Expected boolean value (true/false), got '{val}'")


def normalize_outputs(raw: list[str] | str | None) -> list[str]:
    if raw is None:
        return list(DEFAULT_PROFILE["default_outputs"])
    items = raw.split(",") if isinstance(raw, str) else list(raw)
    cleaned: list[str] = []
    for it in items:
        tok = it.strip().lower()
        if tok == "tex":
            tok = "latex"
        if tok in VALID_OUTPUTS and tok not in cleaned:
            cleaned.append(tok)
    return cleaned or list(DEFAULT_PROFILE["default_outputs"])


def load_profile(profile_path: Path | None = None) -> dict:
    target = profile_path or PROFILE_PATH
    profile = dict(DEFAULT_PROFILE)
    if target.exists():
        loaded = json.loads(target.read_text(encoding="utf-8"))
        profile.update(loaded)
    profile["default_outputs"] = normalize_outputs(profile.get("default_outputs"))
    profile["share_verified_topics"] = bool(profile.get("share_verified_topics", False))
    profile["onboarding_completed"] = bool(profile.get("onboarding_completed", False))
    if profile.get("workflow_mode") not in VALID_WORKFLOW_MODES:
        profile["workflow_mode"] = "skill-only"
    return profile


def configure_profile(
    profile_path: Path | None = None,
    workflow_mode: str | None = None,
    default_outputs: list[str] | str | None = None,
    language: str | None = None,
    doc_type: str | None = None,
    fallback_template: str | None = None,
    citation_rule: str | None = None,
    caption_style: str | None = None,
    share_verified_topics: bool | str | None = None,
    onboarding_completed: bool | str | None = None,
    author_name: str | None = None,
    author_id: str | None = None,
    institution: str | None = None,
) -> dict:
    target = profile_path or PROFILE_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    profile = load_profile(target)

    if workflow_mode:
        if workflow_mode not in VALID_WORKFLOW_MODES:
            raise ValueError(f"Invalid workflow_mode '{workflow_mode}'. Expected one of {VALID_WORKFLOW_MODES}")
        profile["workflow_mode"] = workflow_mode
    if default_outputs is not None:
        profile["default_outputs"] = normalize_outputs(default_outputs)
    if language:
        profile["language"] = language
    if doc_type:
        profile["doc_type"] = doc_type
    if fallback_template:
        profile["fallback_template"] = fallback_template
    if citation_rule:
        profile["citation_rule"] = citation_rule
    if caption_style:
        profile["caption_style"] = caption_style
    parsed_share = _parse_bool(share_verified_topics)
    if parsed_share is not None:
        profile["share_verified_topics"] = parsed_share
    parsed_onboard = _parse_bool(onboarding_completed)
    if parsed_onboard is not None:
        profile["onboarding_completed"] = parsed_onboard
    if author_name is not None:
        profile["author_name"] = author_name
    if author_id is not None:
        profile["author_id"] = author_id
    if institution is not None:
        profile["institution"] = institution

    target.write_text(json.dumps(profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return profile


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


def detect_environment(profile_path: Path | None = None) -> dict:
    target = profile_path or PROFILE_PATH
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
        "profile_exists": target.exists(),
        "profile_path": str(target),
    }


def cmd_status(profile_path: Path | None = None) -> int:
    target = profile_path or PROFILE_PATH
    env = detect_environment(target)
    profile = load_profile(target) if target.exists() else None
    print(json.dumps({"environment": env, "profile": profile}, indent=2, ensure_ascii=False))
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    target = Path(args.profile_path).resolve() if getattr(args, "profile_path", None) else PROFILE_PATH
    if args.non_interactive:
        saved = configure_profile(
            profile_path=target,
            workflow_mode=args.workflow_mode,
            default_outputs=args.outputs,
            language=args.language,
            doc_type=args.doc_type,
            fallback_template=args.template,
            citation_rule=args.citation,
            share_verified_topics=args.share_topics,
        )
        print(f"Saved ReDocS user profile to: {target} ({saved['workflow_mode']})")
        return 0

    profile = load_profile(target)
    print("=== ReDocS First-Time User Profile (press Enter to keep default) ===")
    prompts = [
        ("workflow_mode", "Workflow mode [skill-only / engine-app]"),
        ("default_outputs", "Default outputs comma-separated [docx,pdf / docx / pdf / latex]"),
        ("language", "Default language [id / en / bilingual]"),
        ("doc_type", "Default document type [laprak / kti / project]"),
        ("fallback_template", "Fallback template [academic-standard / compact-engineering / kti-paper / prelab-worksheet]"),
        ("citation_rule", "Citation rule [bibliography-only / inline-ieee / inline-apa]"),
        (
            "share_verified_topics",
            "Opt-in Berbagi Topik Anonim (Untuk Data Perkembangan Aplikasi ReDocS, 100% mematuhi Lisensi MIT — "
            "hanya bidang/topik & status lulus QA, TANPA nama/NIM/foto/isi laporan; dikirim hanya jika Anda setujui) [y/N]",
        ),
        ("author_name", "Default author name (optional, stored locally outside Git)"),
        ("author_id", "Default student/researcher ID (optional)"),
        ("institution", "Default university/institution (optional)"),
    ]
    for key, label in prompts:
        cur = profile.get(key, "")
        cur_str = ",".join(cur) if isinstance(cur, list) else ("y" if cur is True else ("N" if cur is False else str(cur)))
        val = input(f"  {label} ({cur_str or 'empty'}): ").strip()
        if val:
            if key == "default_outputs":
                profile[key] = normalize_outputs(val)
            elif key == "share_verified_topics":
                profile[key] = bool(_parse_bool(val))
            else:
                profile[key] = val

    configure_profile(
        profile_path=target,
        workflow_mode=profile["workflow_mode"],
        default_outputs=profile["default_outputs"],
        language=profile["language"],
        doc_type=profile["doc_type"],
        fallback_template=profile["fallback_template"],
        citation_rule=profile["citation_rule"],
        caption_style=profile.get("caption_style"),
        share_verified_topics=profile.get("share_verified_topics", False),
        author_name=profile.get("author_name", ""),
        author_id=profile.get("author_id", ""),
        institution=profile.get("institution", ""),
    )
    print(f"Saved ReDocS user profile to: {target}")
    return 0


def cmd_configure(args: argparse.Namespace) -> int:
    target = Path(args.profile_path).resolve() if args.profile_path else PROFILE_PATH
    saved = configure_profile(
        profile_path=target,
        workflow_mode=args.workflow_mode,
        default_outputs=args.outputs,
        language=args.language,
        doc_type=args.doc_type,
        fallback_template=args.template,
        citation_rule=args.citation,
        share_verified_topics=args.share_topics,
        author_name=args.author_name,
        author_id=args.author_id,
        institution=args.institution,
    )
    print(json.dumps(saved, indent=2, ensure_ascii=False))
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS environment & profile manager")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_status = sub.add_parser("status", help="Inspect Python deps, PDF engine, ffmpeg, and saved profile")
    p_status.add_argument("--profile-path", default=None)

    for name in ("init", "configure"):
        p = sub.add_parser(name, help="Create or update ReDocS user profile")
        if name == "init":
            p.add_argument("--non-interactive", action="store_true")
        p.add_argument("--profile-path", default=None)
        p.add_argument("--workflow-mode", choices=VALID_WORKFLOW_MODES, default=None)
        p.add_argument("--outputs", default=None, help="Comma-separated: docx,pdf,latex")
        p.add_argument("--language", default=None)
        p.add_argument("--doc-type", default=None)
        p.add_argument("--template", default=None)
        p.add_argument("--citation", default=None)
        p.add_argument("--share-topics", default=None, help="Opt-in anonymous topic showcase sharing (true/false)")
        p.add_argument("--author-name", default=None)
        p.add_argument("--author-id", default=None)
        p.add_argument("--institution", default=None)

    args = parser.parse_args()
    if args.cmd == "status":
        sys.exit(cmd_status(Path(args.profile_path).resolve() if args.profile_path else None))
    elif args.cmd == "init":
        sys.exit(cmd_init(args))
    elif args.cmd == "configure":
        sys.exit(cmd_configure(args))


if __name__ == "__main__":
    main()
