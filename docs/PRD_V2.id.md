# Product Requirements Document (PRD v2.0) — Report Document Skill (`ReDocS`) Native Ecosystem

> **Rencana & Arsitektur Menyeluruh (`v2.0.0`)** — Menggabungkan **Library Ilmiah Mandiri (`redocs-core`)**, **Aplikasi Native Lintas Platform (`Flutter + Rust FFI` untuk Windows `.exe` & Android `.apk`)**, **Guide Book Web (`GitHub Pages`)**, dan **Kesiapan Pendaftaran HAKI DJKI (UU No. 28 Tahun 2014)**.

| Atribut | Spesifikasi |
| :--- | :--- |
| **Produk Utama** | **Report Document Skill (`ReDocS`) v2.0 — Native Desktop & Android Suite** |
| **Library Ilmiah Mandiri** | **`redocs-core`** (Rust Crate · FFI/C-ABI · Python/Dart Bindings · 100% MIT / Apache-2.0) |
| **Aplikasi Native** | **Flutter (Dart) + `flutter_rust_bridge` → `redocs-core` (Rust)** — 0% Python & 0% JS Runtime di mesin user |
| **Target Platform** | **Windows Native (`.exe`/`.msi`)**, **Android Native (`.apk`/`.aab`)**, plus **Agent Skill CLI (`skills/redocs/`)** & **Guide Book Web (`GitHub Pages`)** |
| **Lisensi & HAKI** | **MIT License** (bebas konflik AGPL/GPL; siap pencatatan **e-HakCipta DJKI Kemenkumham RI**) |
| **Tim Multi-Agent** | **`Neon`** (Koordinator, Arsitek, Guide Book & QA) · **`Astra`** (`gpt-6.3-astra`: Rust `redocs-core`, Keamanan, CI/CD & Paket HAKI) · **`Carbon`** (`gemini-4-carbon`: Flutter Native Slim UI PC & Android) · **`Nano Banana 3`** (Aset Visual Orisinal) |

---

## 1. Visi Produk & Prinsip Anti-Slop

`ReDocS v2.0` bukan sekadar pembungkus prompt, melainkan **ekosistem rekayasa dokumen ilmiah *local-first*** yang **ramping (*slim*), super kencang, teruji secara ilmiah, dan aman didaftarkan HAKI**:
- **Zero-Fabrication & Berbasis Metrologi:** Tidak hanya mencegah halusinasi AI, melainkan memvalidasi angka laporan terhadap bukti fisik melalui rumus standar internasional (**ISO/IEC Guide 98-3 GUM** & **W3C PROV**).
- **Slim & Ergonomis (Anti-Clutter):** Menggabungkan efisiensi tata letak **T3 Code** (sidebar ramping `1px`), navigasi multi-proyek **Discord** (rail kiri + drawer mobile), dan alur media/berbagi **WhatsApp** (*thumbnail grid*, status centang `✓`/`✓✓`, *Android 2-Way Share Sheet*).
- **100% Orisinal & Bebas Konflik Lisensi:** Menghapus total ketergantungan `PyMuPDF` (`AGPL-3.0`) dan segala penamaan merek pihak ketiga; seluruh pustaka inti menggunakan **MIT / Apache-2.0 / BSD** yang tercatat resmi di `THIRD_PARTY_LICENSES.md`.

---

## 2. Library Ilmiah Khusus & Reusable: `redocs-core` (Kandidat HAKI & Publikasi)

`redocs-core` dibangun sebagai **pustaka Rust mandiri (`crates/redocs-core/`)** yang dapat dipakai langsung oleh **ReDocS App (Windows/Android)** maupun oleh **developer, peneliti, dan kampus lain** (via `crates.io`, C-ABI/FFI, atau binding Python/Dart).

### Landasan Keilmuan & API Fungsi Orisinal

| Modul `redocs-core` | Landasan Keilmuan Resmi | Fungsi Publik Utama (*Reusable API*) | Nilai Orisinalitas HAKI |
| :--- | :--- | :--- | :--- |
| **`metrology::gum`** | **ISO/IEC Guide 98-3 (GUM)** — Evaluasi Ketidakpastian Pengukuran Tipe A, Tipe B, Gabungan ($u_c$), dan Diperluas ($U = k \cdot u_c$) | `eval_type_a(samples)`, `eval_type_b(resolution, dist)`, `propagate_combined(partials, uncertainties)`, `relative_error_pct(measured, reference)` | Perhitungan ketidakpastian & galat deterministik langsung di mesin native untuk memverifikasi klaim numerik laporan |
| **`provenance::ledger`** | **W3C PROV-DM** (`Entity`, `Activity`, `Agent`) & **Prinsip FAIR** (*Findable, Accessible, Interoperable, Reusable*) | `scan_evidence_dir()`, `hash_artifact_sha256()`, `deduplicate_by_digest()`, `export_prov_jsonld()` | Buku besar silsilah bukti kriptografis yang memetakan setiap angka & foto ke sumber mentah dengan 0 token LLM |
| **`verification::claim`** | **Zero-Fabrication Numerical Claim-to-Evidence Binding** | `extract_numeric_claims(text)`, `verify_claims_against_ledger(claims, metrics, tolerance)`, `score_rubric_readiness()` | Mendeteksi otomatis angka halusinasi di narasi laporan yang tidak cocok dengan tabel CSV/JSON hasil ukur |
| **`ooxml::scopelock`** | **ECMA-376 OpenXML Structural Isolation** | `parse_docx_sections()`, `compute_section_fingerprints()`, `verify_chapter_scope_lock(before, after, target)` | Verifikasi matematis `0 collateral edits` saat mengedit satu bab di dokumen kelompok / Google Docs |
| **`hygiene::unicode`** | **Unicode Technical Standard #39 (UTS #39)** & Sanitasi Metadata Container | `strip_invisible_marks(text)` *(Unicode Tags `U+E0000..7F`, normalisasi spasi eksotis, pelestarian `U+200B` aksara non-spasi)*, `clean_docx_cdata_safe()` | Pembersih teks & metadata container bebas korup `<![CDATA[...]]>` lintas bahasa |
| **`security::archive`** | **OWASP Secure Archive & XML Hardening** | `safe_extract_zip(max_ratio, max_bytes, max_files)`, `validate_path_traversal()`, `parse_xml_no_dtd()` | Perlindungan deterministik terhadap **Zip-Slip**, **Zip-Bomb** (batas rasio 100:1 & batas ukuran), dan **XXE** |
| **`compiler::prompt`** | **Structured One-Shot Prompt Synthesis + 90/10 Human-in-the-Loop Gate** | `compile_master_prompt(request)`, `build_zero_path_web_bundle()` | Perakitan paket Web AI (`.zip` tanpa bocor path lokal) & CLI Master Prompt terpadu |

---

## 3. Arsitektur Aplikasi Komprehensif (Anti-Slop, Production-Grade)

Fitur-fitur standar industri yang wajib hadir di aplikasi *local-first* Desktop & Android profesional:

### A. Database Lokal & Ketahanan Data (*Local-First Data Layer*)
- **SQLite 3 dalam Mode WAL (`PRAGMA journal_mode=WAL; synchronous=NORMAL; busy_timeout=5000;`):** Membaca UI tanpa memblokir *background scanner*.
- **Skema Terversi & *Downgrade Protection*:** Tabel `schema_migrations` mencegah korupsi database saat downgrade versi, ditambah `PRAGMA integrity_check` saat startup dengan *auto-backup* bila file rusak.
- **Autosave & Crash Recovery:** Setiap perubahan slot laporan, catatan dosen, dan hasil scan langsung tersimpan ke SQLite sehingga aman bila laptop mati listrik atau aplikasi HP ditutup OS.
- **Entitas Database:** `workspaces`, `report_jobs`, `evidence_items` (digest SHA-256 + status `used/duplicate/excluded`), `custom_templates`, `compile_history`, `qa_audits`, `app_preferences`.

### B. Keamanan & Privasi (*Zero-Trust Local Security*)
- **Archive & XML Hardening:** Proteksi **Zip-Slip** (path kanonik), **Zip-Bomb** (batas rasio kompresi 100:1 & batas ukuran total), dan **XXE** (DTD & *external entities* nonaktif permanen di `quick-xml`).
- **Penyimpanan Aman OS (*OS Secure Enclave*):** Token OAuth opsional (Mode B Google Docs) hanya disimpan lewat **Windows DPAPI** / **Android Keystore** — tidak pernah ditulis sebagai *plaintext* di JSON/repo.
- **Zero Silent Telemetry & Sanitasi Path:** Tidak ada pelacakan tersembunyi; mode Web AI otomatis menyapu seluruh path komputer/HP lokal sebelum membentuk `redocs_web_bundle.zip`.
- **Verifikasi Integritas Rilis:** Setiap rilis Windows `.exe`/`.msi` dan Android `.apk` menyertakan `SHA256SUMS.txt` yang dibangun otomatis di GitHub Actions.

### C. Desain UI/UX Slim (Adaptasi T3 Code + Discord + WhatsApp) & 5 Tema
- **Desktop Native (Windows `.exe`):**
  - *Far-Left Rail* (`56px`, ala Discord): Berpindah slot laporan (`#1`, `#2`, `+`), Template Tersimpan, Guide Book, Theme Switcher, Pengaturan.
  - *Slim Navigation Sidebar* (`220px`, ala T3 Code): 5 Tahap dengan indikator centang `✓` langsung + kartu **Radnabot** ringkas di bagian bawah.
  - *Main Canvas Ramping* (`1px` hairline border, *command palette* `Ctrl+K`, *drag-and-drop* instan dengan *thumbnail grid* ala WhatsApp).
- **Android Native (`.apk`):**
  - *Swipe Drawer* kiri + *Bottom Thumb Bar* (navigasi satu jempol).
  - **2-Way Android Share Sheet (ala WhatsApp):** Terima langsung *Share* foto/ZIP dari WhatsApp ke ReDocS APK, dan kirim 1 ketuk `redocs_web_bundle.zip` langsung ke aplikasi **ChatGPT / Claude / Gemini** di HP!
- **5 Tema Teruji (Riset Pasar 2025–2026):**
  1. **Midnight Cobalt** *(Default ReDocS)* — `#090d16` / `#38e8ff`
  2. **Obsidian Slim** *(T3 Code Style)* — `#0c0e12` / `#818cf8`
  3. **Graphite Studio** *(Discord Dark)* — `#1e1f22` / `#5865f2`
  4. **Emerald Lab** *(WhatsApp Dark OLED)* — `#0b141a` / `#00a884`
  5. **Paper Daylight** *(Mode Terang Lab)* — `#f7f8fa` / `#1d4ed8`

### D. Observabilitas, Aksesibilitas & Dokumentasi
- **Structured Local Logging:** Log diagnostik lokal terotasi (tanpa data pribadi) agar bug pengguna mudah dilacak tanpa menebak.
- **Bilingual Penuh (`ID / EN`) & Aksesibilitas:** Kontras WCAG AA, navigasi keyboard (`Ctrl+K`, `Esc`, panah), dukungan *Reduced Motion*, dan pengingat wajib **Aturan 90% / 10%**.
- **Guide Book Web (`GitHub Pages · MkDocs Material`) + Video Demo Singkat (Opsional):** Dokumentasi lengkap dipindah ke web buku interaktif `https://azfaaksan-hub.github.io/ReDocS/`, `README` dirampingkan maksimal, dan bila diperlukan dilengkapi 1 video demo singkat *to-the-point* (≤45 detik, tanpa bloat) via Remotion/FFmpeg.

---

## 4. Strategi Pendaftaran HAKI DJKI (e-HakCipta)

Untuk pencatatan resmi **Program Komputer** di **`https://hakcipta.dgip.go.id`**:
1. **Objek Pencatatan:** `redocs-core` (pustaka ilmiah Rust) + `ReDocS Studio v2.0` (aplikasi native Windows & Android + antarmuka orisinal & maskot Radnabot).
2. **Audit Lisensi 100% Bersih:** Semua dependensi Rust & Dart terverifikasi MIT / Apache-2.0 / BSD (`cargo-deny` / audit lisensi + `THIRD_PARTY_LICENSES.md`).
3. **Paket Dokumen Otomatis (`docs/haki/`):**
   - Ringkasan Arsitektur & Daftar Modul Orisinal
   - Buku Manual Pengguna (PDF siap unggah ke DJKI)
   - Cuplikan *Source Code* Inti (`.zip`)
   - Tangkapan Layar UI Desktop & Android (5 Tema)
   - Template draf *Surat Pernyataan Keaslian Ciptaan* (siap tanda tangan meterai Rp10.000).

---

## 5. Tahapan Eksekusi Terstruktur (Multi-Agent Roadmap)

| Fase | Lingkup & Deliverable | Pemilik Agent | Gerbang Verifikasi (Definition of Done) |
| :--- | :--- | :--- | :--- |
| **Fase 0 · Lingkungan & Dokumentasi Dasar** | Pindah & update Rust ke `D:\DevTools\`, install Flutter SDK ke `D:\DevTools\flutter`, finalisasi PRD v2 & Roadmap | **`Neon`** | `rustc` & `flutter` berjalan dari Drive `D:`, PRD v2 tersimpan rapi |
| **Fase 1 · Guide Book Web & Higiene Lisensi** | Bangun **Guide Book Web (`MkDocs Material` + `deploy-docs.yml`)**, rapikan `README.md`/`README.id.md`, hapus referensi merek pihak ketiga, buat `THIRD_PARTY_LICENSES.md`, ganti `PyMuPDF` (AGPL) di CLI Python | **`Neon`** | `mkdocs build --strict` PASS, `0` broken links, `16/16` evals PASS, `0` AGPL conflict |
| **Fase 2 · Library Ilmiah `redocs-core` (Rust)** | Bangun crate `crates/redocs-core/` (ISO GUM, W3C PROV Ledger, Claim Verifier, OOXML Scope-Lock, UTS #39 Hygiene, Zip-Bomb/XXE Guard, Prompt Compiler, SQLite WAL Storage) + `cargo test` | **`Astra`** (`gpt-6.3-astra`) | 100% `cargo test` & `cargo clippy -- -D warnings` PASS, 100% crate MIT/Apache-2.0 |
| **Fase 3 · Aset Visual Orisinal (Nano Banana 3)** | Generate ikon app Windows/Android, 4 ekspresi **Radnabot** (*idle, scan, ready, alert*), dan kartu visual bersih tanpa merek pihak ketiga | **`Nano Banana 3`** | Semua PNG bebas metadata & konsisten 5 tema |
| **Fase 4 · Aplikasi Native PC & Android (Flutter + Rust FFI)** | Bangun `app/` (Flutter + `flutter_rust_bridge` terhubung ke `redocs-core`): UI slim ala T3+Discord+WhatsApp, 5 tema, SQLite WAL, Android 2-Way Share Sheet, Radnabot reaktif | **`Carbon`** (`gemini-4-carbon`) | `flutter analyze` + `flutter test` + Windows native build PASS |
| **Fase 5 · CI/CD Native Release, Paket HAKI & Video Demo** | Workflow GitHub Actions build **Windows `.exe`/`.msi`** + **Android `.apk`** + `SHA256SUMS.txt`, paket dokumen siap unggah **e-HakCipta DJKI**, + video demo singkat ≤45 dtk *(opsional)* | **`Astra`** + **`Neon`** | Release CI hijau, smoke test lulus, dokumen HAKI lengkap & siap daftar |
