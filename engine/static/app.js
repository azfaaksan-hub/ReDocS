(() => {
  const COPY = {
    id: {
      heroTitle: "Susun laporan rapi, fokus satu tahap dalam sekali lihat.",
      heroSubtitle:
        "Pilih tahapan di bawah kapan saja untuk mengubah pengaturan. Asisten Panduan siap mengarahkan apa yang perlu diklik di setiap langkah.",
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
      assistantSub: "Panduan",
      assistantKicker: "RADNABOT · ASISTEN PANDUAN",
      radnabotTips: {
        1: "Hai! Aku Radnabot — di Step 1 pilih CLI atau Web AI & format file dulu ya!",
        2: "Step 2: Masukkan folder/ZIP praktikum atau simpan template dosen biar ga upload ulang!",
        3: "Step 3: Punya aturan khusus dari dosen? Tulis di Catatan Khusus Dosen ya!",
        4: "Step 4: Klik tombol RELOAD untuk merakit 1 Master Prompt siap tempel!",
        5: "Step 5: Jalankan VisualGuard QA & ingat cek ulang 10% terakhir sebelum kumpul!"
      },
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
      stageMeta: {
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
          ],
        },
        3: {
          name: "Klarifikasi",
          heading: "Klarifikasi Cerdas & Scope-Lock Google Docs",
          sub: "Isi panduan singkat hanya bila modul praktikum belum tersedia atau kamu mengerjakan satu bab di Google Docs kelompok.",
          short: "Panduan singkat & Scope Google Docs",
          desc: "Tahap opsional untuk mencegah AI menebak rumus atau variabel bila modul praktikum tidak disertakan. Jika kolaborasi di Google Docs, kamu juga bisa mengunci bab tertentu (mis. BAB 5).",
          nextHint: "Isi kolom jika perlu (atau biarkan kosong bila modul sudah lengkap) → klik Lanjut ke RELOAD Prompt.",
          checklist: [
            { label: "Isi klarifikasi singkat bila modul kosong", selector: "#clarificationsContainer" },
            { label: "Lanjut ke RELOAD Master Prompt (Step 4)", selector: '[data-step="3"] [data-next-step="4"]' },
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
          title: "Navigasi 5 Tahap (Bebas Diklik Kapan Saja)",
          body: "Seluruh alur disusun menjadi 5 tahap tenang agar tidak membingungkan. Kamu bebas klik nomor tahap mana saja untuk meninjau atau mengubah pengaturan.",
          hint: "Tip: Ikuti urutan 01 → 05 untuk pengalaman pertama yang paling mudah.",
        },
        {
          step: 1,
          selector: "#tourTargetHost",
          title: "Step 1A · Pilih Tempat AI Berjalan",
          body: "Pilih 'CLI / Local Agent' jika memakai agy, Claude Code, Codex, atau Cursor di komputer ini; atau 'Web AI Chat' jika memakai ChatGPT, Gemini, atau Claude di browser/HP.",
          hint: "Yang diklik: Pilih salah satu tombol CLI atau Web AI.",
        },
        {
          step: 1,
          selector: "#tourOutputFormats",
          title: "Step 1B · Pilih Format Keluaran Hemat Token",
          body: "Centang hanya format dokumen yang benar-benar dibutuhkan (Word, PDF, atau LaTeX) agar proses cepat dan hemat kuota token AI.",
          hint: "Yang diklik: Centang Word / PDF seperlunya, lalu lanjut ke Step 2.",
        },
        {
          step: 2,
          selector: "#jobsContainer",
          title: "Step 2A · Masukkan Folder atau ZIP Praktikum",
          body: "Klik 'Pilih Folder...', 'Pilih ZIP / File...', atau tarik foto alat ukur, CSV, dan modul praktikum langsung ke kotak unggah.",
          hint: "Yang diklik: Pilih sumber bukti (atau tombol 'Isi Contoh Dataset RC' untuk mencoba).",
        },
        {
          step: 2,
          selector: "#btnScanAll",
          title: "Step 2B · Pindai Semua Bukti (0 Token AI)",
          body: "Memindai seluruh berkas secara lokal tanpa memakan token LLM sekaligus menyaring duplikat foto secara otomatis.",
          hint: "Yang diklik: Klik 'Pindai Semua Slot (0 Token)'.",
        },
        {
          step: 3,
          selector: "#clarificationsContainer",
          title: "Step 3 · Klarifikasi Opsional & Scope Google Docs",
          body: "Jika modul praktikum belum ada, isi tujuan/rumus singkat agar AI tidak mengarang. Jika bekerja di Google Docs kelompok, isi bab yang ingin dikunci (mis. BAB 5).",
          hint: "Yang diklik: Isi bila perlu, atau langsung lanjut ke Step 4.",
        },
        {
          step: 4,
          selector: "#btnReloadCompile",
          title: "Step 4A · Kompilasi One-Shot Master Prompt",
          body: "Klik tombol RELOAD untuk menyatukan seluruh bukti dan aturan anti-fabrikasi menjadi 1 Master Prompt siap eksekusi.",
          hint: "Yang diklik: Klik 'RELOAD — Kompilasi One-Shot Master Prompt'.",
        },
        {
          step: 4,
          selector: "#preCopyGate",
          title: "Step 4B · Konfirmasi & Salin Master Prompt",
          body: "Centang kotak konfirmasi ini untuk mengaktifkan tombol 'Salin Master Prompt' (dan unduh ZIP bila memilih Web AI), lalu tempelkan ke AI Anda.",
          hint: "Yang diklik: Centang konfirmasi → klik 'Salin Master Prompt'.",
        },
        {
          step: 5,
          selector: "#btnRunQa",
          title: "Step 5 · Audit Akhir VisualGuard QA",
          body: "Setelah AI selesai membuat file Word/PDF, kembali ke tahap ini dan klik 'Jalankan Audit VisualGuard' untuk memeriksa kerapian halaman, caption, serta kebersihan metadata.",
          hint: "Tur selesai! Kamu bisa membuka kembali panduan ini kapan saja lewat tombol 'Panduan' atau 'Asisten Panduan'.",
        },
      ],
    },
    en: {
      heroTitle: "Craft publication-ready reports, one calm stage at a time.",
      heroSubtitle:
        "Jump to any stage below whenever you want to adjust settings. Your Guide Assistant explains each stage and highlights exactly what to click.",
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
      assistantSub: "Guide Bot",
      assistantKicker: "RADNABOT · GUIDE ASSISTANT",
      radnabotTips: {
        1: "Hi! I'm Radnabot — pick CLI or Web AI & your output formats here!",
        2: "Stage 2: Drop your lab folder/ZIP or save your lecturer's .docx template once!",
        3: "Stage 3: Have special lecturer rules? Add them in Lecturer Notes!",
        4: "Stage 4: Click RELOAD to compile your ready-to-paste Master Prompt!",
        5: "Stage 5: Run VisualGuard QA & always review the final 10% yourself!"
      },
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
      stageMeta: {
        1: {
          name: "Target & Formats",
          heading: "AI Host & Output Formats",
          sub: "Choose where your AI runs, report language, batch count, and only the file formats you need.",
          short: "Set AI host & output files",
          desc: "Tell ReDocS whether your report will be generated by a local CLI Agent or Web AI Chat (ChatGPT/Gemini/Claude), and pick only required formats (Word/PDF/LaTeX) to save tokens.",
          nextHint: "Pick Target AI Host → check your desired output formats → click Continue to Step 2.",
          checklist: [
            { label: "Choose Target AI Host (CLI or Web AI)", selector: "#tourTargetHost" },
            { label: "Select Output Formats (Word / PDF / LaTeX)", selector: "#tourOutputFormats" },
            { label: "Continue to Step 2", selector: "#btnStep1Next" },
          ],
        },
        2: {
          name: "Evidence & Folders",
          heading: "Practical Evidence Source & Output Folder",
          sub: "Point to a folder/ZIP of instrument photos, CSVs, WhatsApp chats, manuals, or templates and scan with 0 LLM tokens.",
          short: "Add photos, CSVs, or ZIP",
          desc: "Locally inspects your practical folder or ZIP archive with zero AI tokens, removes SHA-256 duplicates, and detects whether manuals or templates are missing.",
          nextHint: "Pick a Folder / ZIP (or drag files into the dropzone, or load the RC sample) → click Scan All Slots.",
          checklist: [
            { label: "Pick Folder / ZIP or drag files into the dropzone", selector: "#jobsContainer" },
            { label: "Click Scan All Slots (0 Token)", selector: "#btnScanAll" },
          ],
        },
        3: {
          name: "Clarifications",
          heading: "Smart Clarifications & Google Docs Scope-Lock",
          sub: "Add brief guidance only if no lab manual is attached or when locking a single chapter in a shared Google Doc.",
          short: "Optional notes & Google Docs scope",
          desc: "Optional stage that prevents the AI from guessing formulas or variables when a lab manual is absent, and lets you lock edits to one chapter (e.g. CHAPTER 5) in collaborative Google Docs.",
          nextHint: "Fill fields only if needed (leave blank if manual is complete) → click Continue to RELOAD Prompt.",
          checklist: [
            { label: "Fill brief clarifications if manual is missing", selector: "#clarificationsContainer" },
            { label: "Continue to RELOAD Prompt (Step 4)", selector: '[data-step="3"] [data-next-step="4"]' },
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
          title: "5-Stage Interactive Navigation",
          body: "Your workflow is organized into 5 calm stages. Click any stage number anytime to review or tweak settings without losing progress.",
          hint: "Tip: Follow 01 → 05 in order for your first report.",
        },
        {
          step: 1,
          selector: "#tourTargetHost",
          title: "Step 1A · Choose Where Your AI Runs",
          body: "Select 'CLI / Local Agent' for agy, Claude Code, Codex, or Cursor on this computer, or 'Web AI Chat' for ChatGPT, Gemini, or Claude in a browser or phone.",
          hint: "What to click: Pick either CLI or Web AI.",
        },
        {
          step: 1,
          selector: "#tourOutputFormats",
          title: "Step 1B · Pick Token-Saving Output Formats",
          body: "Check only the document formats you actually need (Word, PDF, or LaTeX) to keep generation fast and token-lean.",
          hint: "What to click: Select your formats, then continue to Step 2.",
        },
        {
          step: 2,
          selector: "#jobsContainer",
          title: "Step 2A · Add Your Practical Folder or ZIP",
          body: "Pick a folder/ZIP or drag-and-drop oscilloscope photos, CSV tables, and lab manuals directly into the upload box.",
          hint: "What to click: Choose your source files (or load the RC Circuit sample).",
        },
        {
          step: 2,
          selector: "#btnScanAll",
          title: "Step 2B · Scan All Evidence (0 AI Tokens)",
          body: "Scans every file locally with zero LLM tokens and automatically filters out duplicate photos.",
          hint: "What to click: Click 'Pindai Semua Slot (0 Token)'.",
        },
        {
          step: 3,
          selector: "#clarificationsContainer",
          title: "Step 3 · Optional Clarifications & Scope-Lock",
          body: "Provide brief objectives or formulas if no lab manual was included, or lock a specific Google Docs chapter so teammates' work stays untouched.",
          hint: "What to click: Fill only if needed, then proceed to Step 4.",
        },
        {
          step: 4,
          selector: "#btnReloadCompile",
          title: "Step 4A · Compile One-Shot Master Prompt",
          body: "Click RELOAD to package your evidence ledger and zero-fabrication rules into 1 ready-to-run Master Prompt.",
          hint: "What to click: Click the RELOAD button.",
        },
        {
          step: 4,
          selector: "#preCopyGate",
          title: "Step 4B · Confirm & Copy Master Prompt",
          body: "Check the confirmation box to unlock 'Copy Master Prompt' (and the ZIP bundle in Web AI mode), then paste it into your AI.",
          hint: "What to click: Check confirmation → click Copy Master Prompt.",
        },
        {
          step: 5,
          selector: "#btnRunQa",
          title: "Step 5 · Final VisualGuard QA Audit",
          body: "After your AI produces the DOCX/PDF report, return here and run VisualGuard QA to verify layout balance, captions, and clean metadata.",
          hint: "Tour complete! Reopen guidance anytime via 'Guide' or 'Guide Assistant'.",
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
    currentStep: 1,
    visitedSteps: new Set([1]),
    targetHost: "cli",
    compiledPrompt: "",
    webBundleUrl: null,
    samplePath: null,
    hasPdfEngine: true,
    tourActive: false,
    tourIndex: 0,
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
    node.scrollIntoView({ behavior: "smooth", block: "center" });
    node.classList.remove("spotlight-ping");
    void node.offsetWidth;
    node.classList.add("spotlight-ping");
    setTimeout(() => node.classList.remove("spotlight-ping"), 2400);
  }

  function syncStageExplainersAndLabels() {
    const dict = COPY[state.uiLang];
    if (el("heroTitle")) el("heroTitle").textContent = dict.heroTitle;
    if (el("heroSubtitle")) el("heroSubtitle").textContent = dict.heroSubtitle;
    if (el("lblGuideBtn")) el("lblGuideBtn").textContent = dict.guideBtn;
    if (el("lblAssistantFab")) el("lblAssistantFab").textContent = dict.assistantFab;
    if (el("lblAssistantSub")) el("lblAssistantSub").textContent = dict.assistantSub;
    if (el("assistantSubhead")) el("assistantSubhead").textContent = dict.assistantSubhead;
    if (el("btnTourCurrentStep")) el("btnTourCurrentStep").textContent = dict.btnTourCurrent;
    if (el("btnStartSpotlightTour")) el("btnStartSpotlightTour").textContent = dict.btnTourFull;
    if (el("btnReplayWelcomeFromAssistant")) el("btnReplayWelcomeFromAssistant").textContent = dict.btnReplayShort;
    if (el("btnReplayWelcome")) el("btnReplayWelcome").textContent = dict.btnReplayFooter;
    if (el("assistantAndroidTitle")) el("assistantAndroidTitle").textContent = dict.androidBoxTitle;
    if (el("assistantAndroidHint")) el("assistantAndroidHint").textContent = dict.androidBoxHint;
    if (el("customTplHeading")) el("customTplHeading").textContent = dict.customTplHeading;
    if (el("customTplDesc")) el("customTplDesc").textContent = dict.customTplDesc;
    if (el("customTplName")) el("customTplName").placeholder = dict.customTplPlaceholder;
    if (el("lblPickTplFile") && (!el("customTplFile") || !el("customTplFile").files.length)) {
      el("lblPickTplFile").textContent = dict.customTplPick;
    }
    if (el("btnSaveCustomTpl")) el("btnSaveCustomTpl").textContent = dict.customTplSave;
    if (el("qaNinetyTenText")) el("qaNinetyTenText").innerHTML = dict.ninetyTenHtml;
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
    const meta = dict.stageMeta[state.currentStep] || dict.stageMeta[1];
    const numStr = String(state.currentStep).padStart(2, "0");

    if (el("chamberStepLabel")) el("chamberStepLabel").textContent = `${dict.chamberPrefix} ${numStr} / 05`;
    if (el("chamberStepName")) el("chamberStepName").textContent = meta.name;
    if (el("chamberStepShort")) el("chamberStepShort").textContent = meta.short;

    const stageWord = state.uiLang === "id" ? "Tahap" : "Stage";
    if (el("assistantStageHeading")) el("assistantStageHeading").textContent = `${stageWord} ${numStr} · ${meta.name}`;
    if (el("assistantStageDesc")) el("assistantStageDesc").textContent = meta.desc;
    if (el("radnabotBubbleText") && dict.radnabotTips) {
      el("radnabotBubbleText").textContent = dict.radnabotTips[state.currentStep] || dict.radnabotTips[1];
    }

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
          if (window.innerWidth <= 680) toggleAssistantDrawer(false);
          highlightElement(btn.dataset.highlight);
        });
      });
    }
  }

  function goToStep(stepNum) {
    const prev = state.currentStep;
    const target = Math.min(5, Math.max(1, Number(stepNum) || 1));
    const dirClass = target >= prev ? "dir-next" : "dir-prev";

    state.currentStep = target;
    state.visitedSteps.add(target);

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

    document.querySelectorAll(".stepper-btn").forEach((btn) => {
      const s = Number(btn.dataset.gotoStep);
      btn.classList.toggle("active", s === target);
      btn.classList.toggle("completed", state.visitedSteps.has(s) && s !== target);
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
    syncAssistantDrawer();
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

      const isMobile = window.innerWidth <= 680;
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
    state.tourActive = true;
    state.tourIndex = Math.max(0, startIndex);
    toggleAssistantDrawer(false);
    el("assistantTourOverlay").classList.remove("hidden");
    positionTourStep();
  }

  function startTourForCurrentStep() {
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
    el("activeTargetBadge").textContent = isWeb ? "Target: Web AI Chat (+ZIP)" : "Target: CLI Local Agent";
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
          <span>${escapeHtml(t.name)}</span>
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
    renderSavedTemplateChips();
    renderJobs();
    showToast(`Template '${data.template.name}' tersimpan dan siap dipilih kapan saja!`, true);
  }

  function renderJobs() {
    const container = el("jobsContainer");
    container.innerHTML = "";
    state.jobs.forEach((job, idx) => {
      const card = document.createElement("div");
      card.className = "job-card";
      const scan = job.scanResult;
      const missing = scan ? scan.missing_recommended || [] : [];
      const pillsHtml = scan
        ? `<div class="scan-pills">
            <span class="stat-pill">Used: ${Number(scan.counts.used_items) || 0}</span>
            <span class="stat-pill">Foto: ${Number(scan.counts.images) || 0}</span>
            <span class="stat-pill">Data/CSV: ${Number(scan.counts.data_files) || 0}</span>
            <span class="stat-pill">Dokumen: ${Number(scan.counts.documents) || 0}</span>
            <span class="stat-pill">Duplikat Dibuang: ${Number(scan.counts.duplicates) || 0}</span>
            ${missing.map((m) => `<span class="stat-pill warn">Perlu Cek di Step 3: ${escapeHtml(m)}</span>`).join("")}
          </div>`
        : "";

      card.innerHTML = `
        <div class="job-card-head">
          <span class="job-badge">${escapeHtml(job.job_id.toUpperCase())} · SLOT LAPORAN #${idx + 1}</span>
          ${state.jobs.length > 1 ? `<button type="button" class="mini-btn" data-remove="${idx}">Hapus</button>` : ""}
        </div>
        <div class="job-grid">
          <div>
            <label class="field-label">Judul Praktikum / KTI</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="title" value="${escapeHtml(job.title)}" />
          </div>
          <div>
            <label class="field-label">Mode Dokumen</label>
            <select class="studio-input" data-idx="${idx}" data-field="mode">
              <option value="full" ${job.mode === "full" ? "selected" : ""}>Full Lab Report (Laprak Lengkap)</option>
              <option value="prelab" ${job.mode === "prelab" ? "selected" : ""}>Pre-Lab / Laporan Sementara (Lapsem)</option>
              <option value="kti" ${job.mode === "kti" ? "selected" : ""}>Scientific Paper (KTI)</option>
            </select>
          </div>
          <div>
            <label class="field-label">Template Acuan / Fallback</label>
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
            <label class="field-label">Sumber Bukti (Folder / File .ZIP Dituju)</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="source_path" value="${escapeHtml(job.source_path)}" placeholder="Klik Pilih Folder / Pilih ZIP atau tarik berkas ke bawah..." />
            <div class="picker-row">
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="folder">Pilih Folder...</button>
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="zip">Pilih ZIP / File...</button>
            </div>
          </div>
          <div>
            <label class="field-label">Folder Tujuan Output (Tempat Simpan Hasil)</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="output_dir" value="${escapeHtml(job.output_dir)}" placeholder="Opsional: pilih folder simpan hasil laporan..." />
            <div class="picker-row">
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="output_dir">Pilih Tujuan...</button>
              <button type="button" class="mini-btn" data-open-idx="${idx}">Buka Folder</button>
            </div>
          </div>
        </div>

        <div class="file-drop-zone" data-drop-idx="${idx}">
          <span class="drop-hint">Tarik &amp; lepas <strong>.ZIP</strong> atau banyak berkas sekaligus (Foto, CSV, Modul PDF, Template DOCX) ke sini</span>
          <div>
            <input type="file" id="multiFileInp_${idx}" class="hidden" multiple accept=".zip,.png,.jpg,.jpeg,.webp,.csv,.tsv,.xlsx,.pdf,.docx,.md,.mp4" data-multi-idx="${idx}" />
            <label for="multiFileInp_${idx}" class="mini-btn" style="display:inline-flex; align-items:center;">Unggah Multi-Berkas / ZIP</label>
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
        if (f === "output_dir") syncQaSuggestedPaths();
      });
    });

    container.querySelectorAll("[data-remove]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.jobs.splice(Number(btn.dataset.remove), 1);
        el("batchCountSummary").textContent = `Aktif: ${state.jobs.length} slot laporan terisolasi.`;
        renderJobs();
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
    container.innerHTML = "";
    state.jobs.forEach((job, idx) => {
      const scan = job.scanResult;
      const missing = scan ? scan.missing_recommended || [] : [];
      const card = document.createElement("div");
      card.className = "job-card";
      const statusHint = missing.includes("lab_module")
        ? `<span class="stat-pill warn">Modul praktikum belum terdeteksi — disarankan isi panduan singkat</span>`
        : `<span class="stat-pill">Opsional (isi hanya bila ada instruksi khusus dosen)</span>`;

      card.innerHTML = `
        <div class="job-card-head">
          <span class="job-badge">${escapeHtml(job.job_id.toUpperCase())} · ${escapeHtml(job.title)}</span>
          ${statusHint}
        </div>
        <div class="job-grid">
          <div>
            <label class="field-label">Tujuan Percobaan</label>
            <input type="text" class="studio-input" data-cidx="${idx}" data-cfield="objective" value="${escapeHtml(job.objective)}" placeholder="mis. Menentukan konstanta waktu RC" />
          </div>
          <div>
            <label class="field-label">Variabel Bebas &amp; Terikat</label>
            <input type="text" class="studio-input" data-cidx="${idx}" data-cfield="variables" value="${escapeHtml(job.variables)}" placeholder="mis. Waktu t (s) vs Tegangan Vc (V)" />
          </div>
          <div>
            <label class="field-label">Rumus / Tolok Ukur Teori</label>
            <input type="text" class="studio-input" data-cidx="${idx}" data-cfield="formula" value="${escapeHtml(job.formula)}" placeholder="mis. Vc(t) = Vs(1 - e^(-t/RC))" />
          </div>
          <div>
            <label class="field-label">Google Docs Scope-Lock (Opsional)</label>
            <input type="text" class="studio-input" data-cidx="${idx}" data-cfield="target_chapter" value="${escapeHtml(job.target_chapter)}" placeholder="mis. BAB 5 (agar bab teman tidak tersentuh)" />
          </div>
        </div>
        <div class="lecturer-notes-wrap">
          <label class="field-label">${escapeHtml(COPY[state.uiLang].lecturerNotesLabel)}</label>
          <textarea class="studio-input lecturer-notes-area" rows="2" data-cidx="${idx}" data-cfield="lecturer_notes" placeholder="${escapeHtml(COPY[state.uiLang].lecturerNotesPlaceholder)}">${escapeHtml(job.lecturer_notes || "")}</textarea>
        </div>
      `;
      container.appendChild(card);
    });

    container.querySelectorAll("[data-cfield]").forEach((inp) => {
      inp.addEventListener("input", (e) => {
        const i = Number(e.target.dataset.cidx);
        const f = e.target.dataset.cfield;
        state.jobs[i][f] = e.target.value;
      });
    });
  }

  function getSelectedOutputs() {
    const vals = Array.from(document.querySelectorAll('input[name="outFmt"]:checked')).map((c) => c.value);
    return vals.length ? vals : ["docx"];
  }

  async function scanAllJobs() {
    const emptySlot = state.jobs.findIndex((j) => !j.source_path || !j.source_path.trim());
    if (emptySlot !== -1) {
      showToast(
        `Slot Laporan #${emptySlot + 1} belum memiliki path folder/ZIP. Klik 'Pilih Folder...', 'Pilih ZIP...', atau unggah berkas terlebih dahulu.`,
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
    showToast(`Berhasil memindai ${data.total_jobs} slot laporan (0 token LLM).`, true);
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
    state.webBundleUrl = data.web_bundle_url;
    el("compiledPromptOutput").value = data.master_prompt;
    el("manifestSavedPath").textContent = data.web_bundle_url
      ? "Bundle Web AI siap diunduh"
      : `Manifest: ${data.manifest_path}`;
    el("compileStatusMsg").textContent = `Terkompilasi (${data.job_count} laporan • ${data.outputs.join("+").toUpperCase()}). Centang konfirmasi di bawah untuk menyalin.`;
    syncQaSuggestedPaths();
    syncActionButtons();
    showToast("One-Shot Master Prompt berhasil dikompilasi!", true);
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
    showToast(`Antrean diatur ke ${state.jobs.length} slot laporan.`, true);
  }

  async function completeOnboarding(extraProfile = {}, launchTourAfter = false) {
    try {
      localStorage.setItem("redocs_onboarding_done", "1");
    } catch (_) {}
    await safeFetchJson("/api/profile", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ onboarding_completed: true, workflow_mode: "engine-app", ...extraProfile }),
    });
    el("welcomeOverlay").classList.add("hidden");
    goToStep(1);
    if (launchTourAfter) {
      setTimeout(() => startTour(0), 260);
    }
  }

  document.addEventListener("DOMContentLoaded", async () => {
    if ("serviceWorker" in navigator) {
      navigator.serviceWorker.register("/sw.js").catch(() => null);
    }

    updateAdaptiveWarnings();
    goToStep(1);

    // Language switch (full bilingual sync across explainers, assistant, hero, stepper & tour)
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

    // Host switch
    [el("hostCliBtn"), el("hostWebBtn")].forEach((btn) => {
      btn.addEventListener("click", () => {
        state.targetHost = btn.dataset.host;
        el("hostCliBtn").classList.toggle("active", state.targetHost === "cli");
        el("hostWebBtn").classList.toggle("active", state.targetHost === "web");
        updateAdaptiveWarnings();
      });
    });

    // Clickable Stepper Bar + Prev/Next Buttons
    document.querySelectorAll("[data-goto-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(btn.dataset.gotoStep));
    });
    document.querySelectorAll("[data-next-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(btn.dataset.nextStep));
    });
    document.querySelectorAll("[data-prev-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(btn.dataset.prevStep));
    });
    document.querySelectorAll("[data-open-assistant]").forEach((btn) => {
      btn.addEventListener("click", () => toggleAssistantDrawer(true));
    });

    // Assistant Dock (Radnabot) & Pop-up Tour Controls
    el("assistantFab").addEventListener("click", () => toggleAssistantDrawer());
    if (el("radnabotBubbleText")) {
      el("radnabotBubbleText").addEventListener("click", () => toggleAssistantDrawer(true));
    }
    if (el("btnDismissBubble")) {
      el("btnDismissBubble").addEventListener("click", () => {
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
      await completeOnboarding({}, false);
    });
    el("btnWelcomeSaveStart").addEventListener("click", async () => {
      const chosenLang = el("welcomeLangSelect").value;
      const chosenHost = el("welcomeHostSelect").value;
      const shareOpt = el("welcomeShareTopics").checked;
      const autoTour = el("welcomeAutoTour") ? el("welcomeAutoTour").checked : true;
      el("reportLangSelect").value = chosenLang;
      state.targetHost = chosenHost;
      el("hostCliBtn").classList.toggle("active", chosenHost === "cli");
      el("hostWebBtn").classList.toggle("active", chosenHost === "web");
      updateAdaptiveWarnings();
      await completeOnboarding({ language: chosenLang, share_verified_topics: shareOpt }, autoTour);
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
      showToast("Contoh dataset RC Circuit berhasil dimuat.", true);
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
        showToast("Master Prompt berhasil disalin ke clipboard!", true);
      } catch (_) {
        el("compiledPromptOutput").select();
        showToast("Tekan Ctrl+C / Cmd+C pada kotak teks untuk menyalin.", false);
      }
    });
    el("btnRunQa").addEventListener("click", runVisualQa);

    // Probe Health, Prerequisites & First-Run Onboarding State
    const { ok, data: h } = await safeFetchJson("/api/health");
    if (ok) {
      el("healthBadge").textContent = `Engine v${h.version}: Online`;
      if (h.lan_ip && el("assistantAndroidUrl")) {
        const portPart = window.location.port ? `:${window.location.port}` : "";
        el("assistantAndroidUrl").textContent = `http://${h.lan_ip}${portPart}`;
      }
      const pre = h.prerequisites || {};
      state.hasPdfEngine = Boolean(pre.has_pdf_engine);
      state.samplePath = pre.sample_exists ? pre.sample_path : null;

      if (state.samplePath) {
        el("btnLoadSampleData").classList.remove("hidden");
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
