"""ReDocS Revision — OOXML Word Track Changes (<w:ins>/<w:del>) & Response-to-Reviewer matrix generator."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def _make_run_element(text: str, deleted: bool = False) -> OxmlElement:
    r = OxmlElement("w:r")
    t = OxmlElement("w:delText" if deleted else "w:t")
    if text.startswith(" ") or text.endswith(" "):
        t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def _apply_tracked_replacement_to_paragraph(p, find_str: str, repl_str: str, author: str, date_iso: str, rev_id: int) -> tuple[bool, int]:
    full = p.text
    pos = full.find(find_str)
    if pos < 0:
        return False, rev_id

    before = full[:pos]
    after = full[pos + len(find_str) :]

    # Clear existing runs while preserving paragraph properties (<w:pPr>)
    p_el = p._p
    for child in list(p_el):
        if child.tag != qn("w:pPr"):
            p_el.remove(child)

    if before:
        p_el.append(_make_run_element(before, deleted=False))

    del_el = OxmlElement("w:del")
    del_el.set(qn("w:id"), str(rev_id))
    del_el.set(qn("w:author"), author)
    del_el.set(qn("w:date"), date_iso)
    del_el.append(_make_run_element(find_str, deleted=True))
    p_el.append(del_el)
    rev_id += 1

    if repl_str:
        ins_el = OxmlElement("w:ins")
        ins_el.set(qn("w:id"), str(rev_id))
        ins_el.set(qn("w:author"), author)
        ins_el.set(qn("w:date"), date_iso)
        ins_el.append(_make_run_element(repl_str, deleted=False))
        p_el.append(ins_el)
        rev_id += 1

    if after:
        p_el.append(_make_run_element(after, deleted=False))

    return True, rev_id


def apply_track_changes(
    original_docx: Path,
    revision_plan: dict,
    out_docx: Path,
    response_md_out: Path | None = None,
) -> dict:
    doc = Document(str(original_docx))
    author = revision_plan.get("author", "ReDocS Revision Specialist")
    date_iso = revision_plan.get("date") or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    edits = revision_plan.get("edits", [])

    rev_id = 1
    applied = 0
    unmatched: list[str] = []
    matrix_rows: list[str] = [
        "# Response to Reviewer / Lecturer Feedback Matrix",
        "",
        "| # | Reviewer / Lecturer Comment | Change Applied (Track Changes) | Author Response |",
        "| :-: | :--- | :--- | :--- |",
    ]

    for idx, edit in enumerate(edits, 1):
        find_str = edit["find"]
        repl_str = edit.get("replace", "")
        hit = False
        for p in doc.paragraphs:
            ok, rev_id = _apply_tracked_replacement_to_paragraph(p, find_str, repl_str, author, date_iso, rev_id)
            if ok:
                hit = True
                applied += 1
                break
        if not hit:
            for tbl in doc.tables:
                for row in tbl.rows:
                    for cell in row.cells:
                        for p in cell.paragraphs:
                            ok, rev_id = _apply_tracked_replacement_to_paragraph(
                                p, find_str, repl_str, author, date_iso, rev_id
                            )
                            if ok:
                                hit = True
                                applied += 1
                                break
                        if hit:
                            break
                    if hit:
                        break
                if hit:
                    break
        if not hit:
            unmatched.append(find_str)

        comment_txt = edit.get("reviewer_comment", "Revision requested")
        resp_txt = edit.get("author_response", "Updated with Track Changes." if hit else "Target text not found.")
        change_desc = f"`{find_str}` -> `{repl_str}`" if hit else f"*(Unmatched: `{find_str}`)*"
        matrix_rows.append(f"| {idx} | {comment_txt} | {change_desc} | {resp_txt} |")

    out_docx.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_docx))

    if response_md_out:
        response_md_out.parent.mkdir(parents=True, exist_ok=True)
        response_md_out.write_text("\n".join(matrix_rows) + "\n", encoding="utf-8")

    return {
        "original": str(original_docx),
        "revised_docx": str(out_docx),
        "response_matrix": str(response_md_out) if response_md_out else None,
        "applied": applied,
        "unmatched": unmatched,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS OOXML Word Track Changes Revision Builder")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_app = sub.add_parser("apply", help="Apply revision_plan.json as Word Track Changes (<w:ins>/<w:del>)")
    p_app.add_argument("original_docx", help="Original .docx draft")
    p_app.add_argument("revision_plan_json", help="JSON revision plan")
    p_app.add_argument("--out", required=True, help="Output .docx with Track Changes")
    p_app.add_argument("--response-md", default=None, help="Optional Response_to_Reviewer.md output path")
    args = parser.parse_args()

    plan = json.loads(Path(args.revision_plan_json).read_text(encoding="utf-8"))
    res = apply_track_changes(
        Path(args.original_docx).resolve(),
        plan,
        Path(args.out).resolve(),
        Path(args.response_md).resolve() if args.response_md else None,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    sys.exit(0 if not res["unmatched"] else 1)


if __name__ == "__main__":
    main()
