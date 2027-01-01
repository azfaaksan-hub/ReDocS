<div align="center">

# `ReDocS` Installation Hub (Choose by Use Case)

**Pick your device and workflow below — from zero-code Windows `.exe`, Android phones (+ Mobile AI Apps / Web AI), to full Python & AI CLI automation.**

[![🇬🇧 English](https://img.shields.io/badge/Guide-English-2563EB?style=for-the-badge)](./INSTALL_GUIDE.md)
[![🇮🇩 Bahasa Indonesia](https://img.shields.io/badge/Panduan-Bahasa%20Indonesia-DC2626?style=for-the-badge)](./INSTALL_GUIDE.id.md)
[![🏠 Back to README](https://img.shields.io/badge/Home-README-0F172A?style=for-the-badge)](../README.md)

---

### Quick Navigation by Use Case

[![Case 1: Windows .exe](https://img.shields.io/badge/Case%201-Windows%20.exe%20(Zero--Code)-0284C7?style=for-the-badge)](#use-case-1--windows-zero-code-exe-installer--web-ai)
[![Case 2: Android Phone](https://img.shields.io/badge/Case%202-Android%20Phone%20%2B%20AI%20Apps-10B981?style=for-the-badge)](#use-case-2--android-phone-wi-fi-pwa-termux--mobile-ai-apps)
[![Case 3: Python & AI CLI](https://img.shields.io/badge/Case%203-Desktop%20Python%20%26%20AI%20CLI-7C3AED?style=for-the-badge)](#use-case-3--desktop-developer-python-310314--ai-cli)
[![Case 4: Zero-Install Web AI](https://img.shields.io/badge/Case%204-Pure%20Web%20AI%20(0%20Install)-F59E0B?style=for-the-badge)](#use-case-4--pure-web-ai-zero-install-phone--tablet--mac)

</div>

![Choose Your ReDocS Install Path](./images/tutorial-install-hub.png)

---

## Use-Case Comparison Matrix

| Use Case | Device | Needs Python / Coding? | Needs *Unknown Apps* / *Developer Mode*? | AI Used |
| :--- | :--- | :---: | :---: | :--- |
| **[Case 1 · Windows `.exe`](#use-case-1--windows-zero-code-exe-installer--web-ai)** | Windows PC/Laptop | **No** | No *(just click SmartScreen: Run anyway)* | Web AI (ChatGPT, Claude, Gemini) |
| **[Case 2A · Android PWA (Wi-Fi)](#option-2a--wi-fi-pwa-paired-with-laptop-easiest--no-special-permissions)** | Android + Laptop on 1 Wi-Fi | **No** | **Neither required** | **Mobile AI Apps** or Chrome Web AI |
| **[Case 2B · Standalone Android (Termux)](#option-2b--100-standalone-android-no-pc-via-termux--f-droid)** | Android Phone Only | Yes *(auto inside Termux)* | **Yes: *Install Unknown Apps*** *(F-Droid/Termux)*. **Developer Mode: NOT REQUIRED** | **Mobile AI Apps** or Chrome Web AI |
| **[Case 3 · Python & AI CLI](#use-case-3--desktop-developer-python-310314--ai-cli)** | Windows / macOS / Linux | Python `3.10–3.14+` | No | `agy`, Claude Code, Codex, Cursor, Gemini CLI |
| **[Case 4 · Zero-Install Web AI](#use-case-4--pure-web-ai-zero-install-phone--tablet--mac)** | Phone / Tablet / Mac / PC | **No** | **No** | Mobile AI App / Web AI (Projects / Gems / GPT) |

---

## Use Case 1 — Windows Zero-Code (`.exe` Installer + Web AI)

Best for students who want to launch **ReDocS Studio** on Windows with zero Python or terminal setup.

### Downloads
[![Download ReDocS Windows Installer](https://img.shields.io/badge/Download-ReDocS--Engine--Setup--Windows--x64.exe-0EA5E9?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/azfaaksan-hub/ReDocS/releases/latest)
[![Download Portable ZIP](https://img.shields.io/badge/Download-Portable%20Build%20(.zip)-334155?style=for-the-badge)](https://github.com/azfaaksan-hub/ReDocS/releases/latest)

### Steps
1. Download **`ReDocS-Engine-Setup-Windows-x64.exe`** from **[GitHub Releases](https://github.com/azfaaksan-hub/ReDocS/releases/latest)**.
2. Run the installer:
   - **If Windows SmartScreen shows *"Windows protected your PC"*:** This is expected for community MIT releases without a paid commercial certificate. Click **`More info`** → **`Run anyway`** *(checksums are published in `SHA256SUMS.txt`)*.
3. Complete the per-user installer (no Admin/UAC required).
4. Launch **`ReDocS Engine`** → pick **`Web AI Chat`** on **00 · Briefing Hub** → follow **Radnabot**!

---

## Use Case 2 — Android Phone (Wi-Fi PWA, Termux, & Mobile AI Apps)

![Android Setup & Mobile AI Apps Guide for ReDocS](./images/tutorial-android-setup.png)

> [!TIP]
> **Can Android users use both Web AI in Chrome AND installed Mobile AI Apps (ChatGPT / Claude / Gemini)?**
> **YES — 100%!** After `ReDocS` generates **`redocs_web_bundle.zip`** (saved to your phone's `Downloads` folder) and copies the **Master Prompt**, you can send them directly to:
> - **Official installed AI apps on your phone** (*ChatGPT App*, *Claude App*, or *Google Gemini App*), **or**
> - **Web AI inside Android Chrome** (`chatgpt.com`, `claude.ai`, `gemini.google.com`).

### Companion Android App Downloads (Official Badges)

**1. Browser & Local Engine Apps:**
[![Google Chrome Android](https://img.shields.io/badge/Google%20Play-Google%20Chrome%20(For%20PWA)-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white)](https://play.google.com/store/apps/details?id=com.android.chrome)
[![F-Droid Official](https://img.shields.io/badge/Download%20APK-F--Droid%20(Required%20for%20Termux)-1976D2?style=for-the-badge&logo=f-droid&logoColor=white)](https://f-droid.org/)
[![Termux on F-Droid](https://img.shields.io/badge/F--Droid-Termux%20(Offline%20Phone%20Server)-000000?style=for-the-badge&logo=gnubash&logoColor=white)](https://f-droid.org/packages/com.termux/)

**2. Mobile AI Apps (Pick Your Favorite):**
[![ChatGPT Android](https://img.shields.io/badge/Google%20Play-ChatGPT%20App-10A37F?style=for-the-badge&logo=openai&logoColor=white)](https://play.google.com/store/apps/details?id=com.openai.chatgpt)
[![Claude Android](https://img.shields.io/badge/Google%20Play-Claude%20App-D97757?style=for-the-badge&logo=anthropic&logoColor=white)](https://play.google.com/store/apps/details?id=com.anthropic.claude)
[![Gemini Android](https://img.shields.io/badge/Google%20Play-Google%20Gemini%20App-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)](https://play.google.com/store/apps/details?id=com.google.android.apps.bard)

**3. Mobile `.docx` Viewers (For Your Final 10% Review):**
[![Microsoft Word Android](https://img.shields.io/badge/Google%20Play-Microsoft%20Word-2B579A?style=for-the-badge&logo=microsoftword&logoColor=white)](https://play.google.com/store/apps/details?id=com.microsoft.office.word)
[![Google Docs Android](https://img.shields.io/badge/Google%20Play-Google%20Docs-4285F4?style=for-the-badge&logo=googledocs&logoColor=white)](https://play.google.com/store/apps/details?id=com.google.android.apps.docs.editors.docs)

---

### Android Permissions Explained: Do You Need *Unknown Apps* or *Developer Mode*?

| Android Setting | Option 2A (Wi-Fi PWA) | Option 2B (Standalone Termux) | Explanation |
| :--- | :---: | :---: | :--- |
| ***Install Unknown Apps* permission** | **NOT NEEDED** | **YES (One-time)** | Modern **Termux** must be installed from **F-Droid** (the Google Play version is deprecated). When installing F-Droid/Termux APKs, toggle *Settings → Apps → Chrome/Files → Allow from this source*. |
| ***Developer Mode* (Tap Build Number 7x) & USB Debugging** | **NOT NEEDED** | **NOT REQUIRED** | You do **not** need Developer Options or USB Debugging to run ReDocS on Android. *(Advanced note: only needed if Android 12–14 aggressively kills background Termux processes via Phantom Process Killer.)* |
| **Storage permission (`termux-setup-storage`)** | **NOT NEEDED** | **YES (1 command)** | Grants Termux access to your phone's `Downloads` folder and lab photos. |

---

### Option 2A — Wi-Fi PWA Paired with Laptop (Easiest & No Special Permissions)
1. Connect your **PC/Laptop** and **Android phone** to the **same Wi-Fi network**.
2. On your PC, launch **`ReDocS Engine (Android Wi-Fi Mode)`** (or double-click **`launch_engine_android.bat`**) and allow Python on **Private networks** if Windows Firewall prompts.
3. Read the Wi-Fi URL on the **`Android Phone PWA`** card or inside **Radnabot** (e.g., `http://192.168.1.2:8765`).
4. Open that URL in **Android Chrome** → tap **`⋮`** → **`Add to Home Screen` / `Install App`**.
5. Pick **`Web AI Chat`**, attach lab photos/CSVs from your phone's Gallery, tap **`RELOAD`**, download **`redocs_web_bundle.zip`** + copy the **Master Prompt**, then attach the ZIP and paste the prompt into the **ChatGPT / Claude / Gemini** mobile app!

### Option 2B — 100% Standalone Android (No PC, via Termux + F-Droid)
1. Install **F-Droid** from the badge above *(enable **Allow from this source** when Android prompts)*.
2. Open **F-Droid** and install **Termux** *(do not use the outdated Play Store build)*.
3. Run inside **Termux**:
   ```bash
   termux-setup-storage
   pkg update && pkg upgrade -y
   pkg install -y python git
   git clone https://github.com/azfaaksan-hub/ReDocS.git
   cd ReDocS
   pip install -r setup/requirements.txt
   python engine/run_engine.py --no-browser
   ```
4. Open **`http://127.0.0.1:8765`** in **Android Chrome** → **`⋮` → Add to Home Screen**.
5. Compile in **`Web AI Chat`** mode, download `redocs_web_bundle.zip`, and send it with the Master Prompt to your **ChatGPT / Claude / Gemini** Android app!

---

## Use Case 3 — Desktop Developer (Python `3.10–3.14+` & AI CLI)

Best for end-to-end local automation where your AI agent reads folders, runs plotting scripts, builds `.docx`/`.pdf`/`.tex`, and executes VisualGuard QA directly.

### Official Downloads
[![Download Python 3.10-3.14+](https://img.shields.io/badge/Download-Python%203.10%E2%80%933.14%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Download Node.js LTS](https://img.shields.io/badge/Download-Node.js%20LTS%20(For%20AI%20CLI)-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Download LibreOffice](https://img.shields.io/badge/Optional-LibreOffice%20(PDF%20Export)-18A303?style=for-the-badge&logo=libreoffice&logoColor=white)](https://www.libreoffice.org/download/download-libreoffice/)
[![Illustrated Python & CLI Guide](https://img.shields.io/badge/Open-Detailed%20Python%20%26%20CLI%20Guide-10B981?style=for-the-badge)](./TUTORIAL_SETUP.md)

### Quick Summary
1. Install **Python `3.10` through latest (`3.14+`)** — **tick `Add python.exe to PATH`** on Windows.
2. Run the one-time bootstrap:
   - **Windows:** `powershell -ExecutionPolicy Bypass -File setup\setup.ps1`
   - **macOS / Linux:** `bash setup/setup.sh` *(automatically handles PEP 668 `.venv` on Python 3.11–3.14+)*
3. *(Optional AI CLI)* Install the skill in 1 line:
   ```bash
   npx skills add azfaaksan-hub/ReDocS --skill redocs
   ```
4. For step-by-step illustrated instructions and beginner troubleshooting, see **[TUTORIAL_SETUP.md](./TUTORIAL_SETUP.md)**.

---

## Use Case 4 — Pure Web AI Zero-Install (Phone / Tablet / Mac)

Best when using an iPad, locked-down lab computer, Chromebook, or any phone without installing local software.

[![Download Repo ZIP](https://img.shields.io/badge/Download-ReDocS%20ZIP%20(GitHub)-2563EB?style=for-the-badge&logo=github&logoColor=white)](https://github.com/azfaaksan-hub/ReDocS/archive/refs/heads/main.zip)

1. Download and extract the repository ZIP above.
2. Open **Claude Projects**, **Gemini Gems**, **ChatGPT**, or your **Mobile AI App**.
3. Attach these 3 files:
   - `skills/redocs/SKILL.md`
   - `skills/redocs/references/prose-hygiene.md`
   - One starter template from `skills/redocs/assets/templates/` (e.g., `academic-standard.docx`).
4. Attach your lab photos / CSV data and instruct the AI to generate your report following `SKILL.md`!

> [!IMPORTANT]
> **Remember the 90% / 10% Rule:** Regardless of your installation path, always review the final 10% (numbers, equations, prose, and lecturer rules) yourself before submitting.
