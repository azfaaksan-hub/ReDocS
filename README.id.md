<div align="center">

![Banner ReportDocSkill (ReDocS)](./docs/images/readme-banner-redocs.png)

# ReportDocSkill (`ReDocS`)

**AI Agent Skill Terpadu untuk Laporan Praktikum (*Laprak*), Karya Tulis Ilmiah (*KTI*), & Google Docs Kolaboratif**

[![Bahasa Indonesia](https://img.shields.io/badge/Dokumentasi-Bahasa%20Indonesia-DC2626?style=for-the-badge)](./README.id.md)
[![English](https://img.shields.io/badge/Docs-English-2563EB?style=for-the-badge)](./README.md)
[![PRD ID](https://img.shields.io/badge/Spesifikasi-PRD%20ID-0F766E?style=for-the-badge)](./docs/PRD.id.md)
[![Roadmap](https://img.shields.io/badge/Peta%20Jalan-Roadmap-7C3AED?style=for-the-badge)](./docs/ROADMAP.md)

[![Agent Skills Standard](https://img.shields.io/badge/Agent%20Skills-agentskills.io-6366F1?style=flat-square)](https://agentskills.io)
[![Antigravity](https://img.shields.io/badge/Antigravity-Kompatibel-10B981?style=flat-square)](#kompatibilitas--persyaratan)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Kompatibel-D97706?style=flat-square)](#kompatibilitas--persyaratan)
[![Codex CLI](https://img.shields.io/badge/OpenAI%20Codex-Kompatibel-0EA5E9?style=flat-square)](#kompatibilitas--persyaratan)
[![Cursor](https://img.shields.io/badge/Cursor-Kompatibel-8B5CF6?style=flat-square)](#kompatibilitas--persyaratan)
[![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-Kompatibel-3B82F6?style=flat-square)](#kompatibilitas--persyaratan)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square)](./setup/requirements.txt)
[![License: MIT](https://img.shields.io/badge/Lisensi-MIT-22C55E?style=flat-square)](./LICENSE)

</div>

> **🇬🇧 Looking for English documentation?** Jump to **[README.md (English)](./README.md)** or **[PRD (English)](./docs/PRD.md)**.

---

## Mengapa Menggunakan `ReDocS`?

`ReportDocSkill` (**`ReDocS`**) adalah AI Agent Skill *open-source* mandiri agar siapa pun bisa menyusun **laporan praktikum (*laprak*)**, **Karya Tulis Ilmiah (*KTI*)**, maupun **bab laporan kelompok di Google Docs** dengan mutu tata letak siap cetak, data 100% akurat tanpa halusinasi, dan bahasa alami.

Dirancang dari pengalaman lapangan menyusun **15+ dokumen teknik & ilmiah nyata** (Elektronika Nuklir, IoT/MQTT, SCADA/Sistem Kendali, Transfer Daya RF, Proteksi Radiasi, Proyek Akhir Google Docs kolaboratif, laporan pengabdian masyarakat, hingga KTI), seluruh alur terbaiknya disatukan dalam satu repositori bersih yang mudah dipakai ulang.

---

## Fitur Utama (Mandiri & Di-rebranding Asli Milik `ReDocS`)

- **Pre-Intake Check-In, Batch & Pemilih Output Hemat Token:** Setelah setup, `ReDocS` mengecek apakah berkas sumber sudah tersedia, memberi panduan jelas tentang ZIP/folder yang bisa dikirim jika belum ada, mendukung pembuatan 1 maupun beberapa laporan sekaligus (*batch* mis. 3 laprak), menanyakan mode **Skill Langsung** vs **ReDocS Engine App** (v1.2), serta hanya menghasilkan format keluaran yang diminta (`Word`, `PDF`, `LaTeX`, atau kombinasinya).
- **Gerbang Anti-Fabrikasi (*Zero-Fabrication Gate*):** Seluruh angka, pembacaan alat ukur, dan perhitungan wajib bersumber langsung dari foto, CSV, catatan tangan, atau modul. Jika data kurang lengkap, agen akan bertanya dulu — bukan mengarang.
- **Fallback Cerdas untuk Pengguna Baru:**
  - *Tidak punya template dosen?* Otomatis tersedia template generik bawaan `ReDocS` (*Academic Standard*, *Compact Engineering*, dan *KTI*).
  - *Tidak punya modul praktikum?* Agen berhenti dan menanyakan arah tujuan, variabel data, serta rumus acuan yang diinginkan.
- **6 Peran Spesialis Bilingual (Indonesia & English):** Definisi terstruktur *8-part prompt anatomy* di `skills/redocs/agents/`.
- **Modul Internal Terpadu (tanpa wajib install plugin terpisah):**
  - `ReDocS Evidence` — inspeksi arsip ZIP/WhatsApp, foto, CSV, serta ekstraksi *frame* video menjadi bukti foto.
  - `ReDocS DocForge` — pembangun `.docx` dan konverter `.pdf` otomatis (mendukung WordCraft CLI, LibreOffice, maupun `docx2pdf`).
  - `ReDocS VisualGuard` — audit PDF otomatis (cek halaman kosong, konsistensi font, caption *bold-prefix*, *orphan heading*, sitasi dalam teks, dan render PNG per halaman).
  - `ReDocS ProsePolish` — panduan bahasa alami anti-pola AI + pembersih Unicode tersembunyi (Layer A) dan metadata container DOCX/PDF bawaan.
  - `ReDocS CloudSync` — jembatan Google Docs kolaboratif yang hanya mengedit bab tugas Anda (`0 collateral edits`) via Mode A (*zero-auth*) atau Mode B (*live OAuth push*).

---

## Kompatibilitas & Persyaratan

| Platform Agen AI | Status Kompatibilitas | Mekanisme Muat |
| :--- | :---: | :--- |
| **Google Antigravity (`agy`)** | **Native (Teruji Langsung)** | `.agents/skills/redocs/SKILL.md` atau `npx skills add` |
| **Claude Code** | **Standar Native** | `SKILL.md` + `.claude-plugin/plugin.json` |
| **OpenAI Codex CLI** | **Standar Native** | `SKILL.md` (standar `agentskills.io`) |
| **Cursor / Windsurf** | **Kompatibel** | `.cursor/skills/` atau `npx skills add --agent cursor` |
| **Gemini CLI** | **Kompatibel** | `~/.gemini/skills/` atau `.agents/skills/` |

### Persyaratan Sistem
- **Wajib:** Python `3.10+` (`python-docx`, `PyMuPDF`, `matplotlib`, `Pillow`, `numpy` — dipasang otomatis oleh skrip setup).
- **Disarankan (untuk ekspor `.pdf`):** Salah satu dari **LibreOffice** (`soffice`, gratis lintas OS), **WordCraft CLI**, atau Microsoft Word (`docx2pdf`).
- **Opsional:** `ffmpeg` (hanya jika ingin ekstrak *frame* video) dan `credentials.json` OAuth Desktop Google Cloud (hanya jika ingin mengaktifkan Mode B *live push* langsung ke Google Docs).

---

## Panduan Cepat — Tutorial Visual 4 Langkah

![Cara Menggunakan ReDocS dalam 4 Langkah Mudah](./docs/images/tutorial-4-steps.png)

### Cara 1 — Pasang 1 Baris via Agent Skills CLI
```bash
npx skills add azfaaksan-hub/ReDocS --skill redocs
```

### Cara 2 — Clone & Jalankan Skrip Setup Sekali Jalan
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

### Cara 3 — Jalankan Aplikasi Lokal `ReDocS Engine App` (Mode Jendela `--app`, 0 Token LLM)
Pindai folder/ZIP praktikum tanpa makan token LLM, atur 1 laporan atau *batch* (mis. **3 laprak sekaligus**), pilih format keluaran hemat token (`Word`, `PDF`, `LaTeX`), lalu hasilkan **1 Master Prompt** untuk **AI CLI Lokal** maupun **AI Web** (otomatis memaketkan `redocs_web_bundle.zip`):

```bash
# Direkomendasikan (0% peringatan Windows Defender / SmartScreen — jalan langsung dari source):
python engine/run_engine.py
# Atau klik dua kali launch_engine.bat (Windows) / bash launch_engine.sh (macOS/Linux)

# Opsional: Bangun Windows Installer (--onedir + Inno Setup) & Portable ZIP secara lokal
pip install pyinstaller
python engine/build_exe.py
```

> **Installer Windows Siap Pakai:** Unduh `ReDocS-Engine-Setup-Windows-x64.exe` (atau `ReDocS-Engine-Portable-Windows-x64.zip`) beserta `SHA256SUMS.txt` di **[GitHub Releases](https://github.com/azfaaksan-hub/ReDocS/releases)**. Karena rilis open-source MIT belum memakai sertifikat *code-signing* berbayar, Windows SmartScreen dapat menampilkan peringatan 1x (*More info → Run anyway*); verifikasi `SHA256SUMS.txt` atau jalankan langsung dari source di atas.

### Pilih Mode AI Anda: CLI Agent Lokal vs Web AI Chat

![Perbandingan Mode CLI Agent Lokal vs Web AI Chat](./docs/images/tutorial-cli-vs-web.png)

Saat **setup pertama kali**, `ReDocS` akan:
1. Memasang seluruh paket Python dari `setup/requirements.txt`.
2. Mendeteksi mesin konversi PDF yang tersedia di komputer Anda.
3. Menjalankan kuesioner singkat **Profil Awal Pengguna** (bahasa default, template cadangan, aturan sitasi, gaya caption) dan menyimpannya secara lokal di `~/.config/redocs/profile.json` (di luar Git agar aman).

---

## Contoh Cara Pemakaian (Prompt)

1. **Membuat Laporan Praktikum Lengkap dari Folder Data:**
   > *"Gunakan skill ReDocS untuk membuat laporan praktikum dari folder `data/` ini. Jika belum ada template dosen, pakai template Academic Standard."*
2. **Mengerjakan 1 Bab Saja di Google Docs Kelompok:**
   > *"Gunakan ReDocS CloudSync untuk mengerjakan BAB 5 saja dari link Google Docs ini `[URL]` dengan bukti dari `chat_wa.zip`. Jangan ubah bab teman."*
3. **Menyusun Karya Tulis Ilmiah (KTI) dari Dataset CSV:**
   > *"Gunakan ReDocS dengan mode KTI untuk mengolah `hasil_uji.csv`, buat grafik regresi 300 DPI, lalu audit visual PDF-nya."*

---

## 6 Peran Spesialis Bilingual (`ReDocS`)

| # | Nama Bahasa Indonesia | English Role Name | Spesifikasi |
| :-: | :--- | :--- | :--- |
| 1 | **Manajer Intake & Orkestrasi** | *Intake & Workflow Orchestrator* | [role-1-intake-orchestrator.md](./skills/redocs/agents/role-1-intake-orchestrator.md) |
| 2 | **Kurator Bukti & Multimodal** | *Evidence & Multimodal Curator* | [role-2-evidence-curator.md](./skills/redocs/agents/role-2-evidence-curator.md) |
| 3 | **Analis Data & Visualisasi Ilmiah** | *Data & Scientific Figure Analyst* | [role-3-data-figure-analyst.md](./skills/redocs/agents/role-3-data-figure-analyst.md) |
| 4 | **Penulis Akademis & Pembangun Dokumen** | *Academic Writer & Document Builder* | [role-4-academic-writer-builder.md](./skills/redocs/agents/role-4-academic-writer-builder.md) |
| 5 | **Auditor Kualitas & Higiene Prosa** | *Visual QA & Prose Hygiene Auditor* | [role-5-qa-hygiene-auditor.md](./skills/redocs/agents/role-5-qa-hygiene-auditor.md) |
| 6 | **Spesialis Sinkronisasi Google Docs** | *Collaborative Google Docs Sync Editor* | [role-6-gdocs-sync-editor.md](./skills/redocs/agents/role-6-gdocs-sync-editor.md) |

---

## Bukti Pengujian Nyata (*Automated Benchmark*)

Untuk memastikan klaim kualitas dapat dibuktikan siapa saja, `ReDocS` menyertakan dataset praktikum sintetis non-pribadi (`examples/sample-rc-circuit/`) beserta skrip pengujian otomatis:

```bash
python tests/run_redocs_evals.py
```

- **Laporan Hasil Pengujian & Metrik Nyata:** [docs/BENCHMARK_AND_EVALS.md](./docs/BENCHMARK_AND_EVALS.md)
- **Peta Jalan Pengembangan (v1.1 & v1.2 Engine App):** [docs/ROADMAP.md](./docs/ROADMAP.md)
- **Contoh Output PDF Hasil Build Otomatis:** [Sample_Lab_Report_RC_Circuit.pdf](./examples/sample-rc-circuit/output/Sample_Lab_Report_RC_Circuit.pdf)

---

## Kredit, Etika Open-Source & Lisensi

- **Kredit & Atribusi:** Seluruh skrip dan spesifikasi peran `ReDocS` ditulis mandiri dari awal, dengan tetap mencantumkan apresiasi terbuka bagi standar dan proyek komunitas yang menginspirasi arsitekturnya — lihat **[ACKNOWLEDGMENTS.md](./ACKNOWLEDGMENTS.md)**.
- **Lisensi:** Dirilis di bawah **[MIT License](./LICENSE)** — bebas dipakai, dimodifikasi, dan dibagikan untuk kepentingan pendidikan maupun proyek pribadi dengan tetap menyertakan atribusi.
