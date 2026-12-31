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
    jobs: [
      {
        job_id: "job-01",
        title: "Laporan Praktikum 01",
        mode: "full",
        template: "academic-standard",
        source_path: "",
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
  let toastTimer = null;

  function showToast(msg, isOk = false) {
    const banner = el("toastBanner");
    if (!banner) return;
    banner.textContent = msg;
    banner.classList.toggle("ok", Boolean(isOk));
    banner.classList.remove("hidden");
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => banner.classList.add("hidden"), 5500);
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

  function setChamberArmed(num, armed) {
    const node = document.querySelector(`.chamber-slot[data-chamber="${num}"]`);
    if (node) node.classList.toggle("armed", Boolean(armed));
  }

  function goToStep(stepNum) {
    const target = Math.min(5, Math.max(1, Number(stepNum) || 1));
    state.currentStep = target;
    state.visitedSteps.add(target);

    document.querySelectorAll(".wizard-step").forEach((sec) => {
      const s = Number(sec.dataset.step);
      const active = s === target;
      sec.classList.toggle("hidden", !active);
      sec.classList.toggle("active-step", active);
    });

    document.querySelectorAll(".stepper-btn").forEach((btn) => {
      const s = Number(btn.dataset.gotoStep);
      btn.classList.toggle("active", s === target);
      btn.classList.toggle("completed", state.visitedSteps.has(s) && s !== target);
    });

    document.querySelectorAll(".chamber-slot").forEach((slot) => {
      const ch = Number(slot.dataset.chamber);
      slot.classList.toggle("current", ch === target);
    });

    const wheel = el("reloadChamberImg");
    if (wheel) {
      wheel.style.transform = `rotate(${(target - 1) * 60}deg)`;
    }

    if (target === 2) renderJobs();
    if (target === 3) renderClarifications();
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
    showToast(`Mengunggah & memindai ${fileList.length} berkas...`, true);
    const { ok, data } = await safeFetchJson("/api/jobs/upload-files", { method: "POST", body: fd });
    if (!ok) return;
    state.jobs[idx].scanResult = data.jobs[0];
    state.jobs[idx].source_path = data.jobs[0].scanned_dir;
    setChamberArmed(2, true);
    setChamberArmed(3, true);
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
          <span class="job-badge">[${escapeHtml(job.job_id.toUpperCase())}] SLOT LAPORAN #${idx + 1}</span>
          ${state.jobs.length > 1 ? `<button type="button" class="chip-btn" data-remove="${idx}">Hapus</button>` : ""}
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
              <option value="academic-standard" ${job.template === "academic-standard" ? "selected" : ""}>Academic Standard (TNR 12pt)</option>
              <option value="compact-engineering" ${job.template === "compact-engineering" ? "selected" : ""}>Compact Engineering (Arial 10pt)</option>
              <option value="kti-paper" ${job.template === "kti-paper" ? "selected" : ""}>KTI Paper (IMRAD)</option>
              <option value="prelab-worksheet" ${job.template === "prelab-worksheet" ? "selected" : ""}>Pre-Lab Worksheet (Tabel Kosong)</option>
            </select>
          </div>
        </div>

        <div class="job-grid" style="margin-top:0.85rem;">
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
          <span class="drop-hint">Tarik &amp; lepas <strong>.ZIP</strong> atau banyak berkas sekaligus (Foto, CSV, Modul PDF, Template DOCX) ke kotak ini</span>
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
        ? `<span class="stat-pill warn">Modul praktikum belum terdeteksi — disarankan isi panduan singkat di bawah</span>`
        : `<span class="stat-pill">Opsional (isi hanya jika ada instruksi khusus dosen)</span>`;

      card.innerHTML = `
        <div class="job-card-head">
          <span class="job-badge">[${escapeHtml(job.job_id.toUpperCase())}] ${escapeHtml(job.title)}</span>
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
      `;
      container.appendChild(card);
    });

    container.querySelectorAll("[data-cfield]").forEach((inp) => {
      inp.addEventListener("input", (e) => {
        const i = Number(e.target.dataset.cidx);
        const f = e.target.dataset.cfield;
        state.jobs[i][f] = e.target.value;
        if (f === "target_chapter") {
          setChamberArmed(6, state.jobs.some((j) => j.target_chapter.trim().length > 0));
        }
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
    setChamberArmed(2, true);
    setChamberArmed(3, true);
    renderJobs();
    showToast(`Berhasil memindai ${data.total_jobs} slot laporan (0 token LLM).`, true);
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
        source_path: j.source_path.trim() || null,
        output_dir: j.output_dir.trim() || null,
        target_chapter: j.target_chapter.trim() || null,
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
    setChamberArmed(4, true);
    syncQaSuggestedPaths();
    syncActionButtons();
    showToast("One-Shot Master Prompt berhasil dikompilasi!", true);
  }

  async function refreshVerifiedStats() {
    const { ok, data } = await safeFetchJson("/api/stats");
    if (ok) {
      el("verifiedRunsBadge").textContent = `Verified Runs: ${data.public_verified_count}+ Public • ${data.local_verified_reports} Local`;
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

  async function completeOnboarding(extraProfile = {}) {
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
  }

  document.addEventListener("DOMContentLoaded", async () => {
    updateAdaptiveWarnings();
    goToStep(1);

    // Language switch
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

    // Host switch
    [el("hostCliBtn"), el("hostWebBtn")].forEach((btn) => {
      btn.addEventListener("click", () => {
        state.targetHost = btn.dataset.host;
        el("hostCliBtn").classList.toggle("active", state.targetHost === "cli");
        el("hostWebBtn").classList.toggle("active", state.targetHost === "web");
        updateAdaptiveWarnings();
      });
    });

    // Clickable Stepper Bar + Prev/Next Buttons + 6-Chamber HUD Click/Keyboard Jump
    document.querySelectorAll("[data-goto-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(btn.dataset.gotoStep));
    });
    document.querySelectorAll("[data-next-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(btn.dataset.nextStep));
    });
    document.querySelectorAll("[data-prev-step]").forEach((btn) => {
      btn.addEventListener("click", () => goToStep(btn.dataset.prevStep));
    });
    document.querySelectorAll("[data-jump-step]").forEach((slot) => {
      slot.addEventListener("click", () => goToStep(slot.dataset.jumpStep));
      slot.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          goToStep(slot.dataset.jumpStep);
        }
      });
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
      await completeOnboarding();
    });
    el("btnWelcomeSaveStart").addEventListener("click", async () => {
      const chosenLang = el("welcomeLangSelect").value;
      const chosenHost = el("welcomeHostSelect").value;
      const shareOpt = el("welcomeShareTopics").checked;
      el("reportLangSelect").value = chosenLang;
      state.targetHost = chosenHost;
      el("hostCliBtn").classList.toggle("active", chosenHost === "cli");
      el("hostWebBtn").classList.toggle("active", chosenHost === "web");
      updateAdaptiveWarnings();
      await completeOnboarding({ language: chosenLang, share_verified_topics: shareOpt });
    });
    el("btnReplayWelcome").addEventListener("click", () => {
      el("welcomeSetupView").classList.add("hidden");
      el("welcomeChoiceView").classList.remove("hidden");
      el("welcomeOverlay").classList.remove("hidden");
    });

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
      el("healthBadge").textContent = `Engine v${h.version}: ONLINE`;
      const pre = h.prerequisites || {};
      state.hasPdfEngine = Boolean(pre.has_pdf_engine);
      state.samplePath = pre.sample_exists ? pre.sample_path : null;

      if (state.samplePath) {
        el("btnLoadSampleData").classList.remove("hidden");
      }

      if (state.hasPdfEngine) {
        el("pdfEngineBadge").textContent = `PDF: ${h.pdf_engine}`;
      } else {
        el("pdfEngineBadge").textContent = "PDF Engine: Belum Terpasang (Mode DOCX)";
        const chkPdf = el("chkOutPdf");
        if (chkPdf) chkPdf.checked = false;
        const notice = el("prereqNoticeBox");
        notice.textContent =
          "Catatan Prasyarat: LibreOffice / WordCraft belum terdeteksi di perangkat ini. Format keluaran otomatis disesuaikan ke Word (.docx) agar bebas error — pasang LibreOffice gratis jika membutuhkan konversi PDF otomatis.";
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
      el("healthBadge").textContent = "Engine: OFFLINE";
    }

    await refreshVerifiedStats();
  });
})();
