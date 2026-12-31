"""ReDocS Evidence — Multimodal evidence scanner, provenance ledger, deduplicator, and video-frame extractor."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".avi", ".webm"}
DATA_EXTS = {".csv", ".tsv", ".xlsx", ".xls", ".json", ".txt"}
DOC_EXTS = {".pdf", ".docx", ".pptx", ".md"}

TEMPLATE_NAME_RE = re.compile(r"(template|format|draft_template|kop)", re.IGNORECASE)
MODULE_NAME_RE = re.compile(r"(modul|module|manual|panduan|guide|jobsheet)", re.IGNORECASE)
BLUR_NAME_RE = re.compile(r"(blur|corrupt|unreadable)", re.IGNORECASE)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_extract_zip(zip_path: Path, dest_dir: Path) -> Path:
    """Extract a ZIP archive safely while rejecting Zip-Slip traversal and reporting corrupt archives."""
    dest_resolved = dest_dir.resolve()
    dest_resolved.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "r") as zf:
        for info in zf.infolist():
            norm_name = info.filename.replace("\\", "/")
            if norm_name.startswith("/") or re.match(r"^[A-Za-z]:", norm_name):
                raise ValueError(f"Unsafe absolute path in ZIP archive: {info.filename}")
            target_p = (dest_resolved / norm_name).resolve()
            if target_p != dest_resolved and not str(target_p).startswith(str(dest_resolved) + os_sep()):
                raise ValueError(f"Unsafe path traversal (Zip-Slip) blocked in archive: {info.filename}")
        zf.extractall(dest_resolved)
    return dest_resolved


def os_sep() -> str:
    import os
    return os.sep


def scan_to_ledger(
    source: Path,
    out_dir: Path | None = None,
    anomalies: list[dict] | None = None,
) -> dict:
    """Scan folder or ZIP, producing both backward-compatible manifest keys and v1.1 provenance ledger."""
    work_dir = source
    if source.is_file() and source.suffix.lower() == ".zip":
        if out_dir is None:
            out_dir = source.parent / f"{source.stem}_extracted"
        safe_extract_zip(source, out_dir)
        work_dir = out_dir

    images: list[dict] = []
    videos: list[dict] = []
    data_files: list[dict] = []
    documents: list[dict] = []
    duplicates_skipped: list[dict] = []
    items: list[dict] = []
    seen_hashes: dict[str, str] = {}

    has_template = False
    has_module = False
    idx = 0

    for p in sorted(work_dir.rglob("*")):
        if not p.is_file():
            continue
        if p.name in ("evidence_manifest.json", "evidence_ledger.json"):
            continue
        ext = p.suffix.lower()
        rel = str(p.relative_to(work_dir)).replace("\\", "/")
        size_b = p.stat().st_size
        digest = sha256_file(p)
        short_sha = digest[:12]

        category = None
        if ext in IMAGE_EXTS:
            category = "image"
        elif ext in VIDEO_EXTS:
            category = "video"
        elif ext in DATA_EXTS:
            category = "data"
        elif ext in DOC_EXTS:
            category = "document"
        else:
            continue

        idx += 1
        item_id = f"ev-{idx:03d}"

        if digest in seen_hashes:
            orig = seen_hashes[digest]
            if category == "image":
                duplicates_skipped.append({"file": rel, "duplicate_of": orig})
            items.append(
                {
                    "id": item_id,
                    "path": rel,
                    "category": category,
                    "bytes": size_b,
                    "sha256_short": short_sha,
                    "status": "duplicate",
                    "notes": f"Exact SHA-256 duplicate of {orig}",
                }
            )
            continue

        seen_hashes[digest] = rel

        if category == "image" and (size_b < 256 or BLUR_NAME_RE.search(p.stem)):
            items.append(
                {
                    "id": item_id,
                    "path": rel,
                    "category": category,
                    "bytes": size_b,
                    "sha256_short": short_sha,
                    "status": "excluded_blur",
                    "notes": "Excluded due to unreadable/blurry or sub-256B image payload",
                }
            )
            continue

        status = "used"
        note = "Verified primary evidence"
        if category == "image":
            images.append({"file": rel, "bytes": size_b})
        elif category == "video":
            videos.append({"file": rel, "bytes": size_b})
            note = "Video evidence (extract still frames as photo documentation if requested)"
        elif category == "data":
            data_files.append({"file": rel, "bytes": size_b})
        elif category == "document":
            documents.append({"file": rel, "bytes": size_b})
            if ext == ".docx" and TEMPLATE_NAME_RE.search(p.stem):
                has_template = True
                note = "Detected lecturer/report template"
            if MODULE_NAME_RE.search(p.stem):
                has_module = True
                note = "Detected lab module / practical guide"

        items.append(
            {
                "id": item_id,
                "path": rel,
                "category": category,
                "bytes": size_b,
                "sha256_short": short_sha,
                "status": status,
                "notes": note,
            }
        )

    missing_recommended: list[str] = []
    if not has_template:
        missing_recommended.append("lecturer_template")
    if not has_module:
        missing_recommended.append("lab_module")
    if not images and not data_files and not videos:
        missing_recommended.append("measurement_evidence")

    ledger = {
        "source": str(source),
        "scanned_dir": str(work_dir),
        "images": images,
        "videos": videos,
        "data_files": data_files,
        "documents": documents,
        "duplicates_skipped": duplicates_skipped,
        "items": items,
        "missing_recommended": missing_recommended,
        "anomalies_or_failed_runs": list(anomalies or []),
    }

    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
        manifest_compat = {
            k: ledger[k]
            for k in ("source", "scanned_dir", "images", "videos", "data_files", "documents", "duplicates_skipped")
        }
        (out_dir / "evidence_manifest.json").write_text(
            json.dumps(manifest_compat, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        (out_dir / "evidence_ledger.json").write_text(
            json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    return ledger


def cmd_scan(source: Path, out_dir: Path | None) -> int:
    ledger = scan_to_ledger(source, out_dir)
    manifest_compat = {
        k: ledger[k]
        for k in ("source", "scanned_dir", "images", "videos", "data_files", "documents", "duplicates_skipped")
    }
    print(json.dumps(manifest_compat, indent=2, ensure_ascii=False))
    return 0


def cmd_ledger(source: Path, out_dir: Path | None, anomaly_notes: list[str] | None = None) -> int:
    anomalies = [{"trial": f"note-{i+1}", "issue": txt} for i, txt in enumerate(anomaly_notes or [])]
    ledger = scan_to_ledger(source, out_dir, anomalies=anomalies)
    print(json.dumps(ledger, indent=2, ensure_ascii=False))
    return 0


def cmd_extract_frames(video_path: Path, out_dir: Path, timestamps: list[str]) -> int:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("ERROR: ffmpeg not found on PATH. Install ffmpeg to extract video frames.")
        return 2
    out_dir.mkdir(parents=True, exist_ok=True)
    for idx, ts in enumerate(timestamps, 1):
        out_img = out_dir / f"{video_path.stem}_frame_{idx:02d}.png"
        subprocess.run(
            [ffmpeg, "-y", "-ss", ts, "-i", str(video_path), "-frames:v", "1", "-q:v", "2", str(out_img)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print(f"Extracted frame {idx} @ {ts} -> {out_img}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS multimodal evidence scanner & provenance ledger")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_scan = sub.add_parser("scan", help="Scan folder or extract ZIP and build evidence_manifest.json")
    p_scan.add_argument("source", help="Directory or .zip archive")
    p_scan.add_argument("--out-dir", default=None, help="Output folder for extracted files & manifest")

    p_led = sub.add_parser("ledger", help="Build full v1.1 evidence_ledger.json with provenance & missing checks")
    p_led.add_argument("source", help="Directory or .zip archive")
    p_led.add_argument("--out-dir", default=None, help="Output folder for evidence_ledger.json")
    p_led.add_argument("--anomaly", action="append", default=[], help="Record an anomaly or failed trial note")

    p_vid = sub.add_parser("extract-frames", help="Extract crisp still frames from a lab video via ffmpeg")
    p_vid.add_argument("video", help="Path to video file (.mp4)")
    p_vid.add_argument("--out-dir", required=True, help="Directory to save extracted PNG frames")
    p_vid.add_argument("--timestamps", nargs="+", required=True, help="Timestamps e.g. 00:00:05 00:00:18")

    args = parser.parse_args()
    if args.cmd == "scan":
        sys.exit(cmd_scan(Path(args.source).resolve(), Path(args.out_dir).resolve() if args.out_dir else None))
    elif args.cmd == "ledger":
        sys.exit(
            cmd_ledger(
                Path(args.source).resolve(),
                Path(args.out_dir).resolve() if args.out_dir else None,
                args.anomaly,
            )
        )
    elif args.cmd == "extract-frames":
        sys.exit(cmd_extract_frames(Path(args.video).resolve(), Path(args.out_dir).resolve(), args.timestamps))


if __name__ == "__main__":
    main()
