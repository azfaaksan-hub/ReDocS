# Product Requirements Document (PRD) — Report Document Skill (`ReDocS`)

> **[🇬🇧 Read PRD in English](./PRD.md)**

| Informasi | Nilai |
| :--- | :--- |
| **Nama Produk** | **Report Document Skill (`ReDocS`)** |
| **Versi** | `1.2.2` |
| **Kategori** | AI Agent Skill Open-Source (Standar `agentskills.io`) |
| **Pembuat** | Muhammad Azfa Al Aksan Munandar (`azfaaksan-hub`) |
| **Lisensi** | MIT License |
| **Agen yang Didukung** | Web AI (ChatGPT, Claude.ai, Gemini Web), Android Mobile PWA (`--lan`), Google Antigravity (`agy`), Claude Code, OpenAI Codex CLI, Cursor, Gemini CLI |

---

## 1. Ringkasan Eksekutif & Permasalahan

Mahasiswa, peneliti, dan asisten praktikum sering menghabiskan banyak waktu untuk merapikan laporan praktikum (*laprak*), Karya Tulis Ilmiah (*KTI*), laporan proyek, hingga laporan kelompok di Google Docs. Saat memakai AI generik tanpa pagar aturan yang jelas, lima masalah utama sering terjadi:
1. **Halusinasi / Fabrikasi Data:** AI mengarang angka pengukuran osiloskop, isi tabel, atau langkah percobaan saat bahan kurang lengkap.
2. **Tata Letak Berantakan:** Font campur aduk, judul subbab tertinggal di bawah halaman (*orphan heading*), caption terpisah dari gambar/tabel, grafik saling menimpa, atau halaman kosong.
3. **Bingung Saat Tidak Ada Template atau Modul:** Pengguna baru sering tidak punya template `.docx` dosen atau modul PDF, sehingga AI menghasilkan format yang tidak konsisten.
4. **Menimpa Kerja Teman di Google Docs:** Mengedit satu bab pada dokumen kelompok berisiko merusak bab lain yang sedang dikerjakan rekan tim.
5. **Gaya Bahasa Kaku & Metadata Kotor:** Banyak pola kalimat khas AI, karakter Unicode tersembunyi, dan metadata aplikasi yang tertinggal di file `.docx`/`.pdf`.

**`ReDocS` (`Report Document Skill`)** menyelesaikan kelima masalah tersebut dalam **satu repositori skill terpadu dan mandiri** dengan 6 peran spesialis bilingual, skrip verifikasi Python deterministik, mekanisme tanya-jawab adaptif saat bahan tidak lengkap, serta dukungan ekspor DOCX, PDF, dan Google Docs.

---

## 2. Target Pengguna & Cakupan Dokumen

- **Pengguna Utama:** Mahasiswa teknik, sains, vokasi, politeknik, asisten laboratorium, dan peneliti akademis.
- **Jenis Dokumen yang Didukung:**
  1. **Laporan Praktikum (*Laprak*)** — format akademis standar (BAB I–IV/V) maupun format teknik ringkas (*Compact*).
  2. **Karya Tulis Ilmiah (*KTI*)** — artikel/makalah ilmiah terstruktur lengkap dengan grafik data dan daftar pustaka.
  3. **Laporan Proyek & Pengabdian Masyarakat** — dokumentasi proyek, *commissioning*, dan kegiatan lapangan.
  4. **Laporan Kolaboratif Google Docs** — edit bedah khusus satu bab (`BAB X` saja) tanpa menyentuh bab rekan kelompok.

---

## 3. Arsitektur Inti: Modul Internal Mandiri `ReDocS`

Pengguna tidak perlu menginstal banyak plugin terpisah. Seluruh kemampuan inti dibangun ulang dan di-*rebranding* secara asli di dalam `skills/redocs/`:

| Modul | Berkas | Tanggung Jawab |
| :--- | :--- | :--- |
| **`ReDocS Core`** | `skills/redocs/SKILL.md` | Pengendali utama alur 6-fase & *progressive disclosure* hemat token |
| **`ReDocS Intake`** | `scripts/redocs_setup.py`, `references/onboarding-and-fallbacks.md` | Wizard profil awal pengguna (`~/.config/redocs/profile.json`) & wawancara klarifikasi saat bahan belum lengkap |
| **`ReDocS Evidence`** | `scripts/redocs_evidence.py` | Inventarisasi ZIP/WhatsApp, foto, CSV, catatan tangan, modul, dan ekstraksi *frame* video menjadi bukti foto |
| **`ReDocS DocForge`** | `scripts/redocs_docforge.py`, `assets/templates/` | Pembangun `.docx` & konverter `.pdf` lintas OS (deteksi otomatis WordCraft CLI / LibreOffice / docx2pdf) dengan template generik siap pakai |
| **`ReDocS VisualGuard`** | `scripts/redocs_qa.py` | Audit otomatis PDF/DOCX: deteksi halaman kosong, konsistensi font, caption *bold-prefix*, *orphan heading*, cek sitasi dalam teks, dan render PNG per halaman |
| **`ReDocS ProsePolish`** | `scripts/redocs_hygiene.py`, `references/prose-hygiene.md` | Panduan gaya bahasa natural anti-pola AI, pembersih Unicode tersembunyi (Layer A), serta pembersih metadata container DOCX/PDF |
| **`ReDocS CloudSync`** | `scripts/redocs_gdocs.py` | Jembatan kolaborasi Google Docs: Mode A (*Zero-Auth* ekspor + file siap *paste* per bab) & Mode B (*Live OAuth Push* dengan pengunci *scope* dan penjaga konflik) |

---

## 4. Enam Peran Spesialis Bilingual

Setiap peran memiliki spesifikasi *8-part prompt anatomy* lengkap di `skills/redocs/agents/`:

1. **Role 1 — Manajer Intake & Orkestrasi** (*Intake & Workflow Orchestrator*)
2. **Role 2 — Kurator Bukti & Multimodal** (*Evidence & Multimodal Curator*)
3. **Role 3 — Analis Data & Visualisasi Ilmiah** (*Data & Scientific Figure Analyst*)
4. **Role 4 — Penulis Akademis & Pembangun Dokumen** (*Academic Writer & Document Builder*)
5. **Role 5 — Auditor Kualitas & Higiene Prosa** (*Visual QA & Prose Hygiene Auditor*)
6. **Role 6 — Spesialis Sinkronisasi Google Docs** (*Collaborative Google Docs Sync Editor*)

---

## 5. Alur Eksekusi 6 Fase Lengkap & Fallback Cerdas

### Fase 0 — Konfigurasi Sekali Jalan (*One-Time Setup*)
Pengguna cukup menjalankan `setup/setup.ps1` (Windows) atau `setup/setup.sh` (macOS/Linux) satu kali untuk memasang paket Python, mendeteksi mesin PDF, dan menyimpan profil default secara lokal di `~/.config/redocs/profile.json`:
- Nama/institusi default (opsional)
- Bahasa laporan baku (`Indonesia`, `English`, atau `Bilingual`)
- Template cadangan pilihan (*Academic Standard — Times New Roman* atau *Compact Engineering — Arial/Verdana*)
- Aturan sitasi (*Tanpa sitasi dalam paragraf + Daftar Pustaka* vs *Sitasi dalam teks IEEE/APA*)
- Gaya caption (*Hanya prefix bold* vs *Full bold*)

### Fase 0.5 — Pre-Intake Check-In, Penemuan Berkas, Batch & Pemilihan Output Hemat Token
Tepat setelah setup dan sebelum masuk intake berat:
1. **Pilihan Mode (Engine App vs Skill Langsung):** Tanyakan apakah pengguna ingin menjalankan `ReDocS` langsung lewat **Skill di CLI/chat** atau melalui **ReDocS Engine App** (direncanakan di v1.2 untuk memindai folder/ZIP secara lokal dengan 0 token LLM lalu menghasilkan 1 *compiled prompt* siap pakai).
2. **Cek Berkas & Pemberian Informasi Awal:** Periksa apakah berkas sumber (foto/gambar, modul, CSV, template, ZIP) sudah dikirim. Jika sudah ada, jadikan acuan langsung; jika belum ada, jelaskan singkat contoh berkas yang berguna (ekspor chat WhatsApp `.zip`, folder foto praktikum, modul PDF, lapsem, template) lalu tanyakan apakah pengguna memiliki ZIP atau folder tersebut.
3. **Jumlah Laporan (Tunggal vs Batch `1..N`):** Konfirmasi apakah membuat 1 laporan atau beberapa laporan sekaligus (misalnya 3 laprak dalam antrean terisolasi).
4. **Pilihan Format Keluaran (Hemat Token):** Tanyakan secara eksplisit format hasil yang diinginkan — `Word (.docx)`, `PDF (.pdf)`, `LaTeX (.tex)`, atau kombinasinya (misal `Word + PDF`) — agar tidak membuang token membuat format yang tidak dibutuhkan.

### Fase 1 — Intake, Perencanaan & Gerbang Klarifikasi (*Smart Fallback*)
Sebelum menulis satu kalimat pun, Role 1 mengecek kelengkapan bahan dan menerapkan aturan adaptif:
- **Tidak ada template dosen?** Otomatis tawarkan **Template Generik Bawaan ReDocS** (*Academic Standard*, *Compact Engineering*, atau *KTI*) dan konfirmasi ke pengguna.
- **Tidak ada modul praktikum?** **BERHENTI dan ajukan pertanyaan klarifikasi** (dilarang mengarang rumus/prosedur):
  1. Apa judul dan tujuan utama percobaan?
  2. Variabel bebas dan terikat apa yang terekam pada foto/tabel data?
  3. Rumus, teori, atau tolok ukur apa yang ingin dijadikan acuan analisis?
  4. Struktur bab apa saja yang wajib ada?
- **Ada berkas video?** Tanyakan apakah ingin diambil tangkapan layar *frame* terbaik sebagai foto dokumentasi (tanpa menyebut kata video pada narasi).
- **Sumber berupa tautan Google Docs?** Kunci ruang lingkup (*scope lock*) hanya pada bab tugas pengguna (mis. `BAB 5`) agar bab teman aman.

### Fase 2 — Triage Bukti & Gerbang Anti-Fabrikasi (*Zero-Fabrication Gate*)
- Setiap angka, satuan, nama alat, dan tanggal wajib berasal langsung dari foto, CSV, catatan, atau modul.
- Nilai yang buram/hilang wajib dilaporkan jujur kepada pengguna, bukan dikarang.

### Fase 3 — Pengolahan Data & Pembuatan Grafik Publikasi
- Hitung galat, regresi, dan statistik secara terprogram dengan Python.
- Hasilkan grafik resolusi 300 DPI bebas teks bertumpuk dan periksa visual setiap PNG sebelum dimasukkan.

### Fase 4 — Penulisan Narasi & Pembuatan Dokumen (`DocForge`)
- Tulis narasi teknis yang mengalir alami sesuai bahasa dan template terpilih.
- Bangun `.docx` lalu konversi ke `.pdf` secara deterministik.

### Fase 5 — Audit Visual (`VisualGuard`) & Higiene (`ProsePolish`)
- Jalankan `redocs_qa.py` untuk memastikan 0 halaman kosong, font konsisten, caption rapi, 0 *orphan heading*, lalu render PNG untuk inspeksi visual.
- Jalankan `redocs_hygiene.py` untuk membersihkan Unicode tersembunyi (Layer A) dan metadata container (`dc:creator`, `Application`, `customXml`), serta tawarkan pass penghalusan gaya kalimat (Layer B).

### Fase 6 — Penyerahan & Sinkronisasi Google Docs Opsional (`CloudSync`)
- Serahkan `.docx`, `.pdf`, dan skrip pembangun yang dapat direproduksi.
- Untuk Google Docs kolaboratif: pastikan `0 collateral edits` melalui `redocs_gdocs.py verify-scope`, lalu serahkan file siap *paste* khusus bab (Mode A) atau kirim langsung (*live push*) dengan cadangan otomatis (Mode B).

---

## 6. Standar Mutu, Privasi & Pengujian

- **Bebas Data Pribadi:** Repo publik hanya menyertakan template generik dan 1 paket contoh sintetis non-pribadi (`examples/sample-rc-circuit/`).
- **Pengujian Otomatis Terukur:** Skrip `tests/run_redocs_evals.py` memvalidasi seluruh alur secara nyata dan menyimpan hasilnya di `docs/BENCHMARK_AND_EVALS.md`.
- **Keamanan Kredensial:** Kredensial OAuth dan profil pengguna disimpan di `~/.config/redocs/` (di luar repo Git) dan diblokir oleh `.gitignore`.
