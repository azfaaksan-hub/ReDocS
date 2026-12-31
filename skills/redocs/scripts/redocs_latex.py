"""ReDocS LaTeX / Overleaf Adapter — Generates clean .tex and .bib from structured report specs."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LATEX_SPECIALS = {
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


def escape_latex(text: str) -> str:
    out = []
    for ch in str(text):
        if ch == "\\":
            out.append(r"\textbackslash{}")
        else:
            out.append(LATEX_SPECIALS.get(ch, ch))
    return "".join(out)


def build_latex_from_spec(spec: dict, out_tex: Path, preset: str = "academic") -> dict:
    """Emit clean .tex (and optional .bib) from the same structured report spec used by DocForge."""
    out_tex.parent.mkdir(parents=True, exist_ok=True)
    doc_class = "IEEEtran" if preset == "ieee" else "article"
    class_opts = "[conference]" if preset == "ieee" else "[12pt,a4paper]"

    title = escape_latex(spec.get("title", "Practical Laboratory Report"))
    author = escape_latex(spec.get("author", "ReDocS Author"))
    course = escape_latex(spec.get("course", ""))

    lines = [
        f"\\documentclass{class_opts}{{{doc_class}}}",
        r"\usepackage[utf8]{inputenc}",
        r"\usepackage[T1]{fontenc}",
        r"\usepackage[margin=2.5cm]{geometry}" if preset != "ieee" else "% IEEEtran margins",
        r"\usepackage{booktabs}",
        r"\usepackage{graphicx}",
        r"\usepackage{amsmath}",
        r"\usepackage[labelfont=bf]{caption}",
        f"\\title{{{title}}}",
        f"\\author{{{author}" + (f" \\\\ \\small {course}" if course else "") + "}",
        r"\date{\today}",
        r"\begin{document}",
        r"\maketitle",
        "",
    ]

    if spec.get("abstract"):
        lines.extend([r"\begin{abstract}", escape_latex(spec["abstract"]), r"\end{abstract}", ""])

    # Pre-Lab specific fields if provided
    if spec.get("objectives"):
        lines.append(r"\section{Objectives}")
        lines.append(r"\begin{enumerate}")
        for obj in spec["objectives"]:
            lines.append(f"  \\item {escape_latex(obj)}")
        lines.append(r"\end{enumerate}")
        lines.append("")

    if spec.get("theory"):
        lines.extend([r"\section{Theoretical Background}", escape_latex(spec["theory"]), ""])

    if spec.get("procedure"):
        lines.append(r"\section{Apparatus and Procedure}")
        lines.append(r"\begin{enumerate}")
        for step in spec["procedure"]:
            lines.append(f"  \\item {escape_latex(step)}")
        lines.append(r"\end{enumerate}")
        lines.append("")

    if spec.get("observation_columns"):
        cols = spec["observation_columns"]
        n_blank = int(spec.get("observation_blank_rows", 5))
        col_spec = "l" * len(cols)
        lines.extend(
            [
                r"\section{Observation Worksheet}",
                r"\begin{table}[htbp]",
                r"\centering",
                r"\caption{Pre-lab blank observation table.}",
                f"\\begin{{tabular}}{{{col_spec}}}",
                r"\toprule",
                " & ".join(escape_latex(c) for c in cols) + r" \\",
                r"\midrule",
            ]
        )
        for idx in range(1, n_blank + 1):
            cells = [str(idx)] + [r"\hspace{2.2cm}" for _ in cols[1:]]
            lines.append(" & ".join(cells) + r" \\")
        lines.extend([r"\bottomrule", r"\end{tabular}", r"\end{table}", ""])

    for sec in spec.get("sections", []):
        heading = escape_latex(sec.get("heading", "Section"))
        lines.append(f"\\section{{{heading}}}")
        body = sec.get("body", "")
        if isinstance(body, list):
            for para in body:
                lines.extend([escape_latex(para), ""])
        elif body:
            lines.extend([escape_latex(body), ""])

        for tbl in sec.get("tables", []):
            headers = tbl.get("headers", [])
            rows = tbl.get("rows", [])
            if headers:
                col_spec = "c" * len(headers)
                lines.extend(
                    [
                        r"\begin{table}[htbp]",
                        r"\centering",
                        f"\\caption{{{escape_latex(tbl.get('description', 'Measurement data.'))}}}",
                        f"\\begin{{tabular}}{{{col_spec}}}",
                        r"\toprule",
                        " & ".join(escape_latex(h) for h in headers) + r" \\",
                        r"\midrule",
                    ]
                )
                for r in rows:
                    lines.append(" & ".join(escape_latex(v) for v in r) + r" \\")
                lines.extend([r"\bottomrule", r"\end{tabular}", r"\end{table}", ""])

    bib_path = None
    refs = spec.get("references", [])
    if refs:
        bib_path = out_tex.with_suffix(".bib")
        bib_entries = []
        lines.append(r"\nocite{*}")
        for idx, ref in enumerate(refs, 1):
            if isinstance(ref, dict):
                key = ref.get("key", f"ref{idx}")
                author_r = ref.get("author", "Unknown")
                title_r = ref.get("title", ref.get("raw", "Reference"))
                year_r = ref.get("year", "2025")
                bib_entries.append(
                    f"@misc{{{key},\n  author = {{{author_r}}},\n  title = {{{title_r}}},\n  year = {{{year_r}}}\n}}\n"
                )
            else:
                bib_entries.append(f"@misc{{ref{idx},\n  note = {{{escape_latex(str(ref))}}}\n}}\n")
        bib_path.write_text("\n".join(bib_entries), encoding="utf-8")
        lines.extend([r"\bibliographystyle{plain}", f"\\bibliography{{{bib_path.stem}}}", ""])

    lines.append(r"\end{document}")
    out_tex.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"latex": str(out_tex), "bib": str(bib_path) if bib_path else None}


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS LaTeX / Overleaf Adapter")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_b = sub.add_parser("build", help="Generate .tex (and .bib) from a structured spec JSON")
    p_b.add_argument("spec_json", help="Input JSON spec file")
    p_b.add_argument("--out", required=True, help="Output .tex path")
    p_b.add_argument("--preset", choices=("academic", "ieee", "springer"), default="academic")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    res = build_latex_from_spec(spec, Path(args.out).resolve(), preset=args.preset)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    sys.exit(0)


if __name__ == "__main__":
    main()
