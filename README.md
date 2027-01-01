<div align="center">

![Report Document Skill (ReDocS) Banner](./docs/images/readme-banner-redocs.png)

# Report Document Skill (`ReDocS`)

**End-to-End AI Skill & Interactive Studio for Practical Lab Reports (*Laprak*), Scientific Papers (*KTI*), & Collaborative Google Docs — Across Web AI, Android PWA, and CLI Agents**

[![English](https://img.shields.io/badge/Docs-English-2563EB?style=for-the-badge)](./README.md)
[![Bahasa Indonesia](https://img.shields.io/badge/Dokumentasi-Bahasa%20Indonesia-DC2626?style=for-the-badge)](./README.id.md)
[![Install Hub by Use Case](https://img.shields.io/badge/Install%20Tutorial-Pick%20Your%20Use%20Case-0284C7?style=for-the-badge)](./docs/INSTALL_GUIDE.md)
[![Android & Mobile AI Apps](https://img.shields.io/badge/Android-PWA%20%7C%20Termux%20%7C%20AI%20Apps-10B981?style=for-the-badge)](./docs/INSTALL_GUIDE.md#use-case-2--android-phone-wi-fi-pwa-termux--mobile-ai-apps)
[![Python & CLI Guide](https://img.shields.io/badge/Setup-Python%203.10--3.14%2B%20%26%20CLI-059669?style=for-the-badge)](./docs/TUTORIAL_SETUP.md)
[![Changelog](https://img.shields.io/badge/Release-Changelog-0EA5E9?style=for-the-badge)](./CHANGELOG.md)
[![PRD](https://img.shields.io/badge/Spec-PRD-0F766E?style=for-the-badge)](./docs/PRD.md)
[![Roadmap](https://img.shields.io/badge/Plan-Roadmap-7C3AED?style=for-the-badge)](./docs/ROADMAP.md)

[![Web AI Ready](https://img.shields.io/badge/ChatGPT%20%7C%20Claude%20%7C%20Gemini-Web%20AI%20Ready-14B8A6?style=flat-square)](#1-for-web-ai-chat-users-chatgpt-claudeai-gemini-web--zero-coding)
[![Android PWA](https://img.shields.io/badge/Android-Mobile%20PWA%20%2B%20Wi--Fi%20Host-34D399?style=flat-square)](#2-for-android--mobile-users)
[![Agent Skills Standard](https://img.shields.io/badge/Agent%20Skills-agentskills.io-6366F1?style=flat-square)](https://agentskills.io)
[![Antigravity](https://img.shields.io/badge/Antigravity-Compatible-10B981?style=flat-square)](#3-for-cli--local-coding-agents-agy-claude-code-codex-cursor-gemini-cli)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Compatible-D97706?style=flat-square)](#3-for-cli--local-coding-agents-agy-claude-code-codex-cursor-gemini-cli)
[![Codex CLI](https://img.shields.io/badge/OpenAI%20Codex-Compatible-0EA5E9?style=flat-square)](#3-for-cli--local-coding-agents-agy-claude-code-codex-cursor-gemini-cli)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=flat-square)](./LICENSE)

</div>

> **🇮🇩 Pengguna Bahasa Indonesia?** Klik langsung ke **[README.id.md (Panduan Lengkap Bahasa Indonesia)](./README.id.md)**, **[CHANGELOG.md](./CHANGELOG.md)**, atau **[PRD Bahasa Indonesia](./docs/PRD.id.md)**.

---

## Why `ReDocS`?

**Report Document Skill (`ReDocS`)** is a self-contained, open-source AI Agent Skill and companion **Interactive Desktop & Mobile PWA Studio** built so anyone — from non-technical students using Web AI on a browser/phone to power developers in CLI coding agents — can produce publication-grade **laboratory practical reports (*laporan praktikum / laprak*)**, **scientific papers (*Karya Tulis Ilmiah / KTI*)**, and **collaborative Google Docs chapters** without fabricated numbers, broken formatting, or overwritten teammate work.

Battle-tested across **15+ real engineering & scientific deliverables** (Nuclear Electronics, IoT/MQTT, SCADA/Control Systems, RF Power Transfer, Radiation Protection, collaborative Google Docs project reports, community service reports, and KTI manuscripts), `ReDocS` combines strict zero-fabrication rules with a calm, Apple-fluid Midnight-Cobalt studio interface.

> [!IMPORTANT]
> **Mandatory Final Check (90% / 10% Rule):** AI & `ReDocS` can only assist up to ~**90%** of structure, data, and formatting accuracy. **The final 10% is in your hands** — always review the prose, numbers, equations, and lecturer requirements yourself before submitting so nothing slips through.

---

## What's New in `v1.3.0`

- **`00 · Mission Briefing Hub`, Dual-Device Navigation & 3D Reactive `Radnabot`:** Editorial Midnight-Cobalt landing hub with 3 quick-route cards (Web AI, Android PWA, CLI Agent), Desktop Vertical Chapter Rail, Android Sticky Bottom Thumb Nav, dynamic Live Mission Bar (`○` → `✓`), and 3D portrait **Radnabot** reacting live to user progress.
- **Use-Case Installation Hub & Python `3.10–3.14+` Compatibility:** Added **[Installation Hub (`INSTALL_GUIDE.md`)](./docs/INSTALL_GUIDE.md)** with official download badges for Android companion & AI apps (Chrome, F-Droid, Termux, ChatGPT/Claude/Gemini App), clear guidance on *Install Unknown Apps* vs *Developer Mode*, Python `3.10`–`3.14+` CI matrix, and frozen `.exe` dependency bundling (`python-docx`, `lxml`, `PyMuPDF`).
- **Apple-Fluid Interactive Studio + Calm Midnight-Cobalt Theme:** Focused single-stage wizard (`01` → `05`) with smooth directional transitions, sliding progress bar, WCAG AA typography, and full bilingual `ID / EN` live switching.
- **Spotlight Pop-up Guide Tour & Contextual Stage Assistant:** First-time welcome screen, per-stage *"What is this stage?"* explainers, floating **Guide Assistant** checklist that highlights exact buttons on screen, and a 9-step interactive pop-up coachmark tour.
- **Zero-Install Web AI Bundle:** `redocs_web_bundle.zip` now automatically embeds `SKILL.md`, `prose-hygiene.md`, `.docx` templates, and optimized evidence (`0` local paths) so ChatGPT, Claude.ai, and Gemini Web run the full ReDocS workflow out of the box.
- **Saved Custom Templates & Per-Report Lecturer Rules:** Save your lecturer's `.docx` template once under a short name (reusable from the dropdown across future reports without re-uploading), and attach per-report **Lecturer / Assignment Specific Notes** directly into the compiled Master Prompt.
- **ProsePolish `v0.7+` Hygiene & Claude.ai Skills Spec:** Upgraded Layer A cleaner (Unicode Tag characters, exotic space normalization, spaceless-script `U+200B` preservation, XML `<![CDATA[...]]>` safety) plus `agentskills.io` / Claude.ai Skills-validated `SKILL.md` frontmatter.
- **Android Mobile PWA & 1-Click Wi-Fi Host:** Installable standalone PWA (`manifest.json` + Service Worker) with `launch_engine_android.bat` / `--lan` mode and an in-app Wi-Fi URL display inside the Guide Assistant.

---

## How ReDocS Studio Works (5 Guided Stages)

![How ReDocS Studio Works in 5 Guided Stages](./docs/images/tutorial-4-steps.png)

---

## Installation & Usage Guide (Pick Your Platform)

> **Want the dedicated installation tutorial with Android app download badges, *Unknown Apps* / *Developer Mode* rules, & use-case navigation?**
> [![Open ReDocS Installation Hub](https://img.shields.io/badge/Open%20Install%20Tutorial-Choose%20by%20Use%20Case%20(Windows%20%7C%20Android%20%7C%20Python%20%7C%20Web%20AI)-0284C7?style=for-the-badge)](./docs/INSTALL_GUIDE.md)

![3 Ways to Install & Use ReDocS](./docs/images/tutorial-cli-vs-web.png)

### 1. For Web AI Chat Users (ChatGPT, Claude.ai, Gemini Web — Zero Coding)

You do **not** need a CLI coding agent or programming experience to use `ReDocS` with Web AI:

#### Method 1A — Windows Desktop App (`ReDocS Engine`, No Python Required)
1. Download **`ReDocS-Engine-Setup-Windows-x64.exe`** (or `ReDocS-Engine-Portable-Windows-x64.zip`) from **[GitHub Releases](https://github.com/azfaaksan-hub/ReDocS/releases)** and launch **ReDocS Engine**.
   - *Note:* Community MIT builds do not carry a paid commercial certificate, so Windows SmartScreen may show a one-time notice (*More info → Run anyway*). You can verify checksums against `SHA256SUMS.txt`.
2. On first launch, choose **"New User"** to start the **Interactive Spotlight Pop-up Guide**, and select **`Web AI Chat`** in **Stage 01**.
3. In **Stage 02**, drag-and-drop your lab folder, WhatsApp `.zip`, oscilloscope photos, and CSVs, then click **`Scan All Slots (0 Token)`**.
4. In **Stage 04 (`RELOAD`)**, click **`RELOAD`**, check the confirmation box, download **`redocs_web_bundle.zip`**, and click **`Copy Master Prompt`**.
   - *Why no extra plugin install?* `redocs_web_bundle.zip` automatically includes `redocs_skill/SKILL.md`, `prose-hygiene.md`, your chosen `.docx` starter template, and deduplicated evidence!
5. Open **ChatGPT**, **Claude.ai**, or **Gemini Web**, attach `redocs_web_bundle.zip`, paste the Master Prompt, and download your generated report.

#### Method 1B — Direct Web AI Project / Gem / Custom GPT (Mac, Chromebook, Linux, or Browser-Only)
1. Click the green **`Code → Download ZIP`** button at the top of this GitHub repository and extract it.
2. Create a **Claude Project**, **Gemini Gem**, or **ChatGPT Custom GPT / Chat**, and upload:
   - `skills/redocs/SKILL.md`
   - `skills/redocs/references/prose-hygiene.md`
   - Your preferred starter template from `skills/redocs/assets/templates/` (`academic-standard.docx`, `compact-engineering.docx`, `kti-paper.docx`, or `prelab-worksheet.docx`).
3. Upload your lab photos/CSV in chat and ask the AI to build your report strictly following `SKILL.md`!

---

### 2. For Android & Mobile Users

#### Method 2A — Installable Android PWA Connected to Laptop/PC on Same Wi-Fi (Full Studio UI)
1. On your Windows PC/laptop connected to the same Wi-Fi as your phone:
   - If installed via Setup `.exe`: open **Start Menu → `ReDocS Engine (Android Wi-Fi Mode)`**.
   - If running from source: double-click **`launch_engine_android.bat`** (or run `python engine/run_engine.py --lan` / `./launch_engine.sh --lan`).
   - *(If Windows Firewall prompts, allow access on **Private networks**).*
2. Check the Wi-Fi URL printed in the console or inside the **Guide Assistant** button (`http://<YOUR-WIFI-IP>:8765`).
3. Open that URL in **Chrome on Android** → tap the **`⋮`** browser menu → **`Add to Home Screen` / `Install App`**. ReDocS opens as a full-screen standalone Android app!
4. Pick **`Web AI Chat`**, upload lab photos or WhatsApp ZIPs straight from your **Android Gallery / Files**, tap **`RELOAD`**, download `redocs_web_bundle.zip` + copy the Master Prompt, and paste them into the ChatGPT / Claude / Gemini mobile app.

#### Method 2B — 100% Phone-Only (No PC / Laptop Needed)
- **Recommended for everyone:** Follow **Method 1B** directly from your Android browser/AI app — download the repository ZIP on your phone and attach `skills/redocs/SKILL.md` + a `.docx` template + your lab photos to Claude, Gemini, or ChatGPT.
- **For Android power users (Offline Local Server via Termux):**
  ```bash
  pkg install python git
  git clone https://github.com/azfaaksan-hub/ReDocS.git && cd ReDocS
  pip install -r setup/requirements.txt
  python engine/run_engine.py --no-browser
  ```
  Then open `http://127.0.0.1:8765` in Android Chrome and tap **Add to Home Screen**.

---

### 3. For CLI & Local Coding Agents (`agy`, Claude Code, Codex, Cursor, Gemini CLI)

| Agent / Host | Compatibility | How It Loads `ReDocS` |
| :--- | :---: | :--- |
| **Google Antigravity (`agy`)** | **Native (Tested)** | `.agents/skills/redocs/SKILL.md` or `npx skills add` |
| **Claude Code** | **Native Standard** | `SKILL.md` + `.claude-plugin/plugin.json` |
| **OpenAI Codex CLI** | **Native Standard** | `SKILL.md` (`agentskills.io` discovery) |
| **Cursor / Windsurf** | **Compatible** | `.cursor/skills/` or `npx skills add --agent cursor` |
| **Gemini CLI** | **Compatible** | `~/.gemini/skills/` or workspace `.agents/skills/` |

#### Option 3A — 1-Line Install via Agent Skills CLI
```bash
npx skills add azfaaksan-hub/ReDocS --skill redocs
```

#### Option 3B — Clone, Run One-Time Setup & Launch Studio From Source (0% SmartScreen Friction)
**Windows (PowerShell):**
```powershell
git clone https://github.com/azfaaksan-hub/ReDocS.git
cd ReDocS
powershell -ExecutionPolicy Bypass -File setup\setup.ps1
python engine\run_engine.py          # Desktop --app window (or double-click launch_engine.bat)
python engine\run_engine.py --lan    # Desktop + Android Wi-Fi PWA host (or launch_engine_android.bat)
```

**macOS / Linux (Bash):**
```bash
git clone https://github.com/azfaaksan-hub/ReDocS.git
cd ReDocS
bash setup/setup.sh
./launch_engine.sh                   # Add --lan to enable Android Wi-Fi PWA access
```

### Prerequisites (For Source / Local CLI Execution)
> **New to Python or AI CLI?** Follow our 2-minute illustrated guide: **[Beginner Python & AI CLI Setup Guide](./docs/TUTORIAL_SETUP.md)**!

![How to Install Python in 3 Simple Steps](./docs/images/tutorial-install-python.png)

![Optional: Install an AI CLI Agent in 3 Steps](./docs/images/tutorial-install-cli.png)

- **Required:** Python `3.10+` (`python-docx`, `PyMuPDF`, `matplotlib`, `Pillow`, `numpy`, `fastapi`, `uvicorn` — installed automatically by setup script).
- **Recommended (for local `.docx` → `.pdf`):** Any one of **LibreOffice** (`soffice`, free cross-platform), **WordCraft CLI**, or Microsoft Word (`docx2pdf`). If absent, ReDocS automatically adapts to Word (`.docx`) mode without errors.
- **Optional:** `ffmpeg` (for extracting still frames from lab videos) and Google Cloud Desktop OAuth `credentials.json` (for Mode B live Google Docs push).

---

## Core Architecture & 6 Bilingual Specialist Roles

```mermaid
flowchart LR
    P0["Stage 01: Target & Formats<br/>(CLI / Web AI / Android)"] --> P1["Stage 02: Evidence Scan<br/>(0-Token SHA-256 Ledger)"]
    P1 --> P2["Stage 03: Smart Clarify<br/>(& Google Docs Scope-Lock)"]
    P2 --> P3["Stage 04: RELOAD Compiler<br/>(1-Shot Prompt + Web ZIP)"]
    P3 --> P4["AI Execution<br/>(DOCX / PDF / LaTeX)"]
    P4 --> P5["Stage 05: VisualGuard QA<br/>(& ProsePolish Hygiene)"]
```

| # | English Role Name | Nama Bahasa Indonesia | Specification |
| :-: | :--- | :--- | :--- |
| 1 | **Intake & Workflow Orchestrator** | *Manajer Intake & Orkestrasi* | [role-1-intake-orchestrator.md](./skills/redocs/agents/role-1-intake-orchestrator.md) |
| 2 | **Evidence & Multimodal Curator** | *Kurator Bukti & Multimodal* | [role-2-evidence-curator.md](./skills/redocs/agents/role-2-evidence-curator.md) |
| 3 | **Data & Scientific Figure Analyst** | *Analis Data & Visualisasi Ilmiah* | [role-3-data-figure-analyst.md](./skills/redocs/agents/role-3-data-figure-analyst.md) |
| 4 | **Academic Writer & Document Builder** | *Penulis Akademis & Pembangun Dokumen* | [role-4-academic-writer-builder.md](./skills/redocs/agents/role-4-academic-writer-builder.md) |
| 5 | **Visual QA & Prose Hygiene Auditor** | *Auditor Kualitas & Higiene Prosa* | [role-5-qa-hygiene-auditor.md](./skills/redocs/agents/role-5-qa-hygiene-auditor.md) |
| 6 | **Collaborative Google Docs Sync Editor** | *Spesialis Sinkronisasi Google Docs* | [role-6-gdocs-sync-editor.md](./skills/redocs/agents/role-6-gdocs-sync-editor.md) |
| 7 | *(Optional)* **Peer-Review & Track Changes** | *perevisi Track Changes & Reviewer* | [role-7-revision-reviewer.md](./skills/redocs/agents/role-7-revision-reviewer.md) |

---

## Verified Benchmark & Proof of Quality (`16/16 PASS`)

Run the bundled end-to-end evaluation suite yourself on our non-private synthetic RC-circuit lab dataset:

```bash
python tests/run_redocs_evals.py
```

- **Full Evaluation Report (`16/16 PASS`):** [docs/BENCHMARK_AND_EVALS.md](./docs/BENCHMARK_AND_EVALS.md)
- **Release History & GitHub Announcements:** [CHANGELOG.md](./CHANGELOG.md)
- **Generated Sample Report:** [Sample_Lab_Report_RC_Circuit.pdf](./examples/sample-rc-circuit/output/Sample_Lab_Report_RC_Circuit.pdf)

---

## Repository Map

```text
ReDocS/
├── README.md / README.id.md          # Full English & Indonesian guides (Web AI, Android, CLI)
├── CHANGELOG.md                      # Version history & GitHub Release announcement notes
├── LICENSE / ACKNOWLEDGMENTS.md      # MIT License & open-source credits
├── launch_engine.bat / .sh           # 1-click desktop launcher (--app window)
├── launch_engine_android.bat         # 1-click Windows + Android Wi-Fi PWA launcher (--lan)
├── .claude-plugin/plugin.json        # Cross-agent plugin manifest
├── docs/
│   ├── images/                       # Visual banner, 5-stage studio, 3-platform & Python/CLI tutorials
│   ├── TUTORIAL_SETUP.md / .id.md    # Beginner illustrated Python & AI CLI setup guides (EN & ID)
│   ├── PRD.md / PRD.id.md            # Product Requirements Document (EN & ID)
│   ├── ROADMAP.md                    # Product evolution roadmap (v1.0 -> v1.2.2+)
│   └── BENCHMARK_AND_EVALS.md        # Automated 16/16 verification report
├── engine/                           # Report Document Skill (ReDocS) Interactive Studio
│   ├── app.py / compiler.py          # FastAPI routes, PWA endpoints, self-contained Web ZIP bundler
│   ├── run_engine.py / build_exe.py  # Smart port guard, --lan Android host & Inno Setup builder
│   ├── assets/                       # Studio emblem & visual assets
│   └── static/                       # Apple-fluid Midnight-Cobalt UI, Guide Assistant & PWA (manifest+sw)
├── setup/                            # One-time setup scripts (setup.ps1 / setup.sh / requirements.txt)
├── skills/redocs/                    # Self-contained Agent Skill (SKILL.md, 7 roles, 9 scripts, 4 templates)
├── examples/sample-rc-circuit/       # Non-private synthetic demo dataset & verified output
└── tests/run_redocs_evals.py         # Automated 15-gate end-to-end test suite
```

---

## Credits & License

- **Credits & Open-Source Ethics:** All scripts, UI, and role specs in `ReDocS` are written cleanly from scratch — see **[ACKNOWLEDGMENTS.md](./ACKNOWLEDGMENTS.md)**.
- **License:** Released under the **[MIT License](./LICENSE)**.
