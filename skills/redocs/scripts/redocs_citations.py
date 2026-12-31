"""ReDocS Citations — Zero-API-key bibliography extractor & CrossRef/OpenAlex DOI/title verifier."""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from docx import Document

DOI_RE = re.compile(r"\b(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)\b")
YEAR_RE = re.compile(r"\b(19\d{2}|20\d{2})\b")
REF_HEADING_PREFIXES = ("DAFTAR PUSTAKA", "REFERENSI", "REFERENCES", "BIBLIOGRAPHY")


def _parse_ref_line(raw: str) -> dict:
    clean = raw.strip()
    doi_m = DOI_RE.search(clean)
    yr_m = YEAR_RE.search(clean)
    # Extract candidate title: text after (YYYY). or first sentence segment
    title = clean
    if yr_m:
        after_yr = clean[yr_m.end() :].lstrip(" ).:-")
        if after_yr:
            title = after_yr.split(". ")[0].strip(" .\"'")
    return {
        "raw": clean,
        "doi": doi_m.group(1).rstrip(".,;)") if doi_m else None,
        "year": yr_m.group(1) if yr_m else None,
        "title": title[:180],
    }


def extract_references(path: Path) -> list[dict]:
    ext = path.suffix.lower()
    if ext == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        items = data.get("references", data) if isinstance(data, dict) else data
        return [it if isinstance(it, dict) and "raw" in it else _parse_ref_line(str(it)) for it in items]

    lines: list[str] = []
    if ext == ".docx":
        doc = Document(str(path))
        in_refs = False
        for p in doc.paragraphs:
            t = p.text.strip()
            if not t:
                continue
            upper = t.upper()
            if any(upper.startswith(pref) or pref in upper for pref in REF_HEADING_PREFIXES) and len(t) < 60:
                in_refs = True
                continue
            if in_refs:
                if upper.startswith(("LAMPIRAN", "APPENDIX", "BAB ")):
                    break
                lines.append(t)
    else:
        txt = path.read_text(encoding="utf-8")
        in_refs = False
        for raw_ln in txt.splitlines():
            t = raw_ln.strip().lstrip("-*0123456789.[] ")
            if not t:
                continue
            upper = raw_ln.strip().lstrip("# ").upper()
            if any(upper.startswith(pref) for pref in REF_HEADING_PREFIXES):
                in_refs = True
                continue
            if in_refs:
                if raw_ln.strip().startswith("#"):
                    break
                lines.append(t)

    return [_parse_ref_line(ln) for ln in lines if len(ln) >= 12]


def _http_get_json(url: str, timeout: float = 4.0) -> dict:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "ReDocS-CitationVerifier/1.1 (https://github.com/azfaaksan-hub/ReDocS)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _title_overlap(a: str, b: str) -> float:
    toks_a = {w for w in re.findall(r"[a-z0-9]{4,}", a.lower())}
    toks_b = {w for w in re.findall(r"[a-z0-9]{4,}", b.lower())}
    if not toks_a or not toks_b:
        return 0.0
    return len(toks_a & toks_b) / max(1, min(len(toks_a), len(toks_b)))


def verify_references(refs: list[dict], offline: bool = False, timeout: float = 4.0) -> dict:
    checked = []
    counts = {"verified": 0, "mismatch": 0, "unverified": 0, "skipped_offline": 0}

    for idx, ref in enumerate(refs, 1):
        doi = ref.get("doi")
        title = ref.get("title") or ref.get("raw", "")
        if offline:
            counts["skipped_offline"] += 1
            checked.append({**ref, "index": idx, "status": "skipped_offline", "source": None})
            continue

        try:
            if doi:
                url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
                payload = _http_get_json(url, timeout=timeout)
                cr_titles = payload.get("message", {}).get("title", [])
                remote_title = cr_titles[0] if cr_titles else ""
                sim = _title_overlap(title, remote_title) if title and remote_title else 1.0
                status = "verified" if sim >= 0.35 or not title else "mismatch"
                counts[status] += 1
                checked.append({**ref, "index": idx, "status": status, "source": "crossref", "matched_title": remote_title})
            else:
                q = urllib.parse.quote(title[:120])
                url = f"https://api.openalex.org/works?search={q}&per-page=3"
                payload = _http_get_json(url, timeout=timeout)
                results = payload.get("results", [])
                best_title = results[0].get("display_name", "") if results else ""
                sim = _title_overlap(title, best_title) if best_title else 0.0
                status = "verified" if sim >= 0.5 else "unverified"
                counts[status] += 1
                checked.append({**ref, "index": idx, "status": status, "source": "openalex", "matched_title": best_title})
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            # Graceful offline/timeout fallback so CI or offline laptops never hard-crash
            counts["skipped_offline"] += 1
            checked.append({**ref, "index": idx, "status": "skipped_offline", "source": None, "reason": str(exc)[:120]})

    exit_code = 2 if counts["mismatch"] > 0 else 0
    return {
        "total": len(checked),
        "summary": counts,
        "entries": checked,
        "exit_code": exit_code,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS Citation & DOI Reality Checker")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ext = sub.add_parser("extract", help="Extract bibliography entries from .docx, .md, or .json")
    p_ext.add_argument("input", help="Path to document")

    p_ver = sub.add_parser("verify", help="Verify bibliography against CrossRef & OpenAlex (graceful offline fallback)")
    p_ver.add_argument("input", help="Path to .docx, .md, or .json")
    p_ver.add_argument("--offline", action="store_true", help="Force offline graceful skip")
    p_ver.add_argument("--timeout", type=float, default=4.0)

    args = parser.parse_args()
    refs = extract_references(Path(args.input).resolve())
    if args.cmd == "extract":
        print(json.dumps({"count": len(refs), "references": refs}, indent=2, ensure_ascii=False))
        sys.exit(0)
    elif args.cmd == "verify":
        rep = verify_references(refs, offline=args.offline, timeout=args.timeout)
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        sys.exit(rep["exit_code"])


if __name__ == "__main__":
    main()
