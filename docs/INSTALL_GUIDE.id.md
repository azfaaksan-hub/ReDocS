<div align="center">

# Pusat Panduan Instalasi `ReDocS` (Sesuai Studi Kasus)

**Pilih kondisi perangkat & kebutuhanmu lewat tombol navigasi di bawah — mulai dari Windows tanpa coding, HP Android (+ Aplikasi AI / Web AI), hingga Laptop Python & AI CLI Agent.**

[![🇮🇩 Bahasa Indonesia](https://img.shields.io/badge/Panduan-Bahasa%20Indonesia-DC2626?style=for-the-badge)](./INSTALL_GUIDE.id.md)
[![🇬🇧 English](https://img.shields.io/badge/Guide-English-2563EB?style=for-the-badge)](./INSTALL_GUIDE.md)
[![🏠 Kembali ke README](https://img.shields.io/badge/Beranda-README%20ID-0F172A?style=for-the-badge)](../README.id.md)

---

### Navigasi Cepat Berdasarkan Studi Kasus

[![Kasus 1: Windows .exe](https://img.shields.io/badge/Kasus%201-Windows%20.exe%20(Tanpa%20Coding)-0284C7?style=for-the-badge)](#studi-kasus-1--windows-tanpa-coding-installer-exe--web-ai)
[![Kasus 2: HP Android](https://img.shields.io/badge/Kasus%202-HP%20Android%20%2B%20App%20AI-10B981?style=for-the-badge)](#studi-kasus-2--hp-android-pwa-wi-fi-termux--aplikasi-ai-di-hp)
[![Kasus 3: Laptop Python & CLI](https://img.shields.io/badge/Kasus%203-Laptop%20Python%20%26%20AI%20CLI-7C3AED?style=for-the-badge)](#studi-kasus-3--laptop--pc-developer-python-310314--ai-cli)
[![Kasus 4: Web AI 0-Install](https://img.shields.io/badge/Kasus%204-Web%20AI%20Murni%20(0%20Install)-F59E0B?style=for-the-badge)](#studi-kasus-4--web-ai-murni-tanpa-install-apa-pun-hp--tablet--mac)

</div>

![Peta Pilih Jalur Instalasi ReDocS Sesuai Perangkat](./images/tutorial-install-hub.png)

---

## Ringkasan Perbandingan Studi Kasus

| Studi Kasus | Perangkat | Butuh Python / Coding? | Butuh Izin *Unknown Apps* / *Developer Mode*? | AI yang Dipakai |
| :--- | :--- | :---: | :---: | :--- |
| **[Kasus 1 · Windows `.exe`](#studi-kasus-1--windows-tanpa-coding-installer-exe--web-ai)** | Laptop/PC Windows | **Tidak** | Tidak *(cukup klik SmartScreen: Run anyway)* | Web AI (ChatGPT, Claude, Gemini) |
| **[Kasus 2A · HP Android PWA (Wi-Fi)](#opsi-2a--pwa-satu-wi-fi-dengan-laptop-paling-mudah--tanpa-izin-khusus)** | HP Android + Laptop 1 Wi-Fi | **Tidak** | **Tidak perlu keduanya** | **Aplikasi AI di HP** atau Web AI Chrome |
| **[Kasus 2B · HP Android Tanpa Laptop (Termux)](#opsi-2b--100-di-hp-android-tanpa-laptop-lewat-termux--f-droid)** | HP Android saja | Ya *(otomatis di Termux)* | **Ya: *Install Unknown Apps*** *(F-Droid/Termux)*. **Developer Mode: TIDAK WAJIB** | **Aplikasi AI di HP** atau Web AI Chrome |
| **[Kasus 3 · Python & AI CLI](#studi-kasus-3--laptop--pc-developer-python-310314--ai-cli)** | Windows / macOS / Linux | Python `3.10–3.14+` | Tidak | `agy`, Claude Code, Codex, Cursor, Gemini CLI |
| **[Kasus 4 · Web AI 0-Install](#studi-kasus-4--web-ai-murni-tanpa-install-apa-pun-hp--tablet--mac)** | HP / Tablet / Mac / PC | **Tidak** | **Tidak** | Aplikasi AI / Web AI (Projects / Gems / GPT) |

---

## Studi Kasus 1 — Windows Tanpa Coding (Installer `.exe` + Web AI)

Cocok untuk mahasiswa yang ingin langsung membuka **ReDocS Studio** di Windows tanpa menginstal Python atau mengetik perintah terminal.

### Unduh Aplikasi
[![Download ReDocS Windows Installer](https://img.shields.io/badge/Download-ReDocS--Engine--Setup--Windows--x64.exe-0EA5E9?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/azfaaksan-hub/ReDocS/releases/latest)
[![Download Portable ZIP](https://img.shields.io/badge/Download-Versi%20Portable%20(.zip)-334155?style=for-the-badge)](https://github.com/azfaaksan-hub/ReDocS/releases/latest)

### Langkah Instalasi
1. Unduh **`ReDocS-Engine-Setup-Windows-x64.exe`** dari tombol **[GitHub Releases](https://github.com/azfaaksan-hub/ReDocS/releases/latest)** di atas.
2. Klik dua kali file installer:
   - **Jika muncul pop-up biru *Windows protected your PC* (SmartScreen):** Ini wajar untuk rilis *open-source* MIT tanpa sertifikat komersial berbayar. Klik **`More info`** → **`Run anyway`** *(keaslian file dapat dicek lewat `SHA256SUMS.txt` di halaman rilis)*.
3. Ikuti wizard instalasi (*Next → Install*, tidak membutuhkan hak Administrator/UAC).
4. Buka **`ReDocS Engine`** dari Start Menu atau Desktop → pilih jalur **`Web AI Chat`** di **00 · Briefing Hub** → ikuti arahan **Radnabot**!

---

## Studi Kasus 2 — HP Android (PWA Wi-Fi, Termux, & Aplikasi AI di HP)

![Panduan Instalasi HP Android & Aplikasi AI ReDocS](./images/tutorial-android-setup.png)

> [!TIP]
> **Apakah HP Android bisa memakai Web AI sekaligus Aplikasi AI resmi (ChatGPT / Claude / Gemini App)?**
> **BISA 100%!** Di HP Android, setelah `ReDocS` menghasilkan file **`redocs_web_bundle.zip`** (otomatis masuk folder `Downloads` HP) dan menyalin **Master Prompt**, kamu bebas menempelkannya ke:
> - **Aplikasi AI resmi yang terinstal di HP** (*ChatGPT App*, *Claude App*, atau *Google Gemini App*), **atau**
> - **Web AI langsung di browser Chrome HP** (`chatgpt.com`, `claude.ai`, `gemini.google.com`).

### Unduh Aplikasi Pendukung HP Android (Klik Badge Resmi)

**1. Browser & Engine Pendukung:**
[![Google Chrome Android](https://img.shields.io/badge/Google%20Play-Google%20Chrome%20(Untuk%20PWA)-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white)](https://play.google.com/store/apps/details?id=com.android.chrome)
[![F-Droid Official](https://img.shields.io/badge/Download%20APK-F--Droid%20(Wajib%20untuk%20Termux)-1976D2?style=for-the-badge&logo=f-droid&logoColor=white)](https://f-droid.org/)
[![Termux on F-Droid](https://img.shields.io/badge/F--Droid-Termux%20(Server%20Offline%20HP)-000000?style=for-the-badge&logo=gnubash&logoColor=white)](https://f-droid.org/packages/com.termux/)

**2. Aplikasi AI di HP (Pilih Salah Satu Favoritmu):**
[![ChatGPT Android](https://img.shields.io/badge/Google%20Play-ChatGPT%20App-10A37F?style=for-the-badge&logo=openai&logoColor=white)](https://play.google.com/store/apps/details?id=com.openai.chatgpt)
[![Claude Android](https://img.shields.io/badge/Google%20Play-Claude%20App-D97757?style=for-the-badge&logo=anthropic&logoColor=white)](https://play.google.com/store/apps/details?id=com.anthropic.claude)
[![Gemini Android](https://img.shields.io/badge/Google%20Play-Google%20Gemini%20App-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)](https://play.google.com/store/apps/details?id=com.google.android.apps.bard)

**3. Pembuka / Editor `.docx` di HP (Untuk Cek 10% Terakhir):**
[![Microsoft Word Android](https://img.shields.io/badge/Google%20Play-Microsoft%20Word-2B579A?style=for-the-badge&logo=microsoftword&logoColor=white)](https://play.google.com/store/apps/details?id=com.microsoft.office.word)
[![Google Docs Android](https://img.shields.io/badge/Google%20Play-Google%20Docs-4285F4?style=for-the-badge&logo=googledocs&logoColor=white)](https://play.google.com/store/apps/details?id=com.google.android.apps.docs.editors.docs)

---

### Cek Aturan Izin Android: Perlu *Unknown Apps* atau *Developer Mode* Nggak?

| Pengaturan Android | Opsi 2A (PWA via Wi-Fi Laptop) | Opsi 2B (Termux 100% di HP) | Penjelasan Singkat |
| :--- | :---: | :---: | :--- |
| **Izin *"Install Unknown Apps"* / Aplikasi Tidak Dikenal** | **TIDAK PERLU** | **YA (Wajib 1x)** | Termux versi terbaru **wajib diunduh dari F-Droid** (bukan Play Store karena versi Play Store sudah dihentikan). Saat memasang APK F-Droid/Termux, aktifkan *Pengaturan → Aplikasi → Chrome/File Manager → Izinkan dari sumber ini*. |
| ***Developer Mode* (Opsi Pengembang / Ketuk Build Number 7x)** | **TIDAK PERLU** | **TIDAK WAJIB** | Kamu **tidak perlu** mengaktifkan *Developer Mode* atau *USB Debugging* untuk menjalankan ReDocS di HP. *(Catatan lanjutan: hanya diperlukan jika di Android 12–14 sistem menutup paksa Termux saat dipakai lama — "Disable child process restrictions").* |
| **Izin Akses Penyimpanan (`termux-setup-storage`)** | **TIDAK PERLU** | **YA (1 baris perintah)** | Agar Termux bisa membaca folder `Downloads` & galeri foto praktikum di HP. |

---

### Opsi 2A — PWA Satu Wi-Fi dengan Laptop (Paling Mudah & Tanpa Izin Khusus)
1. Pastikan **Laptop** dan **HP Android** tersambung ke **Wi-Fi yang sama** *(matikan data seluler di HP sementara jika perlu)*.
2. Di Laptop, jalankan **`ReDocS Engine (Android Wi-Fi Mode)`** dari Start Menu (atau klik dua kali **`launch_engine_android.bat`**).
   - *Jika muncul pop-up Windows Firewall, centang **Private networks** lalu klik **Allow**.*
3. Buka kartu **`HP Android PWA`** di layar laptop atau menu **Radnabot** untuk melihat alamat Wi-Fi (contoh: `http://192.168.1.2:8765`).
4. Buka alamat tersebut di **Google Chrome HP** → ketuk titik tiga **`⋮`** di pojok kanan atas → pilih **`Tambahkan ke Layar Utama` (`Add to Home Screen` / `Install App`)**.
5. Pilih **`Web AI Chat`** → unggah foto alat ukur/CSV langsung dari Galeri HP → klik **`RELOAD`** → unduh **`redocs_web_bundle.zip`** & salin **Master Prompt** → buka **Aplikasi ChatGPT / Claude / Gemini** di HP → lampirkan file ZIP → tempel Master Prompt!

### Opsi 2B — 100% di HP Android Tanpa Laptop (Lewat Termux + F-Droid)
1. Unduh & install **F-Droid** dari badge di atas *(saat muncul peringatan Android, ketuk **Setelan / Settings** → aktifkan **Izinkan dari sumber ini / Allow from this source**)*.
2. Buka **F-Droid** → cari dan install **Termux** *(jangan install Termux dari Play Store!)*.
3. Buka **Termux**, lalu jalankan perintah berikut:
   ```bash
   termux-setup-storage
   pkg update && pkg upgrade -y
   pkg install -y python git
   git clone https://github.com/azfaaksan-hub/ReDocS.git
   cd ReDocS
   pip install -r setup/requirements.txt
   python engine/run_engine.py --no-browser
   ```
4. Biarkan Termux berjalan di latar belakang, buka **Google Chrome HP** ke **`http://127.0.0.1:8765`** → **`⋮` → Tambahkan ke Layar Utama**.
5. Gunakan mode **`Web AI Chat`**, unduh `redocs_web_bundle.zip`, lalu kirimkan beserta Master Prompt ke **Aplikasi ChatGPT / Claude / Gemini** di HP kamu!

---

## Studi Kasus 3 — Laptop / PC Developer (Python `3.10–3.14+` & AI CLI)

Cocok untuk otomatisasi penuh di komputer (AI langsung membaca folder, membuat grafik Python, menyusun `.docx`/`.pdf`/`.tex`, dan menjalankan audit VisualGuard QA otomatis).

### Unduh Prasyarat Resmi
[![Download Python 3.10-3.14+](https://img.shields.io/badge/Download-Python%203.10%E2%80%933.14%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Download Node.js LTS](https://img.shields.io/badge/Download-Node.js%20LTS%20(Untuk%20AI%20CLI)-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Download LibreOffice](https://img.shields.io/badge/Opsional-LibreOffice%20(Ekspor%20PDF)-18A303?style=for-the-badge&logo=libreoffice&logoColor=white)](https://www.libreoffice.org/download/download-libreoffice/)
[![Tutorial Bergambar Python & CLI](https://img.shields.io/badge/Buka-Tutorial%20Detail%20Python%20%26%20CLI-10B981?style=for-the-badge)](./TUTORIAL_SETUP.id.md)

### Ringkasan Cepat
1. Install **Python `3.10` hingga terbaru (`3.14+`)** — **wajib centang `Add python.exe to PATH`** saat instalasi di Windows.
2. Jalankan bootstrap sekali jalan:
   - **Windows:** `powershell -ExecutionPolicy Bypass -File setup\setup.ps1`
   - **macOS / Linux:** `bash setup/setup.sh` *(otomatis menangani PEP 668 `.venv` pada Python 3.11–3.14+)*
3. *(Opsional AI CLI)* Pasang skill 1 baris:
   ```bash
   npx skills add azfaaksan-hub/ReDocS --skill redocs
   ```
4. Untuk panduan bergambar langkah demi langkah dan solusi error pemula, buka **[TUTORIAL_SETUP.id.md](./TUTORIAL_SETUP.id.md)**.

---

## Studi Kasus 4 — Web AI Murni Tanpa Install Apa Pun (HP / Tablet / Mac)

Cocok jika kamu memakai iPad, HP iOS/Android tanpa laptop, Chromebook, atau komputer kampus yang tidak boleh menginstal aplikasi apa pun.

[![Download Repo ZIP](https://img.shields.io/badge/Download-ReDocS%20ZIP%20(GitHub)-2563EB?style=for-the-badge&logo=github&logoColor=white)](https://github.com/azfaaksan-hub/ReDocS/archive/refs/heads/main.zip)

1. Unduh ZIP repositori dari tombol di atas lalu ekstrak di HP/komputer.
2. Buka **Claude Projects** (*claude.ai*), **Gemini Gems** (*gemini.google.com*), **ChatGPT**, atau **Aplikasi AI di HP**.
3. Unggah 3 file ini sebagai pengetahuan/lampiran:
   - `skills/redocs/SKILL.md`
   - `skills/redocs/references/prose-hygiene.md`
   - 1 template pilihan dari `skills/redocs/assets/templates/` (mis. `academic-standard.docx`).
4. Lampirkan foto praktikum / data CSV-mu dan minta AI menyusun laporan mengikuti aturan `SKILL.md`!

> [!IMPORTANT]
> **Ingat Aturan 90% / 10%:** Apa pun jalur instalasi yang kamu pilih, selalu periksa kembali 10% terakhir (angka, rumus, bahasa, dan kesesuaian aturan dosen) secara mandiri sebelum laporan dikumpulkan.
