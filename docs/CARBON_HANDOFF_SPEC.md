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

### B1. Companion Local App (`engine/`) — Local Web App + Desktop Window Mode (`--app`)
Keep the app lightweight, local-first, cross-OS (Windows/macOS/Linux), zero-Electron-bloat, and privacy-safe:

- **Launch Architecture (`engine/run_engine.py` + `launch_engine.bat` / `launch_engine.sh`):**
  - Starts a local `FastAPI` + `Uvicorn` server on `http://127.0.0.1:8765` (thin HTTP layer over `skills/redocs/scripts/`).
  - Auto-launches in **Desktop App Window Mode** using Chrome/Edge `--app=http://127.0.0.1:8765` (borderless app window without browser address bar), with graceful fallback to the system default browser tab if Chromium is unavailable.
- **Dual-Target Host Support (`CLI Local Agent` vs `Web AI Chat`):**
  - Users toggle their active AI target right in the Engine UI:
    1. **`CLI / Local Agent` (`agy`, Claude Code, Codex CLI, Cursor, Gemini CLI):** Compiles a **One-Shot Master Prompt** referencing local verified paths, `job_manifest.json`, and automated `ReDocS` Python scripts.
    2. **`Web AI Chat` (ChatGPT Web, Claude.ai, Gemini Web, DeepSeek Web):** Since Web AI chats cannot access local disk paths, the Engine automatically packages a lean **`redocs_web_bundle.zip`** (containing only `used` web-optimized photos, CSVs, extracted chat/module text, and reference template `.docx` — stripping duplicates and heavy video) and compiles a **Web-Safe One-Shot Master Prompt** (zero local filesystem paths; instructs the Web AI to read the uploaded bundle and return downloadable `.docx`/`.pdf`/`.tex` or a ready Python builder script; after download, the user drops the output into the local Engine QA tab to verify).
- **Mandatory Pinned Warning Banner & Short Confirmation Gate (Adaptive by Target Host):**
  - Must appear pinned at the top of the workspace AND directly above the **Copy / Fire Master Prompt** button.
  - **CLI Mode Banner:**
    - *ID:* *"Jangan tutup AI / CLI yang sedang aktif. ReDocS Engine hanya memindai berkas dan menyusun Master Prompt siap pakai — tempelkan hasil prompt ke AI/CLI Anda untuk membuat laporan."*
    - *EN:* *"Keep your active AI / CLI session open. ReDocS Engine only scans local files and compiles a ready-to-run Master Prompt — paste its output into your open AI/CLI to generate the report."*
    - *Short Confirmation Checkbox (gates Copy button):* *"Saya paham — sesi AI/CLI saya masih terbuka"* / *"Got it — my AI/CLI session is still open."*
  - **Web AI Mode Banner:**
    - *ID:* *"Jangan tutup tab AI Web Anda. Unduh `redocs_web_bundle.zip`, unggah ke tab AI Web (ChatGPT / Claude / Gemini), lalu tempelkan Master Prompt dari Engine ini."*
    - *EN:* *"Keep your Web AI tab open. Download `redocs_web_bundle.zip`, upload it to your Web AI chat, then paste this compiled Master Prompt."*
    - *Short Confirmation Checkbox (gates Copy button):* *"Saya paham — tab AI Web terbuka & siap unggah `redocs_web_bundle.zip`"* / *"Got it — Web AI tab is open and ready for `redocs_web_bundle.zip`."*
- **Backend Endpoints (`FastAPI` thin HTTP layer over `skills/redocs/scripts/`):**
  - `GET /api/health`, `GET /api/profile`, `POST /api/profile`
  - `POST /api/jobs/scan` — accepts local folder path(s) or uploaded `.zip` archive(s) for `1..N` jobs (e.g., 3 lab reports at once), runs `redocs_evidence.py`, detects missing modules/templates, and returns structured `evidence_ledger.json` per job.
  - `POST /api/jobs/compile-prompt` — accepts `target_host: "cli" | "web"`, `jobs[]` (`1..N`), requested output formats (`docx`/`pdf`/`latex`), fallback templates, clarifying answers, and optional Google Docs scope-lock; emits:
    1. `master_prompt` (One-Shot compiled prompt with pre-confirmation & regulatory guardrails),
    2. `job_manifest.json` saved on disk,
    3. `web_bundle_url` (`redocs_web_bundle.zip`) when `target_host == "web"`.
  - `POST /api/jobs/verify` — runs `redocs_qa.py`, `redocs_citations.py`, and `redocs_hygiene.py` on generated outputs and returns rendered PNG page previews + rubric score.
- **Visual Direction — Original *Persona 3 Reload*–Inspired Studio Theme (MIT-Safe Homage):**
  - **Color Tokens:** Deep Midnight Navy (`#071329`), Cobalt Sapphire (`#0B3B8C`), Electric Cyan (`#1BE7FF` / `#38BDF8`), Crisp Ice White (`#F4FAFF`), sharp black/cobalt diagonal `clip-path` polygons, translucent glass panels, subtle underwater caustic shimmer, and full `prefers-reduced-motion` support.
  - **Copyright Safety:** 100% original science/lab iconography and geometry — zero third-party characters or trademarks.
  - **Signature UI Mechanic — 6-Chamber "RELOAD" Menu / Stage Wheel:** Uses `engine/assets/reload-chamber-p3r.png` (and matching crisp SVG/CSS kinetic rotation) where the **6 glowing cyan chambers map directly to the 6 ReDocS Phases/Roles** (1: Intake, 2: Evidence, 3: Data/Fig, 4: DocForge, 5: VisualGuard/Hygiene, 6: CloudSync). Armed stages illuminate their chamber; triggering **"RELOAD & COMPILE"** executes a crisp diagonal kinetic transition and locks the One-Shot Master Prompt.
  - **Pre-Built Clean PNG Assets Already Shipped in `engine/assets/`:**
    - `engine/assets/emblem-redocs-p3r.png` — App emblem / header lockup / favicon source
    - `engine/assets/hero-bg-p3r.png` — 16:9 hero backdrop (dark readable left half, cobalt/cyan shards & sine wave right half)
    - `engine/assets/dropzone-visual-p3r.png` — 16:9 folder/ZIP evidence dropzone illustration
    - `engine/assets/reload-chamber-p3r.png` — 1:1 6-chamber tactical reload menu / phase wheel emblem
- **Frontend Flow (5 Crisp Screens / Panels):**
  - Step 1: **Target Host (`CLI` vs `Web AI`), Batch Count (`1..N`), & Output Formats (`Word` / `PDF` / `LaTeX` / Combo)**
  - Step 2: **Drop/Select Folder or ZIP** per job (uses `dropzone-visual-p3r.png`) → instant deterministic scan showing detected photos, CSVs, templates, modules, and missing-material pills
  - Step 3: **Smart Clarification Drawer** (only appears for missing templates or missing lab modules)
  - Step 4: **6-Chamber RELOAD & One-Shot Prompt Console** (pinned warning banner + short confirmation checkbox + **Download `redocs_web_bundle.zip`** when in Web AI mode + **Copy Master Prompt** / **Save `job_manifest.json`**)
  - Step 5: **Post-Run VisualGuard QA Viewer** (rendered PNG page previews, rubric readiness score, citation status, and hygiene scrub button)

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
   - `POST /api/jobs/compile-prompt` returns a valid, non-empty One-Shot Master Prompt containing all `N` job paths, requested output formats, and zero-fabrication/confirmation guardrails for `target_host="cli"`, and generates a valid `redocs_web_bundle.zip` + zero-local-path prompt for `target_host="web"`.
   - Zero hardcoded personal paths, credentials, or private files anywhere in the repository.
   - Zero broken local Markdown links across all docs.
