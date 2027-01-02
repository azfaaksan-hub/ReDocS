<div align="center">

![Report Document Skill (ReDocS) Banner](./docs/images/readme-banner-redocs.png)

# Report Document Skill (`ReDocS`)

**Zero-Fabrication AI Skill & Interactive Studio for Lab Reports (*Laprak*), Scientific Papers (*KTI*), & Collaborative Google Docs — Desktop, Android, Web AI, and CLI Agents.**

[![📖 Open Web Guide Book](https://img.shields.io/badge/📖%20Open%20Guide%20Book-Interactive%20Web%20Docs-0284C7?style=for-the-badge)](https://azfaaksan-hub.github.io/ReDocS/)
[![⬇️ Download Installer](https://img.shields.io/badge/⬇️%20Download-Windows%20Installer%20(.exe)-10B981?style=for-the-badge)](https://github.com/azfaaksan-hub/ReDocS/releases/latest)
[![📱 Android Guide](https://img.shields.io/badge/📱%20Android-PWA%20%7C%20Termux%20%7C%20AI%20Apps-059669?style=for-the-badge)](./docs/INSTALL_GUIDE.md#use-case-2--android-phone-wi-fi-pwa-termux--mobile-ai-apps)
[![🇮🇩 Bahasa Indonesia](https://img.shields.io/badge/Dokumentasi-Bahasa%20Indonesia-DC2626?style=for-the-badge)](./README.id.md)

[![Install Hub](https://img.shields.io/badge/Install-Choose%20by%20Use%20Case-0EA5E9?style=flat-square)](./docs/INSTALL_GUIDE.md)
[![Python & CLI Guide](https://img.shields.io/badge/Python%203.10--3.14%2B-CLI%20Setup-6366F1?style=flat-square)](./docs/TUTORIAL_SETUP.md)
[![PRD v2.0 Native](https://img.shields.io/badge/v2.0%20Native-Rust%20%2B%20Flutter%20PRD-7C3AED?style=flat-square)](./docs/PRD_V2.md)
[![Changelog](https://img.shields.io/badge/Release-Changelog-0F766E?style=flat-square)](./CHANGELOG.md)
[![Evals 16/16 PASS](https://img.shields.io/badge/Evals-16%2F16%20PASS-22C55E?style=flat-square)](./docs/BENCHMARK_AND_EVALS.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=flat-square)](./LICENSE)

</div>

---

> [!IMPORTANT]
> **Mandatory Final Check (90% / 10% Rule):** AI & `ReDocS` assist up to ~**90%** of structure, data, and formatting accuracy. **The final 10% is in your hands** — always verify prose, numbers, equations, and lecturer requirements yourself before submitting.

---

## 30-Second Overview

`ReDocS` scans lab folders/ZIPs (instrument photos, CSVs, manuals, WhatsApp exports, lecturer templates) locally with **0 LLM tokens**, compiles **1 Master Prompt** (plus a zero-local-path `redocs_web_bundle.zip` for Web AI & Mobile AI apps), and verifies generated `.docx`/`.pdf` outputs deterministically.

![How ReDocS Studio Works in 5 Guided Stages](./docs/images/tutorial-4-steps.png)

---

## Pick Your Installation Path

All detailed documentation lives cleanly inside the **[ReDocS Web Guide Book](https://azfaaksan-hub.github.io/ReDocS/)** (or jump straight to your use case):

| Workflow | Quick Summary | Guide |
| :--- | :--- | :--- |
| **Windows Zero-Code (`.exe`)** | Download `ReDocS-Engine-Setup-Windows-x64.exe` → use with ChatGPT / Claude / Gemini Web | [Case 1 · Windows `.exe`](./docs/INSTALL_GUIDE.md#use-case-1--windows-zero-code-exe-installer--web-ai) |
| **Android Phone + Mobile AI Apps** | Wi-Fi PWA (0 extra permissions) or F-Droid Termux + ChatGPT/Claude/Gemini Android apps | [Case 2 · Android Phone](./docs/INSTALL_GUIDE.md#use-case-2--android-phone-wi-fi-pwa-termux--mobile-ai-apps) |
| **Desktop Python `3.10–3.14+` & AI CLI** | `npx skills add azfaaksan-hub/ReDocS --skill redocs` (`agy`, Claude Code, Codex, Cursor, Gemini CLI) | [Case 3 · Python & CLI](./docs/TUTORIAL_SETUP.md) |
| **Zero-Install Web AI** | Upload `skills/redocs/SKILL.md` + starter template into Claude Projects / Gemini Gems / ChatGPT | [Case 4 · Zero-Install Web](./docs/INSTALL_GUIDE.md#use-case-4--pure-web-ai-zero-install-phone--tablet--mac) |

---

## Architecture, Roadmap & Licensing

- **Interactive Web Guide Book:** [`https://azfaaksan-hub.github.io/ReDocS/`](https://azfaaksan-hub.github.io/ReDocS/)
- **Specs & Roadmap:** [PRD v2.0 (Native Rust `redocs-core` + Flutter)](./docs/PRD_V2.md) · [PRD v1.x](./docs/PRD.md) · [Roadmap](./docs/ROADMAP.md) · [Changelog](./CHANGELOG.md)
- **License & IP Attribution:** [MIT License](./LICENSE) · [Third-Party Licenses](./THIRD_PARTY_LICENSES.md)
