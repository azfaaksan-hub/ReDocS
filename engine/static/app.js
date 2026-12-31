(() => {
  const COPY = {
    id: {
      cliTopWarn:
        "Jangan tutup AI / CLI yang sedang aktif. ReDocS Engine hanya memindai berkas dan menyusun Master Prompt siap pakai — tempelkan hasil prompt ke AI/CLI Anda untuk membuat laporan.",
      webTopWarn:
        "Jangan tutup tab AI Web Anda. Unduh redocs_web_bundle.zip, unggah ke tab AI Web (ChatGPT / Claude / Gemini), lalu tempelkan Master Prompt dari Engine ini.",
      cliConfirm: "Saya paham — sesi AI/CLI saya masih terbuka dan siap menerima Master Prompt.",
      webConfirm: "Saya paham — tab AI Web terbuka & siap unggah redocs_web_bundle.zip.",
      cliHelper: "Mode CLI memakai path sumber & folder tujuan output lokal langsung via job_manifest.json.",
      webHelper: "Mode Web AI otomatis memaketkan redocs_web_bundle.zip ringan dan menghapus seluruh path lokal.",
    },
    en: {
      cliTopWarn:
        "Keep your active AI / CLI session open. ReDocS Engine only scans local files and compiles a ready-to-run Master Prompt — paste its output into your open AI/CLI to generate the report.",
      webTopWarn:
        "Keep your Web AI tab open. Download redocs_web_bundle.zip, upload it to your Web AI chat, then paste this compiled Master Prompt.",
      cliConfirm: "Got it — my AI/CLI session is still open and ready for the Master Prompt.",
      webConfirm: "Got it — Web AI tab is open and ready for redocs_web_bundle.zip.",
      cliHelper: "CLI mode routes verified local source & target output_dir paths directly via job_manifest.json.",
      webHelper: "Web AI mode packages a lean redocs_web_bundle.zip with zero local filesystem paths.",
    },
  };

  const state = {
    uiLang: "id",
    targetHost: "cli",
    compiledPrompt: "",
    webBundleUrl: null,
    jobs: [
      {
        job_id: "job-01",
        title: "Laporan Praktikum 01",
        mode: "full",
        template: "academic-standard",
        source_path: "examples/sample-rc-circuit/data",
        output_dir: "",
        target_chapter: "",
        objective: "",
        variables: "",
        formula: "",
        scanResult: null,
      },
    ],
  };

  const el = (id) => document.getElementById(id);

  function setChamberArmed(num, armed) {
    const node = document.querySelector(`.chamber-slot[data-chamber="${num}"]`);
    if (node) node.classList.toggle("armed", Boolean(armed));
  }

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
    el("topWarningText").textContent = isWeb ? dict.webTopWarn : dict.cliTopWarn;
    el("gateWarningText").textContent = isWeb ? dict.webTopWarn : dict.cliTopWarn;
    el("confirmCheckboxLabel").textContent = isWeb ? dict.webConfirm : dict.cliConfirm;
    el("hostHelperNote").textContent = isWeb ? dict.webHelper : dict.cliHelper;
    el("activeTargetBadge").textContent = isWeb ? "Target: Web AI Chat (+ZIP Bundle)" : "Target: CLI Local Agent";
    el("confirmSessionOpen").checked = false;
    syncActionButtons();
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
    el("compileStatusMsg").textContent = `Mengunggah & memindai ${fileList.length} berkas untuk ${state.jobs[idx].job_id}...`;
    const res = await fetch("/api/jobs/upload-files", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) {
      el("compileStatusMsg").textContent = `Gagal unggah: ${data.detail || "Periksa berkas"}`;
      return;
    }
    state.jobs[idx].scanResult = data.jobs[0];
    state.jobs[idx].source_path = data.jobs[0].scanned_dir;
    setChamberArmed(2, true);
    setChamberArmed(3, true);
    renderJobs();
    el("compileStatusMsg").textContent = `Berhasil memindai ${fileList.length} berkas ke ${state.jobs[idx].job_id}.`;
  }

  async function triggerNativePicker(idx, mode) {
    const cur = mode === "output_dir" ? state.jobs[idx].output_dir : state.jobs[idx].source_path;
    const res = await fetch("/api/system/pick-path", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mode, initial_dir: cur || null }),
    });
    const data = await res.json();
    if (!res.ok) {
      el("compileStatusMsg").textContent = `Dialog OS tidak tersedia: ${data.detail || "Ketik path atau tarik berkas"}`;
      return;
    }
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
      el("compileStatusMsg").textContent = "Pilih atau isi Folder Tujuan Output terlebih dahulu.";
      return;
    }
    const res = await fetch("/api/system/open-folder", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: target }),
    });
    if (!res.ok) {
      const err = await res.json();
      el("compileStatusMsg").textContent = `Gagal buka folder: ${err.detail || target}`;
    }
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
            <span class="stat-pill">Used: ${scan.counts.used_items}</span>
            <span class="stat-pill">Foto: ${scan.counts.images}</span>
            <span class="stat-pill">Data/CSV: ${scan.counts.data_files}</span>
            <span class="stat-pill">Dokumen: ${scan.counts.documents}</span>
            <span class="stat-pill">Duplikat Dibuang: ${scan.counts.duplicates}</span>
            ${missing.map((m) => `<span class="stat-pill warn">Missing: ${m}</span>`).join("")}
          </div>`
        : "";

      const openAttr = missing.length > 0 ? "open" : "";
      card.innerHTML = `
        <div class="job-card-head">
          <span class="job-badge">[${job.job_id.toUpperCase()}] SLOT LAPORAN #${idx + 1}</span>
          ${state.jobs.length > 1 ? `<button type="button" class="chip-btn" data-remove="${idx}">Hapus</button>` : ""}
        </div>
        <div class="job-grid">
          <div>
            <label class="field-label">Judul Praktikum / KTI</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="title" value="${job.title}" />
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
              <option value="academic-standard" ${job.template === "academic-standard" ? "selected" : ""}>Academic Standard (TNR 12pt)</option>
              <option value="compact-engineering" ${job.template === "compact-engineering" ? "selected" : ""}>Compact Engineering (Arial 10pt)</option>
              <option value="kti-paper" ${job.template === "kti-paper" ? "selected" : ""}>KTI Paper (IMRAD)</option>
              <option value="prelab-worksheet" ${job.template === "prelab-worksheet" ? "selected" : ""}>Pre-Lab Worksheet (Tabel Kosong)</option>
            </select>
          </div>
          <div>
            <label class="field-label">Google Docs Scope-Lock (Opsional)</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="target_chapter" value="${job.target_chapter}" placeholder="mis. BAB 5 (kosongkan jika bukan GDocs)" />
          </div>
        </div>

        <div class="job-grid" style="margin-top:0.85rem;">
          <div>
            <label class="field-label">Sumber Bukti (Folder / File .ZIP Dituju)</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="source_path" value="${job.source_path}" placeholder="Pilih folder / arsip .zip praktikum..." />
            <div class="picker-row">
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="folder">Pilih Folder...</button>
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="zip">Pilih ZIP / File...</button>
            </div>
          </div>
          <div>
            <label class="field-label">Folder Tujuan Output (Tempat Simpan Hasil)</label>
            <input type="text" class="studio-input" data-idx="${idx}" data-field="output_dir" value="${job.output_dir}" placeholder="Opsional: pilih folder simpan hasil laporan..." />
            <div class="picker-row">
              <button type="button" class="mini-btn" data-pick-idx="${idx}" data-pick-mode="output_dir">Pilih Tujuan...</button>
              <button type="button" class="mini-btn" data-open-idx="${idx}">Buka Folder</button>
            </div>
          </div>
        </div>

        <div class="file-drop-zone" data-drop-idx="${idx}">
          <span class="drop-hint">Tarik &amp; lepas <strong>.ZIP</strong> atau banyak berkas sekaligus (Foto, CSV, Modul PDF, Template DOCX) ke kotak ini</span>
          <div>
            <input type="file" id="multiFileInp_${idx}" class="hidden" multiple accept=".zip,.png,.jpg,.jpeg,.webp,.csv,.tsv,.xlsx,.pdf,.docx,.md,.mp4" data-multi-idx="${idx}" />
            <label for="multiFileInp_${idx}" class="mini-btn" style="display:inline-flex; align-items:center;">Unggah Multi-Berkas / ZIP</label>
          </div>
        </div>

        ${pillsHtml}
        <details class="clarify-drawer" ${openAttr}>
          <summary>Laci Klarifikasi Cerdas (Isi bila tidak ada modul praktikum / aturan khusus)</summary>
          <div class="job-grid" style="margin-top:0.75rem;">
            <div>
              <label class="field-label">Tujuan Percobaan</label>
              <input type="text" class="studio-input" data-idx="${idx}" data-field="objective" value="${job.objective}" placeholder="mis. Menentukan konstanta waktu RC" />
            </div>
            <div>
              <label class="field-label">Variabel Bebas &amp; Terikat</label>
              <input type="text" class="studio-input" data-idx="${idx}" data-field="variables" value="${job.variables}" placeholder="mis. Waktu t (s) vs Tegangan Vc (V)" />
            </div>
            <div>
              <label class="field-label">Rumus / Tolok Ukur Teori</label>
              <input type="text" class="studio-input" data-idx="${idx}" data-field="formula" value="${job.formula}" placeholder="mis. Vc(t) = Vs(1 - e^(-t/RC))" />
            </div>
          </div>
        </details>
      `;
      container.appendChild(card);
    });

    container.querySelectorAll("[data-field]").forEach((inp) => {
      inp.addEventListener("input", (e) => {
        const i = Number(e.target.dataset.idx);
        const f = e.target.dataset.field;
        state.jobs[i][f] = e.target.value;
        if (f === "target_chapter") {
          setChamberArmed(6, state.jobs.some((j) => j.target_chapter.trim().length > 0));
        }
        if (f === "output_dir") {
          syncQaSuggestedPaths();
        }
      });
    });

    container.querySelectorAll("[data-remove]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.jobs.splice(Number(btn.dataset.remove), 1);
        renderJobs();
      });
    });

    container.querySelectorAll("[data-pick-idx]").forEach((btn) => {
      btn.addEventListener("click", () => {
        triggerNativePicker(Number(btn.dataset.pickIdx), btn.dataset.pickMode);
      });
    });

    container.querySelectorAll("[data-open-idx]").forEach((btn) => {
      btn.addEventListener("click", () => triggerOpenFolder(Number(btn.dataset.openIdx)));
    });

    container.querySelectorAll("[data-multi-idx]").forEach((fInp) => {
      fInp.addEventListener("change", (e) => {
        uploadJobFiles(Number(e.target.dataset.multiIdx), e.target.files);
      });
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

  function getSelectedOutputs() {
    const vals = Array.from(document.querySelectorAll('input[name="outFmt"]:checked')).map((c) => c.value);
    return vals.length ? vals : ["docx"];
  }

  async function scanAllJobs() {
    const payload = {
      jobs: state.jobs.map((j, i) => ({
        job_id: `job-0${i + 1}`,
        title: j.title,
        source_path: j.source_path,
      })),
    };
    const res = await fetch("/api/jobs/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (!res.ok) {
      el("compileStatusMsg").textContent = `Gagal pindai: ${data.detail || "Periksa path folder/ZIP"}`;
      return;
    }
    data.jobs.forEach((scanned, idx) => {
      if (state.jobs[idx]) {
        state.jobs[idx].job_id = scanned.job_id;
        state.jobs[idx].scanResult = scanned;
      }
    });
    setChamberArmed(2, true);
    setChamberArmed(3, true);
    renderJobs();
    el("compileStatusMsg").textContent = `Berhasil memindai ${data.total_jobs} slot laporan (0 token LLM).`;
  }

  async function reloadAndCompile() {
    const wheel = el("reloadChamberImg");
    wheel.classList.remove("spinning");
    void wheel.offsetWidth;
    wheel.classList.add("spinning");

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
        source_path: j.source_path || null,
        output_dir: j.output_dir || null,
        target_chapter: j.target_chapter || null,
        clarifications: {
          objective: j.objective,
          variables: j.variables,
          formula: j.formula,
        },
      })),
    };

    const res = await fetch("/api/jobs/compile-prompt", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (!res.ok) {
      el("compileStatusMsg").textContent = `Error: ${data.detail || "Gagal kompilasi"}`;
      return;
    }
    state.compiledPrompt = data.master_prompt;
    state.webBundleUrl = data.web_bundle_url;
    el("compiledPromptOutput").value = data.master_prompt;
    el("manifestSavedPath").textContent = data.web_bundle_url
      ? "Bundle Web AI siap diunduh"
      : `Manifest: ${data.manifest_path}`;
    el("compileStatusMsg").textContent = `Terkompilasi (${data.job_count} laporan • ${data.outputs.join("+").toUpperCase()}). Centang konfirmasi di bawah untuk menyalin.`;
    setChamberArmed(4, true);
    syncQaSuggestedPaths();
    syncActionButtons();
  }

  async function refreshVerifiedStats() {
    try {
      const r = await fetch("/api/stats");
      if (r.ok) {
        const st = await r.json();
        el("verifiedRunsBadge").textContent = `Verified Runs: ${st.public_verified_count}+ Public • ${st.local_verified_reports} Local`;
      }
    } catch (_) {}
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
    const res = await fetch("/api/jobs/verify", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    const box = el("qaResultBox");
    box.classList.remove("hidden");
    const shareBtn = el("btnShareShowcase");
    if (!res.ok) {
      box.textContent = `Error QA: ${data.detail || "Periksa path file"}`;
      shareBtn.classList.add("hidden");
      return;
    }
    setChamberArmed(5, data.qa.passed);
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
      .map((u) => `<img src="${u}?t=${Date.now()}" alt="Rendered Report Page Preview" loading="lazy" />`)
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
        source_path: "examples/sample-rc-circuit/data",
        output_dir: "",
        target_chapter: "",
        objective: "",
        variables: "",
        formula: "",
        scanResult: null,
      });
    }
    if (state.jobs.length > count) state.jobs.length = count;
    renderJobs();
  }

  document.addEventListener("DOMContentLoaded", async () => {
    renderJobs();
    updateAdaptiveWarnings();

    el("btnUiId").addEventListener("click", () => {
      state.uiLang = "id";
      el("btnUiId").classList.add("active");
      el("btnUiEn").classList.remove("active");
      updateAdaptiveWarnings();
    });
    el("btnUiEn").addEventListener("click", () => {
      state.uiLang = "en";
      el("btnUiEn").classList.add("active");
      el("btnUiId").classList.remove("active");
      updateAdaptiveWarnings();
    });

    [el("hostCliBtn"), el("hostWebBtn")].forEach((btn) => {
      btn.addEventListener("click", () => {
        state.targetHost = btn.dataset.host;
        el("hostCliBtn").classList.toggle("active", state.targetHost === "cli");
        el("hostWebBtn").classList.toggle("active", state.targetHost === "web");
        updateAdaptiveWarnings();
      });
    });

    el("btnPreset1").addEventListener("click", () => setBatchPreset(1));
    el("btnPreset3").addEventListener("click", () => setBatchPreset(3));
    el("btnAddJob").addEventListener("click", () => {
      if (state.jobs.length < 5) setBatchPreset(state.jobs.length + 1);
    });
    el("btnScanAll").addEventListener("click", scanAllJobs);
    el("btnReloadCompile").addEventListener("click", reloadAndCompile);
    el("confirmSessionOpen").addEventListener("change", syncActionButtons);
    el("btnCopyPrompt").addEventListener("click", async () => {
      await navigator.clipboard.writeText(state.compiledPrompt);
      el("compileStatusMsg").textContent = "Master Prompt berhasil disalin ke clipboard!";
    });
    el("btnRunQa").addEventListener("click", runVisualQa);

    try {
      const r = await fetch("/api/health");
      if (r.ok) {
        const h = await r.json();
        el("healthBadge").textContent = `Engine v${h.version}: ONLINE`;
        el("pdfEngineBadge").textContent = `PDF: ${h.pdf_engine || "DOCX-only"}`;
      }
    } catch (_) {
      el("healthBadge").textContent = "Engine: OFFLINE";
    }
    await refreshVerifiedStats();
  });
})();
