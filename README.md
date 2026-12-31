<div align="center">

![ReportDocSkill (ReDocS) Banner](./docs/images/readme-banner-redocs.png)

# ReportDocSkill (`ReDocS`)

**End-to-End AI Agent Skill for Practical Lab Reports (*Laprak*), Scientific Papers (*KTI*), & Collaborative Google Docs**

[![English](https://img.shields.io/badge/Docs-English-2563EB?style=for-the-badge)](./README.md)
[![Bahasa Indonesia](https://img.shields.io/badge/Dokumentasi-Bahasa%20Indonesia-DC2626?style=for-the-badge)](./README.id.md)
[![PRD](https://img.shields.io/badge/Spec-PRD-0F766E?style=for-the-badge)](./docs/PRD.md)
[![Roadmap](https://img.shields.io/badge/Plan-Roadmap-7C3AED?style=for-the-badge)](./docs/ROADMAP.md)

[![Agent Skills Standard](https://img.shields.io/badge/Agent%20Skills-agentskills.io-6366F1?style=flat-square)](https://agentskills.io)
[![Antigravity](https://img.shields.io/badge/Antigravity-Compatible-10B981?style=flat-square)](#compatibility--requirements)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Compatible-D97706?style=flat-square)](#compatibility--requirements)
[![Codex CLI](https://img.shields.io/badge/OpenAI%20Codex-Compatible-0EA5E9?style=flat-square)](#compatibility--requirements)
[![Cursor](https://img.shields.io/badge/Cursor-Compatible-8B5CF6?style=flat-square)](#compatibility--requirements)
[![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-Compatible-3B82F6?style=flat-square)](#compatibility--requirements)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square)](./setup/requirements.txt)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=flat-square)](./LICENSE)

</div>

> **🇮🇩 Pengguna Bahasa Indonesia?** Klik langsung ke **[README.id.md (Panduan Lengkap Bahasa Indonesia)](./README.id.md)** atau **[PRD Bahasa Indonesia](./docs/PRD.id.md)**.

---

## Why `ReDocS`?

`ReportDocSkill` (**`ReDocS`**) is a self-contained, open-source AI Agent Skill designed so anyone can produce publication-grade **laboratory practical reports (*laporan praktikum / laprak*)**, **scientific papers (*Karya Tulis Ilmiah / KTI*)**, and **collaborative Google Docs chapters** without fabricated numbers, broken formatting, or overwritten teammate work.

Battle-tested across **15+ real engineering & scientific deliverables** (Nuclear Electronics, IoT/MQTT, SCADA/Control Systems, RF Power Transfer, Radiation Protection, collaborative Google Docs project reports, community service reports, and KTI manuscripts), `ReDocS` packages every proven workflow into one clean, portable repository.

---

## Key Features (All Built-In & Rebranded for `ReDocS`)

- **Pre-Intake Discovery, Batch & Token-Saving Output Gate:** After setup, `ReDocS` checks whether files are already provided, guides users on helpful ZIP/folder inputs if missing, supports single or multi-report batches (`1..N`), asks whether to use **Skill-Only** or the planned **ReDocS Engine App**, and builds only the requested output formats (`Word`, `PDF`, `LaTeX`, or combinations).
- **Zero-Fabrication Gate:** Every measurement, error calculation, and label must originate from observed photos, CSVs, handwritten notes, or lab manuals. Missing info triggers a structured clarifying question instead of guessing.
- **Smart Fallback Onboarding:** No lecturer template? `ReDocS` offers built-in generic templates (*Academic Standard*, *Compact Engineering*, *KTI*). No lab module? `ReDocS` pauses and asks focused questions to align analysis direction.
- **6 Bilingual Specialist Roles (`EN` + `ID`):** Modular 8-part prompt anatomy under `skills/redocs/agents/`.
- **All-in-One Internal Modules (`0` external skill dependencies):**
  - `ReDocS Evidence` — sorts ZIP/chat archives, photos, CSVs, and extracts video frames as still photo evidence.
  - `ReDocS DocForge` — builds `.docx` and exports `.pdf` (auto-detects WordCraft CLI, LibreOffice, or `docx2pdf`).
  - `ReDocS VisualGuard` — audits blank pages, fonts, bold-prefix captions, orphan headings, citation rules, and renders PNG page previews.
  - `ReDocS ProsePolish` — anti-AI-tells prose rules + built-in Layer A invisible-Unicode & DOCX/PDF metadata cleaner.
  - `ReDocS CloudSync` — edits **only your assigned chapter** (`BAB X`) in shared Google Docs (`0 collateral edits`) via Mode A (zero-auth) or Mode B (official OAuth live push).

---

## Compatibility & Requirements

| Agent / Host | Compatibility | How It Loads `ReDocS` |
| :--- | :---: | :--- |
| **Google Antigravity (`agy`)** | **Native (Tested)** | `.agents/skills/redocs/SKILL.md` or `npx skills add` |
| **Claude Code** | **Native Standard** | `SKILL.md` + `.claude-plugin/plugin.json` |
| **OpenAI Codex CLI** | **Native Standard** | `SKILL.md` (`agentskills.io` discovery) |
| **Cursor / Windsurf** | **Compatible** | `.cursor/skills/` or `npx skills add --agent cursor` |
| **Gemini CLI** | **Compatible** | `~/.gemini/skills/` or workspace `.agents/skills/` |

### Prerequisites
- **Required:** Python `3.10+` (`python-docx`, `PyMuPDF`, `matplotlib`, `Pillow`, `numpy` — installed automatically by setup script).
- **Recommended (for `.docx` → `.pdf`):** Any one of **LibreOffice** (`soffice`, free cross-platform), **WordCraft CLI**, or Microsoft Word (`docx2pdf`).
- **Optional:** `ffmpeg` (only if extracting still frames from lab videos) and Google Cloud Desktop OAuth `credentials.json` (only if enabling Mode B live Google Docs push).

---

## Quick Start — Visual Tutorial (4 Simple Steps)

![How to Use ReDocS in 4 Simple Steps](./docs/images/tutorial-4-steps.png)

### Option 1 — Install via Agent Skills CLI (`npx skills`)
```bash
npx skills add azfaaksan-hub/ReDocS --skill redocs
```

### Option 2 — Clone & Run One-Time Setup Script
**Windows (PowerShell):**
```powershell
git clone https://github.com/azfaaksan-hub/ReDocS.git
cd ReDocS
powershell -ExecutionPolicy Bypass -File setup\setup.ps1
```

**macOS / Linux (Bash):**
```bash
git clone https://github.com/azfaaksan-hub/ReDocS.git
cd ReDocS
bash setup/setup.sh
```

### Option 3 — Launch Companion `ReDocS Engine App` (`--app` Desktop Window, 0 LLM Tokens)
Scan local folders/ZIPs, queue `1..5` isolated reports (single or 3-report batch), pick token-saving output formats (`Word`, `PDF`, `LaTeX`), and compile a **One-Shot Master Prompt** for **CLI Agents** or **Web AI Chats** (auto-packaging `redocs_web_bundle.zip`):

```bash
# Recommended (0% Windows Defender / SmartScreen friction — runs directly from source):
python engine/run_engine.py
# Or double-click launch_engine.bat (Windows) / bash launch_engine.sh (macOS/Linux)

# Optional: Build antivirus-friendly --onedir Windows Installer & Portable ZIP locally
pip install pyinstaller
python engine/build_exe.py
```

> **Pre-Built Windows Installer:** Download `ReDocS-Engine-Setup-Windows-x64.exe` (or `ReDocS-Engine-Portable-Windows-x64.zip`) + `SHA256SUMS.txt` from **[GitHub Releases](https://github.com/azfaaksan-hub/ReDocS/releases)**. Because community MIT builds are unsigned, Windows SmartScreen may show a one-time notice (*More info → Run anyway*); alternatively run directly from source above.

### Choose Your AI Mode: CLI Local Agent vs Web AI Chat

![CLI Local Agent Mode vs Web AI Chat Mode](./docs/images/tutorial-cli-vs-web.png)

During the **one-time setup**, `ReDocS` will:
1. Install Python dependencies (`setup/requirements.txt`).
2. Detect your available PDF conversion engine (`WordCraft CLI` / `LibreOffice` / `docx2pdf`).
3. Ask a 1-minute **First-Time User Profile** questionnaire (preferred language, default template style, citation preference, caption rule) and save it privately at `~/.config/redocs/profile.json` (never inside Git).

---

## Complete 6-Phase Workflow

```mermaid
flowchart LR
    P0["Phase 0: One-Time Setup<br/>(Profile & Deps)"] --> P1["Phase 1: Intake & Fallbacks<br/>(Template/Module Check)"]
    P1 --> P2["Phase 2: Evidence Triage<br/>(Zero-Fabrication Gate)"]
    P2 --> P3["Phase 3: Data & Figures<br/>(300-DPI Plots)"]
    P3 --> P4["Phase 4: DocForge Build<br/>(DOCX -> PDF)"]
    P4 --> P5["Phase 5: VisualGuard &<br/>ProsePolish Hygiene"]
    P5 --> P6["Phase 6: Delivery /<br/>CloudSync (GDocs)"]
```

### Six Bilingual Specialist Roles

| # | English Role Name | Nama Bahasa Indonesia | Specification |
| :-: | :--- | :--- | :--- |
| 1 | **Intake & Workflow Orchestrator** | *Manajer Intake & Orkestrasi* | [role-1-intake-orchestrator.md](./skills/redocs/agents/role-1-intake-orchestrator.md) |
| 2 | **Evidence & Multimodal Curator** | *Kurator Bukti & Multimodal* | [role-2-evidence-curator.md](./skills/redocs/agents/role-2-evidence-curator.md) |
| 3 | **Data & Scientific Figure Analyst** | *Analis Data & Visualisasi Ilmiah* | [role-3-data-figure-analyst.md](./skills/redocs/agents/role-3-data-figure-analyst.md) |
| 4 | **Academic Writer & Document Builder** | *Penulis Akademis & Pembangun Dokumen* | [role-4-academic-writer-builder.md](./skills/redocs/agents/role-4-academic-writer-builder.md) |
| 5 | **Visual QA & Prose Hygiene Auditor** | *Auditor Kualitas & Higiene Prosa* | [role-5-qa-hygiene-auditor.md](./skills/redocs/agents/role-5-qa-hygiene-auditor.md) |
| 6 | **Collaborative Google Docs Sync Editor** | *Spesialis Sinkronisasi Google Docs* | [role-6-gdocs-sync-editor.md](./skills/redocs/agents/role-6-gdocs-sync-editor.md) |

---

## Verified Benchmark & Proof of Quality

We never ship unproven claims. Run the bundled end-to-end evaluation suite yourself on our non-private synthetic RC-circuit lab dataset:

```bash
python tests/run_redocs_evals.py
```

- **Full Evaluation Report & Metrics:** [docs/BENCHMARK_AND_EVALS.md](./docs/BENCHMARK_AND_EVALS.md)
- **Generated Sample Report (Non-Private Synthetic Dataset):** [Sample_Lab_Report_RC_Circuit.pdf](./examples/sample-rc-circuit/output/Sample_Lab_Report_RC_Circuit.pdf)
- **Rendered QA Preview:** See `examples/sample-rc-circuit/output/qa_renders/` (generated live by `ReDocS VisualGuard`).

---

## Repository Map

```text
ReDocS/
├── README.md                         # English main documentation
├── README.id.md                      # Indonesian main documentation
├── LICENSE                           # MIT License
├── .claude-plugin/plugin.json        # Cross-agent plugin manifest
├── docs/
│   ├── images/                       # Visual README banners & step-by-step tutorials
│   ├── PRD.md / PRD.id.md            # Product Requirements Document (EN & ID)
│   ├── ROADMAP.md                    # v1.0 -> v1.1 -> v1.2 (incl. ReDocS Engine App)
│   ├── CARBON_HANDOFF_SPEC.md        # Engineering blueprint for v1.1/v1.2 build
│   └── BENCHMARK_AND_EVALS.md        # Automated verification & track record
├── engine/                           # Companion ReDocS Engine App (--app window + FastAPI)
│   ├── app.py / compiler.py          # 0-token batch scanner, CLI/Web prompt & ZIP compiler
│   ├── run_engine.py                 # Borderless desktop window launcher
│   ├── assets/                       # Original P3R-inspired studio PNG assets
│   └── static/                       # 6-Chamber RELOAD console UI
├── setup/
│   ├── setup.ps1 / setup.sh          # One-time onboarding bootstrap
│   └── requirements.txt              # Python dependencies
├── skills/redocs/                    # Self-contained Agent Skill
│   ├── SKILL.md                      # Core skill entrypoint (YAML frontmatter)
│   ├── agents/                       # 6 bilingual specialist roles
│   ├── references/                   # Onboarding fallbacks, templates, prose hygiene
│   ├── scripts/                      # 6 standalone ReDocS Python modules
│   └── assets/templates/             # Generic reusable starter templates
├── examples/sample-rc-circuit/       # Non-private synthetic demo dataset & output
└── tests/run_redocs_evals.py         # Automated end-to-end verification suite
```

---

## Credits & License

- **Credits & Open-Source Ethics:** All scripts and role specs in `ReDocS` are written cleanly from scratch, while acknowledging the open standards and community ecosystems that inspired the design — see **[ACKNOWLEDGMENTS.md](./ACKNOWLEDGMENTS.md)**.
- **License:** Released under the **[MIT License](./LICENSE)** — free to use, modify, and distribute with attribution.
