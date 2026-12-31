"""ReDocS DocForge — Cross-platform DOCX/PDF/LaTeX builder, Pre-Lab generator, style-profile loader & batch runner."""
from __future__ import annotations

import argparse
import contextlib
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt

import redocs_hygiene as hygiene
import redocs_latex as latex_mod
from redocs_setup import detect_pdf_engine, normalize_outputs

def _resolve_assets_dir() -> Path:
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        cand = Path(meipass).resolve() / "skills" / "redocs" / "assets"
        if cand.exists():
            return cand
    return Path(__file__).resolve().parents[1] / "assets"


ASSETS_DIR = _resolve_assets_dir()
STYLE_PROFILES_DIR = ASSETS_DIR / "style-profiles"


@contextlib.contextmanager
def zipfile_open_xml(docx_path: Path, member: str):
    with zipfile.ZipFile(docx_path, "r") as zf:
        yield zf.read(member).decode("utf-8", errors="ignore")


def load_style_profile(style_profile: str | Path | dict | None) -> dict | None:
    if style_profile is None:
        return None
    if isinstance(style_profile, dict):
        return style_profile
    p = Path(style_profile)
    if p.is_file():
        return json.loads(p.read_text(encoding="utf-8"))
    preset = STYLE_PROFILES_DIR / f"{style_profile}.json"
    if preset.is_file():
        return json.loads(preset.read_text(encoding="utf-8"))
    raise FileNotFoundError(f"Style profile not found: {style_profile}")


def configure_page(
    doc: Document,
    template: str = "academic-standard",
    style_profile: str | Path | dict | None = None,
) -> str:
    """Configure A4 margins & base font for built-in templates or style-profile.json; returns font name."""
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)

    prof = load_style_profile(style_profile)
    if prof:
        m = prof.get("margins_cm", {})
        sec.top_margin = Cm(float(m.get("top", 3.0)))
        sec.bottom_margin = Cm(float(m.get("bottom", 3.0)))
        sec.left_margin = Cm(float(m.get("left", 4.0)))
        sec.right_margin = Cm(float(m.get("right", 3.0)))
        font_name = str(prof.get("font_family", "Times New Roman"))
        base_pt = float(prof.get("base_font_pt", 12.0))
    elif template == "compact-engineering":
        sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = (
            Cm(2.0), Cm(2.0), Cm(2.0), Cm(2.0)
        )
        font_name, base_pt = "Arial", 10.0
    elif template == "kti-paper":
        sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = (
            Cm(3.0), Cm(3.0), Cm(3.0), Cm(3.0)
        )
        font_name, base_pt = "Times New Roman", 12.0
    elif template == "prelab-worksheet":
        sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = (
            Cm(2.5), Cm(2.5), Cm(3.0), Cm(2.5)
        )
        font_name, base_pt = "Times New Roman", 11.5
    else:  # academic-standard
        sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = (
            Cm(3.0), Cm(3.0), Cm(4.0), Cm(3.0)
        )
        font_name, base_pt = "Times New Roman", 12.0

    normal = doc.styles["Normal"]
    normal.font.name = font_name
    normal.font.size = Pt(base_pt)
    return font_name


def add_heading_chapter(doc: Document, text: str, font_name: str = "Times New Roman", page_break: bool = False) -> None:
    if page_break:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p._p.get_or_add_pPr()
    kn = OxmlElement("w:keepNext")
    kn.set(qn("w:val"), "1")
    pPr.append(kn)
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), "180")
    sp.set(qn("w:after"), "120")
    sp.set(qn("w:line"), "276")
    sp.set(qn("w:lineRule"), "auto")
    pPr.append(sp)
    r = p.add_run(text)
    r.font.name = font_name
    r.font.size = Pt(14)
    r.bold = True


def add_subheading(doc: Document, text: str, font_name: str = "Times New Roman") -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pPr = p._p.get_or_add_pPr()
    kn = OxmlElement("w:keepNext")
    kn.set(qn("w:val"), "1")
    pPr.append(kn)
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), "140")
    sp.set(qn("w:after"), "60")
    sp.set(qn("w:line"), "276")
    sp.set(qn("w:lineRule"), "auto")
    pPr.append(sp)
    r = p.add_run(text)
    r.font.name = font_name
    r.font.size = Pt(12)
    r.bold = True


def add_body_para(doc: Document, text: str, font_name: str = "Times New Roman", size_pt: float = 12.0, indent_cm: float = 1.0) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pPr = p._p.get_or_add_pPr()
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), "0")
    sp.set(qn("w:after"), "100")
    sp.set(qn("w:line"), "360")
    sp.set(qn("w:lineRule"), "auto")
    pPr.append(sp)
    if indent_cm > 0:
        ind = OxmlElement("w:ind")
        ind.set(qn("w:firstLine"), str(int(indent_cm * 567)))
        pPr.append(ind)
    r = p.add_run(text)
    r.font.name = font_name
    r.font.size = Pt(size_pt)


def add_bold_prefix_caption(doc: Document, prefix: str, description: str, font_name: str = "Times New Roman", keep_next: bool = False) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p._p.get_or_add_pPr()
    if keep_next:
        kn = OxmlElement("w:keepNext")
        kn.set(qn("w:val"), "1")
        pPr.append(kn)
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), "100" if keep_next else "60")
    sp.set(qn("w:after"), "60" if keep_next else "140")
    sp.set(qn("w:line"), "260")
    sp.set(qn("w:lineRule"), "auto")
    pPr.append(sp)
    r1 = p.add_run(prefix.strip())
    r1.font.name = font_name
    r1.font.size = Pt(10.5)
    r1.bold = True
    r2 = p.add_run(" " + description.strip())
    r2.font.name = font_name
    r2.font.size = Pt(10.5)
    r2.bold = False


def add_figure_with_caption(doc: Document, image_path: Path, prefix: str, description: str, width_in: float = 5.2, font_name: str = "Times New Roman") -> None:
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p_img._p.get_or_add_pPr()
    kn = OxmlElement("w:keepNext")
    kn.set(qn("w:val"), "1")
    pPr.append(kn)
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), "100")
    sp.set(qn("w:after"), "40")
    pPr.append(sp)
    p_img.add_run().add_picture(str(image_path), width=Inches(width_in))
    add_bold_prefix_caption(doc, prefix, description, font_name=font_name, keep_next=False)


def add_styled_table(
    doc: Document,
    headers: list[str],
    rows: list[list[str]],
    prefix: str,
    description: str,
    font_name: str = "Times New Roman",
) -> None:
    add_bold_prefix_caption(doc, prefix, description, font_name=font_name, keep_next=True)
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    tblPr = tbl._tbl.tblPr
    tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            '<w:top w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
            '<w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
            '<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            "</w:tblBorders>"
        )
    )

    hdr_row = tbl.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    for tag in ("w:tblHeader", "w:cantSplit"):
        el = OxmlElement(tag)
        el.set(qn("w:val"), "1")
        trPr.append(el)
    for cell, htxt in zip(hdr_row.cells, headers):
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="E2E8F0" w:val="clear"/>'))
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(htxt)
        r.font.name = font_name
        r.font.size = Pt(10)
        r.bold = True

    for r_idx, r_vals in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        cs = OxmlElement("w:cantSplit")
        cs.set(qn("w:val"), "1")
        row._tr.get_or_add_trPr().append(cs)
        bg = "FFFFFF" if r_idx % 2 == 0 else "F8FAFC"
        for cell, val in zip(row.cells, r_vals):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg}" w:val="clear"/>'))
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(str(val))
            r.font.name = font_name
            r.font.size = Pt(10)


def convert_docx_to_pdf(docx_path: Path, pdf_path: Path | None = None) -> Path:
    pdf_out = pdf_path or docx_path.with_suffix(".pdf")
    eng = detect_pdf_engine()
    pref = eng.get("preferred")
    if pref == "wordcraft_cli":
        subprocess.run([eng["wordcraft_cli"], "convert", str(docx_path), str(pdf_out), "--strict"], check=True)
        return pdf_out
    if pref == "libreoffice":
        subprocess.run(
            [eng["libreoffice"], "--headless", "--convert-to", "pdf", "--outdir", str(pdf_out.parent), str(docx_path)],
            check=True,
        )
        expected = pdf_out.parent / (docx_path.stem + ".pdf")
        if expected.resolve() != pdf_out.resolve() and expected.exists():
            shutil.move(str(expected), str(pdf_out))
        return pdf_out
    if pref == "docx2pdf":
        from docx2pdf import convert as d2p_convert
        d2p_convert(str(docx_path), str(pdf_out))
        return pdf_out
    raise RuntimeError("No PDF conversion engine found. Install LibreOffice (soffice), WordCraft CLI, or docx2pdf.")


def _populate_docx_from_spec(
    doc: Document,
    spec: dict,
    mode: str,
    font_name: str,
    base_pt: float = 12.0,
) -> None:
    title = spec.get("title", "PRACTICAL LABORATORY REPORT")
    add_heading_chapter(doc, title, font_name)
    meta_parts = [p for p in (spec.get("course"), spec.get("author"), spec.get("institution")) if p]
    if meta_parts:
        add_body_para(doc, " | ".join(meta_parts), font_name, size_pt=base_pt, indent_cm=0.0)

    if mode == "prelab" or spec.get("objectives") or spec.get("observation_columns"):
        if spec.get("objectives"):
            add_subheading(doc, "1. Objectives / Tujuan Praktikum", font_name)
            for idx, obj in enumerate(spec["objectives"], 1):
                add_body_para(doc, f"{idx}. {obj}", font_name, size_pt=base_pt, indent_cm=0.0)
        if spec.get("theory"):
            add_subheading(doc, "2. Concise Theoretical Background / Dasar Teori Singkat", font_name)
            add_body_para(doc, spec["theory"], font_name, size_pt=base_pt)
        if spec.get("procedure"):
            add_subheading(doc, "3. Apparatus & Procedure / Alat dan Prosedur", font_name)
            for idx, step in enumerate(spec["procedure"], 1):
                add_body_para(doc, f"{idx}. {step}", font_name, size_pt=base_pt, indent_cm=0.0)
        if spec.get("observation_columns"):
            add_subheading(doc, "4. Blank Observation Table / Tabel Pengamatan Sementara", font_name)
            cols = list(spec["observation_columns"])
            n_rows = int(spec.get("observation_blank_rows", 5))
            blank_rows = [[str(i)] + ["" for _ in cols[1:]] for i in range(1, n_rows + 1)]
            add_styled_table(
                doc,
                cols,
                blank_rows,
                "Table 1.",
                "Pre-lab blank observation sheet for live experimental recording.",
                font_name=font_name,
            )

    for sec in spec.get("sections", []):
        heading = sec.get("heading", "SECTION")
        if mode == "kti":
            add_subheading(doc, heading, font_name)
        else:
            add_heading_chapter(doc, heading, font_name)
        body = sec.get("body", "")
        if isinstance(body, list):
            for para in body:
                add_body_para(doc, para, font_name, size_pt=base_pt)
        elif body:
            add_body_para(doc, body, font_name, size_pt=base_pt)

        for tbl in sec.get("tables", []):
            add_styled_table(
                doc,
                tbl["headers"],
                tbl["rows"],
                tbl.get("prefix", "Table 1."),
                tbl.get("description", "Verified experimental measurements."),
                font_name=font_name,
            )
        for fig in sec.get("figures", []):
            fp = Path(fig["path"])
            if fp.exists():
                add_figure_with_caption(
                    doc,
                    fp,
                    fig.get("prefix", "Figure 1."),
                    fig.get("description", "Experimental plot."),
                    font_name=font_name,
                )

    if spec.get("references"):
        add_heading_chapter(doc, "REFERENCES / DAFTAR PUSTAKA", font_name)
        for ref in spec["references"]:
            txt = ref.get("raw") if isinstance(ref, dict) and ref.get("raw") else (
                f"{ref.get('author', '')} ({ref.get('year', '')}). {ref.get('title', '')}."
                if isinstance(ref, dict)
                else str(ref)
            )
            add_body_para(doc, txt.strip(), font_name, size_pt=base_pt, indent_cm=0.0)


def build_from_spec(
    spec: dict,
    out_dir: Path,
    stem: str = "Report_Output",
    mode: str = "full",
    outputs: list[str] | str | None = None,
    template: str | None = None,
    style_profile: str | Path | dict | None = None,
) -> dict:
    """Build only the requested output formats (docx, pdf, latex) to save tokens and runtime."""
    out_dir.mkdir(parents=True, exist_ok=True)
    req_outputs = normalize_outputs(outputs)
    chosen_tpl = template or ("prelab-worksheet" if mode == "prelab" else ("kti-paper" if mode == "kti" else "academic-standard"))
    prof = load_style_profile(style_profile)
    base_pt = float(prof.get("base_font_pt", 12.0)) if prof else (10.0 if chosen_tpl == "compact-engineering" else 12.0)

    produced: dict[str, str | None] = {"docx": None, "pdf": None, "latex": None, "bib": None}

    need_docx = "docx" in req_outputs
    need_pdf = "pdf" in req_outputs

    if need_docx or need_pdf:
        doc = Document()
        font_name = configure_page(doc, chosen_tpl, style_profile=prof)
        _populate_docx_from_spec(doc, spec, mode=mode, font_name=font_name, base_pt=base_pt)

        if need_docx:
            docx_out = out_dir / f"{stem}.docx"
            doc.save(str(docx_out))
            hygiene.inspect_and_clean_docx(docx_out, clean=True, in_place=True)
            produced["docx"] = str(docx_out)
            if need_pdf:
                pdf_out = convert_docx_to_pdf(docx_out, out_dir / f"{stem}.pdf")
                hygiene.inspect_and_clean_pdf(pdf_out, clean=True, in_place=True)
                produced["pdf"] = str(pdf_out)
        else:
            # Token/artifact-saving PDF-only path: build intermediate DOCX in temp dir and remove it
            with tempfile.TemporaryDirectory() as td:
                tmp_docx = Path(td) / f"{stem}.docx"
                doc.save(str(tmp_docx))
                pdf_out = convert_docx_to_pdf(tmp_docx, out_dir / f"{stem}.pdf")
                hygiene.inspect_and_clean_pdf(pdf_out, clean=True, in_place=True)
                produced["pdf"] = str(pdf_out)

    if "latex" in req_outputs:
        preset = "ieee" if mode == "kti" else "academic"
        tex_res = latex_mod.build_latex_from_spec(spec, out_dir / f"{stem}.tex", preset=preset)
        produced["latex"] = tex_res["latex"]
        produced["bib"] = tex_res["bib"]

    return produced


def run_batch_manifest(manifest_path: Path) -> dict:
    """Execute 1..N isolated report jobs from a single job_manifest.json with zero cross-job contamination."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    jobs_in = manifest.get("jobs", [])
    if not jobs_in:
        raise ValueError("Batch manifest contains 0 jobs.")

    base_dir = manifest_path.parent
    completed = []
    for idx, job in enumerate(jobs_in, 1):
        job_id = job.get("job_id", f"job-{idx:02d}")
        raw_out = job.get("out_dir") or job.get("output_dir")
        job_out = Path(raw_out).resolve() if raw_out else (base_dir / job_id)
        stem = job.get("stem", f"Report_{job_id}")
        mode = job.get("mode", "full")
        outputs = job.get("outputs", manifest.get("outputs", ["docx", "pdf"]))
        tpl = job.get("template")
        sprof = job.get("style_profile")
        spec = dict(job.get("spec", {}))

        res = build_from_spec(
            spec=spec,
            out_dir=job_out,
            stem=stem,
            mode=mode,
            outputs=outputs,
            template=tpl,
            style_profile=sprof,
        )
        completed.append({"job_id": job_id, "mode": mode, "out_dir": str(job_out), "outputs": res})

    summary = {"batch_id": manifest.get("batch_id", "redocs-batch"), "total_jobs": len(completed), "jobs": completed}
    (base_dir / "batch_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def generate_starter_templates(out_dir: Path) -> list[Path]:
    """Generate the 4 non-private built-in ReDocS generic starter .docx templates (including Pre-Lab)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    created: list[Path] = []

    # 1. academic-standard.docx
    d1 = Document()
    f1 = configure_page(d1, "academic-standard")
    add_heading_chapter(d1, "[PRACTICAL LABORATORY REPORT TITLE / JUDUL LAPORAN PRAKTIKUM]", f1)
    add_body_para(d1, "Course / Mata Kuliah: [Course Name] | Author / Praktikan: [Your Name] ([Student ID]) | Institution: [University / Polytechnic]", f1, indent_cm=0.0)
    for chap, hint in [
        ("BAB I PENDAHULUAN", "[Latar belakang, tujuan percobaan, dan ruang lingkup praktikum.]"),
        ("BAB II DASAR TEORI", "[Ringkasan teori, prinsip kerja perangkat, dan persamaan acuan.]"),
        ("BAB III METODOLOGI PRAKTIKUM", "[Alat, bahan, skema rangkaian, serta prosedur pengambilan data.]"),
        ("BAB IV HASIL DAN PEMBAHASAN", "[Tabel data terverifikasi, grafik 300 DPI, perhitungan galat, dan analisis.]"),
        ("BAB V PENUTUP", "[Kesimpulan bernomor yang menjawab tujuan praktikum dan saran teknis.]"),
        ("DAFTAR PUSTAKA", "[Daftar referensi sesuai format yang ditentukan.]"),
        ("LAMPIRAN", "[Dokumentasi foto alat, lembar data sementara, atau cuplikan kode.]"),
    ]:
        add_heading_chapter(d1, chap, f1)
        add_body_para(d1, hint, f1)
    p1 = out_dir / "academic-standard.docx"
    d1.save(str(p1))
    hygiene.inspect_and_clean_docx(p1, clean=True, in_place=True)
    created.append(p1)

    # 2. compact-engineering.docx
    d2 = Document()
    f2 = configure_page(d2, "compact-engineering")
    add_heading_chapter(d2, "[COMPACT ENGINEERING PRACTICAL REPORT]", f2)
    add_body_para(d2, "Topic: [Experiment Topic] | Author: [Name / ID] | Date: [YYYY-MM-DD]", f2, size_pt=10.0, indent_cm=0.0)
    for sec_title, hint in [
        ("1. Objectives / Tujuan", "[Concise list of experiment goals.]"),
        ("2. Apparatus & Procedure / Prosedur", "[Hardware setup, wiring summary, and test steps.]"),
        ("3. Observed Data / Data Pengamatan", "[Insert verified measurement table and figures.]"),
        ("4. Analysis / Analisis", "[Compare observed readings against theoretical expectations.]"),
        ("5. Conclusion / Kesimpulan", "[Direct quantitative findings.]"),
        ("6. References / Referensi", "[List references.]"),
    ]:
        add_subheading(d2, sec_title, f2)
        add_body_para(d2, hint, f2, size_pt=10.0, indent_cm=0.0)
    p2 = out_dir / "compact-engineering.docx"
    d2.save(str(p2))
    hygiene.inspect_and_clean_docx(p2, clean=True, in_place=True)
    created.append(p2)

    # 3. kti-paper.docx
    d3 = Document()
    f3 = configure_page(d3, "kti-paper")
    add_heading_chapter(d3, "[SCIENTIFIC PAPER TITLE / JUDUL KARYA TULIS ILMIAH]", f3)
    add_body_para(d3, "[Author Name(s)] — [Department, Institution, Email]", f3, indent_cm=0.0)
    for sec_title, hint in [
        ("ABSTRACT / ABSTRAK", "[Concise summary covering problem, methods, quantitative results, and conclusion. Keywords: ...]"),
        ("1. INTRODUCTION / PENDAHULUAN", "[Research context, problem gap, and paper objectives.]"),
        ("2. METHODS / METODOLOGI", "[Experimental setup, dataset sources, equations, and evaluation metrics.]"),
        ("3. RESULTS AND DISCUSSION / HASIL DAN PEMBAHASAN", "[Tables, 300-DPI figures, statistical evaluation, and critical interpretation.]"),
        ("4. CONCLUSION / KESIMPULAN", "[Key takeaways and future research directions.]"),
        ("REFERENCES / DAFTAR PUSTAKA", "[Formatted bibliography.]"),
    ]:
        add_subheading(d3, sec_title, f3)
        add_body_para(d3, hint, f3)
    p3 = out_dir / "kti-paper.docx"
    d3.save(str(p3))
    hygiene.inspect_and_clean_docx(p3, clean=True, in_place=True)
    created.append(p3)

    # 4. prelab-worksheet.docx (v1.1.0 Pre-Lab / Laporan Sementara)
    d4 = Document()
    f4 = configure_page(d4, "prelab-worksheet")
    add_heading_chapter(d4, "[PRE-LAB WORKSHEET / LAPORAN SEMENTARA PRAKTIKUM]", f4)
    add_body_para(d4, "Course / Mata Kuliah: [Course] | Student / Praktikan: [Name / ID] | Lab Session Date: [YYYY-MM-DD]", f4, size_pt=11.5, indent_cm=0.0)
    for sec_title, hint in [
        ("1. Objectives / Tujuan Percobaan", "[State concrete experimental goals before entering the laboratory.]"),
        ("2. Concise Theory / Dasar Teori Singkat", "[Key governing equations, expected behavior, and safety limits.]"),
        ("3. Apparatus & Procedure / Alat dan Prosedur Kerja", "[Checklist of instruments, component values, and step-by-step measurement plan.]"),
        ("4. Blank Observation Sheet / Tabel Pengamatan Sementara", "[Fill live readings below and obtain instructor/assistant signature.]"),
    ]:
        add_subheading(d4, sec_title, f4)
        add_body_para(d4, hint, f4, size_pt=11.5, indent_cm=0.0)
    add_styled_table(
        d4,
        ["No.", "Independent Variable", "Measured Output", "Instrument Range / Notes"],
        [[str(i), "", "", ""] for i in range(1, 6)],
        "Table 1.",
        "Blank pre-lab observation table ready for live laboratory entry.",
        font_name=f4,
    )
    p4 = out_dir / "prelab-worksheet.docx"
    d4.save(str(p4))
    hygiene.inspect_and_clean_docx(p4, clean=True, in_place=True)
    created.append(p4)

    return created


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS DocForge CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_conv = sub.add_parser("to-pdf", help="Convert DOCX to PDF using detected local engine")
    p_conv.add_argument("docx", help="Input .docx path")
    p_conv.add_argument("--out", default=None, help="Optional output .pdf path")

    p_tpl = sub.add_parser("init-templates", help="Generate the 4 built-in generic starter .docx templates")
    p_tpl.add_argument(
        "--out-dir",
        default=str(ASSETS_DIR / "templates"),
        help="Target directory for starter templates",
    )

    p_bld = sub.add_parser("build", help="Build report from spec JSON with selective outputs & style profile")
    p_bld.add_argument("spec_json", help="Path to structured spec JSON")
    p_bld.add_argument("--out-dir", required=True)
    p_bld.add_argument("--stem", default="Report_Output")
    p_bld.add_argument("--mode", choices=("prelab", "full", "kti"), default="full")
    p_bld.add_argument("--outputs", default="docx,pdf", help="Comma-separated: docx,pdf,latex")
    p_bld.add_argument("--template", default=None)
    p_bld.add_argument("--style-profile", default=None)

    p_bat = sub.add_parser("batch", help="Execute 1..N isolated report jobs from job_manifest.json")
    p_bat.add_argument("--manifest", required=True, help="Path to job_manifest.json")

    args = parser.parse_args()
    if args.cmd == "to-pdf":
        out = convert_docx_to_pdf(Path(args.docx).resolve(), Path(args.out).resolve() if args.out else None)
        print(f"PDF generated: {out}")
    elif args.cmd == "init-templates":
        paths = generate_starter_templates(Path(args.out_dir).resolve())
        for p in paths:
            print(f"Starter template created: {p}")
    elif args.cmd == "build":
        spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
        res = build_from_spec(
            spec=spec,
            out_dir=Path(args.out_dir).resolve(),
            stem=args.stem,
            mode=args.mode,
            outputs=args.outputs,
            template=args.template,
            style_profile=args.style_profile,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
    elif args.cmd == "batch":
        summary = run_batch_manifest(Path(args.manifest).resolve())
        print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
