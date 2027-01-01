# Beginner Setup Guide: Installing Python & AI CLI Agents for `ReDocS`

> **[🇮🇩 Baca panduan ini dalam Bahasa Indonesia](./TUTORIAL_SETUP.id.md)**

> [!TIP]
> **Using Web AI (ChatGPT / Claude.ai / Gemini Web) on Windows?**
> You do **not** need to install Python or any CLI tool! Just download **`ReDocS-Engine-Setup-Windows-x64.exe`** from **[GitHub Releases](https://github.com/azfaaksan-hub/ReDocS/releases)**, install it like a normal app, and follow **Radnabot**.
>
> Follow this guide if you want to run **ReDocS from source** (`launch_engine.bat` / `launch_engine_android.bat`) or use a **local AI CLI Agent** (`agy`, Claude Code, Codex CLI, Gemini CLI, Cursor).

---

## Part 1 — Install Python 3.10+ in 2 Minutes

![How to Install Python in 3 Simple Steps](./images/tutorial-install-python.png)

### Windows (Pick Either Option)

#### Option A — Official Graphical Installer (Easiest)
1. Go to **[python.org/downloads](https://www.python.org/downloads/)** and click **Download Python 3.x** (supports **Python 3.10 through latest**: `3.10`, `3.11`, `3.12`, `3.13`, `3.14+`).
2. Run the downloaded installer.
3. **IMPORTANT:** On the first screen, **tick the checkbox `Add python.exe to PATH`** at the bottom!
4. Click **Install Now** and wait for *Setup was successful*.
5. **Verify:** Open PowerShell (press `Windows` → type `PowerShell`) and run:
   ```powershell
   python --version
   ```
   Seeing `Python 3.12.x` means Python is ready.

#### Option B — 1-Line PowerShell Command (`winget`)
```powershell
winget install -e --id Python.Python.3.13
```
*(Any Python `3.10` through latest is fully supported. Restart PowerShell afterward and verify with `python --version` or `py -3 --version`.)*

### macOS
```bash
brew install python
python3 --version
```
*(Or download the official `.pkg` installer from [python.org/downloads/macos](https://www.python.org/downloads/macos/).)*

### Linux (Ubuntu / Debian)
```bash
sudo apt update && sudo apt install -y python3 python3-pip python3-venv
python3 --version
```

### Run the One-Time `ReDocS` Bootstrap
Inside the cloned/extracted `ReDocS` folder:

- **Windows (PowerShell):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File setup\setup.ps1
  ```
- **macOS / Linux:**
  ```bash
  bash setup/setup.sh
  ```
Then simply double-click **`launch_engine.bat`** (desktop) or **`launch_engine_android.bat`** (desktop + Android Wi-Fi PWA)!

---

## Part 2 — Optional: Install an AI CLI Agent (Full Local Automation)

![Optional: Install an AI CLI Agent in 3 Steps](./images/tutorial-install-cli.png)

If you want your AI agent to scan local folders, run plotting scripts, generate `.docx`/`.pdf`/`.tex`, and run VisualGuard QA automatically:

### Step 1 — Install Node.js LTS (Provides `npm` & `npx`)
1. Download **Node.js (LTS)** from **[nodejs.org](https://nodejs.org/)** and complete the installer (or on Windows: `winget install -e --id OpenJS.NodeJS.LTS`).
2. Reopen your terminal and verify:
   ```bash
   node --version
   ```

### Step 2 — Install Your Preferred AI CLI

| AI CLI / Editor | Quick Install Command |
| :--- | :--- |
| **Google Antigravity (`agy`)** | Install Google Antigravity IDE/CLI with your Google account |
| **Claude Code** | `npm install -g @anthropic-ai/claude-code` |
| **OpenAI Codex CLI** | `npm install -g @openai/codex` |
| **Gemini CLI** | `npm install -g @google/gemini-cli` |
| **Cursor / Windsurf** | Download directly from `cursor.com` or `windsurf.com` |

### Step 3 — Add the `ReDocS` Skill in 1 Line
```bash
npx skills add azfaaksan-hub/ReDocS --skill redocs
```
*(For Cursor, append `--agent cursor`.)*

---

## Quick Troubleshooting

| Issue | Fix |
| :--- | :--- |
| `'python' is not recognized` | **`Add python.exe to PATH`** was unchecked during install. Re-run the Python installer → **Modify** → check **Add Python to environment variables**, then reopen PowerShell. |
| `running scripts is disabled on this system` on `setup.ps1` | Run with bypass flag: `powershell -ExecutionPolicy Bypass -File setup\setup.ps1`. |
| No Microsoft Word / LibreOffice installed for PDF export | No problem — `ReDocS` automatically falls back to **Word (`.docx`)** mode without errors. Install free LibreOffice anytime (`winget install TheDocumentFoundation.LibreOffice`). |
| Cannot open Android LAN URL (`http://192.168.x.x:8765`) | Ensure your phone and PC share the **same Wi-Fi** (turn off mobile data briefly) and allow Python on **Private networks** in Windows Firewall. |
