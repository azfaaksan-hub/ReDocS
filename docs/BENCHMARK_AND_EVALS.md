# Verified Evaluation & Benchmark Report — Report Document Skill (`ReDocS`)

This document records **reproducible automated test results** on the bundled non-private synthetic dataset (`examples/sample-rc-circuit/`) alongside an **anonymized real-world validation summary** (zero personal names, student IDs, or private institutional materials).

---

## 1. Automated End-to-End Test Suite (`python tests/run_redocs_evals.py`)

Executed on Windows 11 (`Python 3.10.11`, PDF Engine: `wordcraft_cli`):

| Test Gate | Module Tested | Measured Result | Status |
| :--- | :--- | :--- | :---: |
| **1. Environment & Engine Probe** | `ReDocS Intake` (`redocs_setup.py`) | Python `3.10.11`, all 5 core packages present, PDF engine auto-detected | **PASS** |
| **2. Evidence Manifest Scan** | `ReDocS Evidence` (`redocs_evidence.py`) | Indexed `rc_charging_data.csv` (9 measurement rows), `0` errors | **PASS** |
| **3. Scientific Plot + DOCX/PDF Build** | `ReDocS DocForge` (`redocs_docforge.py`) | 300-DPI curve (`mean_error_pct = 0.76%`), generated `.docx` & `.pdf` | **PASS** |
| **4. Layer A & Container Hygiene** | `ReDocS ProsePolish` (`redocs_hygiene.py`) | `8` DOCX scrub actions, PDF Info + XMP cleared, `2/2` invisible chars stripped | **PASS** |
| **5. Visual & Convention QA** | `ReDocS VisualGuard` (`redocs_qa.py`) | `2` balanced pages, `2/2` bold-prefix captions, `0` in-text citations, `0` warnings | **PASS** |
| **6. Google Docs Scope-Lock Guard** | `ReDocS CloudSync` (`redocs_gdocs.py`) | Positive: `0` collateral edits (`exit=0`); Negative collateral edit blocked (`exit=2`) | **PASS** |
| **7. Built-In Generic Starter Templates** | `ReDocS DocForge` (`assets/templates/`) | All 4 starter `.docx` templates verified (`academic-standard`, `compact-engineering`, `kti-paper`, `prelab-worksheet`), `0` invisible chars | **PASS** |
| **8. CLI Parity & Repo Link Audit** | All `ReDocS` CLIs & Markdown docs | `6/6` CloudSync subcommands present (`fetch`, `verify-scope`, `auth-status`, `auth-login`, `live-inspect`, `live-push-docx`), `0` broken links | **PASS** |
| **9. Provenance Ledger & Pre-Lab Mode** | `redocs_evidence.py`, `redocs_docforge.py` | Emitted `evidence_ledger.json` (`used` + `duplicate` + missing detector), built Pre-Lab `.docx` without unrequested PDF | **PASS** |
| **10. Citation Verifier & Rubric Grader** | `redocs_citations.py`, `redocs_qa.py` | Offline graceful fallback (`skipped_offline`, `exit=0`), cross-consistency passed, rubric `readiness_score = 100/100` | **PASS** |
| **11. 3-Report Batch, LaTeX & Track Changes** | `redocs_docforge.py`, `redocs_latex.py`, `redocs_revision.py` | 3 isolated batch jobs (`0` cross-job contamination), selective `--outputs docx` skipped PDF, `.tex`/`.bib` & OOXML `<w:ins>`/`<w:del>` verified | **PASS** |
| **12. ReDocS Engine App (CLI + Web AI)** | `engine/app.py`, `engine/compiler.py` | Scanned 3 batch jobs via FastAPI, compiled CLI Master Prompt + Web-Safe Prompt (`0` local paths) + `redocs_web_bundle.zip` | **PASS** |
| **13. OS Pickers, Multi-File & EXE Builder** | `engine/app.py`, `engine/paths.py`, `engine/build_exe.py` | Loose multi-file upload (`PNG + CSV`), `output_dir` routed in CLI & scrubbed in Web AI, `_MEIPASS` path resolver, `.ico` & PyInstaller dry-run verified | **PASS** |
| **14. Opt-In Verified Topics & MIT Stats** | `redocs_setup.py`, `redocs_stats.py`, `engine/app.py` | Default `share_verified_topics=False`, `0` silent telemetry, local counter + anonymous MIT-compliant GitHub Showcase Issue URL & auto-counter workflow verified | **PASS** |
| **15. Interactive Wizard, Assistant & PWA** | `engine/run_engine.py`, `engine/app.py`, `engine/static/*` | First-run welcome gate, single-step clickable wizard (`1..5`), spotlight pop-up tour & stage assistant, PWA manifest/SW + `--lan`, corrupt-ZIP `400` & Zip-Slip blocked | **PASS** |
| **16. Custom Templates, Notes, 90/10 & Hygiene v0.7+** | `engine/app.py`, `engine/compiler.py`, `redocs_hygiene.py` | Saved `.docx` template CRUD + Web ZIP auto-bundling (`0` local paths), `lecturer_notes`, mandatory `90%/10%` check notice, exotic-space/Tag-char/Thai-ZWSP/CDATA hygiene & `SKILL.md` spec verified | **PASS** |

### Visual Proof of Generated Sample Output

| Page 1 (Title, Intro, Styled Table 1) | Page 2 (300-DPI Figure 1, Analysis, Conclusion, References) |
| :---: | :---: |
| ![Sample Page 1](../examples/sample-rc-circuit/output/qa_renders/Sample_Lab_Report_RC_Circuit_p01.png) | ![Sample Page 2](../examples/sample-rc-circuit/output/qa_renders/Sample_Lab_Report_RC_Circuit_p02.png) |

---

## 2. Anonymized Real-World Validation Track Record

Before packaging `ReDocS` as a public open-source skill, its underlying 6-role architecture and verification gates were field-tested across **15+ real academic & engineering deliverables** (kept strictly private and excluded from this repository):

| Document Category | Count Tested | Verified Outcomes |
| :--- | :---: | :--- |
| **Nuclear Electronics & Instrumentation Lab Reports** | 6 reports (18–29 pages each) | 100% observed oscilloscope/MCA data, 0 blank pages, 0 in-text citations |
| **IoT, MQTT, SCADA & Control Systems Reports** | 7 reports (11–20 pages each) | Multi-template adaptation (Times New Roman & Compact Verdana), video frames converted cleanly to photo evidence |
| **RF & Radiation Protection Technical Reports** | 3 reports (21–38 pages each) | Native institutional template cloning & publication-grade matplotlib plots |
| **Collaborative Google Docs Group Project Chapter** | 1 live shared doc (32 pages) | Surgical single-chapter edit (`0 collateral edits`), conflict guard prevented overwriting teammate edits, live OAuth push verified |
| **Scientific Papers (KTI) & Field Activity Reports** | 2+ deliverables | Clean academic formatting, custom letterhead preservation, and visual QA |
