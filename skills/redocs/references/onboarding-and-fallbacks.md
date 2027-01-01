# First-Time Onboarding, Pre-Intake Check-In & Smart Fallback Guide (`ReDocS Intake`)

## 1. First-Time User Setup Questions (Ask Once, Save to `~/.config/redocs/profile.json`)

When `redocs_setup.py status` reports no saved profile, ask these short onboarding questions (with sensible defaults so the user can reply `"use defaults"`):

1. **Workflow Mode / Mode Eksekusi Utama:**
   - `skill-only` (Run directly inside CLI/chat without launching the companion app)
   - `engine-app` (Use the local **ReDocS Engine App** to scan folders/ZIPs with zero LLM tokens and generate a single one-shot master prompt for your AI model)
2. **Default Document Language / Bahasa Utama:** `Indonesian (id)` / `English (en)` / `Bilingual`
3. **Default Document Type / Jenis Dokumen Utama:** `Lab Practical Report (Laprak)` / `Scientific Paper (KTI)` / `Engineering Project Report`
4. **Default Output Format(s) / Format Keluaran (Hemat Token):**
   - `docx+pdf` (Word + PDF — default for full visual QA)
   - `docx` (Word `.docx` only)
   - `pdf` (PDF `.pdf` only)
   - `latex` / `latex+pdf` (Clean `.tex` + `.bib` academic output via `redocs_latex.py`)
5. **Fallback Template (when no lecturer template is given):**
   - `academic-standard` (A4, Times New Roman 12 pt, 1.5 spacing, BAB I–IV/V)
   - `compact-engineering` (A4, Arial/Verdana 10 pt, concise 6-section layout)
   - `kti-paper` (A4, Times New Roman 12 pt, Abstract + IMRAD + References)
6. **Citation Rule / Aturan Sitasi:**
   - `bibliography-only` (No in-text citations inside body paragraphs; keep Daftar Pustaka / References at end)
   - `inline-ieee` (Standard numbered `[1]` in-text citations)
   - `inline-apa` (Author-year `(Smith, 2024)` in-text citations)
7. **Author Identity (Optional, stored locally outside Git):** Name, Student ID (NIM), Institution / Department.
8. **Opt-In Anonymous Topic Showcase (Default `No / false` — App Development Data & MIT License Compliant):**
   - *"Opt-in Berbagi Topik Anonim (Untuk Data Perkembangan Aplikasi ReDocS, 100% mematuhi Lisensi MIT — hanya bidang/topik & status lulus QA, TANPA nama, NIM, foto, atau isi laporan; dikirim hanya jika Anda klik/setujui) [y/N]"*
   - *"Opt-in Anonymous Topic Sharing (For ReDocS application development metrics in full compliance with the MIT License — shares only subject topic & QA pass status, ZERO names, IDs, photos, or report content; submitted only via your explicit click/consent) [y/N]"*

---

## 2. Phase 0.5 — Pre-Intake Discovery Check-In (Run After Setup, Before Intake)

Before drafting or deep analysis, run this lightweight check-in so both user and agent share exact expectations and avoid wasted tokens:

1. **Check Existing Inputs First:** Inspect the current prompt and workspace path for any attached files (photos/images, CSVs, PDFs, `.docx` templates, `.zip` archives).
   - **If files already exist:** Acknowledge them immediately and lock them as the primary reference (including visually reading image/photo evidence).
   - **If files are missing or partial:** Provide a brief, helpful explanation first, then ask:
     > *"Before we start, do you have a `.zip` archive or folder containing your practical materials — such as an exported WhatsApp group chat, oscilloscope/LCD photos, lab module PDF, handwritten temporary report (`lapsem`), raw CSV data, or lecturer template? Sharing the folder/ZIP path lets me build everything strictly from real evidence."*
2. **Confirm Batch Count (Single vs Multi-Report):**
   - Ask if the user is generating **1 report** or **multiple reports at once** (e.g., 2–3 lab reports in a single run).
   - For multi-report batches (`N > 1`), isolate each report under its own job ID (`job-01`, `job-02`, `job-03`) with separate evidence manifests, templates, and output folders so measurements never bleed across experiments.
3. **Confirm Output Format(s) (Token-Saving Gate):**
   - Ask whether they want **Word (`.docx`)**, **PDF (`.pdf`)**, **LaTeX (`.tex`)**, or a **combination** (e.g., Word + PDF).
   - Skip unnecessary converters/builders for unrequested formats to keep token usage and runtime minimal.
4. **Check for Lecturer / Assignment Specific Rules (`lecturer_notes`) & Saved Custom Templates:**
   - Ask if there are any special lecturer/TA notes for this assignment (e.g., maximum page count, custom margin rules, mandatory datasheet comparison) and check whether they want to reuse a saved custom `.docx` template from `~/.config/redocs/templates/`.

---

## 3. Smart Fallback Matrix (When Materials Are Incomplete)

| Scenario | What `ReDocS` Must Do | What `ReDocS` Must NEVER Do |
| :--- | :--- | :--- |
| **No files attached yet** | Inform the user what materials help (WhatsApp ZIP, photo folder, module, lapsem, CSV, template) and ask for a folder/ZIP path before proceeding. | Never start writing a generic placeholder report without checking whether the user has real files. |
| **No lecturer `.docx` template provided** | Automatically offer the 3 built-in generic templates (`academic-standard`, `compact-engineering`, `kti-paper`), confirm choice, and proceed cleanly. | Never stall indefinitely or invent chaotic mixed styling. |
| **No lab module / manual provided** | **STOP before drafting** and ask 4 crisp clarifying questions: (1) Experiment title & objective, (2) Meaning/units of variables in photos/CSV, (3) Governing formula/theory to compare against, (4) Required chapter outline. | Never hallucinate experimental procedures, apparatus specs, or theoretical equations. |
| **Blurry photo or missing measurement cell** | Mark `[NEEDS_VERIFICATION]` or ask the user to confirm the exact reading before finalizing. | Never guess oscilloscope voltages, frequencies, or table numbers. |
| **Evidence contains `.mp4` videos** | Ask whether to extract crisp representative frames via `ffmpeg` and present them as still photo evidence (without mentioning "video" in prose). | Never silently skip videos or describe video playback when photo framing was requested. |
| **Multiple reports requested at once (Batch `N > 1`)** | Create isolated job queues (`job-01..job-N`) with separate evidence scans, templates, and verification gates. | Never mix photos, readings, or conclusions between two different experiments. |
| **Shared Google Docs link (group report)** | Ask which exact chapter (`BAB X`) belongs to the user, lock `target_scope`, and verify `0 collateral edits` outside that chapter. | Never overwrite teammates' chapters or push blindly when remote `modifiedTime` is newer than local snapshot. |
