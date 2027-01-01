"""Automated end-to-end verification suite for Report Document Skill (ReDocS).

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
    import shutil
    if TMP_DIR.exists():
        shutil.rmtree(TMP_DIR, ignore_errors=True)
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
    expected_tpls = [
        "academic-standard.docx",
        "compact-engineering.docx",
        "kti-paper.docx",
        "prelab-worksheet.docx",
    ]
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

    # 9. v1.1.0 Profile extension, Evidence Provenance Ledger & Pre-Lab mode
    tmp_profile = TMP_DIR / "test_profile.json"
    rc_cfg = setup_mod.configure_profile(
        profile_path=tmp_profile,
        workflow_mode="engine-app",
        default_outputs=["docx", "latex"],
        language="id",
    )
    assert rc_cfg["workflow_mode"] == "engine-app" and rc_cfg["default_outputs"] == ["docx", "latex"]

    ledger_dir = TMP_DIR / "ev_ledger_test"
    ledger_src = TMP_DIR / "ev_ledger_src"
    ledger_src.mkdir(parents=True, exist_ok=True)
    img_bytes = (REPO_ROOT / "engine" / "assets" / "emblem-redocs-p3r.png").read_bytes()
    (ledger_src / "oscilloscope_01.png").write_bytes(img_bytes)
    (ledger_src / "oscilloscope_01_copy.png").write_bytes(img_bytes)  # exact duplicate
    (ledger_src / "readings.csv").write_text("t,v\n0,0.0\n1,3.12\n", encoding="utf-8")
    ledger = evidence.scan_to_ledger(
        ledger_src,
        ledger_dir,
        anomalies=[{"trial": "run-2", "issue": "probe slipped at t=4s"}],
    )
    assert (ledger_dir / "evidence_ledger.json").exists(), "evidence_ledger.json not emitted"
    statuses = [it["status"] for it in ledger["items"]]
    assert "used" in statuses and "duplicate" in statuses, f"Expected used+duplicate in ledger: {statuses}"
    assert "lecturer_template" in ledger["missing_recommended"]
    assert "lab_module" in ledger["missing_recommended"]
    assert len(ledger["anomalies_or_failed_runs"]) == 1

    prelab_dir = TMP_DIR / "prelab_out"
    prelab_res = docforge.build_from_spec(
        {
            "title": "PRE-LAB WORKSHEET: RC TRANSIENT RESPONSE",
            "author": "Lab Student",
            "course": "Instrumentation Lab",
            "objectives": ["Measure RC charging curve", "Determine time constant tau"],
            "theory": "First-order RC circuits satisfy Vc(t) = Vs * (1 - exp(-t / (R*C))).",
            "procedure": ["Connect R = 10 kOhm and C = 100 uF in series", "Record Vc every 0.5 s"],
            "observation_columns": ["Trial", "Time t (s)", "Measured Vc (V)", "Notes"],
            "observation_blank_rows": 5,
        },
        out_dir=prelab_dir,
        stem="PreLab_RC",
        mode="prelab",
        outputs=["docx"],
    )
    assert Path(prelab_res["docx"]).exists() and prelab_res.get("pdf") is None
    results["9_evidence_ledger_and_prelab"] = {
        "status": "PASS",
        "ledger_items": len(ledger["items"]),
        "missing_detected": ledger["missing_recommended"],
        "prelab_docx": Path(prelab_res["docx"]).name,
    }

    # 10. v1.1.0 Citation Reality Checker (offline graceful fallback) & Rubric + Cross-Consistency Grader
    import redocs_citations as citations

    refs = citations.extract_references(docx_out)
    assert len(refs) >= 1, "Failed to extract bibliography from sample DOCX"
    cit_rep = citations.verify_references(
        refs + [{"raw": "10.1109/5.771073 — Sample DOI entry", "doi": "10.1109/5.771073", "title": "Sample"}],
        offline=True,
    )
    assert cit_rep["summary"]["skipped_offline"] >= 1 and cit_rep["exit_code"] == 0

    metrics_file = TMP_DIR / "rc_metrics.json"
    metrics_file.write_text(
        json.dumps({"mean_error_pct": stats["mean_error_pct"], "v_at_tau": 3.12}, indent=2),
        encoding="utf-8",
    )
    rubric_file = TMP_DIR / "lecturer_rubric.json"
    rubric_file.write_text(
        json.dumps(
            {
                "required_headings": ["CHAPTER 1 INTRODUCTION", "CHAPTER 2 RESULTS", "CHAPTER 3 CONCLUSION", "REFERENCES"],
                "require_bold_prefix_captions": True,
                "forbid_in_text_citations": True,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    graded = qa.audit_pdf_and_docx(
        pdf_out,
        docx_out,
        forbid_in_text_citations=True,
        check_bold_prefix_captions=True,
        check_orphan_headings=True,
        metrics_path=metrics_file,
        rubric_path=rubric_file,
    )
    assert graded["metrics_consistency"]["passed"], f"Metrics consistency failed: {graded['metrics_consistency']}"
    assert graded["rubric_evaluation"]["readiness_score"] >= 95, f"Low rubric score: {graded['rubric_evaluation']}"
    results["10_citations_offline_and_rubric"] = {
        "status": "PASS",
        "refs_extracted": len(refs),
        "offline_status": "skipped_offline (exit=0)",
        "readiness_score": graded["rubric_evaluation"]["readiness_score"],
    }

    # 11. v1.1.0 / v1.2.0 Batch 3-Report Isolation, Selective Outputs, Style Profile, LaTeX & Word Track Changes
    import redocs_latex as latex_mod
    import redocs_revision as revision_mod

    style_preset = REPO_ROOT / "skills" / "redocs" / "assets" / "style-profiles" / "compact-engineering.json"
    assert style_preset.exists(), "Missing bundled style-profile preset"

    batch_root = TMP_DIR / "batch_3_jobs"
    batch_manifest = {
        "batch_id": "eval-batch-3",
        "jobs": [
            {
                "job_id": "job-01-ohm",
                "mode": "full",
                "outputs": ["docx"],
                "style_profile": str(style_preset),
                "out_dir": str(batch_root / "job-01-ohm"),
                "stem": "Laprak_01_Ohm",
                "spec": {
                    "title": "EXPERIMENT 01: OHM LAW VERIFICATION",
                    "sections": [{"heading": "1. RESULTS", "body": "Unique marker OHM_MARKER_101 measured V=5.00V at I=0.50A."}],
                },
            },
            {
                "job_id": "job-02-kirchhoff",
                "mode": "prelab",
                "outputs": ["docx", "latex"],
                "out_dir": str(batch_root / "job-02-kirchhoff"),
                "stem": "Laprak_02_Kirchhoff",
                "spec": {
                    "title": "EXPERIMENT 02: KIRCHHOFF LOOP PRE-LAB",
                    "objectives": ["Verify KVL around dual-loop DC network (KVL_MARKER_202)"],
                    "theory": "Algebraic sum of voltages equals zero.",
                    "procedure": ["Measure branch drops V1, V2, V3"],
                    "observation_columns": ["Branch", "V_measured (V)"],
                    "observation_blank_rows": 3,
                    "references": [{"key": "boylestad2016", "author": "R. L. Boylestad", "title": "Introductory Circuit Analysis", "year": "2016"}],
                },
            },
            {
                "job_id": "job-03-rlc",
                "mode": "kti",
                "outputs": ["latex"],
                "out_dir": str(batch_root / "job-03-rlc"),
                "stem": "Laprak_03_RLC",
                "spec": {
                    "title": "EXPERIMENT 03: RLC RESONANCE STUDY",
                    "sections": [{"heading": "1. INTRODUCTION", "body": "Unique marker RLC_MARKER_303 resonance f0 = 1.59 kHz."}],
                    "references": [{"key": "hayt2019", "author": "W. H. Hayt", "title": "Engineering Circuit Analysis", "year": "2019"}],
                },
            },
        ],
    }
    manifest_path = batch_root / "job_manifest.json"
    batch_root.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(batch_manifest, indent=2), encoding="utf-8")
    batch_res = docforge.run_batch_manifest(manifest_path)
    assert len(batch_res["jobs"]) == 3
    # Verify selective outputs & zero cross-job contamination
    j1_docx = Path(batch_res["jobs"][0]["outputs"]["docx"])
    assert j1_docx.exists() and not j1_docx.with_suffix(".pdf").exists(), "Selective --outputs docx must skip PDF!"
    j1_text = "\n".join(p.text for p in Document(str(j1_docx)).paragraphs)
    assert "OHM_MARKER_101" in j1_text and "KVL_MARKER_202" not in j1_text and "RLC_MARKER_303" not in j1_text
    j2_tex = Path(batch_res["jobs"][1]["outputs"]["latex"])
    j3_tex = Path(batch_res["jobs"][2]["outputs"]["latex"])
    assert j2_tex.exists() and j3_tex.exists() and not (batch_root / "job-03-rlc" / "Laprak_03_RLC.docx").exists()
    j3_tex_txt = j3_tex.read_text(encoding="utf-8")
    assert r"RLC\_MARKER\_303" in j3_tex_txt and "OHM" not in j3_tex_txt

    # Verify Word Track Changes + Role 7 spec existence
    role7_md = REPO_ROOT / "skills" / "redocs" / "agents" / "role-7-revision-reviewer.md"
    assert role7_md.exists(), "Missing optional Role 7 spec"
    rev_docx = TMP_DIR / "revised_track_changes.docx"
    rev_resp = TMP_DIR / "Response_to_Reviewer.md"
    rev_out = revision_mod.apply_track_changes(
        j1_docx,
        {
            "author": "ReDocS Reviewer",
            "edits": [
                {
                    "find": "V=5.00V",
                    "replace": "V = 5.00 V (±0.02 V)",
                    "reviewer_comment": "Please state instrument uncertainty.",
                    "author_response": "Added ±0.02 V voltmeter uncertainty.",
                }
            ],
        },
        rev_docx,
        rev_resp,
    )
    assert rev_out["applied"] == 1 and rev_docx.exists() and rev_resp.exists()
    with docforge.zipfile_open_xml(rev_docx, "word/document.xml") as doc_xml:
        assert "w:ins" in doc_xml and "w:del" in doc_xml, "OOXML Track Changes tags missing"

    results["11_batch_and_selective_outputs"] = {
        "status": "PASS",
        "batch_jobs": 3,
        "selective_docx_skipped_pdf": True,
        "latex_outputs": 2,
        "track_changes_applied": rev_out["applied"],
    }

    # 12. v1.2.0 ReDocS Engine App API (FastAPI), Dual CLI/Web Prompt Compiler, Web Bundle & P3R Assets
    sys.path.insert(0, str(REPO_ROOT))
    from fastapi.testclient import TestClient
    from engine.app import create_app

    for asset_name in ("emblem-redocs-p3r.png", "hero-bg-p3r.png", "dropzone-visual-p3r.png", "reload-chamber-p3r.png"):
        assert (REPO_ROOT / "engine" / "assets" / asset_name).exists(), f"Missing P3R asset: {asset_name}"

    client = TestClient(create_app(workspace_dir=TMP_DIR / "engine_ws"))
    r_health = client.get("/api/health")
    assert r_health.status_code == 200 and r_health.json()["status"] == "ok"

    r_ui = client.get("/")
    assert r_ui.status_code == 200
    ui_html = r_ui.text
    assert "reload-chamber-p3r.png" in ui_html and "dropzone-visual-p3r.png" in ui_html

    # Scan 3 isolated jobs through Engine API
    r_scan = client.post(
        "/api/jobs/scan",
        json={
            "jobs": [
                {"job_id": "job-01", "title": "RC Transient", "source_path": str(SAMPLE_DIR / "data")},
                {"job_id": "job-02", "title": "Oscilloscope Calibration", "source_path": str(ledger_src)},
                {"job_id": "job-03", "title": "RLC Filter", "source_path": str(SAMPLE_DIR / "data")},
            ]
        },
    )
    assert r_scan.status_code == 200, r_scan.text
    scan_data = r_scan.json()
    assert len(scan_data["jobs"]) == 3

    # Compile One-Shot Master Prompt for CLI Local Agent
    r_cli = client.post(
        "/api/jobs/compile-prompt",
        json={
            "target_host": "cli",
            "language": "id",
            "outputs": ["docx", "pdf"],
            "confirmed_session_open": True,
            "jobs": [
                {
                    "job_id": j["job_id"],
                    "title": j["title"],
                    "mode": "full",
                    "template": "academic-standard",
                    "source_path": j["scanned_dir"],
                    "clarifications": {"objective": "Verify transient response", "variables": "t (s), Vc (V)"},
                }
                for j in scan_data["jobs"]
            ],
        },
    )
    assert r_cli.status_code == 200, r_cli.text
    cli_payload = r_cli.json()
    assert "job-01" in cli_payload["master_prompt"] and "job-03" in cli_payload["master_prompt"]
    assert Path(cli_payload["manifest_path"]).exists()

    # Compile Web-Safe Master Prompt + redocs_web_bundle.zip for Web AI Chat (0 local paths!)
    r_web = client.post(
        "/api/jobs/compile-prompt",
        json={
            "target_host": "web",
            "language": "id",
            "outputs": ["docx"],
            "confirmed_session_open": True,
            "jobs": [
                {
                    "job_id": "job-01",
                    "title": "Oscilloscope Calibration",
                    "mode": "full",
                    "template": "academic-standard",
                    "source_path": str(ledger_src),
                    "clarifications": {"objective": "Calibrate probe", "variables": "t, v"},
                }
            ],
        },
    )
    assert r_web.status_code == 200, r_web.text
    web_payload = r_web.json()
    assert "C:\\" not in web_payload["master_prompt"] and "/Users/" not in web_payload["master_prompt"], (
        "Web AI prompt leaked local filesystem path!"
    )
    assert "redocs_web_bundle.zip" in web_payload["master_prompt"]
    r_bundle = client.get(web_payload["web_bundle_url"])
    assert r_bundle.status_code == 200 and len(r_bundle.content) > 100

    # Verify post-run QA endpoint
    r_ver = client.post(
        "/api/jobs/verify",
        json={"pdf_path": str(pdf_out), "docx_path": str(docx_out), "forbid_in_text_citations": True},
    )
    assert r_ver.status_code == 200 and r_ver.json()["qa"]["passed"] is True

    results["12_engine_api_and_prompt_compiler"] = {
        "status": "PASS",
        "scanned_batch_jobs": 3,
        "cli_prompt_chars": len(cli_payload["master_prompt"]),
        "web_bundle_bytes": len(r_bundle.content),
        "web_prompt_zero_local_paths": True,
    }

    # 13. Native OS Picker API, Multi-File Upload, Target output_dir & ReDocS-Engine.exe Builder
    from engine import build_exe, paths as engine_paths

    # Verify get_resource_root() normal & simulated PyInstaller _MEIPASS mode
    assert engine_paths.get_resource_root() == REPO_ROOT
    fake_meipass = TMP_DIR / "fake_meipass"
    fake_meipass.mkdir(parents=True, exist_ok=True)
    setattr(sys, "_MEIPASS", str(fake_meipass))
    try:
        assert engine_paths.get_resource_root() == fake_meipass.resolve()
    finally:
        delattr(sys, "_MEIPASS")

    # Multi-file loose upload (PNG + CSV together without pre-zipping)
    r_multi = client.post(
        "/api/jobs/upload-files",
        data={"job_id": "job-multifile", "title": "Loose Multi-File Lab"},
        files=[
            ("files", ("scope_capture.png", img_bytes, "image/png")),
            ("files", ("voltage_log.csv", b"t,v\n0,0.0\n1,4.95\n", "text/csv")),
        ],
    )
    assert r_multi.status_code == 200, r_multi.text
    multi_job = r_multi.json()["jobs"][0]
    assert multi_job["counts"]["images"] == 1 and multi_job["counts"]["data_files"] == 1

    # Target output_dir in CLI vs Web AI prompt compilation + open-folder validation
    target_out_dir = TMP_DIR / "custom_target_output"
    target_out_dir.mkdir(parents=True, exist_ok=True)
    r_cli_out = client.post(
        "/api/jobs/compile-prompt",
        json={
            "target_host": "cli",
            "language": "id",
            "outputs": ["docx"],
            "confirmed_session_open": True,
            "jobs": [
                {
                    "job_id": "job-01",
                    "title": "Output Dir Routing Test",
                    "mode": "full",
                    "template": "academic-standard",
                    "source_path": multi_job["scanned_dir"],
                    "output_dir": str(target_out_dir),
                }
            ],
        },
    )
    assert r_cli_out.status_code == 200, r_cli_out.text
    cli_out_data = r_cli_out.json()
    assert str(target_out_dir) in cli_out_data["master_prompt"], "CLI prompt must include target output_dir"
    saved_mf = json.loads(Path(cli_out_data["manifest_path"]).read_text(encoding="utf-8"))
    assert saved_mf["jobs"][0]["output_dir"] == str(target_out_dir)

    r_web_out = client.post(
        "/api/jobs/compile-prompt",
        json={
            "target_host": "web",
            "language": "id",
            "outputs": ["docx"],
            "confirmed_session_open": True,
            "jobs": [
                {
                    "job_id": "job-01",
                    "title": "Web Output Dir Guard Test",
                    "mode": "full",
                    "template": "academic-standard",
                    "source_path": multi_job["scanned_dir"],
                    "output_dir": str(target_out_dir),
                }
            ],
        },
    )
    assert r_web_out.status_code == 200, r_web_out.text
    web_out_prompt = r_web_out.json()["master_prompt"]
    assert str(target_out_dir) not in web_out_prompt and "C:\\" not in web_out_prompt and "/Users/" not in web_out_prompt

    # System open-folder (dry_run + 400 on nonexistent path) & pick-path headless dry_run
    r_open_ok = client.post("/api/system/open-folder", json={"path": str(target_out_dir), "dry_run": True})
    assert r_open_ok.status_code == 200 and r_open_ok.json()["status"] == "ready"
    r_open_bad = client.post("/api/system/open-folder", json={"path": str(TMP_DIR / "does_not_exist_999")})
    assert r_open_bad.status_code == 400
    r_pick_dry = client.post("/api/system/pick-path", json={"mode": "folder", "dry_run": True})
    assert r_pick_dry.status_code == 200 and r_pick_dry.json()["mode"] == "folder"

    # PyInstaller --onedir + Inno Setup .iss dry-run builder & multi-res .ico converter
    ico_tmp = TMP_DIR / "emblem-redocs-p3r.ico"
    iss_tmp = TMP_DIR / "ReDocS-Engine.iss"
    dry_info = build_exe.prepare_exe_build(ico_out=ico_tmp, iss_out=iss_tmp, mode="onedir", dry_run=True)
    assert ico_tmp.exists() and ico_tmp.stat().st_size > 200, "Multi-res .ico icon was not created"
    assert iss_tmp.exists() and "PrivilegesRequired=lowest" in iss_tmp.read_text(encoding="utf-8")
    cmd_joined = " ".join(dry_info["pyinstaller_cmd"])
    for expected_tok in (
        "--onedir",
        "--noconsole",
        "ReDocS-Engine",
        "engine/assets",
        "engine/static",
        "skills/redocs/assets",
        "--paths",
        "skills/redocs/scripts",
        "--collect-data docx",
        "--hidden-import docx",
        "--hidden-import lxml.etree",
        "--hidden-import fitz",
        "--hidden-import redocs_citations",
        "--hidden-import redocs_qa",
        "--hidden-import redocs_hygiene",
    ):
        assert expected_tok in cmd_joined.replace("\\", "/"), f"Missing '{expected_tok}' in PyInstaller command: {cmd_joined}"
    workflow_yml = (REPO_ROOT / ".github" / "workflows" / "release-exe.yml").read_text(encoding="utf-8")
    assert "Smoke Test Frozen ReDocS-Engine.exe" in workflow_yml and "/api/health" in workflow_yml, "Missing CI .exe smoke test"
    ci_yml = (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    for py_ver in ('"3.10"', '"3.11"', '"3.12"', '"3.13"', '"3.14"'):
        assert py_ver in ci_yml, f"Missing Python {py_ver} in CI matrix"

    results["13_picker_multifile_and_exe_builder"] = {
        "status": "PASS",
        "multifile_items": multi_job["counts"]["used_items"],
        "cli_output_dir_routed": True,
        "web_output_dir_scrubbed": True,
        "ico_bytes": ico_tmp.stat().st_size,
    }

    # 14. Opt-In Verified Topics & Development Stats (0 silent telemetry, MIT-compliant)
    import urllib.parse
    import redocs_stats as stats_mod

    optin_profile = TMP_DIR / "optin_profile.json"
    p_def = setup_mod.load_profile(optin_profile)
    assert p_def["share_verified_topics"] is False, "share_verified_topics MUST default to False (strictly opt-in)"
    p_on = setup_mod.configure_profile(profile_path=optin_profile, share_verified_topics=True)
    assert p_on["share_verified_topics"] is True

    tmp_stats = TMP_DIR / "usage_stats.json"
    stats_mod.record_verified_run(
        topic="Analytical Chemistry — Acid-Base Titration",
        mode="full",
        outputs=["docx", "pdf"],
        readiness_score=100,
        stats_path=tmp_stats,
    )
    s2 = stats_mod.record_verified_run(
        topic="Industrial IoT — Modbus Telemetry",
        mode="kti",
        outputs=["latex"],
        readiness_score=98,
        stats_path=tmp_stats,
    )
    assert s2["total_verified_reports"] == 2 and len(s2["unique_topics"]) == 2

    issue_url = stats_mod.build_showcase_issue_url(
        topic="Analytical Chemistry — Acid-Base Titration",
        mode="full",
        outputs=["docx", "pdf"],
        readiness_score=100,
    )
    decoded_url = urllib.parse.unquote_plus(issue_url)
    assert "github.com/azfaaksan-hub/ReDocS/issues/new" in issue_url
    assert "labels=verified-topic" in issue_url
    assert "MIT License" in decoded_url and "perkembangan aplikasi" in decoded_url.lower()
    assert "C:\\" not in decoded_url and "/Users/" not in decoded_url

    # Test Engine App stats & verify -> showcase_issue_url integration (isolated stats_path)
    client_stats = TestClient(
        create_app(workspace_dir=TMP_DIR / "engine_ws_stats", profile_path=optin_profile, stats_path=tmp_stats)
    )
    r_st0 = client_stats.get("/api/stats")
    assert r_st0.status_code == 200 and r_st0.json()["local_verified_reports"] == 2
    assert r_st0.json()["share_verified_topics"] is True

    r_ver_topic = client_stats.post(
        "/api/jobs/verify",
        json={
            "pdf_path": str(pdf_out),
            "docx_path": str(docx_out),
            "forbid_in_text_citations": True,
            "topic": "Chemical Titration",
        },
    )
    assert r_ver_topic.status_code == 200, r_ver_topic.text
    vt_data = r_ver_topic.json()
    assert "github.com/azfaaksan-hub/ReDocS/issues/new" in (vt_data.get("showcase_issue_url") or "")
    r_st1 = client_stats.get("/api/stats")
    assert r_st1.json()["local_verified_reports"] == 3 and "Chemical Titration" in r_st1.json()["unique_topics"]

    pub_topics_file = REPO_ROOT / "docs" / "verified_topics.json"
    wf_topics_file = REPO_ROOT / ".github" / "workflows" / "update-verified-topics.yml"
    assert pub_topics_file.exists() and wf_topics_file.exists()
    pub_topics = json.loads(pub_topics_file.read_text(encoding="utf-8"))
    assert pub_topics["baseline_count"] == 15 and pub_topics["total_count"] >= 15

    results["14_optin_verified_topics_tracker"] = {
        "status": "PASS",
        "default_opt_in": False,
        "recorded_local_runs": r_st1.json()["local_verified_reports"],
        "unique_topics": len(r_st1.json()["unique_topics"]),
        "public_baseline_count": pub_topics["baseline_count"],
    }

    # 15. Interactive Single-Step Wizard, First-Run Onboarding, Zip-Slip/Corrupt-ZIP & Port Guard
    import io
    import zipfile
    from engine import run_engine

    wiz_profile = TMP_DIR / "wizard_profile.json"
    p_wiz0 = setup_mod.load_profile(wiz_profile)
    assert p_wiz0["onboarding_completed"] is False, "onboarding_completed must default to False"

    client_wiz = TestClient(create_app(workspace_dir=TMP_DIR / "engine_ws_wiz", profile_path=wiz_profile))
    h_wiz0 = client_wiz.get("/api/health").json()
    assert h_wiz0["onboarding_completed"] is False
    assert "prerequisites" in h_wiz0 and "has_pdf_engine" in h_wiz0["prerequisites"]
    assert h_wiz0["prerequisites"]["sample_exists"] is True

    r_done = client_wiz.post("/api/profile", json={"onboarding_completed": True, "language": "id"})
    assert r_done.status_code == 200 and r_done.json()["profile"]["onboarding_completed"] is True
    assert client_wiz.get("/api/health").json()["onboarding_completed"] is True

    # Corrupt .zip upload must return HTTP 400 (never 500!)
    r_bad_zip = client_wiz.post(
        "/api/jobs/upload-files",
        data={"job_id": "job-corrupt", "title": "Corrupt Archive"},
        files=[("files", ("corrupt.zip", b"NOT_A_VALID_ZIP_HEADER", "application/zip"))],
    )
    assert r_bad_zip.status_code == 400, f"Expected 400 on corrupt zip, got {r_bad_zip.status_code}: {r_bad_zip.text}"

    # Malicious Zip-Slip archive (../evil.txt) must be rejected cleanly
    slip_buf = io.BytesIO()
    with zipfile.ZipFile(slip_buf, "w") as zf_evil:
        zf_evil.writestr("../evil_escape.txt", "blocked")
    slip_zip_path = TMP_DIR / "evil_slip.zip"
    slip_zip_path.write_bytes(slip_buf.getvalue())
    slip_blocked = False
    try:
        evidence.safe_extract_zip(slip_zip_path, TMP_DIR / "slip_target")
    except ValueError:
        slip_blocked = True
    assert slip_blocked, "safe_extract_zip failed to block '../evil_escape.txt' Zip-Slip attack!"

    r_slip_http = client_wiz.post(
        "/api/jobs/upload-files",
        data={"job_id": "job-slip", "title": "Zip Slip Attempt"},
        files=[("files", ("evil.zip", slip_buf.getvalue(), "application/zip"))],
    )
    assert r_slip_http.status_code == 400, f"Expected 400 on Zip-Slip upload, got {r_slip_http.status_code}"

    # Smart port finder check
    picked_port = run_engine.find_available_port("127.0.0.1", start_port=18765, max_tries=10)
    assert 18765 <= picked_port < 18775

    # UI Wizard, Rebranding, Mission Briefing Hub, Dual Nav, Radnabot Mascot & Android PWA/LAN DOM contract
    wiz_html = client_wiz.get("/").text
    assert "Report Document Skill" in wiz_html, "Missing 'Report Document Skill' rebranding in UI HTML"
    for required_dom in (
        'id="welcomeOverlay"',
        'id="missionBriefingHub"',
        'id="verticalStageRail"',
        'id="mobileBottomNav"',
        'id="liveMissionBar"',
        'id="wizardStepper"',
        'id="assistantFab"',
        'id="radnabotBubble"',
        'Radnabot',
        'id="assistantDrawer"',
        'id="assistantTourOverlay"',
        'class="stage-explainer"',
        'class="dossier-drawer"',
        'id="customTemplateBox"',
        'id="qaNinetyTenBox"',
        'reload-chamber-p3r.png',
        'dropzone-visual-p3r.png',
        'studio-hero-keyart.png',
        'radnabot-mascot.png',
        'stage-dossier-card.png',
        'data-explainer-step="1"',
        'data-explainer-step="5"',
        'rel="manifest"',
        'data-step="1"',
        'data-step="2"',
        'data-step="3"',
        'data-step="4"',
        'data-step="5"',
    ):
        assert required_dom in wiz_html, f"Missing interactive wizard/portal DOM contract: {required_dom}"

    for asset_name in (
        "emblem-redocs-p3r.png",
        "reload-chamber-p3r.png",
        "dropzone-visual-p3r.png",
        "studio-hero-keyart.png",
        "radnabot-mascot.png",
        "stage-dossier-card.png",
    ):
        r_asset = client_wiz.get(f"/assets/{asset_name}")
        assert r_asset.status_code == 200 and len(r_asset.content) > 512, f"Asset route failed: /assets/{asset_name}"

    app_js_txt = client_wiz.get("/static/app.js").text
    for required_js in ("getRadnabotReactiveCue", "missionBriefingHub", "liveMissionBar"):
        assert required_js in app_js_txt, f"Missing reactive portal JS contract in app.js: {required_js}"

    # Android PWA manifest & Service Worker endpoints + LAN IP helper
    for manifest_route in ("/static/manifest.json", "/manifest.json"):
        r_man = client_wiz.get(manifest_route)
        assert r_man.status_code == 200, f"PWA manifest route failed ({manifest_route}): {r_man.status_code}"
        man_json = r_man.json()
        assert "Report Document Skill" in man_json.get("name", ""), f"Manifest missing rebranded name: {man_json}"
        assert man_json.get("display") == "standalone", f"Manifest must be standalone PWA: {man_json}"

    r_sw = client_wiz.get("/sw.js")
    assert r_sw.status_code == 200 and "fetch" in r_sw.text, "PWA Service Worker /sw.js missing or invalid"

    lan_ip = run_engine.detect_lan_ip()
    assert isinstance(lan_ip, str) and len(lan_ip.split(".")) == 4, f"Invalid LAN IP detected: {lan_ip}"
    parsed_lan = run_engine.build_arg_parser().parse_args(["--lan"])
    assert parsed_lan.lan is True
    assert (REPO_ROOT / "CHANGELOG.md").exists(), "Missing CHANGELOG.md"
    assert (REPO_ROOT / "launch_engine_android.bat").exists(), "Missing 1-click Android LAN launcher"

    # Verify Web AI bundle is self-contained with redocs_skill/SKILL.md for zero-install Web AI users
    web_zip_file = TMP_DIR / "engine_ws" / "bundles" / "redocs_web_bundle.zip"
    with zipfile.ZipFile(web_zip_file, "r") as zf_web_chk:
        assert "redocs_skill/SKILL.md" in zf_web_chk.namelist(), "Web AI bundle must include redocs_skill/SKILL.md"

    results["15_wizard_onboarding_and_resilience"] = {
        "status": "PASS",
        "rebranded_title": True,
        "first_run_gate": True,
        "assistant_and_tour_dom": True,
        "pwa_manifest_and_lan": True,
        "corrupt_zip_400": True,
        "zip_slip_blocked": True,
        "smart_port_probe": picked_port,
        "wizard_steps_dom": 5,
    }

    # 16. Custom Saved Templates API, Lecturer Notes, 90%/10% Verification Rule & Watermarks-Remover v0.7+ Hygiene
    # 16a. Invalid non-DOCX upload to /api/templates/upload must return 400
    r_bad_tpl = client_wiz.post(
        "/api/templates/upload",
        data={"name": "Fake Template"},
        files=[("file", ("not_a_docx.txt", b"plain text", "text/plain"))],
    )
    assert r_bad_tpl.status_code == 400, f"Expected 400 on non-docx template, got {r_bad_tpl.status_code}"

    # 16b. Upload valid custom .docx template, verify listing, compile Web AI prompt with custom template + lecturer_notes + 90%/10% rule, then delete
    valid_tpl_bytes = (REPO_ROOT / "skills" / "redocs" / "assets" / "templates" / "compact-engineering.docx").read_bytes()
    r_up_tpl = client_wiz.post(
        "/api/templates/upload",
        data={"name": "Lab Elektronika"},
        files=[("file", ("dosen_elins.docx", valid_tpl_bytes, "application/vnd.openxmlformats-officedocument.wordprocessingml.document"))],
    )
    assert r_up_tpl.status_code == 200, f"Custom template upload failed: {r_up_tpl.text}"
    tpl_entry = r_up_tpl.json()["template"]
    assert tpl_entry["id"] == "custom:lab-elektronika" and tpl_entry["slug"] == "lab-elektronika"

    r_list_tpl = client_wiz.get("/api/templates")
    assert r_list_tpl.status_code == 200
    custom_ids = [t["id"] for t in r_list_tpl.json()["custom"]]
    assert "custom:lab-elektronika" in custom_ids

    r_comp_custom = client_wiz.post(
        "/api/jobs/compile-prompt",
        json={
            "target_host": "web",
            "language": "id",
            "outputs": ["docx"],
            "confirmed_session_open": True,
            "jobs": [
                {
                    "job_id": "job-01",
                    "title": "Uji Penguat Operasional",
                    "mode": "full",
                    "template": "custom:lab-elektronika",
                    "source_path": str(SAMPLE_DIR / "data"),
                    "lecturer_notes": "Maksimal 6 halaman, margin 4-3-3-3, bahas perbandingan datasheet LM741.",
                }
            ],
        },
    )
    assert r_comp_custom.status_code == 200, r_comp_custom.text
    comp_custom_json = r_comp_custom.json()
    mp_txt = comp_custom_json["master_prompt"]
    assert "datasheet LM741" in mp_txt, "lecturer_notes missing from compiled Master Prompt"
    assert "90%" in mp_txt and "10%" in mp_txt, "90%/10% verification rule missing from compiled Master Prompt"
    assert str(TMP_DIR) not in mp_txt, "Local path leaked in Web AI prompt with custom template!"

    wiz_bundle_zip = TMP_DIR / "engine_ws_wiz" / "bundles" / "redocs_web_bundle.zip"
    with zipfile.ZipFile(wiz_bundle_zip, "r") as zf_cust:
        assert "templates/lab-elektronika.docx" in zf_cust.namelist(), "Custom template missing from redocs_web_bundle.zip"
        bm_data = json.loads(zf_cust.read("bundle_manifest.json").decode("utf-8"))
        assert "datasheet LM741" in bm_data["jobs"][0].get("lecturer_notes", "")

    r_del_tpl = client_wiz.delete("/api/templates/lab-elektronika")
    assert r_del_tpl.status_code == 200
    assert client_wiz.get("/api/templates").json()["custom"] == []

    # 16c. Watermarks-Remover v0.7+ Layer A parity: exotic spaces -> ' ', Unicode Tags stripped, Thai ZWSP preserved, XML CDATA protected
    exotic_sample = "Tegangan\u00a0ukur\u202f5.0V\U000e0001\U000e007f dan\u200bdata"
    cleaned_exotic, hits_exotic = hygiene.clean_text_invisibles(exotic_sample)
    assert cleaned_exotic == "Tegangan ukur 5.0V dan data" or cleaned_exotic == "Tegangan ukur 5.0V dandata"
    assert "Tegangan ukur 5.0V" in cleaned_exotic and "\U000e0001" not in cleaned_exotic and hits_exotic >= 4

    thai_sample = "ภาษา\u200bไทย dan\u200bLatin"
    cleaned_thai, hits_thai = hygiene.clean_text_invisibles(thai_sample)
    assert "ภาษา\u200bไทย" in cleaned_thai, "U+200B between Thai spaceless script characters must be preserved!"
    assert "danLatin" in cleaned_thai and hits_thai == 1, f"Latin ZWSP must be stripped (got {cleaned_thai!r}, hits={hits_thai})"

    cdata_xml = "<w:p><w:t>Bersih\u200bTeks</w:t><![CDATA[RAW\u200b\u00a0CDATA\U000e0001]]></w:p>"
    cleaned_xml, hits_xml = hygiene.clean_xml_preserving_cdata(cdata_xml)
    assert "<w:t>BersihTeks</w:t>" in cleaned_xml and hits_xml == 1
    assert "<![CDATA[RAW\u200b\u00a0CDATA\U000e0001]]>" in cleaned_xml, "CDATA section was corrupted during XML cleaning!"

    # 16d. SKILL.md agentskills.io / Claude.ai Skills frontmatter spec validation
    skill_raw = (REPO_ROOT / "skills" / "redocs" / "SKILL.md").read_text(encoding="utf-8")
    assert skill_raw.startswith("---\n")
    fm_block = skill_raw.split("---\n", 2)[1]
    assert "license: MIT" in fm_block, "SKILL.md frontmatter should include 'license: MIT'"
    desc_lines = []
    in_desc = False
    for line in fm_block.splitlines():
        if line.startswith("description:"):
            in_desc = True
            continue
        if in_desc:
            if line.startswith("  "):
                desc_lines.append(line.strip())
            else:
                break
    desc_joined = " ".join(desc_lines)
    assert 40 <= len(desc_joined) <= 1024, f"SKILL.md description length out of spec: {len(desc_joined)}"

    results["16_custom_templates_notes_90_10_and_hygiene_v07"] = {
        "status": "PASS",
        "custom_template_crud_and_bundle": True,
        "lecturer_notes_injected": True,
        "ninety_ten_rule_enforced": True,
        "hygiene_exotic_tags_thai_cdata": True,
        "skill_frontmatter_desc_chars": len(desc_joined),
    }

    print("\n=== ReDocS END-TO-END EVALUATION SUMMARY ===")
    print(json.dumps(results, indent=2, ensure_ascii=False))
    (TMP_DIR / "eval_results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
