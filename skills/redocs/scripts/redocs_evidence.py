"""ReDocS Evidence — Multimodal evidence scanner, deduplicator, and video-frame extractor."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".avi", ".webm"}
DATA_EXTS = {".csv", ".tsv", ".xlsx", ".xls", ".json", ".txt"}
DOC_EXTS = {".pdf", ".docx", ".pptx", ".md"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_scan(source: Path, out_dir: Path | None) -> int:
    work_dir = source
    if source.is_file() and source.suffix.lower() == ".zip":
        if out_dir is None:
            out_dir = source.parent / f"{source.stem}_extracted"
        out_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(source) as zf:
            zf.extractall(out_dir)
        work_dir = out_dir

    manifest = {
        "source": str(source),
        "scanned_dir": str(work_dir),
        "images": [],
        "videos": [],
        "data_files": [],
        "documents": [],
        "duplicates_skipped": [],
    }
    seen_hashes: dict[str, str] = {}

    for p in sorted(work_dir.rglob("*")):
        if not p.is_file():
            continue
        ext = p.suffix.lower()
        rel = str(p.relative_to(work_dir))
        if ext in IMAGE_EXTS:
            digest = sha256_file(p)
            if digest in seen_hashes:
                manifest["duplicates_skipped"].append({"file": rel, "duplicate_of": seen_hashes[digest]})
                continue
            seen_hashes[digest] = rel
            manifest["images"].append({"file": rel, "bytes": p.stat().st_size})
        elif ext in VIDEO_EXTS:
            manifest["videos"].append({"file": rel, "bytes": p.stat().st_size})
        elif ext in DATA_EXTS:
            manifest["data_files"].append({"file": rel, "bytes": p.stat().st_size})
        elif ext in DOC_EXTS:
            manifest["documents"].append({"file": rel, "bytes": p.stat().st_size})

    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "evidence_manifest.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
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
    parser = argparse.ArgumentParser(description="ReDocS multimodal evidence scanner & video-frame extractor")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_scan = sub.add_parser("scan", help="Scan folder or extract ZIP and build evidence_manifest.json")
    p_scan.add_argument("source", help="Directory or .zip archive")
    p_scan.add_argument("--out-dir", default=None, help="Output folder for extracted files & manifest")

    p_vid = sub.add_parser("extract-frames", help="Extract crisp still frames from a lab video via ffmpeg")
    p_vid.add_argument("video", help="Path to video file (.mp4)")
    p_vid.add_argument("--out-dir", required=True, help="Directory to save extracted PNG frames")
    p_vid.add_argument("--timestamps", nargs="+", required=True, help="Timestamps e.g. 00:00:05 00:00:18")

    args = parser.parse_args()
    if args.cmd == "scan":
        sys.exit(cmd_scan(Path(args.source).resolve(), Path(args.out_dir).resolve() if args.out_dir else None))
    elif args.cmd == "extract-frames":
        sys.exit(cmd_extract_frames(Path(args.video).resolve(), Path(args.out_dir).resolve(), args.timestamps))


if __name__ == "__main__":
    main()
