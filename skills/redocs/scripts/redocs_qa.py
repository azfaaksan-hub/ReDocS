"""ReDocS VisualGuard — Deterministic PDF/DOCX QA, cross-consistency verifier & rubric readiness grader."""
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


def _extract_docx_full_text(docx_path: Path) -> str:
    d = Document(str(docx_path))
    chunks = [p.text for p in d.paragraphs if p.text.strip()]
    for tbl in d.tables:
        for row in tbl.rows:
            chunks.append(" ".join(c.text.strip() for c in row.cells))
    return "\n".join(chunks)


def check_metrics_consistency(full_text: str, metrics: dict) -> dict:
    checked = 0
    matched: list[str] = []
    missing: list[str] = []

    def _flatten(prefix: str, obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                _flatten(f"{prefix}.{k}" if prefix else k, v)
        elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
            nonlocal checked
            checked += 1
            candidates = {str(obj)}
            if isinstance(obj, float):
                candidates.update({f"{obj:.1f}", f"{obj:.2f}", f"{obj:.3f}", f"{obj:.2f}".replace(".", ",")})
            if any(cand in full_text for cand in candidates):
                matched.append(f"{prefix}={obj}")
            else:
                missing.append(f"{prefix}={obj}")

    _flatten("", metrics)
    return {
        "checked": checked,
        "matched": matched,
        "missing": missing,
        "passed": len(missing) == 0,
    }


def evaluate_rubric(
    full_text: str,
    rubric: dict,
    warnings: list[str],
    docx_checks: dict,
    metrics_consistency: dict | None,
) -> dict:
    score = 100
    breakdown: list[dict] = []
    fixes: list[str] = []
    upper_text = full_text.upper()

    req_headings = rubric.get("required_headings", [])
    if req_headings:
        missing_h = [h for h in req_headings if h.upper() not in upper_text]
        if missing_h:
            pen = min(40, 10 * len(missing_h))
            score -= pen
            fixes.append(f"Add missing required heading(s): {', '.join(missing_h)}")
            breakdown.append({"criterion": "required_headings", "passed": False, "penalty": pen})
        else:
            breakdown.append({"criterion": "required_headings", "passed": True, "penalty": 0})

    if rubric.get("require_bold_prefix_captions"):
        cc, cp = docx_checks.get("captions_checked", 0), docx_checks.get("captions_passed", 0)
        ok = cp == cc
        if not ok:
            score -= 15
            fixes.append("Fix figure/table captions to use bold prefix only (e.g., '**Figure 1.** Description').")
        breakdown.append({"criterion": "bold_prefix_captions", "passed": ok, "penalty": 0 if ok else 15})

    if rubric.get("forbid_in_text_citations"):
        cites = docx_checks.get("in_text_citations", 0)
        ok = cites == 0
        if not ok:
            score -= 15
            fixes.append("Remove inline citations from body prose and keep references in Daftar Pustaka / References.")
        breakdown.append({"criterion": "citation_style", "passed": ok, "penalty": 0 if ok else 15})

    if metrics_consistency is not None:
        ok = metrics_consistency["passed"]
        if not ok:
            score -= 20
            fixes.append(f"Sync missing metric value(s) in prose/tables: {', '.join(metrics_consistency['missing'])}")
        breakdown.append({"criterion": "metrics_cross_consistency", "passed": ok, "penalty": 0 if ok else 20})

    layout_warns = [w for w in warnings if "Blank page" in w or "orphan heading" in w]
    if layout_warns:
        pen = min(20, 10 * len(layout_warns))
        score -= pen
        fixes.extend(layout_warns)
        breakdown.append({"criterion": "page_layout_cleanliness", "passed": False, "penalty": pen})
    else:
        breakdown.append({"criterion": "page_layout_cleanliness", "passed": True, "penalty": 0})

    return {
        "readiness_score": max(0, score),
        "breakdown": breakdown,
        "actionable_fixes": fixes,
    }


def audit_pdf_and_docx(
    pdf_path: Path | None,
    docx_path: Path | None = None,
    render_dir: Path | None = None,
    forbid_in_text_citations: bool = False,
    check_bold_prefix_captions: bool = False,
    check_orphan_headings: bool = False,
    metrics_path: Path | None = None,
    rubric_path: Path | None = None,
) -> dict:
    pages_report = []
    warnings: list[str] = []
    font_counts: dict[str, int] = {}
    full_text_parts: list[str] = []
    total_pages = 0

    if pdf_path and pdf_path.exists():
        doc_pdf = fitz.open(str(pdf_path))
        total_pages = len(doc_pdf)
        if render_dir:
            render_dir.mkdir(parents=True, exist_ok=True)

        for idx, page in enumerate(doc_pdf, 1):
            txt = page.get_text("text").strip()
            full_text_parts.append(txt)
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
        full_text_parts.append(_extract_docx_full_text(docx_path))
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

    combined_text = "\n".join(full_text_parts)
    metrics_consistency = None
    if metrics_path and metrics_path.exists():
        metrics_data = json.loads(metrics_path.read_text(encoding="utf-8"))
        metrics_consistency = check_metrics_consistency(combined_text, metrics_data)
        if not metrics_consistency["passed"]:
            warnings.append(f"Metrics cross-consistency mismatch: missing {metrics_consistency['missing']}")

    rubric_eval = None
    if rubric_path and rubric_path.exists():
        rubric_data = json.loads(rubric_path.read_text(encoding="utf-8"))
        rubric_eval = evaluate_rubric(combined_text, rubric_data, warnings, docx_checks, metrics_consistency)

    top_fonts = sorted(font_counts.items(), key=lambda kv: -kv[1])[:5]
    result = {
        "pdf": str(pdf_path) if pdf_path else None,
        "total_pages": total_pages,
        "top_fonts": top_fonts,
        "pages": pages_report,
        "docx_checks": docx_checks,
        "warnings": warnings,
        "passed": len(warnings) == 0,
    }
    if metrics_consistency is not None:
        result["metrics_consistency"] = metrics_consistency
    if rubric_eval is not None:
        result["rubric_evaluation"] = rubric_eval
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS VisualGuard PDF/DOCX QA Auditor & Rubric Grader")
    parser.add_argument("pdf", nargs="?", default=None, help="Path to PDF file (optional if --docx is given)")
    parser.add_argument("--docx", default=None, help="Optional paired .docx path")
    parser.add_argument("--render-dir", default=None, help="Optional directory to render PNG previews")
    parser.add_argument("--forbid-in-text-citations", action="store_true")
    parser.add_argument("--check-bold-prefix-captions", action="store_true")
    parser.add_argument("--check-orphan-headings", action="store_true")
    parser.add_argument("--metrics", default=None, help="Optional metrics.json for table/prose cross-consistency check")
    parser.add_argument("--rubric", default=None, help="Optional rubric.json for readiness self-grading (0-100)")
    args = parser.parse_args()

    report = audit_pdf_and_docx(
        Path(args.pdf).resolve() if args.pdf else None,
        Path(args.docx).resolve() if args.docx else None,
        Path(args.render_dir).resolve() if args.render_dir else None,
        args.forbid_in_text_citations,
        args.check_bold_prefix_captions,
        args.check_orphan_headings,
        Path(args.metrics).resolve() if args.metrics else None,
        Path(args.rubric).resolve() if args.rubric else None,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(0 if report["passed"] else 1)


if __name__ == "__main__":
    main()
