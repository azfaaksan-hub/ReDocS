<div align="center">

![Banner Report Document Skill (ReDocS)](./docs/images/readme-banner-redocs.png)

# Report Document Skill (`ReDocS`)

**AI Skill & Interactive Studio Terpadu untuk Laporan Praktikum (*Laprak*), Karya Tulis Ilmiah (*KTI*), & Google Docs Kolaboratif — Mendukung Web AI (Tanpa Coding), HP Android (PWA), dan CLI Agent**

[![Bahasa Indonesia](https://img.shields.io/badge/Dokumentasi-Bahasa%20Indonesia-DC2626?style=for-the-badge)](./README.id.md)
[![English](https://img.shields.io/badge/Docs-English-2563EB?style=for-the-badge)](./README.md)
[![Tutorial Install Lengkap](https://img.shields.io/badge/Tutorial%20Install-Pilih%20Studi%20Kasus-0284C7?style=for-the-badge)](./docs/INSTALL_GUIDE.id.md)
[![Install HP Android & App AI](https://img.shields.io/badge/HP%20Android-PWA%20%7C%20Termux%20%7C%20App%20AI-10B981?style=for-the-badge)](./docs/INSTALL_GUIDE.id.md#studi-kasus-2--hp-android-pwa-wi-fi-termux--aplikasi-ai-di-hp)
[![Tutorial Python & CLI](https://img.shields.io/badge/Tutorial-Python%203.10--3.14%2B%20%26%20CLI-059669?style=for-the-badge)](./docs/TUTORIAL_SETUP.id.md)
[![Changelog](https://img.shields.io/badge/Rilis-Changelog-0EA5E9?style=for-the-badge)](./CHANGELOG.md)
[![PRD ID](https://img.shields.io/badge/Spesifikasi-PRD%20ID-0F766E?style=for-the-badge)](./docs/PRD.id.md)
[![Roadmap](https://img.shields.io/badge/Peta%20Jalan-Roadmap-7C3AED?style=for-the-badge)](./docs/ROADMAP.md)

[![Web AI Siap Pakai](https://img.shields.io/badge/ChatGPT%20%7C%20Claude%20%7C%20Gemini-Web%20AI%20Tanpa%20Coding-14B8A6?style=flat-square)](#1-untuk-pengguna-web-ai-chatgpt-claudeai-gemini-web--100-tanpa-coding)
[![Android PWA](https://img.shields.io/badge/Android-Mobile%20PWA%20%2B%20Wi--Fi%20Host-34D399?style=flat-square)](#2-untuk-pengguna-hp-android)
[![Agent Skills Standard](https://img.shields.io/badge/Agent%20Skills-agentskills.io-6366F1?style=flat-square)](https://agentskills.io)
[![Antigravity](https://img.shields.io/badge/Antigravity-Kompatibel-10B981?style=flat-square)](#3-untuk-pengguna-cli--coding-agent-lokal-agy-claude-code-codex-cursor-gemini-cli)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Kompatibel-D97706?style=flat-square)](#3-untuk-pengguna-cli--coding-agent-lokal-agy-claude-code-codex-cursor-gemini-cli)
[![Codex CLI](https://img.shields.io/badge/OpenAI%20Codex-Kompatibel-0EA5E9?style=flat-square)](#3-untuk-pengguna-cli--coding-agent-lokal-agy-claude-code-codex-cursor-gemini-cli)
[![License: MIT](https://img.shields.io/badge/Lisensi-MIT-22C55E?style=flat-square)](./LICENSE)

</div>

> **🇬🇧 Looking for English documentation?** Jump to **[README.md (English)](./README.md)**, **[CHANGELOG.md](./CHANGELOG.md)**, or **[PRD (English)](./docs/PRD.md)**.

---

## Mengapa Menggunakan `ReDocS`?

**Report Document Skill (`ReDocS`)** adalah AI Agent Skill *open-source* mandiri sekaligus aplikasi pendamping **Interactive Studio (Desktop & Android PWA)** agar siapa pun — baik mahasiswa non-koding yang memakai ChatGPT/Gemini/Claude di browser atau HP, maupun pengguna CLI Agent — bisa menyusun **laporan praktikum (*laprak*)**, **Karya Tulis Ilmiah (*KTI*)**, dan **bab laporan kelompok di Google Docs** dengan tata letak siap cetak, angka 100% akurat tanpa halusinasi, dan bahasa alami.

Dirancang dari pengalaman menyusun **15+ dokumen teknik & ilmiah nyata** (Elektronika Nuklir, IoT/MQTT, SCADA/Sistem Kendali, Transfer Daya RF, Proteksi Radiasi, Proyek Akhir Google Docs kolaboratif, laporan pengabdian masyarakat, hingga KTI).

> [!IMPORTANT]
> **Cek Ulang Wajib (Aturan 90% / 10%):** Proses AI & `ReDocS` hanya dapat membantu memastikan sekitar **90%** kerapian struktur, data, dan format. **10% terakhir sepenuhnya ada di tangan Anda** — wajib periksa kembali isi tulisan, angka, rumus, dan kesesuaian aturan dosen sebelum dikumpulkan agar tidak ada kekeliruan yang terlewat.

---

## Pembaruan Utama di `v1.3.0`

- **Portal `00 · Mission Briefing Hub`, Navigasi Dual-Device & Maskot 3D `Radnabot` Reaktif:** Layar pembuka sinematik *Midnight-Cobalt* dengan 3 kartu jalur cepat (Web AI, HP Android PWA, CLI Agent), *Vertical Chapter Rail* di Laptop, *Sticky Bottom Thumb Nav* di HP Android, *Live Mission Bar* dinamis (`○` → `✓`), dan potret 3D **Radnabot** yang bereaksi langsung terhadap progres pengguna.
- **Panduan Instalasi Sesuai Studi Kasus & Dukungan Penuh Python `3.10–3.14+`:** Tersedia **[Pusat Panduan Instalasi (`INSTALL_GUIDE.id.md`)](./docs/INSTALL_GUIDE.id.md)** lengkap dengan badge unduh aplikasi pendukung HP Android (Chrome, F-Droid, Termux, ChatGPT/Claude/Gemini App), penjelasan jujur soal izin *Install Unknown Apps* vs *Developer Mode*, serta matriks CI Python `3.10`–`3.14+` dan hotfix bundling `.exe` (`python-docx`, `lxml`, `PyMuPDF`).
- **Desain Interactive Studio Ala Apple Motion + Tema Midnight-Cobalt Tenang:** Fokus **1 tahap per layar (`01` → `05`)** yang bebas diklik bolak-balik, *sliding progress bar* halus, kontras bersih anti-rame, dan tombol bahasa **`ID / EN`** yang menyinkronkan seluruh penjelasan secara *real-time*.
- **Tur Pop-up Spotlight & Asisten Panduan Interaktif:** Sambutan khusus pengguna baru, kotak penjelasan ***"Ini tahap apa sih?"*** di setiap tahap, tombol mengambang **Asisten Panduan** untuk menyorot elemen yang harus diklik, serta tur pop-up 9 langkah dari Step 1 hingga Step 5.
- **Paket Web AI Mandiri (Tanpa Perlu Install Plugin):** File `redocs_web_bundle.zip` kini otomatis menyertakan `SKILL.md`, `prose-hygiene.md`, template `.docx`, dan berkas bukti tanpa membocorkan path komputer lokal.
- **Simpan Template Sendiri (`.docx`) & Catatan Khusus Dosen:** Simpan template `.docx` dosen sekali saja dengan nama singkat agar bisa dipilih langsung di laporan berikutnya tanpa unggah ulang, serta tambahkan **Catatan / Aturan Khusus Dosen** di tiap slot laporan.
- **Higiene ProsePolish `v0.7+` & Standar Claude.ai Skills:** Pembersih Layer A yang diperbarui (karakter *Unicode Tag*, normalisasi spasi eksotis, pelestarian `U+200B` aksara non-spasi, proteksi `<![CDATA[...]]>` XML DOCX) serta frontmatter `SKILL.md` yang patuh spesifikasi `agentskills.io`.
- **Dukungan HP Android (PWA + 1-Klik Wi-Fi Host):** Bisa dipasang ke layar utama Android (*Add to Home Screen*) lewat `launch_engine_android.bat` / `--lan`, lengkap dengan indikator alamat IP Wi-Fi langsung di dalam menu **Asisten Panduan**.

---

## Alur Kerja ReDocS Studio (5 Tahap Terpandu)

![Cara Kerja ReDocS Studio dalam 5 Tahap Terpandu](./docs/images/tutorial-4-steps.png)

---

## Cara Install & Pakai Sesuai Perangkatmu (Web AI · Android · CLI)

> **Ingin panduan instalasi lengkap dengan badge download aplikasi HP Android, aturan izin *Unknown Apps* / *Developer Mode*, & menu studi kasus?**
> [![Buka Pusat Tutorial Install ReDocS](https://img.shields.io/badge/Buka%20Panduan%20Instalasi-Pilih%20Studi%20Kasus%20(Windows%20%7C%20Android%20%7C%20Python%20%7C%20Web%20AI)-0284C7?style=for-the-badge)](./docs/INSTALL_GUIDE.id.md)

![3 Cara Install dan Pakai ReDocS](./docs/images/tutorial-cli-vs-web.png)

### 1. Untuk Pengguna Web AI (ChatGPT, Claude.ai, Gemini Web — 100% Tanpa Coding)

Kamu **tidak perlu** mengerti coding, terminal, atau menginstal CLI Agent untuk memakai `ReDocS` di Web AI:

#### Cara 1A — Lewat Aplikasi Windows `ReDocS Engine` (Tanpa Perlu Install Python)
1. Buka halaman **[GitHub Releases](https://github.com/azfaaksan-hub/ReDocS/releases)**, lalu unduh dan jalankan **`ReDocS-Engine-Setup-Windows-x64.exe`** (atau ekstrak versi `Portable.zip`).
   - *Catatan SmartScreen:* Karena rilis open-source MIT tidak memakai sertifikat komersial berbayar, jika Windows SmartScreen muncul pertama kali, klik **More info → Run anyway** (keaslian file dapat dicek lewat `SHA256SUMS.txt`).
2. Saat aplikasi terbuka pertama kali, pilih **"Ya, Saya Baru"** agar **Asisten Tur Pop-up** langsung menuntun klik demi klik, lalu pilih **`Web AI Chat`** pada **Tahap 01**.
3. Pada **Tahap 02**, tarik folder/ZIP praktikum (chat WhatsApp, foto osiloskop, CSV, modul) ke kotak unggah, lalu klik **`Pindai Semua Slot (0 Token)`**.
4. Pada **Tahap 04 (`RELOAD`)**, klik tombol **`RELOAD`**, centang kotak konfirmasi, klik **`Unduh redocs_web_bundle.zip`**, lalu klik **`Salin Master Prompt`**.
   - *Kenapa praktis?* Di dalam `redocs_web_bundle.zip` sudah otomatis dibundel aturan `redocs_skill/SKILL.md`, `prose-hygiene.md`, template `.docx` pilihanmu, dan foto/data yang sudah disaring duplikatnya!
5. Buka tab **ChatGPT**, **Claude.ai**, atau **Gemini Web** → unggah `redocs_web_bundle.zip` → tempelkan (*paste*) Master Prompt → unduh dokumen laporan hasilnya!

#### Cara 1B — Pasang Langsung di Claude Projects / Gemini Gems / ChatGPT (Tanpa Install Aplikasi, Bisa di Mac/Chromebook/Browser)
1. Klik tombol hijau **`Code → Download ZIP`** di bagian atas halaman GitHub ini, lalu ekstrak ZIP-nya.
2. Buat **Project** baru di Claude.ai (atau **Gem** di Gemini / **Custom GPT** di ChatGPT), lalu unggah berkas berikut ke bagian *Project Knowledge / Files*:
   - `skills/redocs/SKILL.md`
   - `skills/redocs/references/prose-hygiene.md`
   - Salah satu template awal dari `skills/redocs/assets/templates/` (`academic-standard.docx`, `compact-engineering.docx`, `kti-paper.docx`, atau `prelab-worksheet.docx`).
3. Setiap mau membuat laporan, cukup lampirkan foto alat ukur / CSV praktikum ke ruang chat tersebut dan minta AI menyusun laporan sesuai aturan ReDocS!

---

### 2. Untuk Pengguna HP Android

#### Cara 2A — Install sebagai Aplikasi Android PWA (Tersambung ke Laptop/PC Satu Wi-Fi)
1. Di laptop/PC Windows yang tersambung ke **Wi-Fi yang sama** dengan HP Android kamu:
   - Jika memakai installer `.exe`: buka **Start Menu → `ReDocS Engine (Android Wi-Fi Mode)`**.
   - Jika dari folder source: klik dua kali **`launch_engine_android.bat`** (atau jalankan `python engine/run_engine.py --lan` / `./launch_engine.sh --lan`).
   - *(Jika muncul pop-up Windows Firewall, centang **Private networks** lalu klik **Allow**).*
2. Lihat alamat Wi-Fi lokal yang tampil di jendela aplikasi pada menu **Asisten Panduan** (misalnya `http://192.168.1.2:8765`).
3. Buka alamat tersebut di **Chrome Android** → ketuk ikon titik tiga **`⋮`** di pojok kanan atas → pilih **`Tambahkan ke Layar Utama` (`Add to Home Screen` / `Install App`)**. ReDocS akan terpasang penuh seperti aplikasi Android!
4. Pilih **`Web AI Chat`**, unggah foto osiloskop atau file ZIP WhatsApp langsung dari **Galeri / File Manager HP**, ketuk **`RELOAD`**, unduh `redocs_web_bundle.zip` + salin Master Prompt, lalu tempelkan ke aplikasi ChatGPT / Claude / Gemini di HP kamu.

#### Cara 2B — 100% Hanya Modal HP Android (Tanpa Laptop / PC Sama Sekali)
- **Paling mudah (Tanpa Terminal):** Ikuti **Cara 1B** langsung dari browser/aplikasi AI di HP — unduh ZIP repo ReDocS di HP, lalu lampirkan `skills/redocs/SKILL.md` + template `.docx` + foto praktikum dari Galeri HP ke aplikasi Claude, Gemini, atau ChatGPT.
- **Khusus Power User Android (Server Lokal Offline di Termux):**
  ```bash
  pkg install python git
  git clone https://github.com/azfaaksan-hub/ReDocS.git && cd ReDocS
  pip install -r setup/requirements.txt
  python engine/run_engine.py --no-browser
  ```
  Lalu buka `http://127.0.0.1:8765` di Chrome Android dan pilih **Add to Home Screen**.

---

### 3. Untuk Pengguna CLI & Coding Agent Lokal (`agy`, Claude Code, Codex, Cursor, Gemini CLI)

| Platform Agen AI | Status Kompatibilitas | Mekanisme Muat |
| :--- | :---: | :--- |
| **Google Antigravity (`agy`)** | **Native (Teruji Langsung)** | `.agents/skills/redocs/SKILL.md` atau `npx skills add` |
| **Claude Code** | **Standar Native** | `SKILL.md` + `.claude-plugin/plugin.json` |
| **OpenAI Codex CLI** | **Standar Native** | `SKILL.md` (standar `agentskills.io`) |
| **Cursor / Windsurf** | **Kompatibel** | `.cursor/skills/` atau `npx skills add --agent cursor` |
| **Gemini CLI** | **Kompatibel** | `~/.gemini/skills/` atau `.agents/skills/` |

#### Opsi 3A — Pasang 1 Baris via Agent Skills CLI
```bash
npx skills add azfaaksan-hub/ReDocS --skill redocs
```

#### Opsi 3B — Clone, Setup Sekali Jalan & Buka Studio dari Source (0% Peringatan SmartScreen)
**Windows (PowerShell):**
```powershell
git clone https://github.com/azfaaksan-hub/ReDocS.git
cd ReDocS
powershell -ExecutionPolicy Bypass -File setup\setup.ps1
python engine\run_engine.py          # Jendela desktop --app (atau klik dua kali launch_engine.bat)
python engine\run_engine.py --lan    # Mode Desktop + Android Wi-Fi PWA (atau klik launch_engine_android.bat)
```

**macOS / Linux (Bash):**
```bash
git clone https://github.com/azfaaksan-hub/ReDocS.git
cd ReDocS
bash setup/setup.sh
./launch_engine.sh                   # Tambahkan --lan untuk akses PWA dari HP Android satu Wi-Fi
```

### Persyaratan Sistem & Tutorial Install Python / CLI (Untuk Source / CLI Lokal)
> **Baru pertama kali install Python atau AI CLI?** Ikuti panduan bergambar 2 menit kami: **[Panduan Pemula: Cara Install Python & AI CLI](./docs/TUTORIAL_SETUP.id.md)**!

![Cara Install Python dalam 3 Langkah Simpel](./docs/images/tutorial-install-python.png)

![Opsional: Cara Install AI CLI Agent dalam 3 Langkah](./docs/images/tutorial-install-cli.png)

- **Wajib:** Python `3.10+` (seluruh paket di `setup/requirements.txt` dipasang otomatis oleh skrip setup).
- **Disarankan (untuk konversi `.pdf` lokal):** Salah satu dari **LibreOffice** (`soffice`, gratis lintas OS), **WordCraft CLI**, atau Microsoft Word (`docx2pdf`). Bila belum ada, aplikasi otomatis menyesuaikan ke mode Word (`.docx`) tanpa error.
- **Opsional:** `ffmpeg` (ekstrak foto dari video praktikum) dan `credentials.json` OAuth Google Cloud (khusus Mode B *live push* Google Docs).

---

## Contoh Prompt Langsung (Mode CLI Skill)

1. **Membuat Laporan Praktikum Lengkap dari Folder Data:**
   > *"Gunakan skill ReDocS untuk membuat laporan praktikum dari folder `data/` ini. Jika belum ada template dosen, pakai template Academic Standard."*
2. **Mengerjakan 1 Bab Saja di Google Docs Kelompok:**
   > *"Gunakan ReDocS CloudSync untuk mengerjakan BAB 5 saja dari link Google Docs ini `[URL]` dengan bukti dari `chat_wa.zip`. Jangan ubah bab teman."*
3. **Menyusun Karya Tulis Ilmiah (KTI) dari Dataset CSV:**
   > *"Gunakan ReDocS dengan mode KTI untuk mengolah `hasil_uji.csv`, buat grafik regresi 300 DPI, lalu audit visual PDF-nya."*

---

## Peran Spesialis Bilingual (`ReDocS`)

| # | Nama Bahasa Indonesia | English Role Name | Spesifikasi |
| :-: | :--- | :--- | :--- |
| 1 | **Manajer Intake & Orkestrasi** | *Intake & Workflow Orchestrator* | [role-1-intake-orchestrator.md](./skills/redocs/agents/role-1-intake-orchestrator.md) |
| 2 | **Kurator Bukti & Multimodal** | *Evidence & Multimodal Curator* | [role-2-evidence-curator.md](./skills/redocs/agents/role-2-evidence-curator.md) |
| 3 | **Analis Data & Visualisasi Ilmiah** | *Data & Scientific Figure Analyst* | [role-3-data-figure-analyst.md](./skills/redocs/agents/role-3-data-figure-analyst.md) |
| 4 | **Penulis Akademis & Pembangun Dokumen** | *Academic Writer & Document Builder* | [role-4-academic-writer-builder.md](./skills/redocs/agents/role-4-academic-writer-builder.md) |
| 5 | **Auditor Kualitas & Higiene Prosa** | *Visual QA & Prose Hygiene Auditor* | [role-5-qa-hygiene-auditor.md](./skills/redocs/agents/role-5-qa-hygiene-auditor.md) |
| 6 | **Spesialis Sinkronisasi Google Docs** | *Collaborative Google Docs Sync Editor* | [role-6-gdocs-sync-editor.md](./skills/redocs/agents/role-6-gdocs-sync-editor.md) |
| 7 | *(Opsional)* **Perevisi Track Changes & Reviewer** | *Peer-Review & Track Changes* | [role-7-revision-reviewer.md](./skills/redocs/agents/role-7-revision-reviewer.md) |

---

## Bukti Pengujian Otomatis (`16/16 PASS`)

Jalankan suite pengujian *end-to-end* pada dataset sintetis non-pribadi (`examples/sample-rc-circuit/`):

```bash
python tests/run_redocs_evals.py
```

- **Laporan Hasil Pengujian (`16/16 PASS`):** [docs/BENCHMARK_AND_EVALS.md](./docs/BENCHMARK_AND_EVALS.md)
- **Riwayat Rilis & Pengumuman GitHub:** [CHANGELOG.md](./CHANGELOG.md)
- **Peta Jalan Pengembangan:** [docs/ROADMAP.md](./docs/ROADMAP.md)
- **Contoh Output PDF Hasil Build Otomatis:** [Sample_Lab_Report_RC_Circuit.pdf](./examples/sample-rc-circuit/output/Sample_Lab_Report_RC_Circuit.pdf)

---

## Kredit, Etika Open-Source & Lisensi

- **Kredit & Atribusi:** Seluruh kode, antarmuka, dan spesifikasi peran `ReDocS` ditulis mandiri dari awal — lihat **[ACKNOWLEDGMENTS.md](./ACKNOWLEDGMENTS.md)**.
- **Lisensi:** Dirilis di bawah **[MIT License](./LICENSE)**.
