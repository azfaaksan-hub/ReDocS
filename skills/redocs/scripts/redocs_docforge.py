"""ReDocS DocForge — Cross-platform DOCX builder helpers & PDF converter."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor

from redocs_setup import detect_pdf_engine


def configure_page(doc: Document, template: str = "academic-standard") -> str:
    """Configure A4 margins & base font for built-in generic templates; returns font name."""
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    if template == "compact-engineering":
        sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = (
            Cm(2.0), Cm(2.0), Cm(2.0), Cm(2.0)
        )
        font_name, base_pt = "Arial", 10.0
    elif template == "kti-paper":
        sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = (
            Cm(3.0), Cm(3.0), Cm(3.0), Cm(3.0)
        )
        font_name, base_pt = "Times New Roman", 12.0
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

    # Header row with repeating header + cantSplit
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


def generate_starter_templates(out_dir: Path) -> list[Path]:
    """Generate the 3 non-private built-in ReDocS generic starter .docx templates."""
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
    created.append(p3)

    return created


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS DocForge CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_conv = sub.add_parser("to-pdf", help="Convert DOCX to PDF using detected local engine")
    p_conv.add_argument("docx", help="Input .docx path")
    p_conv.add_argument("--out", default=None, help="Optional output .pdf path")

    p_tpl = sub.add_parser("init-templates", help="Generate the 3 built-in generic starter .docx templates")
    p_tpl.add_argument(
        "--out-dir",
        default=str(Path(__file__).resolve().parents[1] / "assets" / "templates"),
        help="Target directory for starter templates",
    )

    args = parser.parse_args()
    if args.cmd == "to-pdf":
        out = convert_docx_to_pdf(Path(args.docx).resolve(), Path(args.out).resolve() if args.out else None)
        print(f"PDF generated: {out}")
    elif args.cmd == "init-templates":
        paths = generate_starter_templates(Path(args.out_dir).resolve())
        for p in paths:
            print(f"Starter template created: {p}")


if __name__ == "__main__":
    main()
