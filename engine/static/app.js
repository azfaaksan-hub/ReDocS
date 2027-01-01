(() => {
  const COPY = {
    id: {
      railKicker: "BABAK MISI",
      topHubBtn: "00 Hub",
      hubEyebrow: "CHAPTER 00 · MISSION BRIEFING HUB · ZERO-TOKEN ENGINE",
      heroTitle: "Susun laporan praktikum & riset rapi dalam 5 misi terarah.",
      heroSubtitle:
        "Pindai foto alat ukur, CSV, modul, dan template dosen secara lokal tanpa memakan token AI, lalu rakit 1 Master Prompt anti-fabrikasi siap pakai.",
      hubRouteHeading: "Pilih Jalur Kerja Anda (Bisa Diubah Kapan Saja):",
      hubRoutes: {
        web: {
          tag: "TANPA CODING",
          title: "Web AI Chat",
          desc: "ChatGPT, Claude.ai, Gemini Web — otomatis paketkan ZIP bukti bersih.",
        },
        android: {
          tag: "MOBILE WI-FI",
          title: "HP Android PWA",
          desc: "Buka studio di Chrome HP satu Wi-Fi & pantau dengan satu jempol.",
        },
        cli: {
          tag: "OTOMATIS PENUH",
          title: "CLI Local Agent",
          desc: "agy, Claude Code, Codex, Cursor — bangun DOCX/PDF langsung di laptop.",
        },
      },
      hubStartBtn: "Mulai Susun Laporan →",
      hubGuidedBtn: "Mulai dengan Panduan Radnabot",
      hubMapKicker: "PETA 5 MISI REDOCS · KLIK TAHAP MANA SAJA",
      hubMapHint: "Alur lurus dari persiapan hingga audit halaman akhir",
      milestones: {
        1: { title: "Target & Format", sub: "Pilih AI & Word/PDF/LaTeX" },
        2: { title: "Bukti 0-Token", sub: "Pindai folder/ZIP & template" },
        3: { title: "Aturan Dosen", sub: "Catatan khusus & Scope-Lock" },
        4: { title: "RELOAD Prompt", sub: "Salin 1 Master Prompt (+ZIP)" },
        5: { title: "VisualGuard QA", sub: "Audit halaman & cek 90/10" },
      },
      railLabels: {
        0: "Briefing Hub",
        1: "Target & Format",
        2: "Bukti 0-Token",
        3: "Aturan Dosen",
        4: "RELOAD Prompt",
        5: "VisualGuard QA",
      },
      mnavLabels: {
        0: "Hub",
        1: "Target",
        2: "Bukti",
        3: "Aturan",
        4: "Reload",
        5: "QA",
      },
      railTourBtn: "Tur Klik-demi-Klik →",
      missionBarKicker: "LANGKAH WAJIB DI TAHAP INI",
      missionDoneWord: "Selesai",
      missionReadyBadge: "✓ Tahap Siap — Silakan Klik Lanjut!",
      tplDrawerTag: "OPSI LANJUTAN",
      tplDrawerTitle: "Simpan Template Dosen Sendiri (.docx)",
      tplSavedCount: (n) => `${n} tersimpan`,
      clarifyDrawerTag: "DETAIL OPSIONAL",
      clarifyDrawerTitle: "Rumus, Variabel & Google Docs Scope-Lock (Buka bila modul kosong)",
      cliTopWarn:
        "Jangan tutup AI / CLI yang sedang aktif. ReDocS hanya memindai berkas dan menyusun Master Prompt siap tempel.",
      webTopWarn:
        "Jangan tutup tab AI Web Anda. Unduh redocs_web_bundle.zip, unggah ke Web AI, lalu tempelkan Master Prompt.",
      cliConfirm: "Saya paham — sesi AI/CLI saya masih terbuka dan siap menerima Master Prompt.",
      webConfirm: "Saya paham — tab AI Web terbuka & siap unggah redocs_web_bundle.zip.",
      cliHelper: "Mode CLI memakai path sumber & folder tujuan output lokal langsung via job_manifest.json.",
      webHelper: "Mode Web AI otomatis memaketkan redocs_web_bundle.zip ringan dan menghapus seluruh path lokal.",
      guideBtn: "Panduan",
      assistantFab: "Radnabot",
      assistantSub: "Pemandu Aktif",
      assistantKicker: "RADNABOT · ASISTEN PANDUAN",
      assistantSubhead: "Klik item di bawah untuk menyorot tombolnya di layar:",
      btnTourCurrent: "Panduan Tahap Ini",
      btnTourFull: "Tur Lengkap (1–5)",
      btnReplayShort: "Ulangi Sambutan",
      btnReplayFooter: "Ulangi Sambutan Awal",
      androidBoxTitle: "Buka di HP Android (Satu Wi-Fi):",
      androidBoxHint: "Jalankan launch_engine_android.bat (atau --lan), buka URL di Chrome Android → Add to Home Screen.",
      customTplHeading: "Simpan Template Sendiri (.docx)",
      customTplDesc:
        "Simpan template .docx dosen/kampus sekali saja dengan nama singkat (mis. Lab Elektronika). Lain kali cukup pilih dari daftar Template tanpa perlu unggah berulang kali.",
      customTplPlaceholder: "Nama singkat (mis. Lab Elektronika)",
      customTplPick: "Pilih File .docx",
      customTplSave: "Simpan Template",
      optGroupCustom: "Template Tersimpan Saya",
      optGroupBuiltin: "Template Bawaan ReDocS",
      lecturerNotesLabel: "Catatan / Aturan Khusus Dosen / Penerima Laprak (Opsional)",
      lecturerNotesPlaceholder:
        "mis. Maksimal 6 halaman, margin 4-3-3-3, gambar rangkaian taruh di Lampiran, bahas perbandingan datasheet",
      ninetyTenHtml:
        "<strong>Cek Ulang Wajib (Aturan 90% / 10%):</strong> Proses AI &amp; ReDocS hanya dapat membantu memastikan sekitar 90% kerapian struktur, data, dan format. 10% terakhir sepenuhnya ada di tangan Anda — wajib periksa kembali isi tulisan, angka, rumus, dan kesesuaian aturan dosen sebelum dikumpulkan agar tidak ada kekeliruan yang terlewat.",
      chamberPrefix: "TAHAP",
      explainerHeading: "Ini tahap apa sih?",
      explainerClickPrefix: "Yang perlu diklik:",
      navButtons: {
        backHub: "← Briefing Hub",
        s1Next: "Lanjut ke Bukti & Folder →",
        s2Prev: "← Kembali ke Step 1",
        s2Next: "Lanjut ke Aturan Dosen →",
        s3Prev: "← Kembali ke Step 2",
        s3Next: "Lanjut ke RELOAD Prompt →",
        s4Prev: "← Ubah Aturan / Bukti",
        s4Next: "Lanjut ke VisualGuard QA →",
        s5Prev: "← Kembali ke Master Prompt",
        s5Reset: "↺ Kembali ke Briefing Hub",
      },
      stageMeta: {
        0: {
          name: "Briefing Hub",
          heading: "00 · Mission Briefing Hub",
          sub: "Pilih jalur kerja (Web AI, HP Android, atau CLI Agent), lalu mulai misi penyusunan laporan.",
          short: "Pilih jalur & mulai misi",
          desc: "Layar pembuka ReDocS Studio untuk memilih jalur kerja paling nyaman dan melihat peta 5 misi sebelum mulai menyusun laporan.",
          nextHint: "Pilih salah satu kartu jalur kerja → klik Mulai Susun Laporan.",
          checklist: [
            { label: "Pilih Kartu Jalur Kerja (Web AI / Android / CLI)", selector: ".hub-routes-grid" },
            { label: "Klik Mulai Susun Laporan →", selector: "#btnHubStartMission" },
            { label: "Atau Mulai dengan Panduan Radnabot", selector: "#btnHubGuidedTour" },
          ],
        },
        1: {
          name: "Target & Format",
          heading: "Target AI & Format Keluaran",
          sub: "Tentukan di mana AI akan berjalan, bahasa naskah, jumlah laporan, dan format file yang dibutuhkan.",
          short: "Atur AI tujuan & format file",
          desc: "Di tahap awal ini kamu memberi tahu ReDocS apakah laporan akan dikerjakan lewat CLI/Agent lokal atau Web AI (ChatGPT/Gemini/Claude), serta memilih format hasil (Word/PDF/LaTeX) agar hemat token.",
          nextHint: "Pilih Target Host AI → centang format yang diinginkan → klik Lanjut ke Bukti & Folder.",
          checklist: [
            { label: "Pilih Target Host AI (CLI atau Web AI)", selector: "#tourTargetHost" },
            { label: "Pilih Format Keluaran (Word / PDF / LaTeX)", selector: "#tourOutputFormats" },
            { label: "Klik Lanjut ke Step 2", selector: "#btnStep1Next" },
          ],
        },
        2: {
          name: "Bukti & Folder",
          heading: "Sumber Bukti Praktikum & Folder Output",
          sub: "Masukkan folder/ZIP berisi foto alat ukur, CSV, chat WhatsApp, modul, atau template dosen lalu pindai tanpa menghabiskan token.",
          short: "Masukkan foto, CSV, atau ZIP",
          desc: "Di sini ReDocS membaca isi folder/ZIP praktikum secara lokal (0 token AI), membuang file duplikat, dan mendeteksi apakah modul atau template dosen sudah ada.",
          nextHint: "Klik Pilih Folder / ZIP (atau tarik file ke kotak unggah, atau klik Isi Contoh RC) → lalu klik Pindai Semua Slot.",
          checklist: [
            { label: "Pilih Folder / ZIP atau tarik file ke kotak unggah", selector: "#jobsContainer" },
            { label: "Klik Pindai Semua Slot (0 Token)", selector: "#btnScanAll" },
            { label: "Opsional: Simpan Template Dosen (.docx)", selector: "#customTplDrawer" },
          ],
        },
        3: {
          name: "Aturan Dosen",
          heading: "Catatan Khusus Dosen & Klarifikasi Cerdas",
          sub: "Tulis aturan khusus dosen bila ada, atau buka detail rumus/Scope-Lock Google Docs hanya bila diperlukan.",
          short: "Catatan dosen & Scope Google Docs",
          desc: "Tahap opsional untuk mencatat aturan spesifik dosen (margin, batas halaman, fokus bahasan) atau mencegah AI menebak rumus bila modul praktikum belum ada.",
          nextHint: "Isi Catatan Dosen jika perlu (atau biarkan kosong bila modul lengkap) → klik Lanjut ke RELOAD Prompt.",
          checklist: [
            { label: "Isi Catatan Khusus Dosen atau detail modul (opsional)", selector: "#clarificationsContainer" },
            { label: "Lanjut ke RELOAD Master Prompt (Step 4)", selector: "#btnStep3Next" },
          ],
        },
        4: {
          name: "RELOAD Prompt",
          heading: "RELOAD — One-Shot Master Prompt",
          sub: "Kompilasi seluruh bukti, preferensi format, dan aturan anti-fabrikasi menjadi 1 Master Prompt siap tempel ke AI Anda.",
          short: "Kompilasi & salin Master Prompt",
          desc: "Ini tahap inti tempat ReDocS merakit seluruh data menjadi 1 Master Prompt siap pakai (dan paket ZIP bila memilih mode Web AI). Kamu tinggal salin dan tempelkan ke AI untuk menghasilkan laporan.",
          nextHint: "Klik RELOAD Kompilasi → centang kotak konfirmasi → klik Salin Master Prompt.",
          checklist: [
            { label: "Klik tombol RELOAD Kompilasi", selector: "#btnReloadCompile" },
            { label: "Centang konfirmasi sesi AI terbuka", selector: "#preCopyGate" },
            { label: "Klik Salin Master Prompt", selector: "#btnCopyPrompt" },
          ],
        },
        5: {
          name: "VisualGuard QA",
          heading: "VisualGuard QA & Pembersih Higiene",
          sub: "Setelah AI selesai menyusun laporan, audit hasil Word/PDF secara deterministik dan lihat pratinjau tiap halaman.",
          short: "Audit hasil Word/PDF",
          desc: "Tahap pemeriksaan akhir setelah AI selesai menulis laporan. VisualGuard mengecek kerapian caption, larangan sitasi paragraf, metadata dokumen, dan menampilkan pratinjau halaman.",
          nextHint: "Pastikan path file DOCX/PDF hasil terisi → klik Jalankan Audit VisualGuard.",
          checklist: [
            { label: "Pastikan path file DOCX/PDF terisi", selector: "#qaDocxPath" },
            { label: "Klik Jalankan Audit VisualGuard", selector: "#btnRunQa" },
          ],
        },
      },
      tourSteps: [
        {
          step: 1,
          selector: "#wizardStepper",
          title: "Navigasi 5 Misi Terarah",
          body: "Seluruh alur disusun menjadi 5 misi tenang beserta Live Mission Bar di atas tiap halaman agar kamu selalu tahu langkah wajib berikutnya.",
          hint: "Tip: Kamu bebas berpindah babak kapan saja lewat panel kiri (Laptop) atau bar bawah (HP).",
        },
        {
          step: 1,
          selector: "#tourTargetHost",
          title: "Misi 1A · Pilih Tempat AI Berjalan",
          body: "Pilih 'CLI / Local Agent' jika memakai agy, Claude Code, Codex, atau Cursor di komputer ini; atau 'Web AI Chat' jika memakai ChatGPT, Gemini, atau Claude di browser/HP.",
          hint: "Yang diklik: Pilih salah satu tombol CLI atau Web AI.",
        },
        {
          step: 1,
          selector: "#tourOutputFormats",
          title: "Misi 1B · Pilih Format Keluaran Hemat Token",
          body: "Centang hanya format dokumen yang benar-benar dibutuhkan (Word, PDF, atau LaTeX) agar proses cepat dan hemat kuota token AI.",
          hint: "Yang diklik: Centang Word / PDF seperlunya, lalu lanjut ke Step 2.",
        },
        {
          step: 2,
          selector: "#jobsContainer",
          title: "Misi 2A · Masukkan Folder atau ZIP Praktikum",
          body: "Klik 'Pilih Folder...', 'Pilih ZIP / File...', atau tarik foto alat ukur, CSV, dan modul praktikum langsung ke kotak unggah.",
          hint: "Yang diklik: Pilih sumber bukti (atau tombol 'Isi Contoh Dataset RC' untuk mencoba).",
        },
        {
          step: 2,
          selector: "#btnScanAll",
          title: "Misi 2B · Pindai Semua Bukti (0 Token AI)",
          body: "Memindai seluruh berkas secara lokal tanpa memakan token LLM sekaligus menyaring duplikat foto secara otomatis.",
          hint: "Yang diklik: Klik 'Pindai Semua Slot (0 Token)'.",
        },
        {
          step: 3,
          selector: "#clarificationsContainer",
          title: "Misi 3 · Catatan Khusus Dosen & Scope-Lock",
          body: "Tulis aturan khusus dosen (mis. batas halaman/margin) atau kunci satu bab Google Docs kelompok agar bab teman tetap aman.",
          hint: "Yang diklik: Isi bila perlu, atau langsung lanjut ke Step 4.",
        },
        {
          step: 4,
          selector: "#btnReloadCompile",
          title: "Misi 4A · Kompilasi One-Shot Master Prompt",
          body: "Klik tombol RELOAD untuk menyatukan seluruh bukti dan aturan anti-fabrikasi menjadi 1 Master Prompt siap eksekusi.",
          hint: "Yang diklik: Klik 'RELOAD — Kompilasi One-Shot Master Prompt'.",
        },
        {
          step: 4,
          selector: "#preCopyGate",
          title: "Misi 4B · Konfirmasi & Salin Master Prompt",
          body: "Centang kotak konfirmasi ini untuk mengaktifkan tombol 'Salin Master Prompt' (dan unduh ZIP bila memilih Web AI), lalu tempelkan ke AI Anda.",
          hint: "Yang diklik: Centang konfirmasi → klik 'Salin Master Prompt'.",
        },
        {
          step: 5,
          selector: "#btnRunQa",
          title: "Misi 5 · Audit Akhir VisualGuard & Aturan 90/10",
          body: "Setelah AI selesai membuat file Word/PDF, kembali ke tahap ini dan klik 'Jalankan Audit VisualGuard', lalu periksa 10% terakhir secara mandiri.",
          hint: "Tur selesai! Ketuk Radnabot kapan saja jika butuh arahan.",
        },
      ],
    },
    en: {
      railKicker: "CHAPTERS",
      topHubBtn: "00 Hub",
      hubEyebrow: "CHAPTER 00 · MISSION BRIEFING HUB · ZERO-TOKEN ENGINE",
      heroTitle: "Craft publication-ready lab & research reports in 5 guided missions.",
      heroSubtitle:
        "Scan instrument photos, CSVs, manuals, and lecturer templates locally with 0 LLM tokens, then compile one zero-fabrication Master Prompt.",
      hubRouteHeading: "Choose Your Workflow Route (Switchable Anytime):",
      hubRoutes: {
        web: {
          tag: "ZERO CODING",
          title: "Web AI Chat",
          desc: "ChatGPT, Claude.ai, Gemini Web — auto-packages a clean evidence ZIP.",
        },
        android: {
          tag: "MOBILE WI-FI",
          title: "Android Phone PWA",
          desc: "Open Studio in Android Chrome over shared Wi-Fi with one-thumb nav.",
        },
        cli: {
          tag: "FULL AUTOMATION",
          title: "CLI Local Agent",
          desc: "agy, Claude Code, Codex, Cursor — build DOCX/PDF directly on desktop.",
        },
      },
      hubStartBtn: "Start Building Report →",
      hubGuidedBtn: "Start with Radnabot Guide",
      hubMapKicker: "5-MISSION DOSSIER MAP · JUMP TO ANY STAGE",
      hubMapHint: "Straightforward flow from intake to final page QA",
      milestones: {
        1: { title: "Target & Format", sub: "Pick AI & Word/PDF/LaTeX" },
        2: { title: "0-Token Evidence", sub: "Scan folder/ZIP & templates" },
        3: { title: "Lecturer Rules", sub: "Custom notes & Scope-Lock" },
        4: { title: "RELOAD Prompt", sub: "Copy 1 Master Prompt (+ZIP)" },
        5: { title: "VisualGuard QA", sub: "Page audit & 90/10 check" },
      },
      railLabels: {
        0: "Briefing Hub",
        1: "Target & Formats",
        2: "0-Token Evidence",
        3: "Lecturer Rules",
        4: "RELOAD Prompt",
        5: "VisualGuard QA",
      },
      mnavLabels: {
        0: "Hub",
        1: "Target",
        2: "Evidence",
        3: "Rules",
        4: "Reload",
        5: "QA",
      },
      railTourBtn: "Step-by-Step Tour →",
      missionBarKicker: "REQUIRED ACTIONS IN THIS STAGE",
      missionDoneWord: "Done",
      missionReadyBadge: "✓ Stage Ready — Click Continue!",
      tplDrawerTag: "ADVANCED OPTION",
      tplDrawerTitle: "Save Your Own Lecturer Template (.docx)",
      tplSavedCount: (n) => `${n} saved`,
      clarifyDrawerTag: "OPTIONAL DETAILS",
      clarifyDrawerTitle: "Equations, Variables & Google Docs Scope-Lock (Open if manual is missing)",
      cliTopWarn:
        "Keep your active AI / CLI session open. ReDocS only scans local files and compiles a ready-to-paste Master Prompt.",
      webTopWarn:
        "Keep your Web AI tab open. Download redocs_web_bundle.zip, upload it to Web AI, then paste the Master Prompt.",
      cliConfirm: "Got it — my AI/CLI session is still open and ready for the Master Prompt.",
      webConfirm: "Got it — Web AI tab is open and ready for redocs_web_bundle.zip.",
      cliHelper: "CLI mode routes verified local source & target output_dir paths directly via job_manifest.json.",
      webHelper: "Web AI mode packages a lean redocs_web_bundle.zip with zero local filesystem paths.",
      guideBtn: "Guide",
      assistantFab: "Radnabot",
      assistantSub: "Live Guide",
      assistantKicker: "RADNABOT · GUIDE ASSISTANT",
      assistantSubhead: "Click an action below to highlight its control on screen:",
      btnTourCurrent: "Guide This Stage",
      btnTourFull: "Full Tour (1–5)",
      btnReplayShort: "Replay Welcome",
      btnReplayFooter: "Replay Initial Welcome",
      androidBoxTitle: "Open on Android Phone (Same Wi-Fi):",
      androidBoxHint: "Run launch_engine_android.bat (or --lan), open this URL in Android Chrome → Add to Home Screen.",
      customTplHeading: "Save Your Own Template (.docx)",
      customTplDesc:
        "Save your lecturer or department .docx template once with a short name (e.g. Electronics Lab). Next time, simply pick it from the Template dropdown without re-uploading.",
      customTplPlaceholder: "Short name (e.g. Electronics Lab)",
      customTplPick: "Pick .docx File",
      customTplSave: "Save Template",
      optGroupCustom: "My Saved Templates",
      optGroupBuiltin: "Built-In ReDocS Templates",
      lecturerNotesLabel: "Lecturer / Assignment Specific Rules (Optional)",
      lecturerNotesPlaceholder:
        "e.g. Max 6 pages, 4-3-3-3 cm margins, place circuit diagram in Appendix, compare against datasheet",
      ninetyTenHtml:
        "<strong>Mandatory Final Check (90% / 10% Rule):</strong> AI &amp; ReDocS can only assist up to ~90% of structure, data, and formatting accuracy. The final 10% is in your hands — always review the prose, numbers, equations, and lecturer requirements yourself before submitting.",
      chamberPrefix: "STAGE",
      explainerHeading: "What is this stage?",
      explainerClickPrefix: "What to click:",
      navButtons: {
        backHub: "← Briefing Hub",
        s1Next: "Continue to Evidence & Folders →",
        s2Prev: "← Back to Stage 1",
        s2Next: "Continue to Lecturer Rules →",
        s3Prev: "← Back to Stage 2",
        s3Next: "Continue to RELOAD Prompt →",
        s4Prev: "← Edit Rules / Evidence",
        s4Next: "Continue to VisualGuard QA →",
        s5Prev: "← Back to Master Prompt",
        s5Reset: "↺ Return to Briefing Hub",
      },
      stageMeta: {
        0: {
          name: "Briefing Hub",
          heading: "00 · Mission Briefing Hub",
          sub: "Pick your workflow route (Web AI, Android PWA, or CLI Agent) and launch your 5-mission report build.",
          short: "Pick route & start mission",
          desc: "ReDocS Studio portal hub where you pick your preferred AI route and preview all 5 guided missions in 3 seconds.",
          nextHint: "Pick a workflow route card → click Start Building Report.",
          checklist: [
            { label: "Pick Workflow Route (Web AI / Android / CLI)", selector: ".hub-routes-grid" },
            { label: "Click Start Building Report →", selector: "#btnHubStartMission" },
            { label: "Or Start with Radnabot Guide", selector: "#btnHubGuidedTour" },
          ],
        },
        1: {
          name: "Target & Formats",
          heading: "AI Host & Output Formats",
          sub: "Choose where your AI runs, report language, batch count, and only the file formats you need.",
          short: "Set AI host & output files",
          desc: "Tell ReDocS whether your report will be generated by a local CLI Agent or Web AI Chat (ChatGPT/Gemini/Claude), and pick only required formats (Word/PDF/LaTeX) to save tokens.",
          nextHint: "Pick Target AI Host → check your desired output formats → click Continue to Stage 2.",
          checklist: [
            { label: "Choose Target AI Host (CLI or Web AI)", selector: "#tourTargetHost" },
            { label: "Select Output Formats (Word / PDF / LaTeX)", selector: "#tourOutputFormats" },
            { label: "Continue to Stage 2", selector: "#btnStep1Next" },
          ],
        },
        2: {
          name: "0-Token Evidence",
          heading: "Practical Evidence Source & Output Folder",
          sub: "Point to a folder/ZIP of instrument photos, CSVs, WhatsApp chats, manuals, or templates and scan with 0 LLM tokens.",
          short: "Add photos, CSVs, or ZIP",
          desc: "Locally inspects your practical folder or ZIP archive with zero AI tokens, removes SHA-256 duplicates, and detects whether manuals or templates are missing.",
          nextHint: "Pick a Folder / ZIP (or drag files into the dropzone, or load the RC sample) → click Scan All Slots.",
          checklist: [
            { label: "Pick Folder / ZIP or drag files into the dropzone", selector: "#jobsContainer" },
            { label: "Click Scan All Slots (0 Token)", selector: "#btnScanAll" },
            { label: "Optional: Save Custom Template (.docx)", selector: "#customTplDrawer" },
          ],
        },
        3: {
          name: "Lecturer Rules",
          heading: "Lecturer Specific Rules & Smart Clarifications",
          sub: "Add special lecturer instructions if any, or expand formula/Google Docs Scope-Lock details when needed.",
          short: "Optional rules & Google Docs scope",
          desc: "Optional stage to record lecturer rules (page limits, margins, discussion focus) or prevent the AI from guessing formulas when no lab manual is attached.",
          nextHint: "Add Lecturer Rules if needed (leave blank if manual is complete) → click Continue to RELOAD Prompt.",
          checklist: [
            { label: "Fill Lecturer Rules or manual clarifications (optional)", selector: "#clarificationsContainer" },
            { label: "Continue to RELOAD Prompt (Stage 4)", selector: "#btnStep3Next" },
          ],
        },
        4: {
          name: "RELOAD Prompt",
          heading: "RELOAD — One-Shot Master Prompt",
          sub: "Compile all scanned evidence, format preferences, and zero-fabrication rules into one ready-to-paste Master Prompt.",
          short: "Compile & copy Master Prompt",
          desc: "Core stage where ReDocS assembles everything into 1 ready-to-run Master Prompt (plus a clean ZIP bundle for Web AI mode). Simply copy and paste it into your AI.",
          nextHint: "Click RELOAD Compile → check the confirmation box → click Copy Master Prompt.",
          checklist: [
            { label: "Click RELOAD Compile", selector: "#btnReloadCompile" },
            { label: "Check the confirmation box", selector: "#preCopyGate" },
            { label: "Click Copy Master Prompt", selector: "#btnCopyPrompt" },
          ],
        },
        5: {
          name: "VisualGuard QA",
          heading: "VisualGuard QA & Hygiene Cleaner",
          sub: "Once your AI finishes generating the report, run deterministic DOCX/PDF checks and inspect page previews.",
          short: "Audit Word/PDF output",
          desc: "Final verification stage after your AI builds the document: checks bold-prefix captions, citation rules, metadata/Unicode hygiene, and renders page previews.",
          nextHint: "Confirm the generated DOCX/PDF file paths → click Run VisualGuard Audit.",
          checklist: [
            { label: "Confirm output DOCX/PDF file paths", selector: "#qaDocxPath" },
            { label: "Click Run VisualGuard Audit", selector: "#btnRunQa" },
          ],
        },
      },
      tourSteps: [
        {
          step: 1,
          selector: "#wizardStepper",
          title: "5-Mission Guided Navigation",
          body: "Your workflow is organized into 5 calm missions with a Live Mission Bar at the top of each stage showing exact required actions.",
          hint: "Tip: Switch chapters anytime via the left rail (Desktop) or bottom thumb bar (Phone).",
        },
        {
          step: 1,
          selector: "#tourTargetHost",
          title: "Mission 1A · Choose Where Your AI Runs",
          body: "Select 'CLI / Local Agent' for agy, Claude Code, Codex, or Cursor on this computer, or 'Web AI Chat' for ChatGPT, Gemini, or Claude in a browser or phone.",
          hint: "What to click: Pick either CLI or Web AI.",
        },
        {
          step: 1,
          selector: "#tourOutputFormats",
          title: "Mission 1B · Pick Token-Saving Output Formats",
          body: "Check only the document formats you actually need (Word, PDF, or LaTeX) to keep generation fast and token-lean.",
          hint: "What to click: Select your formats, then continue to Stage 2.",
        },
        {
          step: 2,
          selector: "#jobsContainer",
          title: "Mission 2A · Add Your Practical Folder or ZIP",
          body: "Pick a folder/ZIP or drag-and-drop oscilloscope photos, CSV tables, and lab manuals directly into the upload box.",
          hint: "What to click: Choose your source files (or load the RC Circuit sample).",
        },
        {
          step: 2,
          selector: "#btnScanAll",
          title: "Mission 2B · Scan All Evidence (0 AI Tokens)",
          body: "Scans every file locally with zero LLM tokens and automatically filters out duplicate photos.",
          hint: "What to click: Click 'Scan All Slots (0 Token)'.",
        },
        {
          step: 3,
          selector: "#clarificationsContainer",
          title: "Mission 3 · Lecturer Rules & Scope-Lock",
          body: "Add special lecturer rules (margins, page caps) or lock a specific Google Docs chapter so teammates' work stays untouched.",
          hint: "What to click: Fill only if needed, then proceed to Stage 4.",
        },
        {
          step: 4,
          selector: "#btnReloadCompile",
          title: "Mission 4A · Compile One-Shot Master Prompt",
          body: "Click RELOAD to package your evidence ledger and zero-fabrication rules into 1 ready-to-run Master Prompt.",
          hint: "What to click: Click the RELOAD button.",
        },
        {
          step: 4,
          selector: "#preCopyGate",
          title: "Mission 4B · Confirm & Copy Master Prompt",
          body: "Check the confirmation box to unlock 'Copy Master Prompt' (and the ZIP bundle in Web AI mode), then paste it into your AI.",
          hint: "What to click: Check confirmation → click Copy Master Prompt.",
        },
        {
          step: 5,
          selector: "#btnRunQa",
          title: "Mission 5 · Final VisualGuard QA & 90/10 Rule",
          body: "After your AI produces the DOCX/PDF report, run VisualGuard QA here and perform your own final 10% human verification.",
          hint: "Tour complete! Tap Radnabot anytime for live guidance.",
        },
      ],
    },
  };

  function escapeHtml(val) {
    return String(val ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  const state = {
    uiLang: "id",
    currentStep: 0,
    visitedSteps: new Set([0]),
    quickRoute: "cli",
    targetHost: "cli",
    compiledPrompt: "",
    promptCopied: false,
    qaCompleted: false,
    webBundleUrl: null,
    samplePath: null,
    hasPdfEngine: true,
    tourActive: false,
    tourIndex: 0,
    lastBubbleCueKey: "",
    bubbleDismissedForKey: "",
    customTemplates: [],
    jobs: [
      {
        job_id: "job-01",
        title: "Laporan Praktikum 01",
        mode: "full",
        template: "academic-standard",
        source_path: "",
        output_dir: "",
        target_chapter: "",
        lecturer_notes: "",
        objective: "",
        variables: "",
        formula: "",
        scanResult: null,
      },
    ],
  };

  const el = (id) => document.getElementById(id);
  let toastTimer = null;

  function showToast(msg, isOk = false) {
    const banner = el("toastBanner");
    if (!banner) return;
    banner.textContent = msg;
    banner.classList.toggle("ok", Boolean(isOk));
    banner.classList.remove("hidden");
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => banner.classList.add("hidden"), 5000);
  }

  async function safeFetchJson(url, options = {}) {
    try {
      const res = await fetch(url, options);
      let data = {};
      try {
        data = await res.json();
      } catch (_) {}
      if (!res.ok) {
        const detail = data.detail || `HTTP ${res.status}`;
        showToast(`Perhatian: ${detail}`, false);
        return { ok: false, status: res.status, data };
      }
      return { ok: true, status: res.status, data };
    } catch (err) {
      showToast("Koneksi ke server lokal ReDocS Engine terputus. Pastikan aplikasi masih berjalan.", false);
      return { ok: false, status: 0, data: { detail: String(err) } };
    }
  }

  function highlightElement(selector) {
    const node = document.querySelector(selector);
    if (!node) return;
    if (node.tagName === "DETAILS" && !node.open) {
      node.open = true;
    }
    node.scrollIntoView({ behavior: "smooth", block: "center" });
    node.classList.remove("spotlight-ping");
    void node.offsetWidth;
    node.classList.add("spotlight-ping");
    setTimeout(() => node.classList.remove("spotlight-ping"), 2400);
  }

  function getSelectedOutputs() {
    const vals = Array.from(document.querySelectorAll('input[name="outFmt"]:checked')).map((c) => c.value);
    return vals.length ? vals : ["docx"];
  }

  /* =========================================================
     Live Stage Mission Tracker & Reactive Radnabot Companion
     ========================================================= */
  function getStageReadiness(stepNum) {
    const isId = state.uiLang === "id";
    const allHaveSource = state.jobs.length > 0 && state.jobs.every((j) => Boolean(j.source_path && j.source_path.trim()));
    const allScanned = state.jobs.length > 0 && state.jobs.every((j) => Boolean(j.scanResult));
    const missingModule = state.jobs.some((j) => (j.scanResult?.missing_recommended || []).includes("lab_module"));
    const anyClarified = state.jobs.some((j) =>
      Boolean((j.lecturer_notes || "").trim() || (j.objective || "").trim() || (j.formula || "").trim())
    );
    const hasCompiled = state.compiledPrompt.length > 0;
    const isConfirmed = Boolean(el("confirmSessionOpen") && el("confirmSessionOpen").checked);
    const hasQaPath = Boolean(
      (el("qaDocxPath") && el("qaDocxPath").value.trim()) || (el("qaPdfPath") && el("qaPdfPath").value.trim())
    );

    if (stepNum === 1) {
      const fmts = getSelectedOutputs().map((f) => f.toUpperCase()).join("+");
      const hostLbl = state.targetHost === "web" ? "Web AI" : "CLI Agent";
      const items = [
        {
          label: isId ? `Target AI: ${hostLbl}` : `AI Host: ${hostLbl}`,
          done: state.visitedSteps.has(1),
          selector: "#tourTargetHost",
        },
        {
          label: isId ? `Format: ${fmts}` : `Formats: ${fmts}`,
          done: state.visitedSteps.has(1) && fmts.length > 0,
          selector: "#tourOutputFormats",
        },
      ];
      return { items, allDone: items.every((i) => i.done) };
    }
    if (stepNum === 2) {
      const items = [
        {
          label: isId ? "Pilih / Tarik Bukti Folder & ZIP" : "Select / Drop Evidence Folder or ZIP",
          done: allHaveSource,
          selector: "#jobsContainer",
        },
        {
          label: isId ? "Klik Pindai Semua Slot (0 Token)" : "Click Scan All Slots (0 Token)",
          done: allScanned,
          selector: "#btnScanAll",
        },
      ];
      return { items, allDone: allHaveSource && allScanned };
    }
    if (stepNum === 3) {
      const step3Ready = state.visitedSteps.has(3) && (!missingModule || anyClarified);
      const items = [
        {
          label: missingModule
            ? isId
              ? "Isi Tujuan / Rumus (Modul Belum Ada)"
              : "Add Objective / Formula (Manual Missing)"
            : isId
              ? "Cek Catatan Dosen (Opsional)"
              : "Review Lecturer Rules (Optional)",
          done: step3Ready,
          selector: "#clarificationsContainer",
        },
        {
          label: isId ? "Siap Lanjut ke RELOAD" : "Ready for RELOAD",
          done: step3Ready,
          selector: "#btnStep3Next",
        },
      ];
      return { items, allDone: step3Ready };
    }
    if (stepNum === 4) {
      const items = [
        {
          label: isId ? "Klik RELOAD Kompilasi" : "Click RELOAD Compile",
          done: hasCompiled,
          selector: "#btnReloadCompile",
        },
        {
          label: isId ? "Centang Konfirmasi Sesi AI" : "Check AI Session Confirmation",
          done: hasCompiled && isConfirmed,
          selector: "#preCopyGate",
        },
        {
          label:
            state.targetHost === "web"
              ? isId
                ? "Salin Prompt & Unduh ZIP"
                : "Copy Prompt & Download ZIP"
              : isId
                ? "Salin Master Prompt"
                : "Copy Master Prompt",
          done: state.promptCopied,
          selector: "#btnCopyPrompt",
        },
      ];
      return { items, allDone: hasCompiled && isConfirmed && state.promptCopied };
    }
    if (stepNum === 5) {
      const items = [
        {
          label: isId ? "Isi Path File DOCX / PDF Hasil" : "Confirm Output DOCX / PDF Path",
          done: hasQaPath,
          selector: "#qaDocxPath",
        },
        {
          label: isId ? "Audit VisualGuard & Cek 90/10" : "Run VisualGuard & 90/10 Check",
          done: state.qaCompleted,
          selector: "#btnRunQa",
        },
      ];
      return { items, allDone: hasQaPath && state.qaCompleted };
    }
    return { items: [], allDone: state.currentStep > 0 };
  }

  function getRadnabotReactiveCue() {
    const isId = state.uiLang === "id";
    const s = state.currentStep;

    if (s === 0) {
      const routeName =
        state.quickRoute === "android"
          ? isId
            ? "HP Android PWA"
            : "Android Phone PWA"
          : state.targetHost === "web"
            ? "Web AI Chat"
            : "CLI Local Agent";
      return {
        key: `s0-${state.quickRoute}-${state.uiLang}`,
        ready: false,
        text: isId
          ? `Hai! Aku Radnabot — jalur "${routeName}" aktif. Klik "Mulai Susun Laporan →" untuk masuk ke Misi 01!`
          : `Hi! I'm Radnabot — "${routeName}" route selected. Click "Start Building Report →" to begin Mission 01!`,
      };
    }

    if (s === 1) {
      const hostTxt = state.targetHost === "web" ? "Web AI (+ZIP)" : "CLI Local Agent";
      const fmts = getSelectedOutputs().join("+").toUpperCase();
      return {
        key: `s1-${state.targetHost}-${fmts}-${state.uiLang}`,
        ready: true,
        text: isId
          ? `✓ Mode ${hostTxt} (${fmts}) siap! Klik "Lanjut ke Bukti & Folder →" untuk memasukkan data praktikum.`
          : `✓ ${hostTxt} (${fmts}) set! Click "Continue to Evidence & Folders →" to add your lab files.`,
      };
    }

    if (s === 2) {
      const allHaveSource = state.jobs.every((j) => Boolean(j.source_path && j.source_path.trim()));
      const allScanned = state.jobs.every((j) => Boolean(j.scanResult));
      if (!allHaveSource) {
        const sampleTip = state.samplePath
          ? isId
            ? ' atau klik "Isi Contoh Dataset RC" buat coba cepat!'
            : ' or click "Load RC Sample" to test!'
          : "!";
        return {
          key: `s2-empty-${Boolean(state.samplePath)}-${state.uiLang}`,
          ready: false,
          text: isId
            ? `Misi 02: Klik "Pilih Folder / ZIP" (atau tarik berkas ke kotak unggah)${sampleTip}`
            : `Mission 02: Click "Pick Folder / ZIP" (or drag files into the dropzone)${sampleTip}`,
        };
      }
      if (!allScanned) {
        return {
          key: `s2-unscanned-${state.uiLang}`,
          ready: false,
          text: isId
            ? `Sumber bukti sudah masuk! Sekarang klik tombol biru "Pindai Semua Slot (0 Token)" ya.`
            : `Evidence source added! Now click "Scan All Slots (0 Token)" to inspect your files locally.`,
        };
      }
      const totalUsed = state.jobs.reduce((acc, j) => acc + (Number(j.scanResult?.counts?.used_items) || 0), 0);
      return {
        key: `s2-scanned-${totalUsed}-${state.uiLang}`,
        ready: true,
        text: isId
          ? `✓ Mantap! ${totalUsed} berkas bukti bersih terdeteksi (0 token). Yuk klik Lanjut ke Step 3 atau langsung RELOAD di Step 4!`
          : `✓ Awesome! ${totalUsed} verified evidence files detected (0 tokens). Continue to Stage 3 or jump to Stage 4 RELOAD!`,
      };
    }

    if (s === 3) {
      const missingMod = state.jobs.some((j) => (j.scanResult?.missing_recommended || []).includes("lab_module"));
      const hasNotes = state.jobs.some((j) => Boolean((j.lecturer_notes || "").trim()));
      if (missingMod) {
        return {
          key: `s3-missingmod-${state.uiLang}`,
          ready: false,
          text: isId
            ? `Modul PDF belum terdeteksi di folder tadi — isi Tujuan/Rumus singkat atau Catatan Dosen biar AI tidak mengarang ya!`
            : `No lab manual detected earlier — add a brief Objective/Formula or Lecturer Rules so the AI never guesses!`,
        };
      }
      return {
        key: `s3-optional-${hasNotes}-${state.uiLang}`,
        ready: true,
        text: isId
          ? hasNotes
            ? `✓ Catatan Khusus Dosen tercatat! Klik "Lanjut ke RELOAD Prompt →" untuk merakit prompt.`
            : `Tahap 03 ini opsional kecuali ada Catatan Khusus Dosen / Google Docs Scope-Lock. Aman lanjut ke Step 4!`
          : hasNotes
            ? `✓ Lecturer Rules saved! Click "Continue to RELOAD Prompt →" to compile.`
            : `Stage 03 is optional unless you have special Lecturer Rules or Google Docs Scope-Lock. Ready for Stage 4!`,
      };
    }

    if (s === 4) {
      const hasCompiled = state.compiledPrompt.length > 0;
      const isConfirmed = Boolean(el("confirmSessionOpen") && el("confirmSessionOpen").checked);
      if (!hasCompiled) {
        return {
          key: `s4-precompile-${state.uiLang}`,
          ready: false,
          text: isId
            ? `Misi 04: Klik tombol "RELOAD — Kompilasi One-Shot Master Prompt" untuk merakit seluruh instruksi!`
            : `Mission 04: Click "RELOAD — Compile One-Shot Master Prompt" to assemble everything!`,
        };
      }
      if (!isConfirmed) {
        return {
          key: `s4-unconfirmed-${state.uiLang}`,
          ready: false,
          text: isId
            ? `Prompt sudah jadi! Sekarang centang kotak konfirmasi kuning agar tombol Salin terbuka.`
            : `Prompt compiled! Now tick the amber confirmation checkbox to unlock Copy.`,
        };
      }
      if (!state.promptCopied) {
        return {
          key: `s4-readycopy-${state.targetHost}-${state.uiLang}`,
          ready: true,
          text: isId
            ? state.targetHost === "web"
              ? `✓ Siap eksekusi! Klik "Salin Master Prompt" & "Unduh redocs_web_bundle.zip", lalu unggah ke Web AI kamu!`
              : `✓ Siap eksekusi! Klik "Salin Master Prompt" lalu tempelkan ke terminal AI CLI kamu!`
            : state.targetHost === "web"
              ? `✓ Ready! Click "Copy Master Prompt" & "Download redocs_web_bundle.zip", then send both to your Web AI!`
              : `✓ Ready! Click "Copy Master Prompt" and paste it into your active CLI Agent!`,
        };
      }
      return {
        key: `s4-copied-${state.uiLang}`,
        ready: true,
        text: isId
          ? `✓ Master Prompt tersalin! Setelah AI selesai membuat DOCX/PDF, lanjut ke Step 5 untuk Audit VisualGuard ya.`
          : `✓ Master Prompt copied! Once your AI generates the DOCX/PDF, head to Stage 5 for VisualGuard QA.`,
      };
    }

    // Step 5
    if (state.qaCompleted) {
      return {
        key: `s5-done-${state.uiLang}`,
        ready: true,
        text: isId
          ? `✓ Audit VisualGuard selesai! Ingat Aturan 90% / 10%: wajib cek mandiri 10% terakhir (angka, rumus, aturan dosen) sebelum dikumpul!`
          : `✓ VisualGuard QA complete! Remember the 90% / 10% Rule: review the final 10% (numbers, formulas, lecturer rules) yourself!`,
      };
    }
    return {
      key: `s5-ready-${state.uiLang}`,
      ready: false,
      text: isId
        ? `Misi 05: Klik "Jalankan Audit VisualGuard" untuk cek halaman & higiene, lalu lakukan cek mandiri Aturan 90% / 10%!`
        : `Mission 05: Click "Run VisualGuard Audit" to inspect layout & hygiene, then apply the 90% / 10% final human check!`,
    };
  }

  function renderLiveMissionBar() {
    const dict = COPY[state.uiLang];
    if (el("missionBarKicker")) el("missionBarKicker").textContent = dict.missionBarKicker;

    if (state.currentStep >= 1 && state.currentStep <= 5) {
      const { items, allDone } = getStageReadiness(state.currentStep);
      const barRoot = el("liveMissionBar");
      if (barRoot) barRoot.classList.toggle("is-stage-ready", allDone);
      const doneCount = items.filter((i) => i.done).length;
      const badge = el("missionBarBadge");
      if (badge) {
        badge.textContent = allDone ? dict.missionReadyBadge : `${doneCount} / ${items.length} ${dict.missionDoneWord}`;
        badge.classList.toggle("all-done", allDone);
      }
      const list = el("missionStepsList");
      if (list) {
        list.innerHTML = items
          .map(
            (item, idx) => `
            <button type="button" class="mission-pill-btn ${item.done ? "done" : ""}" data-mission-focus="${escapeHtml(item.selector)}">
              <span class="mission-pill-icon">${item.done ? "✓" : idx + 1}</span>
              <span>${escapeHtml(item.label)}</span>
            </button>`
          )
          .join("");
        list.querySelectorAll("[data-mission-focus]").forEach((btn) => {
          btn.addEventListener("click", () => highlightElement(btn.dataset.missionFocus));
        });
      }

      // Highlight active stage's primary Next button when required missions are done
      const activeSection = document.querySelector(`.wizard-step[data-step="${state.currentStep}"]`);
      if (activeSection) {
        const nextBtn = activeSection.querySelector("[data-next-step]");
        if (nextBtn) {
          nextBtn.classList.toggle("btn-next-ready", allDone);
        }
      }
    }

    // Sync Vertical Stage Rail (Desktop) & Sticky Bottom Nav (Mobile) & Horizontal Stepper
    for (let s = 0; s <= 5; s += 1) {
      const isCurrent = s === state.currentStep;
      const isDone = s === 0 ? state.currentStep > 0 : getStageReadiness(s).allDone;

      document.querySelectorAll(`.rail-btn[data-goto-step="${s}"]`).forEach((btn) => {
        btn.classList.toggle("active", isCurrent);
        btn.classList.toggle("done", isDone && !isCurrent);
      });
      const stNode = document.querySelector(`[data-rail-state="${s}"]`);
      if (stNode) {
        stNode.textContent = isCurrent ? "●" : isDone ? "✓" : "○";
      }

      document.querySelectorAll(`.mnav-btn[data-goto-step="${s}"]`).forEach((btn) => {
        btn.classList.toggle("active", isCurrent);
        btn.classList.toggle("done", isDone && !isCurrent);
      });

      if (s >= 1) {
        document.querySelectorAll(`.stepper-btn[data-goto-step="${s}"]`).forEach((btn) => {
          btn.classList.toggle("active", isCurrent);
          btn.classList.toggle("completed", (isDone || state.visitedSteps.has(s)) && !isCurrent);
        });
      }
    }
  }

  function syncRadnabotCue() {
    const cue = getRadnabotReactiveCue();
    const bubble = el("radnabotBubble");
    const bubbleBtn = el("radnabotBubbleText");
    if (!bubble || !bubbleBtn) return;

    bubbleBtn.textContent = cue.text;
    bubble.classList.toggle("is-ready", Boolean(cue.ready));

    // Re-show bubble softly when the reactive state key changes (unless drawer is open)
    const drawerOpen = el("assistantDrawer") && !el("assistantDrawer").classList.contains("hidden");
    if (cue.key !== state.lastBubbleCueKey) {
      state.lastBubbleCueKey = cue.key;
      if (!drawerOpen && state.bubbleDismissedForKey !== cue.key) {
        bubble.classList.remove("hidden");
      }
    }
  }

  function syncStageExplainersAndLabels() {
    const dict = COPY[state.uiLang];
    if (el("railKicker")) el("railKicker").textContent = dict.railKicker;
    if (el("lblTopHubBtn")) el("lblTopHubBtn").textContent = dict.topHubBtn;
    if (el("hubEyebrow")) el("hubEyebrow").textContent = dict.hubEyebrow;
    if (el("heroTitle")) el("heroTitle").textContent = dict.heroTitle;
    if (el("heroSubtitle")) el("heroSubtitle").textContent = dict.heroSubtitle;
    if (el("hubRouteHeading")) el("hubRouteHeading").textContent = dict.hubRouteHeading;

    ["web", "android", "cli"].forEach((rk) => {
      const cap = rk.charAt(0).toUpperCase() + rk.slice(1);
      const rCopy = dict.hubRoutes[rk];
      if (el(`hubTag${cap}`)) el(`hubTag${cap}`).textContent = rCopy.tag;
      if (el(`hubTitle${cap}`)) el(`hubTitle${cap}`).textContent = rCopy.title;
      if (el(`hubDesc${cap}`)) el(`hubDesc${cap}`).textContent = rCopy.desc;
    });

    if (el("lblHubStartBtn")) el("lblHubStartBtn").textContent = dict.hubStartBtn;
    if (el("lblHubGuidedBtn")) el("lblHubGuidedBtn").textContent = dict.hubGuidedBtn;
    if (el("hubMapKicker")) el("hubMapKicker").textContent = dict.hubMapKicker;
    if (el("hubMapHint")) el("hubMapHint").textContent = dict.hubMapHint;
    if (el("btnRailTour")) el("btnRailTour").textContent = dict.railTourBtn;

    for (let s = 0; s <= 5; s += 1) {
      const rLbl = document.querySelector(`[data-rail-label="${s}"]`);
      if (rLbl && dict.railLabels[s]) rLbl.textContent = dict.railLabels[s];
      const mLbl = document.querySelector(`[data-mnav-label="${s}"]`);
      if (mLbl && dict.mnavLabels[s]) mLbl.textContent = dict.mnavLabels[s];
      if (s >= 1 && dict.milestones[s]) {
        const msT = document.querySelector(`[data-ms-title="${s}"]`);
        const msS = document.querySelector(`[data-ms-sub="${s}"]`);
        if (msT) msT.textContent = dict.milestones[s].title;
        if (msS) msS.textContent = dict.milestones[s].sub;
      }
    }

    if (el("lblGuideBtn")) el("lblGuideBtn").textContent = dict.guideBtn;
    if (el("lblAssistantFab")) el("lblAssistantFab").textContent = dict.assistantFab;
    if (el("lblAssistantSub")) el("lblAssistantSub").textContent = dict.assistantSub;
    if (el("lblAssistantKicker")) el("lblAssistantKicker").textContent = dict.assistantKicker;
    if (el("assistantSubhead")) el("assistantSubhead").textContent = dict.assistantSubhead;
    if (el("btnTourCurrentStep")) el("btnTourCurrentStep").textContent = dict.btnTourCurrent;
    if (el("btnStartSpotlightTour")) el("btnStartSpotlightTour").textContent = dict.btnTourFull;
    if (el("btnReplayWelcomeFromAssistant")) el("btnReplayWelcomeFromAssistant").textContent = dict.btnReplayShort;
    if (el("btnReplayWelcome")) el("btnReplayWelcome").textContent = dict.btnReplayFooter;
    if (el("assistantAndroidTitle")) el("assistantAndroidTitle").textContent = dict.androidBoxTitle;
    if (el("assistantAndroidHint")) el("assistantAndroidHint").textContent = dict.androidBoxHint;

    if (el("lblTplDrawerTag")) el("lblTplDrawerTag").textContent = dict.tplDrawerTag;
    if (el("lblTplDrawerTitle")) el("lblTplDrawerTitle").textContent = dict.tplDrawerTitle;
    if (el("savedTplCountBadge")) el("savedTplCountBadge").textContent = dict.tplSavedCount(state.customTemplates.length);
    if (el("customTplHeading")) el("customTplHeading").textContent = dict.customTplHeading;
    if (el("customTplDesc")) el("customTplDesc").textContent = dict.customTplDesc;
    if (el("customTplName")) el("customTplName").placeholder = dict.customTplPlaceholder;
    if (el("lblPickTplFile") && (!el("customTplFile") || !el("customTplFile").files.length)) {
      el("lblPickTplFile").textContent = dict.customTplPick;
    }
    if (el("btnSaveCustomTpl")) el("btnSaveCustomTpl").textContent = dict.customTplSave;
    if (el("qaNinetyTenText")) el("qaNinetyTenText").innerHTML = dict.ninetyTenHtml;

    // Navigation footer buttons
    const nb = dict.navButtons;
    if (el("btnBackToHub")) el("btnBackToHub").textContent = nb.backHub;
    if (el("btnStep1Next")) el("btnStep1Next").textContent = nb.s1Next;
    if (el("btnStep2Prev")) el("btnStep2Prev").textContent = nb.s2Prev;
    if (el("btnStep2Next")) el("btnStep2Next").textContent = nb.s2Next;
    if (el("btnStep3Prev")) el("btnStep3Prev").textContent = nb.s3Prev;
    if (el("btnStep3Next")) el("btnStep3Next").textContent = nb.s3Next;
    if (el("btnStep4Prev")) el("btnStep4Prev").textContent = nb.s4Prev;
    if (el("btnStep4Next")) el("btnStep4Next").textContent = nb.s4Next;
    if (el("btnStep5Prev")) el("btnStep5Prev").textContent = nb.s5Prev;
    if (el("btnStep5Reset")) el("btnStep5Reset").textContent = nb.s5Reset;

    if (state.currentStep === 2) renderJobs();
    if (state.currentStep === 3) renderClarifications();

    for (let s = 1; s <= 5; s += 1) {
      const meta = dict.stageMeta[s];
      if (!meta) continue;

      const stepBtnLbl = document.querySelector(`.stepper-btn[data-goto-step="${s}"] .stepper-label`);
      if (stepBtnLbl) stepBtnLbl.textContent = meta.name;

      const sec = document.querySelector(`.wizard-step[data-step="${s}"]`);
      if (sec) {
        const h2 = sec.querySelector("h2");
        const sub = sec.querySelector(".panel-sub");
        if (h2) h2.textContent = meta.heading;
        if (sub) sub.textContent = meta.sub;
      }

      const exp = document.querySelector(`.stage-explainer[data-explainer-step="${s}"]`);
      if (exp) {
        const t = exp.querySelector(".explainer-title");
        const body = exp.querySelector(".explainer-text");
        const nxt = exp.querySelector(".explainer-next");
        if (t) t.textContent = dict.explainerHeading;
        if (body) body.textContent = meta.desc;
        if (nxt) {
          nxt.innerHTML = `<strong>${escapeHtml(dict.explainerClickPrefix)}</strong> ${escapeHtml(meta.nextHint)}`;
        }
      }
    }
  }

  function syncAssistantDrawer() {
    const dict = COPY[state.uiLang];
    const meta = dict.stageMeta[state.currentStep] || dict.stageMeta[0];
    const numStr = String(state.currentStep).padStart(2, "0");

    if (state.currentStep >= 1) {
      if (el("chamberStepLabel")) el("chamberStepLabel").textContent = `${dict.chamberPrefix} ${numStr} / 05`;
      if (el("chamberStepName")) el("chamberStepName").textContent = meta.name;
      if (el("chamberStepShort")) el("chamberStepShort").textContent = meta.short;
    }

    const stageWord = state.uiLang === "id" ? "Babak" : "Chapter";
    if (el("assistantStageHeading")) el("assistantStageHeading").textContent = `${stageWord} ${numStr} · ${meta.name}`;
    if (el("assistantStageDesc")) el("assistantStageDesc").textContent = meta.desc;

    const list = el("assistantChecklist");
    if (list) {
      list.innerHTML = meta.checklist
        .map(
          (item, i) => `
          <li>
            <button type="button" class="assistant-check-item" data-highlight="${escapeHtml(item.selector)}">
              <span class="assistant-step-dot">${i + 1}</span>
              <span>${escapeHtml(item.label)}</span>
            </button>
          </li>`
        )
        .join("");

      list.querySelectorAll("[data-highlight]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (window.innerWidth <= 720) toggleAssistantDrawer(false);
          highlightElement(btn.dataset.highlight);
        });
      });
    }

    renderLiveMissionBar();
    syncRadnabotCue();
  }

  function selectQuickRoute(routeKey) {
    state.quickRoute = routeKey;
    state.targetHost = routeKey === "cli" ? "cli" : "web";
    document.querySelectorAll("[data-hub-route]").forEach((card) => {
      card.classList.toggle("active", card.dataset.hubRoute === routeKey);
    });
    if (el("hostCliBtn")) el("hostCliBtn").classList.toggle("active", state.targetHost === "cli");
    if (el("hostWebBtn")) el("hostWebBtn").classList.toggle("active", state.targetHost === "web");
    updateAdaptiveWarnings();
  }

  function goToStep(stepNum) {
    const prev = state.currentStep;
    const raw = Number(stepNum);
    const target = Number.isFinite(raw) ? Math.min(5, Math.max(0, raw)) : 0;
    const dirClass = target >= prev ? "dir-next" : "dir-prev";

    state.currentStep = target;
    state.visitedSteps.add(target);

    const hub = el("missionBriefingHub");
    const ws = el("wizardWorkspace");
    if (target === 0) {
      if (hub) hub.classList.remove("hidden");
      if (ws) ws.classList.add("hidden");
    } else {
      if (hub) hub.classList.add("hidden");
      if (ws) ws.classList.remove("hidden");

      document.querySelectorAll(".wizard-step").forEach((sec) => {
        const s = Number(sec.dataset.step);
        const active = s === target;
        sec.classList.toggle("hidden", !active);
        sec.classList.remove("active-step", "dir-next", "dir-prev");
        if (active) {
          void sec.offsetWidth;
          sec.classList.add("active-step", dirClass);
        }
      });

      const prog = el("stepperProgressBar");
      if (prog) {
        prog.style.transform = `scaleX(${target / 5})`;
      }

      const wheel = el("reloadChamberImg");
      if (wheel) {
        wheel.style.transform = `rotate(${(target - 1) * 60}deg)`;
      }

      if (target === 2) renderJobs();
      if (target === 3) renderClarifications();
    }

    syncAssistantDrawer();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  /* =========================================================
     Interactive Spotlight Pop-up Tour Engine (Desktop & Mobile)
     ========================================================= */
  function positionTourStep() {
    if (!state.tourActive) return;
    const steps = COPY[state.uiLang].tourSteps;
    const current = steps[state.tourIndex];
    if (!current) {
      closeTour();
      return;
    }

    if (state.currentStep !== current.step) {
      goToStep(current.step);
    }

    requestAnimationFrame(() => {
      const target = document.querySelector(current.selector);
      const spotlight = el("assistantSpotlight");
      const popover = el("assistantPopover");
      if (!target || !spotlight || !popover) return;

      const isMobile = window.innerWidth <= 720;
      target.scrollIntoView({ behavior: "smooth", block: isMobile ? "start" : "center" });

      setTimeout(() => {
        if (!state.tourActive) return;
        const rect = target.getBoundingClientRect();
        const pad = 8;
        const topClamp = Math.max(8, rect.top - pad);
        const leftClamp = Math.max(8, rect.left - pad);
        const maxW = Math.max(60, window.innerWidth - leftClamp - 8);
        const maxH = Math.max(44, window.innerHeight - topClamp - 8);

        spotlight.style.top = `${topClamp}px`;
        spotlight.style.left = `${leftClamp}px`;
        spotlight.style.width = `${Math.min(maxW, rect.width + pad * 2)}px`;
        spotlight.style.height = `${Math.min(maxH, rect.height + pad * 2)}px`;

        el("tourStepBadge").textContent = `Radnabot · ${state.uiLang === "id" ? "Panduan" : "Guide"} ${state.tourIndex + 1} / ${steps.length}`;
        el("tourTitle").textContent = current.title;
        el("tourBody").textContent = current.body;
        el("tourClickHint").textContent = current.hint;
        el("btnTourPrev").disabled = state.tourIndex === 0;
        el("btnTourPrev").textContent = state.uiLang === "id" ? "← Sebelumnya" : "← Back";
        el("btnTourSkip").textContent = state.uiLang === "id" ? "Lewati" : "Skip";
        el("btnTourNext").textContent =
          state.tourIndex === steps.length - 1
            ? state.uiLang === "id"
              ? "Selesai ✓"
              : "Finish ✓"
            : state.uiLang === "id"
              ? "Lanjut →"
              : "Next →";

        if (isMobile) {
          popover.style.top = "";
          popover.style.left = "";
        } else {
          const popW = Math.min(390, window.innerWidth - 32);
          const popH = popover.offsetHeight || 225;
          let top = rect.bottom + 16;
          if (top + popH > window.innerHeight - 16) {
            top = Math.max(16, rect.top - popH - 16);
          }
          const left = Math.min(window.innerWidth - popW - 16, Math.max(16, rect.left));
          popover.style.top = `${top}px`;
          popover.style.left = `${left}px`;
        }
      }, 240);
    });
  }

  function startTour(startIndex = 0) {
    if (state.currentStep === 0) {
      goToStep(1);
    }
    state.tourActive = true;
    state.tourIndex = Math.max(0, startIndex);
    toggleAssistantDrawer(false);
    el("assistantTourOverlay").classList.remove("hidden");
    positionTourStep();
  }

  function startTourForCurrentStep() {
    if (state.currentStep === 0) {
      startTour(0);
      return;
    }
    const steps = COPY[state.uiLang].tourSteps;
    const idx = steps.findIndex((t) => t.step === state.currentStep);
    startTour(idx >= 0 ? idx : 0);
  }

  function closeTour() {
    state.tourActive = false;
    el("assistantTourOverlay").classList.add("hidden");
  }

  function toggleAssistantDrawer(forceOpen) {
    const drawer = el("assistantDrawer");
    const fab = el("assistantFab");
    if (!drawer || !fab) return;
    const willOpen = typeof forceOpen === "boolean" ? forceOpen : drawer.classList.contains("hidden");
    drawer.classList.toggle("hidden", !willOpen);
    fab.setAttribute("aria-expanded", String(willOpen));
    if (el("radnabotBubble") && willOpen) {
      el("radnabotBubble").classList.add("hidden");
    }
    if (willOpen) syncAssistantDrawer();
  }

  /* =========================================================
     Core ReDocS Workflow Functions
     ========================================================= */
  function syncQaSuggestedPaths() {
    const firstWithOut = state.jobs.find((j) => j.output_dir && j.output_dir.trim());
    if (!firstWithOut) return;
    const base = firstWithOut.output_dir.trim().replace(/[\\/]+$/, "");
    const stem = `Report_${firstWithOut.job_id}`;
    if (!el("qaDocxPath").value.trim()) el("qaDocxPath").value = `${base}/${stem}.docx`;
    if (!el("qaPdfPath").value.trim()) el("qaPdfPath").value = `${base}/${stem}.pdf`;
  }

  function updateAdaptiveWarnings() {
    const dict = COPY[state.uiLang];
    const isWeb = state.targetHost === "web";
    document.documentElement.lang = state.uiLang;
    el("topWarningText").textContent = isWeb ? dict.webTopWarn : dict.cliTopWarn;
    el("gateWarningText").textContent = isWeb ? dict.webTopWarn : dict.cliTopWarn;
    el("confirmCheckboxLabel").textContent = isWeb ? dict.webConfirm : dict.cliConfirm;
    el("hostHelperNote").textContent = isWeb ? dict.webHelper : dict.cliHelper;
    el("activeTargetBadge").textContent =
      state.quickRoute === "android"
        ? "Target: Android PWA (+ZIP)"
        : isWeb
          ? "Target: Web AI Chat (+ZIP)"
          : "Target: CLI Local Agent";
    el("confirmSessionOpen").checked = false;
    syncStageExplainersAndLabels();
    syncActionButtons();
    syncAssistantDrawer();
  }

  function syncActionButtons() {
    const ok = el("confirmSessionOpen").checked && state.compiledPrompt.length > 0;
    el("btnCopyPrompt").disabled = !ok;
    const bundleBtn = el("btnDownloadWebBundle");
    if (state.targetHost === "web" && state.webBundleUrl) {
      bundleBtn.classList.remove("hidden");
      bundleBtn.href = state.webBundleUrl;
      bundleBtn.classList.toggle("disabled-link", !ok);
    } else {
      bundleBtn.classList.add("hidden");
    }
    renderLiveMissionBar();
    syncRadnabotCue();
  }

  async function uploadJobFiles(idx, fileList) {
    if (!fileList || !fileList.length) return;
    const fd = new FormData();
    fd.append("job_id", state.jobs[idx].job_id);
    fd.append("title", state.jobs[idx].title);
    Array.from(fileList).forEach((f) => fd.append("files", f));
    showToast(`Mengunggah & memindai ${fileList.length} berkas...`, true);
    const { ok, data } = await safeFetchJson("/api/jobs/upload-files", { method: "POST", body: fd });
    if (!ok) return;
    state.jobs[idx].scanResult = data.jobs[0];
    state.jobs[idx].source_path = data.jobs[0].scanned_dir;
    renderJobs();
    syncAssistantDrawer();
    showToast(`Berhasil memindai ${fileList.length} berkas ke ${state.jobs[idx].job_id}.`, true);
  }

  async function triggerNativePicker(idx, mode) {
    const cur = mode === "output_dir" ? state.jobs[idx].output_dir : state.jobs[idx].source_path;
    const { ok, data } = await safeFetchJson("/api/system/pick-path", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mode, initial_dir: cur || null }),
    });
    if (!ok) return;
    if (data.status === "ok" && data.selected) {
      if (mode === "output_dir") {
        state.jobs[idx].output_dir = data.selected;
        syncQaSuggestedPaths();
      } else {
        state.jobs[idx].source_path = data.selected;
      }
      renderJobs();
      syncAssistantDrawer();
    }
  }

  async function triggerOpenFolder(idx) {
    const target = state.jobs[idx].output_dir || state.jobs[idx].source_path;
    if (!target) {
      showToast("Pilih atau isi Folder Tujuan Output terlebih dahulu.", false);
      return;
    }
    await safeFetchJson("/api/system/open-folder", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: target }),
    });
  }

  async function refreshCustomTemplates() {
    const { ok, data } = await safeFetchJson("/api/templates");
    if (!ok) return;
    state.customTemplates = Array.isArray(data.custom) ? data.custom : [];
    if (el("savedTplCountBadge")) {
      el("savedTplCountBadge").textContent = COPY[state.uiLang].tplSavedCount(state.customTemplates.length);
    }
    renderSavedTemplateChips();
    if (state.currentStep === 2) renderJobs();
  }

  function renderSavedTemplateChips() {
    const wrap = el("savedTemplatesList");
    if (!wrap) return;
    if (!state.customTemplates.length) {
      wrap.innerHTML = "";
      return;
    }
    wrap.innerHTML = state.customTemplates
      .map(
        (t) => `
        <span class="saved-tpl-chip">
          <span>★ ${escapeHtml(t.name)}</span>
          <button type="button" class="saved-tpl-del" data-del-tpl="${escapeHtml(t.slug)}" title="Hapus template">×</button>
        </span>`
      )
      .join("");
    wrap.querySelectorAll("[data-del-tpl]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const slug = btn.dataset.delTpl;
        const { ok } = await safeFetchJson(`/api/templates/${encodeURIComponent(slug)}`, { method: "DELETE" });
        if (!ok) return;
        state.jobs.forEach((j) => {
          if (j.template === `custom:${slug}`) j.template = "academic-standard";
        });
        await refreshCustomTemplates();
        showToast(`Template '${slug}' dihapus.`, true);
      });
    });
  }

  async function saveCustomTemplate() {
    const nameInp = el("customTplName");
    const fileInp = el("customTplFile");
    const name = nameInp ? nameInp.value.trim() : "";
    const file = fileInp && fileInp.files ? fileInp.files[0] : null;
    if (!name) {
      showToast("Isi nama singkat template terlebih dahulu (mis. Lab Elektronika).", false);
      return;
    }
    if (!file) {
      showToast("Pilih berkas template Word (.docx) terlebih dahulu.", false);
      return;
    }
    const fd = new FormData();
    fd.append("name", name);
    fd.append("file", file);
    const { ok, data } = await safeFetchJson("/api/templates/upload", { method: "POST", body: fd });
    if (!ok) return;
    state.customTemplates = Array.isArray(data.custom) ? data.custom : state.customTemplates;
    if (data.template && data.template.id && state.jobs[0]) {
      state.jobs[0].template = data.template.id;
    }
    nameInp.value = "";
    fileInp.value = "";
    if (el("lblPickTplFile")) el("lblPickTplFile").textContent = COPY[state.uiLang].customTplPick;
    if (el("savedTplCountBadge")) {
      el("savedTplCountBadge").textContent = COPY[state.uiLang].tplSavedCount(state.customTemplates.length);
    }
    renderSavedTemplateChips();
    renderJobs();
    showToast(`Template '${data.template.name}' tersimpan dan siap dipilih kapan saja!`, true);
  }

  function renderJobs() {
    const container = el("jobsContainer");
    if (!container) return;
    const isId = state.uiLang === "id";
    container.innerHTML = "";
    state.jobs.forEach((job, idx) => {
      const card = document.createElement("div");
      card.className = "job-card";
      const scan = job.scanResult;
      const missing = scan ? scan.missing_recommended || [] : [];
      const pillsHtml = scan
        ? `<div class="scan-pills">
            <span class="stat-pill ok">✓ ${isId ? "Terpakai" : "Used"}: ${Number(scan.counts.used_items) || 0}</span>
            <span class="stat-pill">${isId ? "Foto" : "Photos"}: ${Number(scan.counts.images) || 0}</span>
            <span class="stat-pill">CSV/Data: ${Number(scan.counts.data_files) || 0}</span>
            <span class="stat-pill">${isId ? "Dokumen" : "Docs"}: ${Number(scan.counts.documents) || 0}</span>
            <span class="stat-pill">${isId ? "Duplikat Dibuang" : "Duplicates Skipped"}: ${Number(scan.counts.duplicates) || 0}</span>
            ${missing.map((m) => `<span class="stat-pill warn">${isId ? "Cek di Step 3" : "Check Stage 3"}: ${escapeHtml(m)}</span>`).join("")}
          </div>`
        : "";

      card.innerHTML = `
        <div class="job-card-head">
          <span class="job-badge">${escapeHtml(job.job_id.toUpperCase())} · ${isId ? "SLOT LAPORAN" : "REPORT SLOT"} #${idx + 1}</span>
          ${state.jobs.length > 1 ? `<button type="button" class="mini-btn" data-remove="${idx}">${isId ? "Hapus" : "Remove"}</button>` : ""}
        </div>
        <div class="job-grid">
          <div>
            <label class="field-label">${isId ? "Judul Praktikum / KTI" : "Report / Paper Title"}</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="title" value="${escapeHtml(job.title)}" />
          </div>
          <div>
            <label class="field-label">${isId ? "Mode Dokumen" : "Document Mode"}</label>
            <select class="studio-input" data-idx="${idx}" data-field="mode">
              <option value="full" ${job.mode === "full" ? "selected" : ""}>Full Lab Report (Laprak Lengkap)</option>
              <option value="prelab" ${job.mode === "prelab" ? "selected" : ""}>Pre-Lab / Laporan Sementara (Lapsem)</option>
              <option value="kti" ${job.mode === "kti" ? "selected" : ""}>Scientific Paper (KTI)</option>
            </select>
          </div>
          <div>
            <label class="field-label">${isId ? "Template Acuan / Fallback" : "Reference / Fallback Template"}</label>
            <select class="studio-input" data-idx="${idx}" data-field="template">
              ${
                state.customTemplates.length
                  ? `<optgroup label="${escapeHtml(COPY[state.uiLang].optGroupCustom)}">
                      ${state.customTemplates
                        .map(
                          (t) =>
                            `<option value="${escapeHtml(t.id)}" ${job.template === t.id ? "selected" : ""}>★ ${escapeHtml(t.name)}</option>`
                        )
                        .join("")}
                    </optgroup>`
                  : ""
              }
              <optgroup label="${escapeHtml(COPY[state.uiLang].optGroupBuiltin)}">
                <option value="academic-standard" ${job.template === "academic-standard" ? "selected" : ""}>Academic Standard (TNR 12pt)</option>
                <option value="compact-engineering" ${job.template === "compact-engineering" ? "selected" : ""}>Compact Engineering (Arial 10pt)</option>
                <option value="kti-paper" ${job.template === "kti-paper" ? "selected" : ""}>KTI Paper (IMRAD)</option>
                <option value="prelab-worksheet" ${job.template === "prelab-worksheet" ? "selected" : ""}>Pre-Lab Worksheet (Tabel Kosong)</option>
              </optgroup>
            </select>
          </div>
        </div>

        <div class="job-grid" style="margin-top:0.9rem;">
          <div>
            <label class="field-label">${isId ? "Sumber Bukti (Folder / File .ZIP Dituju)" : "Evidence Source (Folder / .ZIP Path)"}</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="source_path" value="${escapeHtml(job.source_path)}" placeholder="${isId ? "Klik Pilih Folder / Pilih ZIP atau tarik berkas ke bawah..." : "Pick Folder / Pick ZIP or drag files below..."}" />
            <div class="picker-row">
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="folder">${isId ? "Pilih Folder..." : "Pick Folder..."}</button>
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="zip">${isId ? "Pilih ZIP / File..." : "Pick ZIP / Files..."}</button>
            </div>
          </div>
          <div>
            <label class="field-label">${isId ? "Folder Tujuan Output (Tempat Simpan Hasil)" : "Target Output Folder (Optional)"}</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="output_dir" value="${escapeHtml(job.output_dir)}" placeholder="${isId ? "Opsional: pilih folder simpan hasil laporan..." : "Optional: folder where final report will be saved..."}" />
            <div class="picker-row">
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="output_dir">${isId ? "Pilih Tujuan..." : "Pick Output..."}</button>
              <button type="button" class="mini-btn" data-open-idx="${idx}">${isId ? "Buka Folder" : "Open Folder"}</button>
            </div>
          </div>
        </div>

        <div class="file-drop-zone" data-drop-idx="${idx}">
          <span class="drop-hint">${isId ? "Tarik &amp; lepas <strong>.ZIP</strong> atau banyak berkas sekaligus (Foto, CSV, Modul PDF, Template DOCX) ke sini" : "Drag &amp; drop a <strong>.ZIP</strong> or multiple lab files (Photos, CSV, Manual PDF, DOCX) here"}</span>
          <div>
            <input type="file" id="multiFileInp_${idx}" class="hidden" multiple accept=".zip,.png,.jpg,.jpeg,.webp,.csv,.tsv,.xlsx,.pdf,.docx,.md,.mp4" data-multi-idx="${idx}" />
            <label for="multiFileInp_${idx}" class="mini-btn" style="display:inline-flex; align-items:center;">${isId ? "Unggah Multi-Berkas / ZIP" : "Upload Files / ZIP"}</label>
          </div>
        </div>
        ${pillsHtml}
      `;
      container.appendChild(card);
    });

    container.querySelectorAll("[data-field]").forEach((inp) => {
      inp.addEventListener("input", (e) => {
        const i = Number(e.target.dataset.idx);
        const f = e.target.dataset.field;
        state.jobs[i][f] = e.target.value;
        if (f === "source_path") state.jobs[i].scanResult = null;
        if (f === "output_dir") syncQaSuggestedPaths();
        renderLiveMissionBar();
        syncRadnabotCue();
      });
    });

    container.querySelectorAll("[data-remove]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.jobs.splice(Number(btn.dataset.remove), 1);
        el("batchCountSummary").textContent = `Aktif: ${state.jobs.length} slot laporan terisolasi.`;
        renderJobs();
        syncAssistantDrawer();
      });
    });

    container.querySelectorAll("[data-pick-idx]").forEach((btn) => {
      btn.addEventListener("click", () => triggerNativePicker(Number(btn.dataset.pickIdx), btn.dataset.pickMode));
    });

    container.querySelectorAll("[data-open-idx]").forEach((btn) => {
      btn.addEventListener("click", () => triggerOpenFolder(Number(btn.dataset.openIdx)));
    });

    container.querySelectorAll("[data-multi-idx]").forEach((fInp) => {
      fInp.addEventListener("change", (e) => uploadJobFiles(Number(e.target.dataset.multiIdx), e.target.files));
    });

    container.querySelectorAll("[data-drop-idx]").forEach((zone) => {
      const idx = Number(zone.dataset.dropIdx);
      zone.addEventListener("dragover", (e) => {
        e.preventDefault();
        zone.classList.add("drag-over");
      });
      zone.addEventListener("dragleave", () => zone.classList.remove("drag-over"));
      zone.addEventListener("drop", (e) => {
        e.preventDefault();
        zone.classList.remove("drag-over");
        if (e.dataTransfer && e.dataTransfer.files.length) {
          uploadJobFiles(idx, e.dataTransfer.files);
        }
      });
    });
  }

  function renderClarifications() {
    const container = el("clarificationsContainer");
    if (!container) return;
    const dict = COPY[state.uiLang];
    const isId = state.uiLang === "id";
    container.innerHTML = "";

    state.jobs.forEach((job, idx) => {
      const scan = job.scanResult;
      const missing = scan ? scan.missing_recommended || [] : [];
      const needsManualExpand =
        missing.includes("lab_module") ||
        Boolean((job.objective || "").trim() || (job.variables || "").trim() || (job.formula || "").trim() || (job.target_chapter || "").trim());

      const card = document.createElement("div");
      card.className = "job-card";
      const statusHint = missing.includes("lab_module")
        ? `<span class="stat-pill warn">${isId ? "Modul belum terdeteksi — disarankan isi tujuan/rumus" : "Manual missing — brief objective/formula recommended"}</span>`
        : `<span class="stat-pill ok">✓ ${isId ? "Opsional (lanjut bila tidak ada aturan khusus)" : "Optional (skip if no custom rules)"}</span>`;

      card.innerHTML = `
        <div class="job-card-head">
          <span class="job-badge">${escapeHtml(job.job_id.toUpperCase())} · ${escapeHtml(job.title)}</span>
          ${statusHint}
        </div>
        <div class="lecturer-notes-wrap">
          <label class="field-label">${escapeHtml(dict.lecturerNotesLabel)}</label>
          <textarea class="studio-input lecturer-notes-area" rows="2" data-cidx="${idx}" data-cfield="lecturer_notes" placeholder="${escapeHtml(dict.lecturerNotesPlaceholder)}">${escapeHtml(job.lecturer_notes || "")}</textarea>
        </div>
        <details class="dossier-drawer" ${needsManualExpand ? "open" : ""}>
          <summary class="dossier-drawer-summary">
            <span class="dossier-summary-left">
              <span class="dossier-tag">${escapeHtml(dict.clarifyDrawerTag)}</span>
              <strong>${escapeHtml(dict.clarifyDrawerTitle)}</strong>
            </span>
          </summary>
          <div class="dossier-drawer-body">
            <div class="job-grid">
              <div>
                <label class="field-label">${isId ? "Tujuan Percobaan" : "Experiment Objective"}</label>
                <input type="text" class="studio-input" data-cidx="${idx}" data-cfield="objective" value="${escapeHtml(job.objective)}" placeholder="${isId ? "mis. Menentukan konstanta waktu RC" : "e.g. Determine RC time constant"}" />
              </div>
              <div>
                <label class="field-label">${isId ? "Variabel Bebas &amp; Terikat" : "Independent &amp; Dependent Variables"}</label>
                <input type="text" class="studio-input" data-cidx="${idx}" data-cfield="variables" value="${escapeHtml(job.variables)}" placeholder="${isId ? "mis. Waktu t (s) vs Tegangan Vc (V)" : "e.g. Time t (s) vs Voltage Vc (V)"}" />
              </div>
              <div>
                <label class="field-label">${isId ? "Rumus / Tolok Ukur Teori" : "Theoretical Formula / Benchmark"}</label>
                <input type="text" class="studio-input" data-cidx="${idx}" data-cfield="formula" value="${escapeHtml(job.formula)}" placeholder="Vc(t) = Vs(1 - e^(-t/RC))" />
              </div>
              <div>
                <label class="field-label">Google Docs Scope-Lock (${isId ? "Opsional" : "Optional"})</label>
                <input type="text" class="studio-input" data-cidx="${idx}" data-cfield="target_chapter" value="${escapeHtml(job.target_chapter)}" placeholder="${isId ? "mis. BAB 5 (agar bab teman aman)" : "e.g. CHAPTER 5 (protects teammates' sections)"}" />
              </div>
            </div>
          </div>
        </details>
      `;
      container.appendChild(card);
    });

    container.querySelectorAll("[data-cfield]").forEach((inp) => {
      inp.addEventListener("input", (e) => {
        const i = Number(e.target.dataset.cidx);
        const f = e.target.dataset.cfield;
        state.jobs[i][f] = e.target.value;
        renderLiveMissionBar();
        syncRadnabotCue();
      });
    });
  }

  async function scanAllJobs() {
    const emptySlot = state.jobs.findIndex((j) => !j.source_path || !j.source_path.trim());
    if (emptySlot !== -1) {
      showToast(
        state.uiLang === "id"
          ? `Slot Laporan #${emptySlot + 1} belum memiliki path folder/ZIP. Klik 'Pilih Folder...', 'Pilih ZIP...', atau unggah berkas terlebih dahulu.`
          : `Report Slot #${emptySlot + 1} has no folder/ZIP path yet. Pick a folder/ZIP or upload files first.`,
        false
      );
      return;
    }
    const payload = {
      jobs: state.jobs.map((j, i) => ({
        job_id: `job-0${i + 1}`,
        title: j.title,
        source_path: j.source_path.trim(),
      })),
    };
    const { ok, data } = await safeFetchJson("/api/jobs/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!ok) return;
    data.jobs.forEach((scanned, idx) => {
      if (state.jobs[idx]) {
        state.jobs[idx].job_id = scanned.job_id;
        state.jobs[idx].scanResult = scanned;
      }
    });
    renderJobs();
    syncAssistantDrawer();
    showToast(
      state.uiLang === "id"
        ? `Berhasil memindai ${data.total_jobs} slot laporan (0 token LLM).`
        : `Successfully scanned ${data.total_jobs} report slot(s) (0 LLM tokens).`,
      true
    );
  }

  async function reloadAndCompile() {
    const wheel = el("reloadChamberImg");
    if (wheel) {
      wheel.classList.remove("spinning");
      void wheel.offsetWidth;
      wheel.classList.add("spinning");
    }

    const payload = {
      target_host: state.targetHost,
      language: el("reportLangSelect").value,
      outputs: getSelectedOutputs(),
      citation_rule: el("citationRuleSelect").value,
      confirmed_session_open: true,
      jobs: state.jobs.map((j, i) => ({
        job_id: `job-0${i + 1}`,
        title: j.title,
        mode: j.mode,
        template: j.template,
        source_path: j.source_path.trim() || null,
        output_dir: j.output_dir.trim() || null,
        target_chapter: j.target_chapter.trim() || null,
        lecturer_notes: (j.lecturer_notes || "").trim(),
        clarifications: {
          objective: j.objective,
          variables: j.variables,
          formula: j.formula,
        },
      })),
    };

    const { ok, data } = await safeFetchJson("/api/jobs/compile-prompt", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!ok) return;

    state.compiledPrompt = data.master_prompt;
    state.promptCopied = false;
    state.webBundleUrl = data.web_bundle_url;
    el("compiledPromptOutput").value = data.master_prompt;
    el("manifestSavedPath").textContent = data.web_bundle_url
      ? state.uiLang === "id"
        ? "Bundle Web AI siap diunduh"
        : "Web AI ZIP bundle ready"
      : `Manifest: ${data.manifest_path}`;
    el("compileStatusMsg").textContent =
      state.uiLang === "id"
        ? `Terkompilasi (${data.job_count} laporan • ${data.outputs.join("+").toUpperCase()}). Centang konfirmasi di bawah untuk menyalin.`
        : `Compiled (${data.job_count} report(s) • ${data.outputs.join("+").toUpperCase()}). Check confirmation below to copy.`;
    syncQaSuggestedPaths();
    syncActionButtons();
    showToast(
      state.uiLang === "id"
        ? "One-Shot Master Prompt berhasil dikompilasi!"
        : "One-Shot Master Prompt compiled successfully!",
      true
    );
  }

  async function refreshVerifiedStats() {
    const { ok, data } = await safeFetchJson("/api/stats");
    if (ok) {
      el("verifiedRunsBadge").textContent = `Verified: ${data.public_verified_count}+ Public • ${data.local_verified_reports} Local`;
    }
  }

  async function runVisualQa() {
    const payload = {
      pdf_path: el("qaPdfPath").value.trim() || null,
      docx_path: el("qaDocxPath").value.trim() || null,
      forbid_in_text_citations: el("qaForbidCite").checked,
      clean_hygiene: el("qaCleanHygiene").checked,
      topic: el("qaTopicInput").value.trim() || null,
      outputs: getSelectedOutputs(),
    };
    const { ok, data } = await safeFetchJson("/api/jobs/verify", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const box = el("qaResultBox");
    const shareBtn = el("btnShareShowcase");
    if (!ok) {
      shareBtn.classList.add("hidden");
      return;
    }
    state.qaCompleted = true;
    box.classList.remove("hidden");
    if (data.showcase_issue_url) {
      shareBtn.href = data.showcase_issue_url;
      shareBtn.classList.remove("hidden");
      await refreshVerifiedStats();
    } else {
      shareBtn.classList.add("hidden");
    }
    box.textContent = JSON.stringify(
      {
        passed: data.qa.passed,
        total_pages: data.qa.total_pages,
        docx_checks: data.qa.docx_checks,
        warnings: data.qa.warnings,
        hygiene_invisible_hits: data.hygiene ? data.hygiene.invisible_unicode_hits : 0,
      },
      null,
      2
    );
    const grid = el("qaPreviewGrid");
    grid.innerHTML = (data.preview_urls || [])
      .map((u) => `<img src="${escapeHtml(u)}?t=${Date.now()}" alt="Rendered Report Page Preview" loading="lazy" />`)
      .join("");
    syncAssistantDrawer();
  }

  function setBatchPreset(count) {
    while (state.jobs.length < count) {
      const n = state.jobs.length + 1;
      state.jobs.push({
        job_id: `job-0${n}`,
        title: `Laporan Praktikum 0${n}`,
        mode: "full",
        template: "academic-standard",
        source_path: state.samplePath || "",
        output_dir: "",
        target_chapter: "",
        lecturer_notes: "",
        objective: "",
        variables: "",
        formula: "",
        scanResult: null,
      });
    }
    if (state.jobs.length > count) state.jobs.length = count;
    el("batchCountSummary").textContent = `Aktif: ${state.jobs.length} slot laporan terisolasi.`;
    renderJobs();
    syncAssistantDrawer();
    showToast(`Antrean diatur ke ${state.jobs.length} slot laporan.`, true);
  }

  async function completeOnboarding(extraProfile = {}, launchTourAfter = false, destStep = 0) {
    try {
      localStorage.setItem("redocs_onboarding_done", "1");
    } catch (_) {}
    await safeFetchJson("/api/profile", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ onboarding_completed: true, workflow_mode: "engine-app", ...extraProfile }),
    });
    el("welcomeOverlay").classList.add("hidden");
    goToStep(destStep);
    if (launchTourAfter) {
      setTimeout(() => startTour(0), 260);
    }
  }

  document.addEventListener("DOMContentLoaded", async () => {
    if ("serviceWorker" in navigator) {
      navigator.serviceWorker.register("/sw.js").catch(() => null);
    }

    updateAdaptiveWarnings();
    goToStep(0);

    // Language switch (full bilingual sync across Briefing Hub, Mission Bar, Radnabot, Rail & Bottom Nav)
    el("btnUiId").addEventListener("click", () => {
      state.uiLang = "id";
      el("btnUiId").classList.add("active");
      el("btnUiEn").classList.remove("active");
      updateAdaptiveWarnings();
      if (state.tourActive) positionTourStep();
    });
    el("btnUiEn").addEventListener("click", () => {
      state.uiLang = "en";
      el("btnUiEn").classList.add("active");
      el("btnUiId").classList.remove("active");
      updateAdaptiveWarnings();
      if (state.tourActive) positionTourStep();
    });

    // Briefing Hub Quick-Route Cards & CTAs
    document.querySelectorAll("[data-hub-route]").forEach((card) => {
      card.addEventListener("click", () => selectQuickRoute(card.dataset.hubRoute));
    });
    if (el("btnHubStartMission")) {
      el("btnHubStartMission").addEventListener("click", () => goToStep(1));
    }
    if (el("btnHubGuidedTour")) {
      el("btnHubGuidedTour").addEventListener("click", () => {
        goToStep(1);
        setTimeout(() => startTour(0), 220);
      });
    }
    if (el("btnRailTour")) {
      el("btnRailTour").addEventListener("click", () => startTour(0));
    }

    // Host switch in Step 1 (stays synced with Hub route cards)
    [el("hostCliBtn"), el("hostWebBtn")].forEach((btn) => {
      btn.addEventListener("click", () => {
        selectQuickRoute(btn.dataset.host === "cli" ? "cli" : "web");
      });
    });

    // Output format checkboxes update Live Mission Bar & Radnabot
    document.querySelectorAll('input[name="outFmt"]').forEach((chk) => {
      chk.addEventListener("change", () => {
        renderLiveMissionBar();
        syncRadnabotCue();
      });
    });

    // Clickable Rail, Stepper, Milestones, Mobile Bottom Nav & Prev/Next Buttons
    document.querySelectorAll("[data-goto-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(Number(btn.dataset.gotoStep)));
    });
    document.querySelectorAll("[data-next-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(Number(btn.dataset.nextStep)));
    });
    document.querySelectorAll("[data-prev-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(Number(btn.dataset.prevStep)));
    });

    // QA path inputs update Mission 05 readiness live
    ["qaDocxPath", "qaPdfPath"].forEach((id) => {
      if (el(id)) {
        el(id).addEventListener("input", () => {
          renderLiveMissionBar();
          syncRadnabotCue();
        });
      }
    });

    // Assistant Dock (Radnabot) & Pop-up Tour Controls
    el("assistantFab").addEventListener("click", () => toggleAssistantDrawer());
    if (el("radnabotBubbleText")) {
      el("radnabotBubbleText").addEventListener("click", () => toggleAssistantDrawer(true));
    }
    if (el("btnDismissBubble")) {
      el("btnDismissBubble").addEventListener("click", () => {
        state.bubbleDismissedForKey = state.lastBubbleCueKey;
        if (el("radnabotBubble")) el("radnabotBubble").classList.add("hidden");
      });
    }
    el("btnCloseAssistant").addEventListener("click", () => toggleAssistantDrawer(false));
    el("btnOpenTourTop").addEventListener("click", () => startTour(0));
    el("btnStartSpotlightTour").addEventListener("click", () => startTour(0));
    if (el("btnTourCurrentStep")) {
      el("btnTourCurrentStep").addEventListener("click", startTourForCurrentStep);
    }
    el("btnTourClose").addEventListener("click", closeTour);
    el("btnTourSkip").addEventListener("click", closeTour);
    el("btnTourPrev").addEventListener("click", () => {
      if (state.tourIndex > 0) {
        state.tourIndex -= 1;
        positionTourStep();
      }
    });
    el("btnTourNext").addEventListener("click", () => {
      const steps = COPY[state.uiLang].tourSteps;
      if (state.tourIndex < steps.length - 1) {
        state.tourIndex += 1;
        positionTourStep();
      } else {
        closeTour();
        showToast(
          state.uiLang === "id"
            ? "Tur panduan selesai! Kamu siap menyusun laporan."
            : "Guided tour complete! You are ready to build your report.",
          true
        );
      }
    });
    window.addEventListener("resize", () => {
      if (state.tourActive) positionTourStep();
    });
    document.addEventListener("keydown", (e) => {
      if (!state.tourActive) return;
      if (e.key === "Escape") {
        closeTour();
      } else if (e.key === "ArrowRight") {
        e.preventDefault();
        el("btnTourNext").click();
      } else if (e.key === "ArrowLeft" && state.tourIndex > 0) {
        e.preventDefault();
        el("btnTourPrev").click();
      }
    });

    // First-Run Welcome Screen Interactions
    el("btnWelcomeNewUser").addEventListener("click", () => {
      el("welcomeChoiceView").classList.add("hidden");
      el("welcomeSetupView").classList.remove("hidden");
    });
    el("btnWelcomeBack").addEventListener("click", () => {
      el("welcomeSetupView").classList.add("hidden");
      el("welcomeChoiceView").classList.remove("hidden");
    });
    el("btnWelcomeExperienced").addEventListener("click", async () => {
      await completeOnboarding({}, false, 0);
    });
    el("btnWelcomeSaveStart").addEventListener("click", async () => {
      const chosenLang = el("welcomeLangSelect").value;
      const chosenHost = el("welcomeHostSelect").value;
      const shareOpt = el("welcomeShareTopics").checked;
      const autoTour = el("welcomeAutoTour") ? el("welcomeAutoTour").checked : true;
      el("reportLangSelect").value = chosenLang;
      selectQuickRoute(chosenHost === "cli" ? "cli" : "web");
      await completeOnboarding({ language: chosenLang, share_verified_topics: shareOpt }, autoTour, 1);
    });

    const replayWelcome = () => {
      toggleAssistantDrawer(false);
      closeTour();
      el("welcomeSetupView").classList.add("hidden");
      el("welcomeChoiceView").classList.remove("hidden");
      el("welcomeOverlay").classList.remove("hidden");
    };
    el("btnReplayWelcome").addEventListener("click", replayWelcome);
    if (el("btnReplayWelcomeFromAssistant")) {
      el("btnReplayWelcomeFromAssistant").addEventListener("click", replayWelcome);
    }

    // Core Controls
    el("btnPreset1").addEventListener("click", () => setBatchPreset(1));
    el("btnPreset3").addEventListener("click", () => setBatchPreset(3));
    el("btnAddJob").addEventListener("click", () => {
      if (state.jobs.length < 5) setBatchPreset(state.jobs.length + 1);
    });
    el("btnLoadSampleData").addEventListener("click", () => {
      if (!state.samplePath) return;
      state.jobs.forEach((j) => {
        if (!j.source_path) j.source_path = state.samplePath;
      });
      renderJobs();
      syncAssistantDrawer();
      showToast(
        state.uiLang === "id"
          ? "Contoh dataset RC Circuit dimuat — sekarang klik Pindai Semua Slot!"
          : "RC Circuit sample loaded — now click Scan All Slots!",
        true
      );
    });
    el("btnScanAll").addEventListener("click", scanAllJobs);
    if (el("customTplFile")) {
      el("customTplFile").addEventListener("change", (e) => {
        const f = e.target.files && e.target.files[0];
        if (el("lblPickTplFile")) {
          el("lblPickTplFile").textContent = f ? f.name : COPY[state.uiLang].customTplPick;
        }
      });
    }
    if (el("btnSaveCustomTpl")) {
      el("btnSaveCustomTpl").addEventListener("click", saveCustomTemplate);
    }
    el("btnReloadCompile").addEventListener("click", reloadAndCompile);
    el("confirmSessionOpen").addEventListener("change", syncActionButtons);
    el("btnCopyPrompt").addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(state.compiledPrompt);
        state.promptCopied = true;
        syncAssistantDrawer();
        showToast(
          state.uiLang === "id"
            ? "Master Prompt berhasil disalin ke clipboard!"
            : "Master Prompt copied to clipboard!",
          true
        );
      } catch (_) {
        state.promptCopied = true;
        el("compiledPromptOutput").select();
        syncAssistantDrawer();
        showToast("Tekan Ctrl+C / Cmd+C pada kotak teks untuk menyalin.", false);
      }
    });
    el("btnRunQa").addEventListener("click", runVisualQa);

    // Probe Health, Prerequisites & First-Run Onboarding State
    const { ok, data: h } = await safeFetchJson("/api/health");
    if (ok) {
      el("healthBadge").textContent = `Engine v${h.version}: Online`;
      if (h.lan_ip) {
        const portPart = window.location.port ? `:${window.location.port}` : "";
        const lanFull = `http://${h.lan_ip}${portPart}`;
        if (el("assistantAndroidUrl")) el("assistantAndroidUrl").textContent = lanFull;
        if (el("hubLanUrlChip")) el("hubLanUrlChip").textContent = lanFull;
      }
      const pre = h.prerequisites || {};
      state.hasPdfEngine = Boolean(pre.has_pdf_engine);
      state.samplePath = pre.sample_exists ? pre.sample_path : null;

      if (state.samplePath) {
        el("btnLoadSampleData").classList.remove("hidden");
        syncRadnabotCue();
      }

      if (state.hasPdfEngine) {
        el("pdfEngineBadge").textContent = `PDF: ${h.pdf_engine}`;
      } else {
        el("pdfEngineBadge").textContent = "PDF: Mode DOCX";
        const chkPdf = el("chkOutPdf");
        if (chkPdf) chkPdf.checked = false;
        const notice = el("prereqNoticeBox");
        notice.textContent =
          "Catatan Prasyarat: LibreOffice / WordCraft belum terdeteksi di perangkat ini. Format keluaran otomatis disesuaikan ke Word (.docx) agar bebas error.";
        notice.classList.remove("hidden");
      }

      let localDone = false;
      try {
        localDone = localStorage.getItem("redocs_onboarding_done") === "1";
      } catch (_) {}
      if (!h.onboarding_completed && !localDone) {
        el("welcomeOverlay").classList.remove("hidden");
      }
    } else {
      el("healthBadge").textContent = "Engine: Offline";
    }

    await refreshCustomTemplates();
    await refreshVerifiedStats();
  });
})();
