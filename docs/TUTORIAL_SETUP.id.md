# Panduan Pemula: Cara Install Python & AI CLI untuk `ReDocS`

> **[🇬🇧 Read this guide in English](./TUTORIAL_SETUP.md)**

> [!TIP]
> **Pakai Web AI (ChatGPT / Claude.ai / Gemini Web) di Windows?**
> Kamu **tidak wajib** menginstal Python atau CLI sama sekali! Cukup unduh **`ReDocS-Engine-Setup-Windows-x64.exe`** di **[GitHub Releases](https://github.com/azfaaksan-hub/ReDocS/releases)**, install seperti aplikasi Windows biasa, dan ikuti panduan **Radnabot**.
>
> Panduan di halaman ini ditujukan bagi kamu yang ingin menjalankan **ReDocS dari source code** (`launch_engine.bat` / `launch_engine_android.bat`) atau memakai **AI CLI Agent lokal** (`agy`, Claude Code, Codex, Gemini CLI, Cursor).

---

## Bagian 1 — Cara Install Python 3.10+ (2 Menit)

![Cara Install Python dalam 3 Langkah Simpel](./images/tutorial-install-python.png)

### Windows (Pilih Salah Satu)

#### Cara A — Lewat Installer Resmi (Paling Mudah untuk Pemula)
1. Buka **[python.org/downloads](https://www.python.org/downloads/)** lalu klik tombol kuning **Download Python 3.x** (mendukung **Python 3.10 hingga versi terbaru / latest**: `3.10`, `3.11`, `3.12`, `3.13`, `3.14+`).
2. Buka file installer yang selesai diunduh.
3. **PENTING:** Di bagian bawah layar pertama installer, **centang kotak `Add python.exe to PATH`**!
4. Klik **Install Now** dan tunggu hingga muncul tulisan *Setup was successful*.
5. **Cek apakah berhasil:** Tekan tombol `Windows`, ketik `PowerShell`, lalu ketik:
   ```powershell
   python --version
   ```
   Jika muncul tulisan seperti `Python 3.12.x`, berarti Python sudah siap!

#### Cara B — 1 Baris di PowerShell (`winget`)
```powershell
winget install -e --id Python.Python.3.13
```
*(Semua versi Python `3.10` hingga terbaru / latest didukung penuh. Tutup lalu buka ulang PowerShell setelah selesai, lalu cek `python --version` atau `py -3 --version`.)*

### macOS
```bash
brew install python
python3 --version
```
*(Atau unduh installer `.pkg` langsung dari [python.org/downloads/macos](https://www.python.org/downloads/macos/).)*

### Linux (Ubuntu / Debian)
```bash
sudo apt update && sudo apt install -y python3 python3-pip python3-venv
python3 --version
```

### Jalankan Setup `ReDocS` Sekali Jalan
Setelah Python terpasang, clone atau ekstrak ZIP repositori `ReDocS`, lalu jalankan:

- **Windows (PowerShell):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File setup\setup.ps1
  ```
- **macOS / Linux:**
  ```bash
  bash setup/setup.sh
  ```
Setelah selesai, cukup klik dua kali **`launch_engine.bat`** (desktop) atau **`launch_engine_android.bat`** (desktop + HP Android satu Wi-Fi)!

---

## Bagian 2 — Opsional: Cara Install AI CLI Agent (Mode Otomatis Penuh)

![Cara Install AI CLI Agent dalam 3 Langkah](./images/tutorial-install-cli.png)

Jika kamu ingin AI langsung membaca folder praktikum, menjalankan Python grafik, membuat file Word/PDF, dan mengaudit halamannya otomatis di laptop:

### Langkah 1 — Install Node.js LTS (Dibutuhkan untuk `npm` & `npx`)
1. Unduh **Node.js (LTS)** dari **[nodejs.org](https://nodejs.org/)** lalu install dengan klik *Next → Finish* (atau di Windows: `winget install -e --id OpenJS.NodeJS.LTS`).
2. Tutup & buka ulang PowerShell, lalu cek:
   ```bash
   node --version
   ```

### Langkah 2 — Pilih & Install Satu AI CLI Favoritmu

| AI CLI / Editor | Cara Install Singkat |
| :--- | :--- |
| **Google Antigravity (`agy`)** | Pasang Google Antigravity IDE/CLI sesuai akun Google kamu |
| **Claude Code** | `npm install -g @anthropic-ai/claude-code` |
| **OpenAI Codex CLI** | `npm install -g @openai/codex` |
| **Gemini CLI** | `npm install -g @google/gemini-cli` |
| **Cursor / Windsurf** | Unduh langsung dari situs resminya (`cursor.com` / `windsurf.com`) |

### Langkah 3 — Pasang Skill `ReDocS` dalam 1 Baris
```bash
npx skills add azfaaksan-hub/ReDocS --skill redocs
```
*(Khusus Cursor tambahkan `--agent cursor` di belakang perintah.)*

---

## Troubleshooting Cepat Pemula

| Masalah yang Muncul | Solusi Cepat |
| :--- | :--- |
| `'python' is not recognized as an internal or external command` | Saat install Python tadi kotak **`Add python.exe to PATH`** belum dicentang. Jalankan ulang installer Python → pilih **Modify** → centang **Add Python to environment variables**, lalu buka ulang PowerShell. |
| Error `running scripts is disabled on this system` saat menjalankan `setup.ps1` | Jalankan dengan bendera bypass: `powershell -ExecutionPolicy Bypass -File setup\setup.ps1`. |
| Tidak punya Microsoft Word / LibreOffice untuk ekspor PDF | Tidak masalah! `ReDocS` otomatis menyesuaikan keluaran ke **Word (`.docx`)** agar bebas error. Jika butuh konversi PDF otomatis gratis, install LibreOffice (`winget install TheDocumentFoundation.LibreOffice`). |
| Tidak bisa buka alamat HP Android (`http://192.168.x.x:8765`) | Pastikan HP & laptop di **Wi-Fi yang sama** (matikan data seluler sementara) dan izinkan Python pada pop-up **Windows Firewall (Private networks)**. |
