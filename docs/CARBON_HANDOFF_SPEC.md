# Engineering Implementation Spec — `ReDocS` v1.1.0 & v1.2.0 (Engine App + Core Upgrades)

> **Audience:** Coding agent / engineer implementing **v1.1.0** (Core Quality, Pre-Lab, Batch CLI & Selective Output) and **v1.2.0** (Companion `ReDocS Engine App`, One-Shot Master Prompt Compiler, Style Profile, Track Changes, LaTeX Adapter, & Role 7).
> **Baseline:** All **v1.0.0** tests pass (`python tests/run_redocs_evals.py` → `8/8 PASS`, exit code `0`). Do not regress any v1.0.0 contract.

---

## 1. Architectural Principles

1. **Zero Token Waste by Design:** Heavy deterministic tasks (ZIP extraction, file inventory, image/video classification, profile loading, batch job queuing, template validation) run locally in Python (`0` LLM tokens) before the AI model is even prompted.
2. **One-Shot Compiled Prompt Handoff:** The `ReDocS Engine App` compiles all verified local evidence, user preferences, output format flags, and regulatory guardrails into **one confirmation-ready Master Prompt** (+ `job_manifest.json`) so the user can trigger an entire report — or a multi-report batch (e.g., 3 reports at once) — in **1 prompt** inside any AI CLI/app (`agy`, Claude Code, Codex CLI, Cursor, Gemini CLI).
3. **Dual-Track Compatibility:** Every workflow MUST work both **with** the `ReDocS Engine App` and **without** it (`skill-only` mode).
4. **Strict Job Isolation in Batch Mode (`1..N`):** When processing `N` reports in a single run, every job has its own `job_id`, `evidence_ledger.json`, `template`, `output_formats`, and `output_dir` so measurements never leak between experiments.
5. **Smallest Complete Diff & TDD:** Keep dependencies minimal (Python standard library + existing `setup/requirements.txt` + optional FastAPI/Uvicorn for the local Engine App); add deterministic unit/integration tests for every new module.

---

## 2. Workstream A — v1.1.0 Core Quality, Pre-Lab & Batch CLI

### A1. Pre-Intake Profile & Mode Fields (`skills/redocs/scripts/redocs_setup.py`)
Extend `~/.config/redocs/profile.json` schema (backward-compatible with v1.0.0 defaults):
- `workflow_mode`: `"skill-only"` | `"engine-app"` (default: `"skill-only"`)
- `default_outputs`: list of `["docx", "pdf", "latex"]` (default: `["docx", "pdf"]`)
- Add CLI flags to `redocs_setup.py configure` so both CLI users and the Engine App can update settings non-interactively.

### A2. Evidence Provenance Ledger (`skills/redocs/scripts/redocs_evidence.py`)
Upgrade `scan` and add `ledger`:
- Emit `evidence_ledger.json` containing:
  - `items[]`: `{id, path, category, sha256_short, status: "used"|"duplicate"|"excluded_blur"|"excluded_unrelated", notes}`
  - `missing_recommended[]`: e.g., `["lecturer_template", "lab_module"]` so Phase 0.5 / Engine UI knows exactly what clarifying questions to display
  - `anomalies_or_failed_runs[]`: optional structured log for failed trials or out-of-range measurements
- Keep backward compatibility with existing `scan --json` output keys.

### A3. Pre-Lab Mode & Selective Output Formats (`skills/redocs/scripts/redocs_docforge.py`)
- Add 4th starter template: `skills/redocs/assets/templates/prelab-worksheet.docx` (Objectives, Concise Theory, Apparatus & Procedure, Blank Observation Table).
- Add `--mode prelab|full|kti` and `--outputs docx,pdf,latex` flags:
  - If `--outputs docx` → skip PDF conversion completely.
  - If `--outputs pdf` → build intermediate `.docx` in temp dir, export `.pdf`, clean up temp `.docx`.
  - If `--outputs docx,pdf` → produce and clean both.
- Support batch execution via `redocs_batch.py` (or `--manifest job_manifest.json`) that iterates `jobs[]` cleanly with isolated directories and aggregated summary JSON.

### A4. Citation / DOI Reality Checker (`skills/redocs/scripts/redocs_citations.py`)
- New standalone script:
  - `extract` bibliography entries from `.docx` / `.md` / `.json`.
  - `verify` DOIs and titles against CrossRef (`https://api.crossref.org/works/...`) and OpenAlex (`https://api.openalex.org/works?...`) using Python stdlib `urllib.request` (zero new dependencies, zero API keys).
  - `--offline` or network-timeout graceful fallback: returns `"status": "skipped_offline"` with exit code `0` so offline/CI environments never fail unexpectedly.
  - Flags unverified or mismatched entries clearly (`verified`, `mismatch`, `unverified`, `skipped_offline`).

### A5. Cross-Consistency & Rubric Self-Grader (`skills/redocs/scripts/redocs_qa.py`)
- Add `--metrics <metrics.json>` check: verifies key numeric values (mean, error %, slope, sample count) in `metrics.json` appear consistently in the `.docx`/`.pdf` prose & tables.
- Add `--rubric <rubric.json>` check: scores required sections, caption compliance, citation rule compliance, layout cleanliness, and outputs `readiness_score` (`0–100`) + actionable fix list.

---

## 3. Workstream B — v1.2.0 Companion `ReDocS Engine App` & Ecosystem Power-Ups

### B1. Companion Local App (`apps/redocs-engine/` or `engine/`)
Keep the app lightweight, local-first, zero-cloud-lock-in, and privacy-safe:
- **Backend (`FastAPI` thin HTTP layer over `skills/redocs/scripts/`):**
  - `GET /api/health` & `GET /api/profile` / `POST /api/profile`
  - `POST /api/jobs/scan` — accepts local folder path or uploaded `.zip` archive(s) for `1..N` jobs (e.g., 3 lab reports at once), runs `redocs_evidence.py`, detects missing modules/templates, and returns structured `evidence_ledger.json` per job.
  - `POST /api/jobs/compile-prompt` — takes verified `job_manifest.json` (1..N jobs, selected output formats `docx`/`pdf`/`latex`, fallback templates, answers to missing-module questions, citation rules, Google Docs scope-lock if any) and compiles:
    1. A **One-Shot Master Prompt** (copy-pasteable or dispatchable to CLI agents) that embeds:
       - Explicit pre-confirmation checklist (so the AI confirms compliance once and executes without 10 back-and-forth turns),
       - Exact verified file paths & ledger summary,
       - Requested output format(s) only (token-saving constraint),
       - Isolated per-job targets for multi-report batches (`job-01..job-N`),
       - Mandatory `ReDocS` QA & Hygiene verification commands.
    2. A saved `job_manifest.json` file on disk that the AI model reads deterministically.
  - `POST /api/jobs/verify` — runs `redocs_qa.py`, `redocs_citations.py`, and `redocs_hygiene.py` on generated outputs and surfaces rendered PNG page previews in the UI.
- **Frontend (Clean Single-Page Local UI — Vanilla/React+Vite, intentional non-templated studio aesthetic):**
  - Step 1: **Mode & Batch Setup** (1 report vs Batch 2–5 reports; Output formats: Word / PDF / LaTeX / Combo).
  - Step 2: **Drop/Select Folder or ZIP** per job → instant deterministic scan card showing detected photos, CSVs, templates, modules, and explicit warning pills if template or module is missing.
  - Step 3: **Smart Clarification Drawer** (only opens for missing materials — template selector or 4 module questions).
  - Step 4: **One-Shot Prompt Preview & Export** ("Copy Master Prompt", "Save `job_manifest.json`", or "Copy CLI Command" for `agy` / `claude` / `codex`).
  - Step 5: **Post-Run QA Viewer** (inspect PNG page previews, rubric readiness score, citation status, and hygiene status).

### B2. Ecosystem Power-Ups (v1.2.0)
1. **Single-File Style Profile (`style-profile.json`):** JSON schema + `--style-profile` loader in `redocs_docforge.py` with 3 bundled presets matching the starter templates.
2. **LaTeX / Overleaf Adapter (`skills/redocs/scripts/redocs_latex.py`):** Generates clean `.tex` + `.bib` from the same structured report spec JSON used by `redocs_docforge.py`.
3. **Word Track Changes Revision Mode (`skills/redocs/scripts/redocs_revision.py`) + Optional Role 7 (`skills/redocs/agents/role-7-revision-reviewer.md`):**
   - Takes `original.docx` + `revision_plan.json`, writes OOXML `<w:ins>` and `<w:del>` nodes cleanly, and generates a `Response_to_Reviewer.md` / `.docx` matrix.
   - Role 7 is loaded **only** when revising an existing draft (`0` startup token cost for new reports).

---

## 4. Verification & Acceptance Gates (Must Pass Before Merge)

1. All existing **8/8** checks in `tests/run_redocs_evals.py` remain `PASS`.
2. Add new automated eval gates (`9_evidence_ledger_and_prelab`, `10_citations_offline_and_rubric`, `11_batch_and_selective_outputs`, `12_engine_api_and_prompt_compiler`) verifying:
   - Selective `--outputs docx` skips PDF generation cleanly.
   - Multi-report batch (`N = 3` synthetic jobs) executes with `0` cross-job contamination.
   - `POST /api/jobs/compile-prompt` returns a valid, non-empty One-Shot Master Prompt containing all `N` job paths, requested output formats, and zero-fabrication/confirmation guardrails.
   - Zero hardcoded personal paths, credentials, or private files anywhere in the repository.
   - Zero broken local Markdown links across all docs.
