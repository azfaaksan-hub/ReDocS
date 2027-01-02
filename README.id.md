<div align="center">

![Banner Report Document Skill (ReDocS)](./docs/images/readme-banner-redocs.png)

# Report Document Skill (`ReDocS`)

**AI Skill & Interactive Studio untuk Laporan Praktikum (*Laprak*), Karya Tulis Ilmiah (*KTI*), & Google Docs Kolaboratif — Zero-Fabrication, 0-Token Evidence Scanner, dan Siap Desktop, Android, & Web AI.**

[![📖 Buka Guide Book Web](https://img.shields.io/badge/📖%20Buka%20Guide%20Book-Panduan%20Lengkap%20Web-0284C7?style=for-the-badge)](https://azfaaksan-hub.github.io/ReDocS/)
[![⬇️ Download Installer](https://img.shields.io/badge/⬇️%20Download-Windows%20Installer%20(.exe)-10B981?style=for-the-badge)](https://github.com/azfaaksan-hub/ReDocS/releases/latest)
[![📱 Install HP Android](https://img.shields.io/badge/📱%20HP%20Android-PWA%20%7C%20Termux%20%7C%20App%20AI-059669?style=for-the-badge)](./docs/INSTALL_GUIDE.id.md#studi-kasus-2--hp-android-pwa-wi-fi-termux--aplikasi-ai-di-hp)
[![🇬🇧 English](https://img.shields.io/badge/Docs-English-2563EB?style=for-the-badge)](./README.md)

[![Pusat Instalasi](https://img.shields.io/badge/Instalasi-Pilih%20Studi%20Kasus-0EA5E9?style=flat-square)](./docs/INSTALL_GUIDE.id.md)
[![Tutorial Python & CLI](https://img.shields.io/badge/Python%203.10--3.14%2B-Tutorial%20CLI-6366F1?style=flat-square)](./docs/TUTORIAL_SETUP.id.md)
[![PRD v2.0 Native](https://img.shields.io/badge/v2.0%20Native-Rust%20%2B%20Flutter%20PRD-7C3AED?style=flat-square)](./docs/PRD_V2.id.md)
[![Changelog](https://img.shields.io/badge/Rilis-Changelog-0F766E?style=flat-square)](./CHANGELOG.md)
[![Evaluasi 16/16 PASS](https://img.shields.io/badge/Evals-16%2F16%20PASS-22C55E?style=flat-square)](./docs/BENCHMARK_AND_EVALS.md)
[![License: MIT](https://img.shields.io/badge/Lisensi-MIT-22C55E?style=flat-square)](./LICENSE)

</div>

---

> [!IMPORTANT]
> **Aturan 90% / 10% (Human-in-the-Loop):** AI & `ReDocS` membantu memastikan ~**90%** kerapian struktur, data, dan format. **10% terakhir sepenuhnya ada di tangan Anda** — selalu periksa isi tulisan, angka, rumus, dan aturan dosen sebelum dikumpulkan.

---

## Ringkasan 30 Detik

`ReDocS` memindai folder/ZIP praktikum (foto alat ukur, CSV, modul PDF, chat WhatsApp, template dosen) secara lokal dengan **0 token LLM**, lalu merakit **1 Master Prompt** (plus `redocs_web_bundle.zip` tanpa path lokal untuk Web AI / Aplikasi AI di HP) serta mengaudit hasil `.docx`/`.pdf` secara deterministik.

![Alur Kerja 5 Misi ReDocS Studio](./docs/images/tutorial-4-steps.png)

---

## Pilih Jalur Instalasi & Dokumentasi

Seluruh panduan terstruktur rapi di **[Guide Book Web ReDocS](https://azfaaksan-hub.github.io/ReDocS/)** (atau buka langsung babnya di bawah):

| Jalur Penggunaan | Ringkasan Cepat | Panduan Lengkap |
| :--- | :--- | :--- |
| **Windows Tanpa Coding (`.exe`)** | Unduh `ReDocS-Engine-Setup-Windows-x64.exe` → pakai dengan ChatGPT / Claude / Gemini Web | [Kasus 1 · Windows `.exe`](./docs/INSTALL_GUIDE.id.md#studi-kasus-1--windows-tanpa-coding-installer-exe--web-ai) |
| **HP Android + Aplikasi AI** | PWA satu Wi-Fi (0 izin khusus) atau Termux F-Droid + Aplikasi ChatGPT/Claude/Gemini di HP | [Kasus 2 · HP Android](./docs/INSTALL_GUIDE.id.md#studi-kasus-2--hp-android-pwa-wi-fi-termux--aplikasi-ai-di-hp) |
| **Laptop Python `3.10–3.14+` & AI CLI** | `npx skills add azfaaksan-hub/ReDocS --skill redocs` (`agy`, Claude Code, Codex, Cursor, Gemini CLI) | [Kasus 3 · Python & CLI](./docs/TUTORIAL_SETUP.id.md) |
| **Web AI Murni (0 Install)** | Unggah `skills/redocs/SKILL.md` + template ke Claude Projects / Gemini Gems / ChatGPT | [Kasus 4 · Web AI 0-Install](./docs/INSTALL_GUIDE.id.md#studi-kasus-4--web-ai-murni-tanpa-install-apa-pun-hp--tablet--mac) |

---

## Arsitektur, Peta Jalan & Hak Cipta

- **Guide Book Web:** [`https://azfaaksan-hub.github.io/ReDocS/`](https://azfaaksan-hub.github.io/ReDocS/)
- **Spesifikasi & Peta Jalan:** [PRD v2.0 (Native Rust `redocs-core` + Flutter)](./docs/PRD_V2.id.md) · [PRD v1.x](./docs/PRD.id.md) · [Roadmap](./docs/ROADMAP.md) · [Changelog](./CHANGELOG.md)
- **Lisensi & Atribusi HAKI:** [MIT License](./LICENSE) · [Third-Party Licenses](./THIRD_PARTY_LICENSES.md)
