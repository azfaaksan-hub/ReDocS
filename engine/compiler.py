"""Deterministic 0-token local evidence scanner, web bundle packager & One-Shot Master Prompt compiler."""
from __future__ import annotations

import io
import json
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image

from engine.paths import redocs_assets_dir, redocs_scripts_dir, redocs_skill_dir
from engine.schemas import CompilePromptRequest, ScanJobInput

SCRIPTS_DIR = redocs_scripts_dir()
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import redocs_evidence as evidence
from redocs_setup import normalize_outputs

NINETY_TEN_ID = (
    "Cek Ulang Wajib (Aturan 90% / 10%): Proses AI & ReDocS hanya dapat membantu memastikan sekitar 90% "
    "kerapian struktur, data, dan format. 10% terakhir sepenuhnya ada di tangan Anda — wajib periksa kembali "
    "isi tulisan, angka, rumus, dan kesesuaian aturan dosen sebelum dikumpulkan agar tidak ada kekeliruan yang terlewat."
)

NINETY_TEN_EN = (
    "Mandatory Final Check (90% / 10% Rule): AI & ReDocS can only assist up to ~90% of structure, data, "
    "and formatting accuracy. The final 10% is in your hands — always review the prose, numbers, equations, "
    "and lecturer requirements yourself before submitting."
)


def _safe_slug(val: str) -> str:
    s = re.sub(r"[^A-Za-z0-9_-]+", "-", val.strip().lower()).strip("-")
    return s or "job-01"


def resolve_template_source(
    template_id: str,
    builtin_dir: Path,
    custom_templates_dir: Path | None = None,
) -> tuple[Path | None, str]:
    """Resolve either a built-in template name or 'custom:<slug>' to (local_docx_path, bundle_arc_path)."""
    if template_id.startswith("custom:"):
        slug = _safe_slug(template_id.split(":", 1)[1])
        if custom_templates_dir is not None:
            cand = custom_templates_dir / f"{slug}.docx"
            if cand.is_file():
                return cand, f"templates/{slug}.docx"
        raise FileNotFoundError(f"Saved custom template not found: {template_id}")
    tpl_file = f"{template_id}.docx"
    cand = builtin_dir / tpl_file
    return (cand if cand.is_file() else None), f"templates/{tpl_file}"


def scan_batch_jobs(jobs: list[ScanJobInput], workspace_dir: Path) -> dict:
    scans_root = workspace_dir / "scans"
    scans_root.mkdir(parents=True, exist_ok=True)
    results = []

    for idx, job in enumerate(jobs, 1):
        jid = _safe_slug(job.job_id or f"job-{idx:02d}")
        src = Path(job.source_path).expanduser().resolve()
        if not src.exists():
            raise FileNotFoundError(f"Source path not found for {jid}: {job.source_path}")
        out_dir = scans_root / jid
        ledger = evidence.scan_to_ledger(src, out_dir, anomalies=job.anomalies)
        counts = {
            "images": len(ledger["images"]),
            "videos": len(ledger["videos"]),
            "data_files": len(ledger["data_files"]),
            "documents": len(ledger["documents"]),
            "duplicates": len(ledger["duplicates_skipped"]),
            "used_items": sum(1 for it in ledger["items"] if it["status"] == "used"),
        }
        results.append(
            {
                "job_id": jid,
                "title": job.title,
                "scanned_dir": ledger["scanned_dir"],
                "ledger_path": str(out_dir / "evidence_ledger.json"),
                "counts": counts,
                "missing_recommended": ledger["missing_recommended"],
                "items": ledger["items"],
            }
        )
    return {"total_jobs": len(results), "jobs": results}


def build_web_bundle(
    req: CompilePromptRequest,
    workspace_dir: Path,
    custom_templates_dir: Path | None = None,
) -> tuple[Path, dict]:
    """Package lean redocs_web_bundle.zip for Web AI Chat (ChatGPT/Claude/Gemini Web) with ZERO local paths."""
    bundles_dir = workspace_dir / "bundles"
    bundles_dir.mkdir(parents=True, exist_ok=True)
    bundle_path = bundles_dir / "redocs_web_bundle.zip"
    templates_dir = redocs_assets_dir() / "templates"

    bundle_manifest = {
        "bundle_format": "ReDocS-Web-Bundle-v1.2.1",
        "language": req.language,
        "outputs": normalize_outputs(req.outputs),
        "citation_rule": req.citation_rule,
        "jobs": [],
    }

    with zipfile.ZipFile(bundle_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        skill_root = redocs_skill_dir()
        skill_md = skill_root / "SKILL.md"
        hygiene_md = skill_root / "references" / "prose-hygiene.md"
        if skill_md.exists():
            zf.write(skill_md, "redocs_skill/SKILL.md")
        if hygiene_md.exists():
            zf.write(hygiene_md, "redocs_skill/prose-hygiene.md")

        added_templates: set[str] = set()
        for idx, job in enumerate(req.jobs, 1):
            jid = _safe_slug(job.job_id or f"job-{idx:02d}")
            tpl_src, tpl_arc = resolve_template_source(job.template, templates_dir, custom_templates_dir)
            if tpl_src is not None and tpl_arc not in added_templates:
                zf.write(tpl_src, tpl_arc)
                added_templates.add(tpl_arc)

            bundled_files: list[str] = []
            if job.source_path:
                src_p = Path(job.source_path).expanduser().resolve()
                if src_p.exists():
                    ledger = evidence.scan_to_ledger(src_p, workspace_dir / "scans" / jid)
                    scan_root = Path(ledger["scanned_dir"])
                    for item in ledger["items"]:
                        if item["status"] != "used" or item["category"] == "video":
                            continue
                        fpath = scan_root / item["path"]
                        if not fpath.is_file():
                            continue
                        arc_rel = f"{jid}/evidence/{item['path']}"
                        if item["category"] == "image":
                            try:
                                with Image.open(fpath) as im:
                                    im_rgb = im.convert("RGB")
                                    if max(im_rgb.size) > 1600:
                                        im_rgb.thumbnail((1600, 1600))
                                    buf = io.BytesIO()
                                    im_rgb.save(buf, format="JPEG", quality=86, optimize=True)
                                    arc_rel = str(Path(arc_rel).with_suffix(".jpg")).replace("\\", "/")
                                    zf.writestr(arc_rel, buf.getvalue())
                            except Exception:
                                zf.write(fpath, arc_rel)
                        else:
                            zf.write(fpath, arc_rel)
                        bundled_files.append(arc_rel)

            bundle_manifest["jobs"].append(
                {
                    "job_id": jid,
                    "title": job.title,
                    "mode": job.mode,
                    "template_in_bundle": tpl_arc if tpl_src is not None else job.template,
                    "target_chapter": job.target_chapter,
                    "lecturer_notes": (job.lecturer_notes or "").strip(),
                    "clarifications": job.clarifications,
                    "evidence_files": bundled_files,
                }
            )

        zf.writestr("bundle_manifest.json", json.dumps(bundle_manifest, indent=2, ensure_ascii=False) + "\n")

    return bundle_path, bundle_manifest


def compile_master_prompt(
    req: CompilePromptRequest,
    workspace_dir: Path,
    custom_templates_dir: Path | None = None,
) -> dict:
    if not req.confirmed_session_open:
        raise ValueError("Confirmation gate required: confirm that your AI/CLI or Web AI session is open first.")

    outputs = normalize_outputs(req.outputs)
    out_str = ", ".join(o.upper() for o in outputs)
    is_id = req.language in ("id", "bilingual")
    builtin_tpl_dir = redocs_assets_dir() / "templates"

    manifests_dir = workspace_dir / "manifests"
    manifests_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = manifests_dir / "job_manifest.json"

    jobs_dumped = []
    for j in req.jobs:
        jd = j.model_dump()
        jd["lecturer_notes"] = (j.lecturer_notes or "").strip()
        if jd.get("output_dir"):
            jd["out_dir"] = jd["output_dir"]
        if j.template.startswith("custom:"):
            tpl_src, _ = resolve_template_source(j.template, builtin_tpl_dir, custom_templates_dir)
            if tpl_src is not None:
                jd["custom_template_path"] = str(tpl_src)
        jobs_dumped.append(jd)

    manifest_data = {
        "batch_id": f"redocs-{req.target_host}-batch",
        "target_host": req.target_host,
        "language": req.language,
        "outputs": outputs,
        "citation_rule": req.citation_rule,
        "jobs": jobs_dumped,
    }
    manifest_path.write_text(json.dumps(manifest_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if req.target_host == "cli":
        job_lines = []
        for idx, j in enumerate(req.jobs, 1):
            jid = _safe_slug(j.job_id or f"job-{idx:02d}")
            clar_txt = (
                "; ".join(f"{k}: {v}" for k, v in j.clarifications.items() if v)
                if j.clarifications
                else ("Gunakan bukti terverifikasi di folder sumber" if is_id else "Use verified evidence in source folder")
            )
            tpl_label = j.template
            if j.template.startswith("custom:"):
                tpl_src, _ = resolve_template_source(j.template, builtin_tpl_dir, custom_templates_dir)
                tpl_label = f"{j.template} (`{tpl_src}`)"
            out_dir_txt = f" | Tujuan Output: `{j.output_dir}`" if j.output_dir else ""
            scope_txt = f" | Google Docs Scope-Lock: HANYA `{j.target_chapter}`" if j.target_chapter else ""
            l_note = (j.lecturer_notes or "").strip()
            note_txt = (
                f"\n    * **Catatan/Aturan Khusus Dosen (WAJIB DIPATUHI, tunduk Zero-Fabrication):** {l_note}"
                if (l_note and is_id)
                else (f"\n    * **Lecturer Specific Rules (MANDATORY, subject to Zero-Fabrication):** {l_note}" if l_note else "")
            )
            job_lines.append(
                f"  - [{jid}] Judul: {j.title} | Mode: `{j.mode}` | Template: `{tpl_label}` | "
                f"Sumber: `{j.source_path or 'workspace'}`{out_dir_txt}{scope_txt} | Klarifikasi: {clar_txt}{note_txt}"
            )

        if is_id:
            prompt = (
                "Aktifkan skill **Report Document Skill / ReDocS (`skills/redocs/SKILL.md`)** dan eksekusi pembuatan laporan dalam **1 giliran terverifikasi** "
                "berdasarkan manifest yang sudah dipindai ReDocS Engine:\n\n"
                f"1. **Manifest Terkunci:** `{manifest_path}`\n"
                f"2. **Jumlah Pekerjaan (Isolasi Ketat):** `{len(req.jobs)}` laporan\n"
                + "\n".join(job_lines)
                + "\n"
                f"3. **Gerbang Hemat Token (Output Terpilih):** HANYA bangun format **`{out_str}`** (`--outputs {','.join(outputs)}`). "
                "Jangan membuang token membangun format yang tidak diminta.\n"
                f"4. **Aturan Sitasi & Caption:** `{req.citation_rule}`, caption **bold-prefix-only** (`**Gambar 1.** Keterangan` / `**Tabel 1.** Keterangan`), "
                "serta **Zero-Fabrication Gate** (100% angka berasal dari `evidence_ledger.json`/CSV/foto; dilarang mengarang angka).\n"
                "5. **Verifikasi Wajib & Penutup 90%/10%:** Jalankan `redocs_docforge.py`, `redocs_qa.py`, `redocs_citations.py --offline`, "
                "dan `redocs_hygiene.py clean --in-place`, simpan hasil di folder tujuan output masing-masing, lalu **WAJIB tutup jawaban akhir Anda** dengan kalimat pengingat ini secara ringkas:\n"
                f'   > "{NINETY_TEN_ID}"'
            )
        else:
            prompt = (
                "Activate the **Report Document Skill / ReDocS (`skills/redocs/SKILL.md`)** skill and execute this verified **one-shot report run** "
                "compiled by ReDocS Engine:\n\n"
                f"1. **Locked Manifest:** `{manifest_path}`\n"
                f"2. **Isolated Job Queue:** `{len(req.jobs)}` report(s)\n"
                + "\n".join(job_lines)
                + "\n"
                f"3. **Token-Saving Output Gate:** Generate ONLY **`{out_str}`** (`--outputs {','.join(outputs)}`). Skip all unrequested formats.\n"
                f"4. **Academic Rules:** Citation mode `{req.citation_rule}`, **bold-prefix-only** captions, and strict **Zero-Fabrication Gate**.\n"
                "5. **Mandatory Verification & 90%/10% Closing Notice:** Run `redocs_docforge.py`, `redocs_qa.py`, `redocs_citations.py --offline`, "
                "and `redocs_hygiene.py clean --in-place`, save deliverables to each target output directory, and **ALWAYS conclude your final reply** with this exact verification reminder:\n"
                f'   > "{NINETY_TEN_EN}"'
            )

        return {
            "target_host": "cli",
            "master_prompt": prompt,
            "manifest_path": str(manifest_path),
            "web_bundle_url": None,
            "outputs": outputs,
            "job_count": len(req.jobs),
        }

    # Web AI Chat Mode — package redocs_web_bundle.zip & emit strictly zero-local-path prompt (never emit output_dir!)
    _, bundle_manifest = build_web_bundle(req, workspace_dir, custom_templates_dir=custom_templates_dir)
    web_job_lines = []
    for j_entry in bundle_manifest["jobs"]:
        clar_txt = (
            "; ".join(f"{k}: {v}" for k, v in j_entry["clarifications"].items() if v)
            if j_entry["clarifications"]
            else "See uploaded bundle files"
        )
        scope_txt = f" | Scope-Lock: ONLY `{j_entry['target_chapter']}`" if j_entry.get("target_chapter") else ""
        l_note = j_entry.get("lecturer_notes", "")
        note_txt = (
            f"\n    * **Catatan/Aturan Khusus Dosen (WAJIB DIPATUHI, tunduk Zero-Fabrication):** {l_note}"
            if (l_note and is_id)
            else (f"\n    * **Lecturer Specific Rules (MANDATORY, subject to Zero-Fabrication):** {l_note}" if l_note else "")
        )
        web_job_lines.append(
            f"  - [{j_entry['job_id']}] {j_entry['title']} | Mode: `{j_entry['mode']}` | "
            f"Template inside ZIP: `{j_entry['template_in_bundle']}` | Files: `{len(j_entry['evidence_files'])}`{scope_txt} | Notes: {clar_txt}{note_txt}"
        )

    if is_id:
        prompt = (
            "Saya telah mengunggah paket bukti praktikum **`redocs_web_bundle.zip`** (dibuat oleh **Report Document Skill / ReDocS Engine**). "
            "Buka dan baca `redocs_skill/SKILL.md`, `redocs_skill/prose-hygiene.md`, `bundle_manifest.json`, beserta seluruh berkas bukti di dalam `redocs_web_bundle.zip`, lalu kerjakan dalam **1 eksekusi lengkap**:\n\n"
            f"1. **Daftar Laporan Terisolasi (`{len(bundle_manifest['jobs'])}` laporan):**\n"
            + "\n".join(web_job_lines)
            + "\n"
            f"2. **Format Keluaran Hemat Token:** Hasilkan HANYA file **`{out_str}`** siap unduh (jangan buat format lain yang tidak diminta).\n"
            "3. **Regulasi Wajib ReDocS:**\n"
            "   - **Zero-Fabrication Gate:** Seluruh angka tabel, pembacaan alat, dan perhitungan galat wajib bersumber 100% dari CSV/foto di dalam `redocs_web_bundle.zip`. Jika ada foto buram, tandai `[PERLU_KONFIRMASI]`.\n"
            "   - **Gaya Tata Letak & Caption:** Ikuti template `.docx` di folder `templates/` dalam ZIP (serta Catatan Khusus Dosen bila tercantum di atas); gunakan **bold-prefix-only caption** (`**Gambar 1.** Keterangan` dan `**Tabel 1.** Keterangan`, teks keterangan tidak di-bold).\n"
            f"   - **Aturan Sitasi & Bahasa:** `{req.citation_rule}`, tulis dengan bahasa teknis alami bebas klise AI dan tanpa karakter Unicode tersembunyi.\n"
            "4. **Output & Konfirmasi Akhir 90%/10%:** Berikan tautan unduh langsung untuk setiap file hasil agar bisa saya uji di tab **VisualGuard QA**, lalu **WAJIB tutup jawaban akhir Anda** dengan pengingat ini:\n"
            f'   > "{NINETY_TEN_ID}"'
        )
    else:
        prompt = (
            "I have uploaded **`redocs_web_bundle.zip`** (packaged by **Report Document Skill / ReDocS Engine**). "
            "Read `redocs_skill/SKILL.md`, `redocs_skill/prose-hygiene.md`, `bundle_manifest.json`, and every evidence file inside `redocs_web_bundle.zip`, then complete this run in **one pass**:\n\n"
            f"1. **Isolated Report Queue (`{len(bundle_manifest['jobs'])}` report(s)):**\n"
            + "\n".join(web_job_lines)
            + "\n"
            f"2. **Token-Saving Output Gate:** Generate ONLY downloadable **`{out_str}`** file(s).\n"
            "3. **Mandatory ReDocS Guardrails:**\n"
            "   - **Zero-Fabrication Gate:** Every reading, table entry, and error calculation must come 100% from CSVs/photos inside `redocs_web_bundle.zip`. Flag unreadable values as `[NEEDS_VERIFICATION]`.\n"
            "   - **Template & Captions:** Match the `.docx` template inside `templates/` (and any Lecturer Specific Rules listed above); enforce **bold-prefix-only captions** (`**Figure 1.** Caption` / `**Table 1.** Caption`).\n"
            f"   - **Citations & Prose Hygiene:** `{req.citation_rule}`, natural technical prose with zero invisible Unicode marks.\n"
            "4. **Deliverables & Mandatory 90%/10% Closing Notice:** Provide direct download links for local **VisualGuard QA**, and **ALWAYS conclude your final reply** with this exact reminder:\n"
            f'   > "{NINETY_TEN_EN}"'
        )

    return {
        "target_host": "web",
        "master_prompt": prompt,
        "manifest_path": str(manifest_path),
        "web_bundle_url": "/api/bundles/redocs_web_bundle.zip",
        "outputs": outputs,
        "job_count": len(req.jobs),
    }
