# Product Requirements Document (PRD) — Report Document Skill (`ReDocS`)

> **[🇮🇩 Baca PRD dalam Bahasa Indonesia](./PRD.id.md)**

| Field | Value |
| :--- | :--- |
| **Product Name** | **Report Document Skill (`ReDocS`)** |
| **Version** | `1.2.1` |
| **Category** | Open-Source AI Agent Skill (`agentskills.io` Standard) |
| **Author** | Muhammad Azfa Al Aksan Munandar (`azfaaksan-hub`) |
| **License** | MIT License |
| **Supported Hosts** | Web AI (ChatGPT, Claude.ai, Gemini Web), Android Mobile PWA (`--lan`), Google Antigravity (`agy`), Claude Code, OpenAI Codex CLI, Cursor, Gemini CLI |

---

## 1. Executive Summary & Problem Statement

Students, researchers, and engineering interns routinely spend hours formatting laboratory practical reports (*laporan praktikum / laprak*), scientific papers (*Karya Tulis Ilmiah / KTI*), project reports, and collaborative Google Docs reports. When using generic AI assistants without structured guardrails, five critical failures occur:
1. **Data Fabrication:** Models guess oscilloscope readings, table values, or experimental steps when photos or modules are incomplete.
2. **Broken Formatting & Layout Drift:** Mixed fonts, orphaned headings, detached figure/table captions, clipped graphs, and blank pages.
3. **Rigid Templates or Missing Guides:** Users often lack a lecturer's `.docx` template or practical module PDF and do not know how to steer the AI.
4. **Collaborator Overwrites in Google Docs:** Editing one chapter in a shared group report risks overwriting teammates' work in other chapters.
5. **Robotic Prose & Dirty Container Metadata:** Formulaic AI transitions, em-dash overuse, invisible Unicode characters, and leftover metadata.

**`ReDocS` (`Report Document Skill`)** solves all five problems inside a **single, self-contained, zero-bloat Agent Skill repository** with 6 bilingual specialist roles, deterministic Python verification gates, smart fallback interviews when materials are missing, and cross-platform DOCX/PDF/Google Docs output.

---

## 2. Target Users & Document Scope

- **Primary Users:** University & polytechnic students (engineering, physics, instrumentation, electronics, computer science, natural sciences), teaching assistants, and academic researchers.
- **Supported Document Types:**
  1. **Laboratory Practical Reports (*Laporan Praktikum / Laprak*)** — multi-chapter standard or compact single/multi-page engineering formats.
  2. **Scientific Papers (*Karya Tulis Ilmiah / KTI*)** — structured academic papers with reproducible data figures and references.
  3. **Project & Field Activity Reports** — engineering project milestones, commissioning reports, and community service (*PEMAS*) documentation.
  4. **Collaborative Google Docs Reports** — chapter-scoped surgical editing (`BAB X` only) without disturbing teammates.

---

## 3. Core Architecture: Rebranded Self-Contained `ReDocS` Modules

Instead of forcing users to install 6 separate third-party plugins, `ReDocS` bundles its own original, unified internal modules under `skills/redocs/`:

| Module | File(s) | Responsibility |
| :--- | :--- | :--- |
| **`ReDocS Core`** | `skills/redocs/SKILL.md` | Master 6-phase workflow orchestrator & progressive disclosure hub |
| **`ReDocS Intake`** | `scripts/redocs_setup.py`, `references/onboarding-and-fallbacks.md` | First-time user profile wizard (`~/.config/redocs/profile.json`) & missing-input clarifying interview |
| **`ReDocS Evidence`** | `scripts/redocs_evidence.py` | Inventories ZIP/WhatsApp exports, photos, CSVs, handwritten notes, modules, and optional video-frame extraction |
| **`ReDocS DocForge`** | `scripts/redocs_docforge.py`, `assets/templates/` | Cross-platform `.docx` builder & PDF converter (auto-detects WordCraft CLI / LibreOffice / docx2pdf) with generic templates |
| **`ReDocS VisualGuard`** | `scripts/redocs_qa.py` | Deterministic PDF/DOCX QA: blank-page detection, font consistency, bold-prefix captions, orphan headings, zero in-text citation check, and PNG page rendering |
| **`ReDocS ProsePolish`** | `scripts/redocs_hygiene.py`, `references/prose-hygiene.md` | Natural-writing anti-AI-tells guide, invisible Unicode (Layer A) scrubber, and DOCX/PDF container metadata cleaner |
| **`ReDocS CloudSync`** | `scripts/redocs_gdocs.py` | Collaborative Google Docs bridge: Mode A (Zero-Auth export + surgical chapter paste-ready `.docx`) & Mode B (optional official OAuth live push with scope-lock & conflict guard) |

---

## 4. Six Bilingual Specialist Roles

Each role has a dedicated 8-part prompt anatomy specification under `skills/redocs/agents/`:

1. **Role 1 — Intake & Workflow Orchestrator** (*Manajer Intake & Orkestrasi*)
2. **Role 2 — Evidence & Multimodal Curator** (*Kurator Bukti & Multimodal*)
3. **Role 3 — Data & Scientific Figure Analyst** (*Analis Data & Visualisasi Ilmiah*)
4. **Role 4 — Academic Writer & Document Builder** (*Penulis Akademis & Pembangun Dokumen*)
5. **Role 5 — Visual QA & Prose Hygiene Auditor** (*Auditor Kualitas & Higiene Prosa*)
6. **Role 6 — Collaborative Google Docs Sync Editor** (*Spesialis Sinkronisasi Google Docs*)

---

## 5. Complete 6-Phase Execution Pipeline & Smart Fallbacks

### Phase 0 — One-Time Setup & User Profile (Run Once)
Users run `setup/setup.ps1` (Windows) or `setup/setup.sh` (macOS/Linux) once to install Python dependencies, detect the local PDF engine, and save personal defaults outside the repository (`~/.config/redocs/profile.json`):
- Default author name / institution (optional)
- Default document language (`Indonesian`, `English`, or `Bilingual`)
- Preferred fallback template (`Academic Standard — Times New Roman` or `Compact Engineering — Arial/Verdana`)
- Citation rule (`Zero in-text citations + Bibliography at end` vs `Standard IEEE/APA in-text citations`)
- Caption formatting (`Bold prefix only` vs `Full bold`)

### Phase 0.5 — Pre-Intake Check-In, Discovery, Batch & Token-Saving Output Gate
Immediately after setup and before heavy intake:
1. **Engine vs Skill-Only Mode:** Ask whether the user wants to run via **Skill-Only** directly in CLI/chat or through the companion **ReDocS Engine App** (planned v1.2, which pre-scans folders/ZIPs with zero LLM tokens and compiles a single confirmation-ready one-shot prompt).
2. **Input Discovery with Guidance:** Check if source files (photos, CSVs, PDFs, templates, ZIPs) are already provided; if not, briefly explain what materials help (e.g., WhatsApp export `.zip`, photo folder, lab module, handwritten *lapsem*, template) and ask for the folder/ZIP path.
3. **Single vs Batch Count (`1..N`):** Confirm whether this run targets 1 report or multiple reports at once (e.g., 3 lab reports in isolated job queues).
4. **Output Format Selection (Token-Saving):** Ask explicitly for `Word (.docx)`, `PDF (.pdf)`, `LaTeX (.tex)`, or a specific combination so no tokens are wasted building unrequested formats.

### Phase 1 — Intake, Planning & Smart Fallback Gate
Before drafting a single sentence, Role 1 inspects available inputs and applies explicit fallback rules:
- **No Lecturer Template Provided?** Automatically offer ReDocS's built-in generic templates (*Academic Standard* or *Compact Engineering* or *KTI*) and confirm before building.
- **No Practical Module / Lab Manual Provided?** **STOP and ask clarifying questions** rather than guessing:
  1. What is the exact experiment title and objective?
  2. What are the independent and dependent variables shown in the photos/CSV?
  3. Which governing equations or theoretical benchmarks should anchor the analysis?
  4. Which chapters/sections are required?
- **Videos Present in Evidence?** Ask whether to extract clean still frames and treat them as photo documentation (without mentioning "video" in report prose).
- **Shared Google Docs Link Provided?** Lock `target_scope` to the user's assigned chapter only (e.g., `BAB 5`) so teammates' chapters remain untouched.

### Phase 2 — Evidence Triage & Zero-Fabrication Gate
- Every number, measurement, device label, and timestamp must trace to an observed photo, CSV, chat log, or manual.
- Unreadable or missing values must be explicitly flagged to the user rather than invented.

### Phase 3 — Data Analysis & Publication Figures
- Compute errors, regressions, and summary statistics programmatically.
- Generate 300-DPI, overlap-free figures and inspect every PNG visually before embedding.

### Phase 4 — Academic Drafting & Document Forging
- Draft natural, direct technical prose matching the target language and template conventions.
- Build `.docx` via `ReDocS DocForge` and convert cleanly to `.pdf`.

### Phase 5 — VisualGuard QA & ProsePolish Hygiene
- Run `redocs_qa.py` to verify zero blank pages, consistent fonts, bold-prefix captions, zero orphan headings, and render PNG previews for visual inspection.
- Run `redocs_hygiene.py` to scrub invisible Unicode characters (Layer A) and container metadata (`dc:creator`, `Application`, `customXml`), and offer an optional natural-prose rewrite pass (Layer B).

### Phase 6 — Delivery & Optional Google Docs Sync
- Deliver final `.docx`, `.pdf`, and reproducible builder script.
- For collaborative Google Docs: verify `0 collateral edits` via `redocs_gdocs.py verify-scope`, then deliver both paste-ready chapter `.docx` (Mode A) or push live with conflict guard & automatic backup (Mode B).

---

## 6. Non-Functional Requirements & Quality Benchmarks

- **Zero Personal Data Leakage:** Public repository ships exclusively with generic templates and a synthetic RC-circuit benchmark example (`examples/sample-rc-circuit/`).
- **Deterministic Verifiability:** Automated evaluation script (`tests/run_redocs_evals.py`) must pass 100% of assertions (evidence scan, figure generation, DOCX build, PDF export, QA audit, hygiene scrub, and Google Docs scope-lock verification).
- **Cross-Agent Compatibility:** Follows `agentskills.io` `SKILL.md` YAML frontmatter + `.claude-plugin/plugin.json` manifest so it works across Antigravity, Claude Code, Codex CLI, Cursor, and Gemini CLI.
- **Security & Ethics:** Never bypasses Google OAuth or scrapes private cookies; stores credentials strictly in `~/.config/redocs/` outside Git.
