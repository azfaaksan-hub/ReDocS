# Product Requirements Document (PRD v2.0) — Report Document Skill (`ReDocS`) Native Ecosystem

> **[🇮🇩 Baca PRD v2.0 dalam Bahasa Indonesia](./PRD_V2.id.md)**

| Field | Specification |
| :--- | :--- |
| **Product** | **Report Document Skill (`ReDocS`) v2.0 — Native Desktop & Android Suite** |
| **Standalone Scientific Library** | **`redocs-core`** (Rust Crate · C-ABI/FFI · Dart/Python Bindings · 100% MIT / Apache-2.0) |
| **Native Application** | **Flutter (Dart) + `flutter_rust_bridge` → `redocs-core` (Rust)** — 0% Python & 0% JS Runtime on user machines |
| **Build Targets** | **Windows Native (`.exe`/`.msi`)**, **Android Native (`.apk`/`.aab`)**, plus **CLI Agent Skill (`skills/redocs/`)** & **GitHub Pages Guide Book** |
| **License & IP (HAKI)** | **MIT License** (100% AGPL-free; structured for **Indonesian DJKI e-HakCipta** computer program registration under Law No. 28/2014) |
| **Multi-Agent Team** | **`Neon`** (Coordinator, Architect, Guide Book & QA) · **`Astra`** (`gpt-6.3-astra`: Rust `redocs-core`, Security, CI/CD & IP Dossier) · **`Carbon`** (`gemini-4-carbon`: Flutter Native Slim UI PC & Android) · **`Nano Banana 3`** (Original Visual Assets) |

---

## 1. Scientific Foundation & Reusable Library: `redocs-core`

`redocs-core` (`crates/redocs-core/`) is an original, standalone Rust library designed both as the engine of `ReDocS Studio v2.0` and as an open reusable library for researchers, universities, and developers:

1. **`metrology::gum` (ISO/IEC Guide 98-3 GUM):** Deterministic Type A & Type B measurement uncertainty evaluation, combined standard uncertainty ($u_c$), expanded uncertainty ($U = k \cdot u_c$), and relative error computation.
2. **`provenance::ledger` (W3C PROV-DM & FAIR Principles):** Cryptographic SHA-256 artifact ledger (`Entity`, `Activity`, `Agent`), exact deduplication, and JSON-LD provenance export with 0 LLM tokens.
3. **`verification::claim` (Zero-Fabrication Numerical Claim Binding):** Cross-checks numeric claims in report prose against raw CSV/metrics ledgers to flag fabricated figures before submission.
4. **`ooxml::scopelock` (ECMA-376 OpenXML Structural Isolation):** Section-level cryptographic fingerprinting guaranteeing `0 collateral edits` during collaborative chapter edits.
5. **`hygiene::unicode` (UTS #39 & CDATA-Safe Container Cleaning):** Strips invisible AI/control marks (including Unicode Tags `U+E0000–U+E007F`), normalizes exotic spaces, preserves spaceless-script `U+200B`, and preserves XML `<![CDATA[...]]>` blocks byte-for-byte.
6. **`security::archive` (OWASP Archive & XML Hardening):** Zip-Slip canonical path validation, Zip-Bomb ratio/size/file-count caps, and DTD-disabled XML parsing (XXE-immune).
7. **`compiler::prompt` (One-Shot Synthesis & 90/10 Human-in-the-Loop Gate):** Generates clean CLI Master Prompts and zero-local-path `redocs_web_bundle.zip` packages.

---

## 2. Production Local-First Native App Architecture (Anti-Slop)

- **Local-First Database:** SQLite 3 in **WAL mode** (`PRAGMA journal_mode=WAL; synchronous=NORMAL; busy_timeout=5000;`), versioned `schema_migrations`, startup `PRAGMA integrity_check` with auto-backup recovery, downgrade protection, and continuous crash-safe autosave.
- **Zero-Trust Local Security:** OS Secure Storage (**Windows DPAPI** / **Android Keystore**) for optional OAuth tokens, Zip-Bomb/Zip-Slip/XXE defenses, zero silent telemetry, and CI-signed `SHA256SUMS.txt`.
- **Slim Cross-Platform UI (T3 Code + Discord + WhatsApp Patterns) & 5 Themes:**
  - **Desktop:** Slim `56px` left workspace rail + `220px` stage sidebar with live `✓` indicators + `1px` hairline main canvas + `Ctrl+K` command palette + WhatsApp-style media thumbnail grid.
  - **Android APK:** Swipe drawer + one-thumb bottom bar + **2-Way Android Share Sheet** (receive photos/ZIP directly from WhatsApp; share `redocs_web_bundle.zip` straight into ChatGPT / Claude / Gemini mobile apps).
  - **5 Market-Researched Themes:** *Midnight Cobalt*, *Obsidian Slim*, *Graphite Studio*, *Emerald Lab*, and *Paper Daylight*.

---

## 3. Phased Multi-Agent Execution Plan

- **Phase 0:** Relocate & update Rust (`D:\DevTools\rustup`, `D:\DevTools\cargo`) + install Flutter SDK (`D:\DevTools\flutter`), finalize v2.0 PRD & Roadmap (**`Neon`**).
- **Phase 1:** Launch GitHub Pages **Guide Book (`MkDocs Material`)**, streamline `README.md`/`README.id.md`, replace AGPL `PyMuPDF` with MIT/Apache-2.0 libraries, remove third-party names, add `THIRD_PARTY_LICENSES.md` (**`Neon`**).
- **Phase 2:** Build & test `crates/redocs-core/` + SQLite WAL storage (**`Astra` — `gpt-6.3-astra`**).
- **Phase 3:** Generate original icon set & 4 `Radnabot` expression assets (**`Nano Banana 3`**).
- **Phase 4:** Build native Windows & Android Flutter app (`app/`) wired to `redocs-core` via `flutter_rust_bridge` (**`Carbon` — `gemini-4-carbon`**).
- **Phase 5:** Automated Windows `.exe`/`.msi` + Android `.apk` GitHub Actions releases, e-HakCipta DJKI documentation kit (`docs/haki/`), and concise ≤45s launch demo (**`Astra` + `Neon`**).
