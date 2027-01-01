# Changelog — Report Document Skill (`ReDocS`)

All notable changes and GitHub Release announcements for **Report Document Skill (`ReDocS`)** are documented in this file.

---

## [v1.3.0] — Cinematic `00 · Mission Briefing Hub`, Dual-Device Navigation, Live Mission Bar, 3D Reactive `Radnabot` & Python 3.10–3.14+ Support

- **`00 · Mission Briefing Hub` Portal Experience:** Added an editorial Midnight-Cobalt & Electric Cyan opening hub (`studio-hero-keyart.png`) with 3 interactive Quick-Route cards (**Web AI Chat**, **Android Wi-Fi PWA** with live LAN URL readout, and **CLI Local Agent**), 1-click primary launch CTA, guided Radnabot launch, and a clickable **5-Mission Dossier Milestone Strip**.
- **Dual-Device Navigation (Desktop Vertical Rail + Android Bottom Thumb Bar):**
  - **Desktop (`>= 960px`):** Sticky left **Vertical Chapter Rail** (`00 Briefing Hub` → `05 VisualGuard QA`) with live active (`●`) and completed (`✓`) stage indicators.
  - **Android / Mobile (`<= 720px`):** Sticky **Bottom Thumb Navigation Bar** (`safe-area-inset-bottom` aware) with floating `Radnabot` positioned cleanly above the bottom bar.
- **Progressive Technical Guidance (`Live Mission Bar` & Collapsible Dossier Drawers):** Added per-stage required-action pills (`stage-dossier-card.png`) that transition dynamically from pending to `✓` green and highlight the **Continue** CTA once ready, while tucking advanced settings (*Saved Custom Templates* & *Formula/Google Docs Scope-Lock*) into clean `<details class="dossier-drawer">` drawers.
- **3D Reactive `Radnabot` Companion (`radnabot-mascot.png`):** Upgraded `Radnabot` with a 3D portrait avatar and real-time `getRadnabotReactiveCue()` dialogue reacting to live user state (route selection, unscanned vs scanned file counts, lecturer notes, RELOAD confirmation/copying, and the **90% / 10% Final Check Rule**) across `ID / EN`.
- **Full Python `3.10`–Latest (`3.14+`) Compatibility:** Added multi-version CI matrix (`3.10`–`3.14`), PEP 668 auto-`.venv` bootstrap in `setup/setup.sh`, and `python` / `py -3` auto-detection in `setup/setup.ps1` & Windows `.bat` launchers.

---

## [v1.2.3] — Hotfix: Windows `.exe` Bundling (`python-docx`, `lxml`, `PyMuPDF`) & CI Smoke Test

- **Fixed Frozen `.exe` Crash (`ModuleNotFoundError: No module named 'docx'`):** Added `--paths skills/redocs/scripts`, `--collect-data docx`, and explicit `--hidden-import` entries (`docx`, `lxml`, `lxml.etree`, `fitz`, `PIL`, `tkinter.filedialog`, and all `redocs_*` modules) to `engine/build_exe.py` so the Windows `--onedir` installer and portable `.zip` bundle every runtime dependency cleanly.
- **Automated Frozen `.exe` CI Smoke Test:** Added a boot + `/api/health` verification step in `.github/workflows/release-exe.yml` before publishing GitHub Release artifacts so broken executables can never be shipped.

---

## [v1.2.2] — Floating `Radnabot` Mascot, Beginner Python & AI CLI Illustrated Guides, Custom Templates, Lecturer Notes, 90/10 Rule & Hygiene v0.7+

### Highlights (For GitHub Release Announcement)
- **Floating Interactive Mascot (`Radnabot`):** Added an animated Midnight-Cobalt & Electric Cyan floating assistant bot (`Radnabot`) on both Desktop and Android PWA with contextual per-stage speech bubbles, button highlighters, and a 9-step Spotlight Pop-up Tour.
- **Illustrated Beginner Python & AI CLI Tutorials:** Added [docs/TUTORIAL_SETUP.id.md](./docs/TUTORIAL_SETUP.id.md) & [docs/TUTORIAL_SETUP.md](./docs/TUTORIAL_SETUP.md) plus new visual infographics (`tutorial-install-python.png` & `tutorial-install-cli.png`) covering Windows/macOS/Linux Python installation, `Add to PATH`, Node.js/AI CLI setup, and common beginner fixes.
- **Rebranded Full Name:** Unified across documentation, desktop installer, plugin manifests, and UI as **Report Document Skill (`ReDocS`)** while preserving `azfaaksan-hub/ReDocS` URLs and `redocs` CLI compatibility.
- **Calm Apple-Fluid Studio Redesign (Midnight-Cobalt Theme):**
  - Eliminated visual clutter and duplicate navigation bars in favor of a focused **5-Stage Single-Step Interactive Wizard (`01` → `05`)** with smooth directional spring transitions, a sliding progress bar, WCAG AA typography, and instant live **`ID / EN`** bilingual switching.
- **Interactive Spotlight Pop-up Tour & Contextual Guide Assistant:**
  - First-time welcome modal with 30-second setup (experienced users skip straight to Stage 01).
  - Built-in ***"Ini tahap apa sih?" / "What is this stage?"*** explainers at the top of every stage.
  - Floating **Guide Assistant** drawer with clickable action checklists (spotlighting exact target buttons on screen), **Guide This Stage**, and a **9-step Spotlight Pop-up Tour** covering Stage 01 through Stage 05 on both desktop and mobile bottom-sheets.
- **Zero-Code Web AI Onboarding & Self-Contained `redocs_web_bundle.zip`:**
  - `redocs_web_bundle.zip` now automatically embeds `redocs_skill/SKILL.md` and `redocs_skill/prose-hygiene.md` alongside `.docx` templates and deduplicated evidence (`0` local paths), plus dedicated step-by-step installation tutorials for **ChatGPT, Claude.ai, and Gemini Web** users (both via Windows `.exe` and direct Claude Projects / Gemini Gems / Custom GPTs).
- **Android Mobile PWA & 1-Click Wi-Fi LAN Host:**
  - Added standalone Web App Manifest (`/manifest.json`), offline-resilient Service Worker (`/sw.js`), 1-click `launch_engine_android.bat` (plus Start Menu `ReDocS Engine (Android Wi-Fi Mode)` shortcut in the Windows Installer), `--lan` CLI flag, and live Wi-Fi URL readout inside the Guide Assistant so Android users can tap **Add to Home Screen** in Chrome.
- **Saved Custom Templates, Per-Report Lecturer Rules & 90%/10% Verification Gate:**
  - Users can save custom lecturer/campus `.docx` templates locally under a short name (`~/.config/redocs/templates/`) and pick them from the dropdown across future reports (auto-bundled into `redocs_web_bundle.zip` in Web AI mode with `0` local path leaks).
  - Added per-report **Lecturer / Assignment Specific Notes (`lecturer_notes`)** injected into compiled CLI & Web AI Master Prompts.
  - Enforced the **Mandatory 90% / 10% Final Check Rule** (*Human-in-the-Loop skepticism*) across compiled AI prompts, Stage 05 VisualGuard QA, `SKILL.md`, and READMEs.
- **ProsePolish `v0.7+` Hygiene Sync & Resilience (`16/16 PASS`):**
  - Synced `redocs_hygiene.py` with `watermarks-remover` v0.7+ Layer A improvements (Unicode Tag characters `U+E0000–U+E007F`, exotic space normalization to ASCII `' '`, spaceless-script `U+200B` preservation, and XML `<![CDATA[...]]>` safety in `.docx`), plus `agentskills.io`-compliant `SKILL.md` frontmatter (`license: MIT`, `description <= 1024`).
  - Single-instance & smart port fallback (`8765–8785`), automatic DOCX fallback when no PDF converter is installed, thread-safe OS pickers, HTTP `400` corrupt-ZIP handling, and `safe_extract_zip()` Zip-Slip traversal protection.

---

## [v1.2.0] — Companion ReDocS Engine App, Batch Execution, LaTeX, Track Changes & Antivirus-Friendly Installer

- Shipped the local FastAPI + borderless `--app` **ReDocS Engine**, dual **CLI Local Agent** vs **Web AI Chat** One-Shot Master Prompt compiler, 3-report isolated batch queue, selective token-saving output formats (`Word`, `PDF`, `LaTeX`), OOXML Word Track Changes (`redocs_revision.py` + optional Role 7), opt-in anonymous MIT-compliant verified topic counter, and GitHub Actions `--onedir` + Inno Setup Windows Installer (`release-exe.yml`).

---

## [v1.0.0] — Foundation Cross-Agent Skill Release

- Initial open-source MIT release compatible with Antigravity (`agy`), Claude Code, OpenAI Codex CLI, Cursor, and Gemini CLI, featuring 6 bilingual specialist roles, 6 standalone Python modules (`Intake`, `Evidence`, `DocForge`, `VisualGuard`, `ProsePolish`, `CloudSync` Google Docs scope-lock), starter `.docx` templates, synthetic RC-circuit benchmark dataset, and automated end-to-end evaluations.
