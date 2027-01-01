"""FastAPI application factory for Companion ReDocS Engine App (v1.2.0)."""
from __future__ import annotations

import io
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles

from engine.paths import engine_assets_dir, engine_static_dir, get_resource_root, redocs_scripts_dir

SCRIPTS_DIR = redocs_scripts_dir()
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import redocs_citations as citations
import redocs_evidence as evidence
import redocs_hygiene as hygiene
import redocs_qa as qa
import redocs_setup as setup_mod
import redocs_stats as stats_mod

from engine.compiler import compile_master_prompt, scan_batch_jobs
from engine.schemas import (
    CompilePromptRequest,
    OpenFolderRequest,
    PickPathRequest,
    ProfileUpdateRequest,
    ScanBatchRequest,
    ScanJobInput,
    VerifyJobRequest,
)

_TK_DIALOG_LOCK = threading.Lock()


def _open_native_dialog(mode: str, initial_dir: str | None = None) -> dict:
    """Thread-safe OS native file/folder dialog via stdlib tkinter with graceful headless handling."""
    with _TK_DIALOG_LOCK:
        root = None
        try:
            import tkinter as tk
            from tkinter import filedialog

            root = tk.Tk()
            root.withdraw()
            try:
                root.attributes("-topmost", True)
            except Exception:
                pass

            init_d = (
                str(Path(initial_dir).expanduser())
                if initial_dir and Path(initial_dir).expanduser().exists()
                else None
            )
            selected: str | None = None
            files_list: list[str] = []

            if mode in ("folder", "output_dir"):
                title = "Pilih Folder Tujuan Output" if mode == "output_dir" else "Pilih Folder Bukti Praktikum"
                res = filedialog.askdirectory(initialdir=init_d, title=title)
                selected = str(Path(res)) if res else None
            elif mode == "zip":
                res = filedialog.askopenfilename(
                    initialdir=init_d,
                    title="Pilih Arsip ZIP Praktikum",
                    filetypes=[("ZIP Archives", "*.zip"), ("All Supported Files", "*.*")],
                )
                selected = str(Path(res)) if res else None
            elif mode == "files":
                res_tuple = filedialog.askopenfilenames(
                    initialdir=init_d,
                    title="Pilih Berkas Praktikum (ZIP / Foto / CSV / Modul PDF / Template DOCX)",
                    filetypes=[
                        ("Lab Evidence & Docs", "*.zip *.png *.jpg *.jpeg *.webp *.csv *.tsv *.xlsx *.pdf *.docx *.md *.mp4"),
                        ("All Files", "*.*"),
                    ],
                )
                files_list = [str(Path(p)) for p in res_tuple] if res_tuple else []
                if len(files_list) == 1:
                    selected = files_list[0]
                elif len(files_list) > 1:
                    selected = str(Path(files_list[0]).parent)

            return {
                "status": "ok" if (selected or files_list) else "cancelled",
                "mode": mode,
                "selected": selected,
                "files": files_list,
            }
        except Exception as exc:
            raise RuntimeError(f"Native OS file dialog unavailable in headless session: {exc}") from exc
        finally:
            if root is not None:
                try:
                    root.destroy()
                except Exception:
                    pass


def create_app(
    workspace_dir: Path | None = None,
    profile_path: Path | None = None,
    stats_path: Path | None = None,
) -> FastAPI:
    ws_dir = (workspace_dir or (Path.home() / ".config" / "redocs" / "engine_workspace")).resolve()
    ws_dir.mkdir(parents=True, exist_ok=True)
    renders_root = ws_dir / "renders"
    renders_root.mkdir(parents=True, exist_ok=True)
    custom_tpl_dir = ((profile_path.parent if profile_path else setup_mod.CONFIG_DIR) / "templates").resolve()
    custom_tpl_dir.mkdir(parents=True, exist_ok=True)
    tpl_registry_file = custom_tpl_dir / "registry.json"

    builtin_templates = [
        {"id": "academic-standard", "name": "Academic Standard (TNR 12pt)"},
        {"id": "compact-engineering", "name": "Compact Engineering (Arial 10pt)"},
        {"id": "kti-paper", "name": "KTI Paper (IMRAD)"},
        {"id": "prelab-worksheet", "name": "Pre-Lab Worksheet (Tabel Kosong)"},
    ]

    def _load_custom_templates() -> list[dict]:
        if not tpl_registry_file.exists():
            return []
        try:
            items = json.loads(tpl_registry_file.read_text(encoding="utf-8"))
            return [
                it
                for it in items
                if isinstance(it, dict)
                and it.get("slug")
                and (custom_tpl_dir / f"{it['slug']}.docx").is_file()
            ]
        except Exception:
            return []

    def _save_custom_templates(items: list[dict]) -> None:
        tpl_registry_file.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    assets_dir = engine_assets_dir()
    static_dir = engine_static_dir()

    app = FastAPI(
        title="Report Document Skill (ReDocS) Engine",
        version="1.3.0",
        description="Zero-token local evidence scanner & One-Shot Master Prompt compiler for Report Document Skill (ReDocS).",
    )

    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")
    if static_dir.exists():
        app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
    app.mount("/renders", StaticFiles(directory=str(renders_root)), name="renders")

    @app.get("/", response_class=HTMLResponse)
    def index() -> HTMLResponse:
        index_html = static_dir / "index.html"
        if not index_html.exists():
            raise HTTPException(status_code=404, detail="Engine UI static/index.html not found.")
        return HTMLResponse(index_html.read_text(encoding="utf-8"))

    @app.get("/manifest.json")
    def pwa_manifest() -> FileResponse:
        manifest_file = static_dir / "manifest.json"
        if not manifest_file.exists():
            raise HTTPException(status_code=404, detail="PWA manifest.json not found.")
        return FileResponse(str(manifest_file), media_type="application/manifest+json")

    @app.get("/sw.js")
    def pwa_service_worker() -> FileResponse:
        sw_file = static_dir / "sw.js"
        if not sw_file.exists():
            raise HTTPException(status_code=404, detail="PWA sw.js not found.")
        return FileResponse(str(sw_file), media_type="application/javascript")

    @app.get("/api/health")
    def health() -> dict:
        env = setup_mod.detect_environment(profile_path)
        prof = setup_mod.load_profile(profile_path)
        pref_pdf = env["pdf_engine"]["preferred"]
        sample_dir = get_resource_root() / "examples" / "sample-rc-circuit" / "data"
        has_sample = sample_dir.is_dir()
        lan_ip = "127.0.0.1"
        try:
            import socket
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as _s:
                _s.connect(("10.255.255.255", 1))
                _cand = _s.getsockname()[0]
                if _cand and not _cand.startswith("127."):
                    lan_ip = _cand
        except Exception:
            pass
        return {
            "status": "ok",
            "app": "redocs-engine",
            "title": "Report Document Skill (ReDocS) Engine",
            "version": "1.3.0",
            "lan_ip": lan_ip,
            "pdf_engine": pref_pdf,
            "packages": env["packages"],
            "onboarding_completed": bool(prof.get("onboarding_completed", False)),
            "prerequisites": {
                "pdf_engine": pref_pdf,
                "has_pdf_engine": bool(pref_pdf),
                "has_ffmpeg": bool(env.get("ffmpeg")),
                "sample_exists": has_sample,
                "sample_path": "examples/sample-rc-circuit/data" if has_sample else None,
            },
        }

    @app.get("/api/profile")
    def get_profile() -> dict:
        return {
            "environment": setup_mod.detect_environment(profile_path),
            "profile": setup_mod.load_profile(profile_path),
        }

    @app.post("/api/profile")
    def update_profile(payload: ProfileUpdateRequest) -> dict:
        saved = setup_mod.configure_profile(
            profile_path=profile_path,
            workflow_mode=payload.workflow_mode,
            default_outputs=payload.default_outputs,
            language=payload.language,
            doc_type=payload.doc_type,
            fallback_template=payload.fallback_template,
            citation_rule=payload.citation_rule,
            share_verified_topics=payload.share_verified_topics,
            onboarding_completed=payload.onboarding_completed,
            author_name=payload.author_name,
            author_id=payload.author_id,
            institution=payload.institution,
        )
        return {"status": "saved", "profile": saved}

    @app.get("/api/stats")
    def get_stats() -> dict:
        local_st = stats_mod.load_stats(stats_path)
        prof = setup_mod.load_profile(profile_path)
        pub_file = get_resource_root() / "docs" / "verified_topics.json"
        pub_total = 15
        if pub_file.exists():
            try:
                pub_total = int(json.loads(pub_file.read_text(encoding="utf-8")).get("total_count", 15))
            except Exception:
                pub_total = 15
        return {
            "local_verified_reports": local_st["total_verified_reports"],
            "unique_topics": local_st["unique_topics"],
            "share_verified_topics": bool(prof.get("share_verified_topics", False)),
            "public_verified_count": pub_total,
        }

    @app.post("/api/system/pick-path")
    def api_pick_path(req: PickPathRequest) -> dict:
        if req.dry_run:
            return {"status": "dry_run", "mode": req.mode, "selected": None, "files": []}
        try:
            return _open_native_dialog(req.mode, req.initial_dir)
        except RuntimeError as exc:
            raise HTTPException(status_code=503, detail=str(exc)) from exc

    @app.post("/api/system/open-folder")
    def api_open_folder(req: OpenFolderRequest) -> dict:
        target = Path(req.path).expanduser().resolve()
        if not target.exists() or not target.is_dir():
            raise HTTPException(status_code=400, detail=f"Target directory does not exist: {req.path}")
        if req.dry_run:
            return {"status": "ready", "path": str(target)}
        try:
            if sys.platform == "win32":
                os.startfile(str(target))  # type: ignore[attr-defined]
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(target)])
            else:
                subprocess.Popen(["xdg-open", str(target)])
            return {"status": "opened", "path": str(target)}
        except Exception as exc:
            raise HTTPException(status_code=500, detail=f"Failed to open folder: {exc}") from exc

    @app.post("/api/jobs/scan")
    def api_scan_jobs(req: ScanBatchRequest) -> dict:
        try:
            return scan_batch_jobs(req.jobs, ws_dir)
        except (FileNotFoundError, zipfile.BadZipFile, ValueError) as exc:
            raise HTTPException(status_code=400, detail=f"Invalid archive or path: {exc}") from exc

    @app.post("/api/jobs/upload-zip")
    async def api_upload_zip(
        job_id: str = Form("job-01"),
        title: str = Form("Practical Report"),
        archive: UploadFile = File(...),
    ) -> dict:
        uploads_dir = ws_dir / "uploads"
        uploads_dir.mkdir(parents=True, exist_ok=True)
        safe_name = Path(archive.filename or f"{job_id}.zip").name
        dst = uploads_dir / f"{job_id}_{safe_name}"
        dst.write_bytes(await archive.read())
        try:
            return scan_batch_jobs([ScanJobInput(job_id=job_id, title=title, source_path=str(dst))], ws_dir)
        except (zipfile.BadZipFile, ValueError, FileNotFoundError) as exc:
            dst.unlink(missing_ok=True)
            raise HTTPException(status_code=400, detail=f"Invalid or corrupted ZIP archive: {exc}") from exc

    @app.post("/api/jobs/upload-files")
    async def api_upload_files(
        job_id: str = Form("job-01"),
        title: str = Form("Practical Report"),
        files: list[UploadFile] = File(...),
    ) -> dict:
        if not files:
            raise HTTPException(status_code=400, detail="No files uploaded.")
        stage_dir = ws_dir / "uploads" / f"{job_id}_staged"
        if stage_dir.exists():
            shutil.rmtree(stage_dir)
        stage_dir.mkdir(parents=True, exist_ok=True)

        try:
            for up in files:
                safe_name = Path(up.filename or "evidence.bin").name
                raw = await up.read()
                dst = stage_dir / safe_name
                dst.write_bytes(raw)
                if dst.suffix.lower() == ".zip":
                    evidence.safe_extract_zip(dst, stage_dir / dst.stem)
                    dst.unlink()
            return scan_batch_jobs([ScanJobInput(job_id=job_id, title=title, source_path=str(stage_dir))], ws_dir)
        except (zipfile.BadZipFile, ValueError, FileNotFoundError) as exc:
            shutil.rmtree(stage_dir, ignore_errors=True)
            raise HTTPException(status_code=400, detail=f"Invalid or unsafe archive uploaded: {exc}") from exc

    @app.get("/api/templates")
    def api_list_templates() -> dict:
        return {"builtin": builtin_templates, "custom": _load_custom_templates()}

    @app.post("/api/templates/upload")
    async def api_upload_template(
        name: str = Form(...),
        file: UploadFile = File(...),
    ) -> dict:
        clean_name = re.sub(r"\s+", " ", (name or "").strip())[:60]
        if not clean_name:
            raise HTTPException(status_code=400, detail="Template short name is required.")
        orig_filename = Path(file.filename or "").name
        if not orig_filename.lower().endswith(".docx"):
            raise HTTPException(status_code=400, detail="Only valid Word (.docx) template files are supported.")
        raw = await file.read()
        if not raw or len(raw) > 25 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="Template file must be non-empty and under 25 MB.")
        try:
            with zipfile.ZipFile(io.BytesIO(raw), "r") as zf_chk:
                if "word/document.xml" not in zf_chk.namelist():
                    raise ValueError("Missing word/document.xml inside .docx container.")
        except (zipfile.BadZipFile, ValueError) as exc:
            raise HTTPException(status_code=400, detail=f"Invalid .docx template file: {exc}") from exc

        slug = re.sub(r"[^a-z0-9_-]+", "-", clean_name.lower()).strip("-") or "custom-template"
        dst = custom_tpl_dir / f"{slug}.docx"
        dst.write_bytes(raw)
        entry = {
            "id": f"custom:{slug}",
            "slug": slug,
            "name": clean_name,
            "filename": dst.name,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        existing = [it for it in _load_custom_templates() if it.get("slug") != slug]
        existing.append(entry)
        _save_custom_templates(existing)
        return {"status": "saved", "template": entry, "custom": existing}

    @app.delete("/api/templates/{slug}")
    def api_delete_template(slug: str) -> dict:
        clean_slug = re.sub(r"[^a-z0-9_-]+", "-", (slug or "").strip().lower()).strip("-")
        existing = _load_custom_templates()
        remaining = [it for it in existing if it.get("slug") != clean_slug]
        target_file = custom_tpl_dir / f"{clean_slug}.docx"
        if len(remaining) == len(existing) and not target_file.exists():
            raise HTTPException(status_code=404, detail=f"Custom template not found: {clean_slug}")
        target_file.unlink(missing_ok=True)
        _save_custom_templates(remaining)
        return {"status": "deleted", "slug": clean_slug, "custom": remaining}

    @app.post("/api/jobs/compile-prompt")
    def api_compile_prompt(req: CompilePromptRequest) -> dict:
        try:
            return compile_master_prompt(req, ws_dir, custom_templates_dir=custom_tpl_dir)
        except (ValueError, FileNotFoundError, zipfile.BadZipFile) as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.get("/api/bundles/{bundle_name}")
    def api_download_bundle(bundle_name: str) -> FileResponse:
        safe = Path(bundle_name).name
        target = ws_dir / "bundles" / safe
        if not target.is_file():
            raise HTTPException(status_code=404, detail="Web bundle not found. Compile in Web AI mode first.")
        return FileResponse(str(target), media_type="application/zip", filename=safe)

    @app.post("/api/jobs/verify")
    def api_verify_job(req: VerifyJobRequest) -> dict:
        pdf_p = Path(req.pdf_path).expanduser().resolve() if req.pdf_path else None
        docx_p = Path(req.docx_path).expanduser().resolve() if req.docx_path else None
        if (not pdf_p or not pdf_p.exists()) and (not docx_p or not docx_p.exists()):
            raise HTTPException(status_code=400, detail="Provide an existing pdf_path or docx_path to verify.")

        tag = (pdf_p or docx_p).stem
        r_dir = renders_root / tag
        if req.clean_hygiene:
            if docx_p and docx_p.exists():
                hygiene.inspect_and_clean_docx(docx_p, clean=True, in_place=True)
            if pdf_p and pdf_p.exists():
                hygiene.inspect_and_clean_pdf(pdf_p, clean=True, in_place=True)

        qa_rep = qa.audit_pdf_and_docx(
            pdf_path=pdf_p if (pdf_p and pdf_p.exists()) else None,
            docx_path=docx_p if (docx_p and docx_p.exists()) else None,
            render_dir=r_dir if (pdf_p and pdf_p.exists()) else None,
            forbid_in_text_citations=req.forbid_in_text_citations,
            check_bold_prefix_captions=req.check_bold_prefix_captions,
            check_orphan_headings=req.check_orphan_headings,
            metrics_path=Path(req.metrics_path).resolve() if req.metrics_path else None,
            rubric_path=Path(req.rubric_path).resolve() if req.rubric_path else None,
        )
        cit_rep = None
        if docx_p and docx_p.exists():
            refs = citations.extract_references(docx_p)
            cit_rep = citations.verify_references(refs, offline=True)
        hyg_rep = hygiene.inspect_and_clean_docx(docx_p, clean=False) if (docx_p and docx_p.exists()) else None
        preview_urls = (
            [f"/renders/{tag}/{p.name}" for p in sorted(r_dir.glob("*.png"))]
            if r_dir.exists()
            else []
        )
        showcase_url = None
        if qa_rep.get("passed") and req.topic and req.topic.strip():
            r_score = qa_rep.get("rubric_evaluation", {}).get("readiness_score", 100)
            stats_mod.record_verified_run(
                topic=req.topic.strip(),
                mode=req.mode,
                outputs=req.outputs,
                readiness_score=r_score,
                stats_path=stats_path,
            )
            showcase_url = stats_mod.build_showcase_issue_url(
                topic=req.topic.strip(),
                mode=req.mode,
                outputs=req.outputs,
                readiness_score=r_score,
            )
        return {
            "qa": qa_rep,
            "citations": cit_rep,
            "hygiene": hyg_rep,
            "preview_urls": preview_urls,
            "showcase_issue_url": showcase_url,
        }

    return app
