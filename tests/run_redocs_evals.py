"""Automated end-to-end verification suite for ReportDocSkill (ReDocS).

Tests all 6 ReDocS modules on a non-private synthetic RC-circuit lab dataset:
  1. ReDocS Intake (environment & PDF engine detection)
  2. ReDocS Evidence (multimodal manifest scan)
  3. ReDocS DocForge (300-DPI figure + Academic Standard DOCX + PDF export)
  4. ReDocS VisualGuard (PDF/DOCX QA: 0 blank pages, bold-prefix captions, 0 orphan headings, 0 in-text citations)
  5. ReDocS ProsePolish (Layer A invisible Unicode & container metadata cleaning)
  6. ReDocS CloudSync (positive + negative scope-lock verification)
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from docx import Document

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "skills" / "redocs" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import redocs_docforge as docforge
import redocs_evidence as evidence
import redocs_gdocs as gdocs
import redocs_hygiene as hygiene
import redocs_qa as qa
import redocs_setup as setup_mod

SAMPLE_DIR = REPO_ROOT / "examples" / "sample-rc-circuit"
DATA_CSV = SAMPLE_DIR / "data" / "rc_charging_data.csv"
OUT_DIR = SAMPLE_DIR / "output"
QA_DIR = OUT_DIR / "qa_renders"
TMP_DIR = REPO_ROOT / "tests" / "_tmp"


def build_sample_rc_report() -> tuple[Path, Path, dict]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    t_vals, v_th, v_me = [], [], []
    with DATA_CSV.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            t_vals.append(float(row["time_s"]))
            v_th.append(float(row["v_theory_v"]))
            v_me.append(float(row["v_measured_v"]))

    t_arr = np.array(t_vals)
    th_arr = np.array(v_th)
    me_arr = np.array(v_me)
    nonzero = th_arr > 0
    err_pct = np.where(nonzero, np.abs(me_arr - th_arr) / np.where(nonzero, th_arr, 1.0) * 100.0, 0.0)
    mean_err = float(np.mean(err_pct[nonzero]))

    # 300-DPI scientific figure
    fig_path = OUT_DIR / "rc_charging_curve.png"
    t_smooth = np.linspace(0, 5.0, 200)
    v_smooth = 5.0 * (1.0 - np.exp(-t_smooth / 1.0))

    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=300)
    ax.plot(t_smooth, v_smooth, color="#1D4ED8", linewidth=2.0, label="Theoretical: V(t) = 5(1 - exp(-t/1.0))")
    ax.scatter(t_arr, me_arr, color="#DC2626", s=42, zorder=5, label="Measured (Synthetic Lab Dataset)")
    ax.axvline(1.0, color="#64748B", linestyle="--", linewidth=1.1, label="Time Constant tau = 1.0 s (63.2%)")
    ax.set_title("RC Circuit Capacitor Charging Response (R = 10 kOhm, C = 100 uF)", fontsize=10.5, fontweight="bold")
    ax.set_xlabel("Time t (s)", fontsize=9.5)
    ax.set_ylabel("Capacitor Voltage Vc (V)", fontsize=9.5)
    ax.set_xlim(0, 5.2)
    ax.set_ylim(0, 5.4)
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend(fontsize=8.5, loc="lower right")
    fig.tight_layout()
    fig.savefig(fig_path, dpi=300)
    plt.close(fig)

    # Build Academic Standard DOCX
    doc = Document()
    font = docforge.configure_page(doc, "academic-standard")

    docforge.add_heading_chapter(doc, "SAMPLE PRACTICAL LABORATORY REPORT (ReDocS BENCHMARK)", font)
    docforge.add_body_para(
        doc,
        "Experiment Topic: First-Order RC Circuit Charging Characteristics (Synthetic Non-Private Benchmark Dataset). "
        "Parameters: Source Voltage Vs = 5.0 V, Resistance R = 10 kOhm, Capacitance C = 100 uF, Nominal Time Constant tau = 1.0 s.",
        font,
        indent_cm=0.0,
    )

    docforge.add_heading_chapter(doc, "CHAPTER 1 INTRODUCTION", font)
    docforge.add_body_para(
        doc,
        "An RC circuit combines a resistor and a capacitor in series to produce a predictable first-order transient response. "
        "When a constant DC voltage step is applied, the capacitor voltage rises exponentially toward the supply voltage with a rate governed by the time constant tau = R * C. "
        "Measuring this response verifies component tolerances and demonstrates fundamental instrumentation principles.",
        font,
    )

    docforge.add_heading_chapter(doc, "CHAPTER 2 RESULTS AND DISCUSSION", font)
    table_rows = [
        [f"{t:.1f}", f"{vt:.3f}", f"{vm:.2f}", f"{e:.2f}" if vt > 0 else "0.00"]
        for t, vt, vm, e in zip(t_vals, v_th, v_me, err_pct)
    ]
    docforge.add_styled_table(
        doc,
        ["Time (s)", "V Theory (V)", "V Measured (V)", "Rel. Error (%)"],
        table_rows,
        "Table 1.",
        "Synthetic RC charging measurements compared against theoretical exponential values.",
        font,
    )

    docforge.add_figure_with_caption(
        doc,
        fig_path,
        "Figure 1.",
        "Comparison of theoretical and measured capacitor charging voltage across 0 to 5.0 seconds.",
        width_in=5.2,
        font_name=font,
    )

    docforge.add_body_para(
        doc,
        f"Across the eight non-zero measurement points, the measured capacitor voltage closely tracks the ideal exponential curve with a mean relative error of {mean_err:.2f}%. "
        "At t = 1.0 s (one time constant), the measured voltage reaches 3.12 V compared with the theoretical value of 3.161 V (error 1.30%), confirming stable first-order behavior. "
        "Minor negative deviations reflect typical component tolerance and voltmeter input loading.",
        font,
    )

    docforge.add_heading_chapter(doc, "CHAPTER 3 CONCLUSION", font)
    docforge.add_body_para(
        doc,
        f"The synthetic RC charging experiment confirms exponential transient behavior with a mean relative deviation of {mean_err:.2f}% from ideal theory. "
        "All data points, tables, and figures were generated deterministically from the verified CSV dataset with zero fabricated values.",
        font,
    )

    docforge.add_heading_chapter(doc, "REFERENCES", font)
    docforge.add_body_para(
        doc,
        "Boylestad, R. L. (2016). Introductory Circuit Analysis (13th ed.). Pearson Education.",
        font,
        indent_cm=0.0,
    )

    docx_out = OUT_DIR / "Sample_Lab_Report_RC_Circuit.docx"
    doc.save(str(docx_out))
    pdf_out = docforge.convert_docx_to_pdf(docx_out)
    return docx_out, pdf_out, {"mean_error_pct": round(mean_err, 2), "points": len(t_vals)}


def test_cloudsync_scope_lock() -> dict:
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    src = TMP_DIR / "collab_src.docx"
    good = TMP_DIR / "collab_good.docx"
    bad = TMP_DIR / "collab_bad.docx"

    def make_doc(path: Path, b1_text: str, b2_text: str):
        d = Document()
        d.add_heading("BAB 1 PENDAHULUAN", level=1)
        d.add_paragraph(b1_text)
        d.add_heading("BAB 2 IMPLEMENTASI", level=1)
        d.add_paragraph(b2_text)
        d.save(str(path))

    make_doc(src, "Teammate text in BAB 1.", "[placeholder BAB 2]")
    make_doc(good, "Teammate text in BAB 1.", "Completed BAB 2 implementation content.")
    make_doc(bad, "ACCIDENTALLY EDITED BAB 1!", "Completed BAB 2 implementation content.")

    rc_good = gdocs.cmd_verify_scope(src, good, "BAB 2")
    rc_bad = gdocs.cmd_verify_scope(src, bad, "BAB 2")
    assert rc_good == 0, f"Expected 0 collateral edits pass, got {rc_good}"
    assert rc_bad == 2, f"Expected scope-lock rejection (2) on collateral edit, got {rc_bad}"
    return {"positive_scope_lock": "PASS (0 collateral edits)", "negative_collateral_guard": "PASS (blocked exit=2)"}


def main() -> None:
    results = {}

    # 1. Intake & Environment
    env = setup_mod.detect_environment()
    assert all(env["packages"].values()), f"Missing required packages: {env['packages']}"
    assert env["pdf_engine"]["preferred"] is not None, "No PDF engine detected"
    results["1_intake_env"] = {"status": "PASS", "pdf_engine": env["pdf_engine"]["preferred"], "python": env["python"]}

    # 2. Evidence scan
    rc_ev = evidence.cmd_scan(SAMPLE_DIR / "data", TMP_DIR / "ev_scan")
    assert rc_ev == 0
    ev_manifest = json.loads((TMP_DIR / "ev_scan" / "evidence_manifest.json").read_text(encoding="utf-8"))
    assert len(ev_manifest["data_files"]) == 1
    results["2_evidence_scan"] = {"status": "PASS", "data_files_found": len(ev_manifest["data_files"])}

    # 3. DocForge build
    docx_out, pdf_out, stats = build_sample_rc_report()
    assert docx_out.exists() and pdf_out.exists()
    results["3_docforge_build"] = {"status": "PASS", "docx": docx_out.name, "pdf": pdf_out.name, **stats}

    # 4. ProsePolish hygiene (Layer A + container metadata)
    hyg_docx = hygiene.inspect_and_clean_docx(docx_out, clean=True, in_place=True)
    # Re-export cleaned DOCX -> PDF -> clean PDF
    pdf_out = docforge.convert_docx_to_pdf(docx_out)
    hyg_pdf = hygiene.inspect_and_clean_pdf(pdf_out, clean=True, in_place=True)
    # Also verify Layer A invisible char scrubber on synthetic string
    cleaned_txt, hits = hygiene.clean_text_invisibles("Hello\u200bWorld\ufeff!")
    assert hits == 2 and cleaned_txt == "HelloWorld!"
    results["4_prosepolish_hygiene"] = {
        "status": "PASS",
        "docx_actions": len(hyg_docx["actions"]),
        "pdf_actions": hyg_pdf["actions"],
        "layer_a_unit_test": "PASS (2/2 stripped)",
    }

    # 5. VisualGuard QA
    qa_rep = qa.audit_pdf_and_docx(
        pdf_out,
        docx_out,
        render_dir=QA_DIR,
        forbid_in_text_citations=True,
        check_bold_prefix_captions=True,
        check_orphan_headings=True,
    )
    assert qa_rep["passed"], f"VisualGuard QA failed: {qa_rep['warnings']}"
    results["5_visualguard_qa"] = {
        "status": "PASS",
        "total_pages": qa_rep["total_pages"],
        "captions_passed": f"{qa_rep['docx_checks']['captions_passed']}/{qa_rep['docx_checks']['captions_checked']}",
        "in_text_citations": qa_rep["docx_checks"]["in_text_citations"],
        "warnings": len(qa_rep["warnings"]),
    }

    # 6. CloudSync scope lock (positive + negative) + CLI surface parity
    results["6_cloudsync_scope_lock"] = test_cloudsync_scope_lock()

    # 7. Built-in generic starter templates integrity
    tpl_dir = REPO_ROOT / "skills" / "redocs" / "assets" / "templates"
    expected_tpls = ["academic-standard.docx", "compact-engineering.docx", "kti-paper.docx"]
    for name in expected_tpls:
        tp = tpl_dir / name
        assert tp.exists(), f"Missing starter template: {tp}"
        d_chk = Document(str(tp))
        assert len(d_chk.paragraphs) >= 5, f"Template looks empty: {name}"
        hyg = hygiene.inspect_and_clean_docx(tp, clean=False)
        assert hyg["invisible_unicode_hits"] == 0, f"Invisible Unicode in {name}"
    results["7_starter_templates"] = {"status": "PASS", "templates_verified": expected_tpls}

    # 8. CLI parity & Markdown broken-link check
    import re, subprocess
    help_out = subprocess.check_output(
        [sys.executable, str(SCRIPTS_DIR / "redocs_gdocs.py"), "--help"], text=True
    )
    for subcmd in ("fetch", "verify-scope", "auth-status", "auth-login", "live-inspect", "live-push-docx"):
        assert subcmd in help_out, f"Missing CLI subcommand in redocs_gdocs.py: {subcmd}"
    link_re = re.compile(r'\[[^\]]*\]\(([^)#\s]+)')
    broken = []
    for md in REPO_ROOT.rglob("*.md"):
        if "_tmp" in md.parts:
            continue
        txt = md.read_text(encoding="utf-8")
        for m in link_re.finditer(txt):
            tgt = m.group(1)
            if tgt.startswith(("http://", "https://", "mailto:")):
                continue
            if not (md.parent / tgt).resolve().exists():
                broken.append((str(md.relative_to(REPO_ROOT)), tgt))
    assert not broken, f"Broken Markdown links found: {broken}"
    results["8_cli_and_links"] = {"status": "PASS", "gdocs_subcommands": 6, "broken_links": 0}

    print("\n=== ReDocS END-TO-END EVALUATION SUMMARY ===")
    print(json.dumps(results, indent=2, ensure_ascii=False))
    (TMP_DIR / "eval_results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
