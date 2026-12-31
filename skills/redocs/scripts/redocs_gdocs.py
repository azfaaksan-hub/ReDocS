"""ReDocS CloudSync — Collaborative Google Docs bridge (Mode A Zero-Auth & Mode B OAuth Live Sync)."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

W_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
W_VAL = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val"
DOC_ID_RE = re.compile(r"/document/d/([a-zA-Z0-9_-]{15,})")

CRED_DIR = Path.home() / ".config" / "redocs"
CREDS_FILE = Path(os.environ.get("REDOCS_GDOCS_CREDENTIALS", str(CRED_DIR / "credentials.json")))
TOKEN_FILE = Path(os.environ.get("REDOCS_GDOCS_TOKEN", str(CRED_DIR / "token.json")))

OAUTH_SCOPES = [
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/drive",
]


def extract_doc_id(url_or_id: str) -> str:
    m = DOC_ID_RE.search(url_or_id)
    if m:
        return m.group(1)
    if re.fullmatch(r"[a-zA-Z0-9_-]{15,}", url_or_id.strip()):
        return url_or_id.strip()
    raise ValueError(f"Could not extract Google Docs ID from: {url_or_id}")


def has_google_sdk() -> bool:
    try:
        import googleapiclient.discovery  # noqa: F401
        import google_auth_oauthlib.flow  # noqa: F401
        return True
    except ImportError:
        return False


def extract_chapter_texts(docx_path: Path) -> list[tuple[str, list[str]]]:
    with zipfile.ZipFile(docx_path) as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    body = root.find("w:body", W_NS)
    sections: list[tuple[str, list[str]]] = [("FRONT_MATTER", [])]
    if body is None:
        return sections
    for el in body:
        tag = el.tag.split("}")[-1]
        if tag not in ("p", "tbl"):
            continue
        txt = " ".join("".join(el.itertext()).split())
        if not txt:
            continue
        pstyle = el.find("w:pPr/w:pStyle", W_NS)
        st = pstyle.attrib.get(W_VAL, "") if pstyle is not None else ""
        if tag == "p" and (
            st == "Heading1"
            or re.match(r"^(?:BAB\s+[IVX0-9]+|CHAPTER\s+\d+|DAFTAR\s+PUSTAKA|REFERENCES|LAMPIRAN)\b", txt.upper())
        ):
            sections.append((txt, []))
        else:
            sections[-1][1].append(txt)
    return sections


def cmd_verify_scope(src_docx: Path, upd_docx: Path, target_heading: str) -> int:
    src_secs = dict(extract_chapter_texts(src_docx))
    upd_secs = dict(extract_chapter_texts(upd_docx))
    target_upper = target_heading.strip().upper()
    collateral: list[str] = []
    target_changed = False

    for title, src_blocks in src_secs.items():
        upd_blocks = upd_secs.get(title)
        if target_upper in title.upper():
            target_changed = upd_blocks != src_blocks
            print(f"TARGET SECTION [{title}]: before={len(src_blocks)} -> after={len(upd_blocks or [])} (changed={target_changed})")
            continue
        if upd_blocks != src_blocks:
            collateral.append(f"Section [{title}] changed unexpectedly")

    for es in upd_secs:
        if es not in src_secs:
            collateral.append(f"Unexpected new section added: [{es}]")

    if collateral:
        print("SCOPE VERIFICATION FAILED:", collateral)
        return 2
    if not target_changed:
        print("WARNING: Target section unchanged.")
        return 1
    print("SCOPE VERIFICATION PASSED: 0 collateral edits outside target chapter.")
    return 0


def cmd_fetch(url_or_id: str, out_dir: Path) -> int:
    doc_id = extract_doc_id(url_or_id)
    out_dir.mkdir(parents=True, exist_ok=True)
    for fmt in ("docx", "txt"):
        url = f"https://docs.google.com/document/d/{doc_id}/export?format={fmt}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
                if fmt == "docx" and not data.startswith(b"PK"):
                    print("ERROR: Link is private. Set sharing to 'Anyone with the link' or enable Mode B OAuth.")
                    return 2
                target = out_dir / f"gdocs_source.{fmt}"
                target.write_bytes(data)
                print(f"Downloaded {target.name} ({len(data):,} bytes)")
        except urllib.error.HTTPError as exc:
            print(f"HTTP {exc.code} exporting {fmt}")
            return 2
    for title, blocks in extract_chapter_texts(out_dir / "gdocs_source.docx"):
        print(f"  [{title}] ({len(blocks)} blocks)")
    return 0


def cmd_auth_status() -> int:
    status = {
        "mode_b_ready": has_google_sdk() and TOKEN_FILE.exists(),
        "google_sdk_installed": has_google_sdk(),
        "credentials_file": str(CREDS_FILE),
        "credentials_exists": CREDS_FILE.exists(),
        "token_file": str(TOKEN_FILE),
        "token_exists": TOKEN_FILE.exists(),
    }
    print(json.dumps(status, indent=2))
    return 0


def cmd_auth_login(cred_src: Path | None) -> int:
    if not has_google_sdk():
        print("Install Google SDKs first: pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib")
        return 2
    from google_auth_oauthlib.flow import InstalledAppFlow

    CRED_DIR.mkdir(parents=True, exist_ok=True)
    if cred_src and cred_src.resolve() != CREDS_FILE.resolve():
        shutil.copy2(cred_src, CREDS_FILE)
    if not CREDS_FILE.exists():
        print(f"ERROR: credentials.json not found at {CREDS_FILE}")
        return 2
    flow = InstalledAppFlow.from_client_secrets_file(str(CREDS_FILE), OAUTH_SCOPES)
    creds = flow.run_local_server(port=0)
    TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    print(f"Mode B OAuth token saved to: {TOKEN_FILE}")
    return 0


def load_oauth_credentials():
    if not has_google_sdk():
        raise RuntimeError(
            "Google SDKs not installed. Run: pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib"
        )
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials

    if not TOKEN_FILE.exists():
        raise RuntimeError(f"OAuth token not found at {TOKEN_FILE}. Run `redocs_gdocs.py auth-login` first.")
    creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), OAUTH_SCOPES)
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    return creds


def download_drive_docx_bytes(drive_svc, doc_id: str, mime_type: str) -> bytes:
    if mime_type == "application/vnd.google-apps.document":
        return (
            drive_svc.files()
            .export_media(
                fileId=doc_id,
                mimeType="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            )
            .execute()
        )
    return drive_svc.files().get_media(fileId=doc_id, supportsAllDrives=True).execute()


def cmd_live_inspect(url_or_id: str) -> int:
    from googleapiclient.discovery import build

    doc_id = extract_doc_id(url_or_id)
    creds = load_oauth_credentials()
    drive_svc = build("drive", "v3", credentials=creds, cache_discovery=False)
    meta = (
        drive_svc.files()
        .get(
            fileId=doc_id,
            fields="id,name,mimeType,modifiedTime,webViewLink,capabilities(canEdit),lastModifyingUser(displayName)",
            supportsAllDrives=True,
        )
        .execute()
    )
    print(json.dumps(meta, indent=2, ensure_ascii=False))
    return 0


def cmd_live_push_docx(
    url_or_id: str,
    updated_docx: Path,
    source_snapshot: Path | None,
    target_heading: str | None,
    force: bool,
) -> int:
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    if not updated_docx.exists():
        print(f"ERROR: Updated DOCX not found: {updated_docx}")
        return 2

    if source_snapshot and target_heading:
        rc = cmd_verify_scope(source_snapshot, updated_docx, target_heading)
        if rc != 0:
            print("ABORTED: Scope-lock check failed; refusing to push.")
            return rc

    doc_id = extract_doc_id(url_or_id)
    creds = load_oauth_credentials()
    drive_svc = build("drive", "v3", credentials=creds, cache_discovery=False)

    meta = (
        drive_svc.files()
        .get(
            fileId=doc_id,
            fields="id,name,mimeType,modifiedTime,capabilities(canEdit),lastModifyingUser(displayName)",
            supportsAllDrives=True,
        )
        .execute()
    )
    if not meta.get("capabilities", {}).get("canEdit", False):
        print("ERROR: Authenticated account lacks edit permission on target Google Doc.")
        return 3

    if source_snapshot and source_snapshot.exists() and not force and meta.get("modifiedTime"):
        remote_dt = dt.datetime.fromisoformat(meta["modifiedTime"].replace("Z", "+00:00"))
        snap_dt = dt.datetime.fromtimestamp(source_snapshot.stat().st_mtime, tz=dt.timezone.utc)
        if remote_dt > snap_dt + dt.timedelta(seconds=5):
            print(
                f"CONFLICT GUARD: Remote doc modified at {remote_dt.isoformat()} by "
                f"{meta.get('lastModifyingUser', {}).get('displayName')}, newer than snapshot ({snap_dt.isoformat()})."
            )
            return 4

    backup_path = updated_docx.with_suffix(".pre_push_backup.docx")
    backup_path.write_bytes(download_drive_docx_bytes(drive_svc, doc_id, meta.get("mimeType", "")))
    print(f"Saved pre-push backup: {backup_path}")

    media = MediaFileUpload(
        str(updated_docx),
        mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        resumable=True,
    )
    res = (
        drive_svc.files()
        .update(
            fileId=doc_id,
            media_body=media,
            supportsAllDrives=True,
            fields="id,name,modifiedTime,webViewLink",
        )
        .execute()
    )
    print("LIVE PUSH SUCCEEDED:")
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS CloudSync Google Docs Bridge")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_f = sub.add_parser("fetch", help="Mode A: Download shared Google Docs DOCX & TXT")
    p_f.add_argument("url_or_id")
    p_f.add_argument("--out-dir", required=True)

    p_v = sub.add_parser("verify-scope", help="Verify zero collateral edits outside target chapter")
    p_v.add_argument("source_docx")
    p_v.add_argument("updated_docx")
    p_v.add_argument("--target-heading", required=True)

    sub.add_parser("auth-status", help="Mode B: Check OAuth credentials & SDK status")
    p_l = sub.add_parser("auth-login", help="Mode B: Run official Desktop OAuth browser login")
    p_l.add_argument("--credentials", default=None)

    p_li = sub.add_parser("live-inspect", help="Mode B: Inspect live Google Doc metadata & edit permissions")
    p_li.add_argument("url_or_id")

    p_lp = sub.add_parser("live-push-docx", help="Mode B: Push verified DOCX live with scope-lock, conflict guard & backup")
    p_lp.add_argument("url_or_id")
    p_lp.add_argument("updated_docx")
    p_lp.add_argument("--source-snapshot", default=None)
    p_lp.add_argument("--target-heading", default=None)
    p_lp.add_argument("--force", action="store_true")

    args = parser.parse_args()
    if args.cmd == "fetch":
        sys.exit(cmd_fetch(args.url_or_id, Path(args.out_dir).resolve()))
    elif args.cmd == "verify-scope":
        sys.exit(cmd_verify_scope(Path(args.source_docx).resolve(), Path(args.updated_docx).resolve(), args.target_heading))
    elif args.cmd == "auth-status":
        sys.exit(cmd_auth_status())
    elif args.cmd == "auth-login":
        sys.exit(cmd_auth_login(Path(args.credentials).resolve() if args.credentials else None))
    elif args.cmd == "live-inspect":
        sys.exit(cmd_live_inspect(args.url_or_id))
    elif args.cmd == "live-push-docx":
        snap = Path(args.source_snapshot).resolve() if args.source_snapshot else None
        sys.exit(cmd_live_push_docx(args.url_or_id, Path(args.updated_docx).resolve(), snap, args.target_heading, args.force))


if __name__ == "__main__":
    main()
