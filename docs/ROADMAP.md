# Roadmap — Report Document Skill (`ReDocS`)

This roadmap defines the phased evolution of **Report Document Skill (`ReDocS`)** from the lean, battle-tested **v1.0.0** core release through **v1.1.0** (quality & pre-lab upgrades) and **v1.2.0+** (the companion **ReDocS Engine App**, one-shot prompt compiler, interactive guided assistant, Android PWA/LAN support, batch execution, and revision ecosystem).

---

## v1.0.0 — Foundation Release *(Shipped)*

- Self-contained cross-agent skill (`skills/redocs/SKILL.md` + `.claude-plugin/plugin.json`) compatible with Antigravity (`agy`), Claude Code, Codex CLI, Cursor, and Gemini CLI.
- **6 Bilingual Specialist Roles (`EN` + `ID`)** with modular 8-part prompt anatomy (`skills/redocs/agents/`).
- **Phase 0 & Phase 0.5 Pre-Intake Check-In:** First-time profile wizard, Engine-vs-Skill mode selection, input folder/ZIP discovery with helpful prompts, single vs batch job scoping, and token-saving output format selector (`Word`, `PDF`, `LaTeX`, or combinations).
- **6 Standalone Internal Modules (`scripts/`):** `Intake`, `Evidence`, `DocForge`, `VisualGuard`, `ProsePolish`, and `CloudSync` (Google Docs Mode A zero-auth & Mode B OAuth live sync with Scope-Lock).
- **3 Built-In Generic Starter Templates:** `academic-standard.docx`, `compact-engineering.docx`, and `kti-paper.docx`.
- **Automated 8/8 End-to-End Evaluation Suite** (`tests/run_redocs_evals.py`) + GitHub Actions CI (`.github/workflows/ci.yml`).

---

## v1.1.0 — Core Quality, Pre-Lab & Batch CLI Upgrades *(Shipped in v1.2.0)*

> **Role Impact:** Zero new roles required — all 4 capabilities fit cleanly into the existing 6 core roles (Roles 1, 2, 4, and 5) to keep startup context lean.

1. **Pre-Lab / Temporary Report Mode (`lapsem`)**
   - Adds `skills/redocs/assets/templates/prelab-worksheet.docx` and `--mode prelab|full|kti` in `redocs_docforge.py`.
   - Generates structured pre-lab worksheets (Objectives, Concise Theory, Apparatus/Procedures, and Blank Observation Tables ready for lab entry).
2. **Evidence Provenance Ledger (`evidence_ledger.json`)**
   - Upgrades `redocs_evidence.py` to record explicit per-file disposition (`used`, `duplicate`, `excluded_blur`, `missing`) plus `anomalies_or_failed_runs` so Zero-Fabrication claims are auditable file-by-file.
3. **Citation / DOI Reality Checker (`scripts/redocs_citations.py`)**
   - Optional zero-API-key reference verifier querying CrossRef and OpenAlex to catch hallucinated DOIs/titles; gracefully skips when offline.
4. **Rubric & Cross-Consistency Self-Grader (`scripts/redocs_qa.py`)**
   - Verifies numerical agreement between data tables (`metrics.json`) and discussion prose, and scores report readiness against an optional lecturer rubric checklist.
5. **CLI Batch Runner & Selective Format Pipeline (`--outputs docx,pdf,tex`)**
   - Deterministic CLI support for queuing `1..N` isolated report jobs (e.g., 3 lab reports in one batch) and executing only the exact output formats requested by the user to conserve tokens.

---

## v1.2.0 — Companion ReDocS Engine App & Ecosystem Power-Ups *(Shipped)*

> **Role Impact:** Adds **1 optional on-demand role** — **Role 7: Revision & Peer-Review Specialist** (*Spesialis Revisi & Peer-Review*), loaded only when revising graded/reviewed drafts (`0` token overhead for new reports).

1. **Companion `ReDocS Engine App` (Local Web UI + FastAPI + CLI Bridge)**
   - **Zero-Token Pre-Processing:** Users drop folders/ZIPs (WhatsApp chats, photos, CSVs, templates, modules), pick single or multi-report batch (`1..N` reports), pick output formats (`Word`, `PDF`, `LaTeX`, or combo), and configure rules in a clean local interface.
   - **One-Shot Compiled Master Prompt Generator:** Runs `redocs_evidence.py` and `redocs_setup.py` locally (`0` LLM tokens), validates missing files/fallbacks in the UI, and outputs a **single, regulation-compliant, confirmation-ready Master Prompt** (plus `job_manifest.json`) that the user pastes or dispatches directly to any AI CLI/app (`agy`, Claude Code, Codex, Cursor, Gemini CLI) so the entire report (or 3-report batch) runs in **one prompt**.
2. **Single-File Style Profile (`style-profile.json`)**
   - Shareable JSON styling presets (fonts, margins, campus header/footer rules, caption rules) so classmates or departments share consistent formatting without trading raw `.docx` files.
3. **Word Track Changes Revision Mode (`scripts/redocs_revision.py` + Role 7)**
   - Emits OOXML `<w:ins>` / `<w:del>` revisions and a response-to-reviewer matrix when updating a report based on lecturer feedback.
4. **LaTeX / Overleaf Export Adapter (`scripts/redocs_latex.py`)**
   - Native `.tex` output (IEEE / Springer / Academic Standard) with automatic `.bib` export for STEM/research workflows.

---

## v1.3.0 — Cinematic Mission Hub, Dual-Device Nav, Python 3.10–3.14+ & Use-Case Install Hub *(Current Release — 16/16 Evals Passing)*

1. **Official Rebranding to Report Document Skill (`ReDocS`)**
   - Unified product identity across READMEs, PRDs, Windows Installer, plugin manifests, and visual studio banners while keeping `azfaaksan-hub/ReDocS` and `redocs` CLI identifiers intact.
2. **Mission Briefing Hub (`00`), Dual-Device Navigation & 3D Reactive `Radnabot` (`ID / EN`)**
   - Added `00 · Mission Briefing Hub`, Desktop Vertical Chapter Rail, Android Sticky Bottom Thumb Nav, Live Mission Bar (`○` → `✓`), and 3D reactive `Radnabot`.
3. **Frozen `.exe` Bundling Fix, Python `3.10–3.14+` CI Matrix & Use-Case Install Hub**
   - Fixed PyInstaller bundling (`python-docx`, `lxml`, `PyMuPDF`) with CI `/api/health` smoke test, added Python `3.10–3.14` CI matrix + PEP 668 auto-`.venv`, and published bilingual `INSTALL_GUIDE` with Android companion & AI app badges.

---

## v2.0.0 — Native Rust+Flutter Suite, Scientific `redocs-core` Library, Guide Book Web & HAKI DJKI Readiness *(In Progress — See [PRD_V2.id.md](./PRD_V2.id.md))*

1. **Phase 1 — GitHub Pages Guide Book (`MkDocs Material`) & 100% MIT/Apache-2.0 License Hygiene**
   - Launch interactive documentation book at `https://azfaaksan-hub.github.io/ReDocS/`, streamline `README.md`/`README.id.md`, replace AGPL `PyMuPDF` with MIT/Apache-2.0 alternatives, remove third-party naming, and add `THIRD_PARTY_LICENSES.md`.
2. **Phase 2 — Standalone Scientific Rust Library (`crates/redocs-core`)**
   - Publishable, HAKI-ready original library grounded in **ISO/IEC Guide 98-3 (GUM)** uncertainty propagation, **W3C PROV / FAIR** cryptographic evidence ledger, numerical claim verification, **ECMA-376 OOXML** chapter scope-lock, **UTS #39** Unicode hygiene, and **Zip-Bomb / Zip-Slip / XXE** security guards.
3. **Phase 3 & 4 — Native Desktop (Windows `.exe`/`.msi`) & Android (`.apk`) App (`Flutter + Rust FFI`)**
   - True native GPU-rendered slim workspace inspired by T3 Code, Discord, and WhatsApp (5 curated themes, SQLite WAL local-first DB with crash recovery, OS secure storage, Android 2-Way Share Sheet, and reactive 3D `Radnabot`).
4. **Phase 5 — Native CI/CD Releases, e-HakCipta DJKI Dossier & Short Launch Demo**
   - Automated Windows & Android `.apk` builds with `SHA256SUMS.txt` plus complete Indonesian DJKI Copyright registration package (`docs/haki/`).

---

## Engineering Handoff Specification

For contributors or coding models implementing **v1.1.0** and **v1.2.0** (including the companion `ReDocS Engine App`), see the complete implementation blueprint and test contract in [docs/CARBON_HANDOFF_SPEC.md](./CARBON_HANDOFF_SPEC.md).
