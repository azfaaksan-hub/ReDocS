---
name: redocs
description: >-
  Report Document Skill (ReDocS) — End-to-end self-contained AI Agent Skill for creating,
  auditing, and polishing practical laboratory reports (laporan praktikum / laprak),
  scientific papers (Karya Tulis Ilmiah / KTI), project/field reports, and surgical
  single-chapter collaborative Google Docs edits. Includes 6 bilingual roles (EN/ID),
  first-time user onboarding, smart fallbacks when templates or lab modules are missing,
  zero-fabrication evidence triage, 300-DPI scientific figure generation, automated
  visual PDF QA, prose hygiene cleaning, and Google Docs Mode A/B sync. Always trigger
  whenever the user asks to write, structure, audit, humanize, or sync a lab report,
  practical report, laprak, KTI, or shared Google Docs academic report.
license: MIT
compatibility: Requires Python 3.10+ (python-docx, PyMuPDF, matplotlib, Pillow, numpy). Optional LibreOffice/WordCraft CLI for PDF export, ffmpeg for video frames, and Google OAuth for Mode B live Docs sync.
---

# Report Document Skill (`ReDocS`) — Master Skill Playbook

`ReDocS` is a **self-contained, cross-agent skill** designed to produce publication-grade laboratory practical reports (*laporan praktikum*), scientific papers (*KTI*), and collaborative Google Docs chapters with **zero fabricated data** and **deterministic visual QA**.

---

## 1. Progressive Disclosure Map

Load supporting files only when entering the corresponding phase:
- **First-Time Onboarding & Missing-Material Fallbacks:** [references/onboarding-and-fallbacks.md](./references/onboarding-and-fallbacks.md)
- **Built-In Generic Templates & Custom Template Cloning:** [references/template-catalog.md](./references/template-catalog.md)
- **Prose Hygiene & Natural Writing Standard (`ReDocS ProsePolish`):** [references/prose-hygiene.md](./references/prose-hygiene.md)
- **6 Bilingual Specialist Roles (`agents/`):**
  1. [Role 1 — Intake & Workflow Orchestrator / Manajer Intake & Orkestrasi](./agents/role-1-intake-orchestrator.md)
  2. [Role 2 — Evidence & Multimodal Curator / Kurator Bukti & Multimodal](./agents/role-2-evidence-curator.md)
  3. [Role 3 — Data & Scientific Figure Analyst / Analis Data & Visualisasi Ilmiah](./agents/role-3-data-figure-analyst.md)
  4. [Role 4 — Academic Writer & Document Builder / Penulis Akademis & Pembangun Dokumen](./agents/role-4-academic-writer-builder.md)
  5. [Role 5 — Visual QA & Prose Hygiene Auditor / Auditor Kualitas & Higiene Prosa](./agents/role-5-qa-hygiene-auditor.md)
  6. [Role 6 — Collaborative Google Docs Sync Editor / Spesialis Sinkronisasi Google Docs](./agents/role-6-gdocs-sync-editor.md)
  7. *(Optional / On-Demand)* [Role 7 — Revision & Peer-Review Specialist / Spesialis Revisi & Peer-Review](./agents/role-7-revision-reviewer.md)
- **Standalone Python Modules (`scripts/`) & Companion Engine (`engine/`):**
  - `scripts/redocs_setup.py` — First-time profile (`workflow_mode`, `default_outputs`) & environment probe
  - `scripts/redocs_evidence.py` — ZIP/photo/CSV/video-frame triage & `evidence_ledger.json` provenance tracker
  - `scripts/redocs_docforge.py` — Cross-platform DOCX/PDF/LaTeX builder, Pre-Lab generator, `style-profile.json` loader & isolated batch runner (`1..N`)
  - `scripts/redocs_qa.py` — VisualGuard PDF/DOCX QA, `--metrics` cross-consistency checker & `--rubric` readiness grader
  - `scripts/redocs_citations.py` — Zero-API-key CrossRef/OpenAlex reference verifier with `--offline` graceful fallback
  - `scripts/redocs_hygiene.py` — Layer A invisible-Unicode & container metadata cleaner
  - `scripts/redocs_latex.py` — LaTeX / Overleaf `.tex` + `.bib` export adapter
  - `scripts/redocs_revision.py` — OOXML Word Track Changes (`<w:ins>`/`<w:del>`) & Response-to-Reviewer matrix builder
  - `scripts/redocs_stats.py` — Privacy-first local verified run counter & opt-in anonymous MIT-compliant GitHub Showcase link builder (`0` silent telemetry)
  - `scripts/redocs_gdocs.py` — Google Docs Mode A (zero-auth) & Mode B (OAuth live sync)
  - `../../engine/run_engine.py` — Companion **ReDocS Engine App** (`--app` desktop window, 0-token scanner, Dual CLI/Web AI One-Shot Master Prompt compiler)

---

## 2. Complete 6-Phase Execution Plan

### Phase 0 — One-Time Setup & Profile Check (`ReDocS Intake`)
1. Check whether `~/.config/redocs/profile.json` exists by running:
   ```bash
   python skills/redocs/scripts/redocs_setup.py status
   ```
2. If this is the user's first run (no profile yet), ask the **First-Time Onboarding Questions** from [references/onboarding-and-fallbacks.md](./references/onboarding-and-fallbacks.md) (including whether they want to run `ReDocS` **with the companion ReDocS Engine App** for one-shot compiled prompts or **Skill-Only directly in chat/CLI**) and save their preferences outside Git so future runs stay automatic.

### Phase 0.5 — Pre-Intake Check-In, File Discovery, Output & Batch Gate (Role 1)
Before entering heavy intake or reading large files, run a fast, informative **Pre-Intake Check-In**:
1. **Execution Mode Check (if not locked in profile):** Ask whether the user wants **Skill-Only Mode** (interactive directly in this CLI/chat) or **ReDocS Engine Mode** (local app scans folders/ZIPs with `0` LLM tokens and emits one verified one-shot prompt for this model).
2. **Input File Discovery Check:** Inspect whether the user already provided source files (photos, screenshots, lab modules, CSVs, templates, or archives):
   - **If files exist:** Inventory them immediately and use those exact files (including images/photos) as ground-truth reference.
   - **If no files or incomplete files were attached:** First **briefly inform the user** what helpful source materials look like (e.g., exported WhatsApp lab chat `.zip`, a folder of oscilloscope/LCD photos, lab module PDF, handwritten temporary report / *lapsem*, CSV readings, or lecturer `.docx` template), then ask whether they have a **ZIP archive or folder** ready to point to before proceeding.
3. **Single vs Batch Count Check:** Confirm whether this run targets **1 report** or **multiple reports in one batch** (e.g., 2–3 lab reports at once) so each report gets an isolated folder, evidence manifest, and output pipeline.
4. **Token-Saving Output Format Selector:** Ask explicitly which deliverable format(s) the user actually needs:
   - `Word (.docx)` only
   - `PDF (.pdf)` only
   - `LaTeX (.tex)` only
   - Or a **specific combination** (e.g., `Word + PDF`, `LaTeX + PDF`).
   - **Token-Saving Rule:** Never spend tokens generating or converting formats the user did not request.

### Phase 1 — Intake, Planning & Smart Fallback Gate (Role 1)
Before writing any prose, present a concise **Execution Plan** and resolve missing inputs honestly:
- **Saved Custom Templates or Fallback?** Check `~/.config/redocs/templates/` if the user named a saved custom lecturer template; if no lecturer template is given, automatically offer `ReDocS`'s built-in generic templates (`Academic Standard`, `Compact Engineering`, `KTI`, or `Pre-Lab Worksheet`) and confirm the user's choice.
- **Lecturer / Assignment Specific Notes (`lecturer_notes`)?** Ask briefly whether the lecturer or teaching assistant gave special instructions (e.g., page limit, custom margins, datasheet comparison, appendix rules) and honor them strictly under the Zero-Fabrication Gate.
- **No Lab Module / Manual?** **STOP and ask clarifying questions** before analyzing data:
  1. Experiment title & primary objective?
  2. What independent/dependent variables are shown in the photos/CSV?
  3. Which equations or theoretical benchmarks should anchor the discussion?
  4. Required chapter structure?
- **Videos in Evidence?** Confirm whether to extract sharp still frames and present them strictly as photo documentation (without writing the word "video" in prose).
- **Google Docs Link Shared?** Lock `target_scope` to the user's assigned chapter only (e.g., `BAB 5`) so teammates' chapters remain 100% untouched.

### Phase 2 — Evidence Triage & Zero-Fabrication Gate (Role 2)
Run `scripts/redocs_evidence.py scan <input_dir_or_zip>` and visually inspect every relevant photo:
- **Hard Rule:** Every number, instrument reading, date, and component label must originate directly from observed evidence. If a photo is blurry or a value is missing, report it honestly to the user — never invent values.
- **Privacy Redaction:** Always mask personal Wi-Fi passwords, phone numbers, or sensitive credentials if visible in screenshots or code.

### Phase 3 — Data Processing & Scientific Figures (Role 3)
- Compute errors, regressions, and summary tables via reproducible Python scripts.
- Generate 300-DPI, overlap-free figures (`matplotlib` / `Pillow`) and visually inspect every generated PNG before embedding.

### Phase 4 — Academic Drafting & Document Forging (Role 4)
- Draft natural, direct prose matching the user's language (`EN` / `ID`) and citation preference.
- Enforce **bold-prefix-only captions** (`**Figure 1.** Description` / `**Gambar 1.** Keterangan`) unless the user's template dictates otherwise.
- Build `.docx` and convert to `.pdf` using `scripts/redocs_docforge.py`.

### Phase 5 — VisualGuard QA & ProsePolish Hygiene (Role 5)
1. Run automated QA and render PNG previews:
   ```bash
   python skills/redocs/scripts/redocs_qa.py "<output.pdf>" --docx "<output.docx>" --render-dir "<qa_dir>" --check-bold-prefix-captions --check-orphan-headings
   ```
2. Visually inspect rendered PNG pages; fix any blank page, orphan heading, or awkward table wrap before delivering.
3. Run built-in container & Layer A Unicode hygiene cleaning:
   ```bash
   python skills/redocs/scripts/redocs_hygiene.py clean "<output.docx>" --in-place
   python skills/redocs/scripts/redocs_hygiene.py clean "<output.pdf>" --in-place
   ```
4. Apply the natural-writing checklist in [references/prose-hygiene.md](./references/prose-hygiene.md) and always offer an optional **Layer B** prose humanization pass.

### Phase 6 — Delivery, Optional Google Docs CloudSync & Mandatory 90% / 10% Check (Role 6)
- Deliver clickable links to the final `.docx`, `.pdf`, and reproducible scripts.
- For shared Google Docs: run `scripts/redocs_gdocs.py verify-scope` (must report `0 collateral edits`), then deliver either a standalone **Chapter-Only Paste-Ready `.docx`** (Mode A) or execute `live-push-docx` with conflict guard & automatic backup (Mode B).
- **Mandatory 90% / 10% Final Check Notice:** Always close every completed report delivery with this concise reminder (matching the user's language):
  - **ID:** *"Cek Ulang Wajib (Aturan 90% / 10%): Proses AI & ReDocS hanya dapat membantu memastikan sekitar 90% kerapian struktur, data, dan format. 10% terakhir sepenuhnya ada di tangan Anda — wajib periksa kembali isi tulisan, angka, rumus, dan kesesuaian aturan dosen sebelum dikumpulkan agar tidak ada kekeliruan yang terlewat."*
  - **EN:** *"Mandatory Final Check (90% / 10% Rule): AI & ReDocS can only assist up to ~90% of structure, data, and formatting accuracy. The final 10% is in your hands — always review the prose, numbers, equations, and lecturer requirements yourself before submitting."*
