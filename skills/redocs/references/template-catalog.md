# Built-In Generic Templates & Custom Template Strategy (`ReDocS DocForge`)

`ReDocS` ships with **four non-private generic `.docx` starter templates** (`assets/templates/`) plus **shareable single-file JSON style profiles** (`assets/style-profiles/*.json`) so any user can start immediately even without a lecturer's `.docx` file:

## 1. `academic-standard` (Default for University Lab Reports)
- **Page Setup:** A4 (`21.0 × 29.7 cm`), Margins `Left 4 cm / Top 3 cm / Right 3 cm / Bottom 3 cm`.
- **Typography:** 100% `Times New Roman` (`12 pt` body, `1.5` line spacing, justified, first-line indent `1.0 cm`; `14 pt` bold centered chapter headings; `12 pt` bold subheadings).
- **Structure:** Cover Page → BAB I Pendahuluan (*Introduction*) → BAB II Dasar Teori (*Theory*) → BAB III Metodologi (*Methodology*) → BAB IV Hasil dan Pembahasan (*Results & Discussion*) → BAB V Penutup (*Conclusion*) → Daftar Pustaka (*References*) → Lampiran (*Appendix*).
- **Captions:** Bold prefix only (`**Gambar 4.1.** ...` / `**Tabel 4.1.** ...`).

## 2. `compact-engineering` (Concise Technical / Instrumentation Reports)
- **Page Setup:** A4, compact margins (`2.0 cm`), 100% `Arial` or `Verdana` (`10 pt` body, `1.15` line spacing).
- **Structure:** Header banner (Course, Topic, Author/ID) → Objectives → Procedure → Observed Data & Figures → Analysis → Conclusion → References.

## 3. `kti-paper` (Scientific Paper / Karya Tulis Ilmiah)
- **Page Setup:** A4, Margins `3 cm` all around, `Times New Roman 12 pt` (`1.5` spacing).
- **Structure:** Title & Author Block → Abstract (*Abstrak* + Keywords) → 1. Introduction → 2. Literature Review / Theoretical Basis → 3. Research Methods → 4. Results & Discussion → 5. Conclusion → References.

## 4. `prelab-worksheet` (Pre-Lab / Temporary Report / *Laporan Sementara*)
- **Page Setup:** A4, Margins `Top/Bottom/Right 2.5 cm / Left 3.0 cm`, `Times New Roman 11.5 pt`.
- **Structure:** Header metadata → 1. Objectives → 2. Concise Theory → 3. Apparatus & Procedure → 4. Blank Observation Table ready for live laboratory recording.

## 5. Custom Lecturer Template & `style-profile.json` Mode
When the user supplies an existing `.docx`/`.pdf` template or a single-file `style-profile.json`:
1. Inspect its exact margins, fonts, styles, and header/footer structure first.
2. Clone its visual hierarchy faithfully (or pass `--style-profile <path>` to `redocs_docforge.py`).
