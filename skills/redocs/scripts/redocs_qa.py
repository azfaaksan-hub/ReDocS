"""ReDocS VisualGuard — Deterministic PDF & DOCX visual and academic convention QA."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import fitz
from docx import Document

CAPTION_RE = re.compile(r"^(Gambar|Tabel|Figure|Table|Lampiran|Appendix)\s+[A-Za-z0-9.]+\.")
INTEXT_CITE_RE = re.compile(r"(\[[0-9,\s–-]+\]|\([A-Z][A-Za-z]+(?:\s+et\s+al\.)?,\s*\d{4}\))")
HEADING_RE = re.compile(r"^(BAB\s+[IVX0-9]+|CHAPTER\s+\d+|\d+\.\d+\.?\s+[A-Z])")


def audit_pdf_and_docx(
    pdf_path: Path,
    docx_path: Path | None = None,
    render_dir: Path | None = None,
    forbid_in_text_citations: bool = False,
    check_bold_prefix_captions: bool = False,
    check_orphan_headings: bool = False,
) -> dict:
    doc_pdf = fitz.open(str(pdf_path))
    pages_report = []
    warnings: list[str] = []
    font_counts: dict[str, int] = {}

    if render_dir:
        render_dir.mkdir(parents=True, exist_ok=True)

    for idx, page in enumerate(doc_pdf, 1):
        txt = page.get_text("text").strip()
        imgs = len(page.get_images())
        lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
        pages_report.append({"page": idx, "chars": len(txt), "images": imgs, "preview": txt[:90].replace("\n", " ")})

        if len(txt) < 10 and imgs == 0:
            warnings.append(f"Blank page detected at P{idx:02d}")
        if check_orphan_headings and lines and HEADING_RE.match(lines[-1]):
            warnings.append(f"Potential orphan heading at bottom of P{idx:02d}: '{lines[-1][:60]}'")

        for blk in page.get_text("dict").get("blocks", []):
            for ln in blk.get("lines", []):
                for sp in ln.get("spans", []):
                    fn = sp.get("font", "unknown")
                    font_counts[fn] = font_counts.get(fn, 0) + len(sp.get("text", ""))

        if render_dir:
            page.get_pixmap(dpi=150).save(str(render_dir / f"{pdf_path.stem}_p{idx:02d}.png"))

    docx_checks = {"captions_checked": 0, "captions_passed": 0, "in_text_citations": 0}
    if docx_path and docx_path.exists():
        d = Document(str(docx_path))
        in_refs = False
        for p in d.paragraphs:
            t = p.text.strip()
            if not t:
                continue
            if t.upper().startswith(("DAFTAR PUSTAKA", "REFERENSI", "REFERENCES")):
                in_refs = True
                continue
            if check_bold_prefix_captions and CAPTION_RE.match(t):
                docx_checks["captions_checked"] += 1
                runs = [r for r in p.runs if r.text.strip()]
                if len(runs) >= 2 and bool(runs[0].bold) and not bool(runs[-1].bold):
                    docx_checks["captions_passed"] += 1
                else:
                    warnings.append(f"Caption does not follow bold-prefix-only rule: '{t[:60]}'")
            if forbid_in_text_citations and not in_refs and INTEXT_CITE_RE.search(t):
                docx_checks["in_text_citations"] += 1
                warnings.append(f"In-text citation detected: '{t[:70]}'")

    top_fonts = sorted(font_counts.items(), key=lambda kv: -kv[1])[:5]
    return {
        "pdf": str(pdf_path),
        "total_pages": len(doc_pdf),
        "top_fonts": top_fonts,
        "pages": pages_report,
        "docx_checks": docx_checks,
        "warnings": warnings,
        "passed": len(warnings) == 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS VisualGuard PDF/DOCX QA Auditor")
    parser.add_argument("pdf", help="Path to PDF file")
    parser.add_argument("--docx", default=None, help="Optional paired .docx path")
    parser.add_argument("--render-dir", default=None, help="Optional directory to render PNG previews")
    parser.add_argument("--forbid-in-text-citations", action="store_true")
    parser.add_argument("--check-bold-prefix-captions", action="store_true")
    parser.add_argument("--check-orphan-headings", action="store_true")
    args = parser.parse_args()

    report = audit_pdf_and_docx(
        Path(args.pdf).resolve(),
        Path(args.docx).resolve() if args.docx else None,
        Path(args.render_dir).resolve() if args.render_dir else None,
        args.forbid_in_text_citations,
        args.check_bold_prefix_captions,
        args.check_orphan_headings,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(0 if report["passed"] else 1)


if __name__ == "__main__":
    main()
