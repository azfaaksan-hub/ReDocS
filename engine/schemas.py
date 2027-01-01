"""Pydantic request and response schemas for ReDocS Engine App."""
from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field


class ProfileUpdateRequest(BaseModel):
    workflow_mode: Literal["skill-only", "engine-app"] | None = None
    default_outputs: list[str] | None = None
    language: str | None = None
    doc_type: str | None = None
    fallback_template: str | None = None
    citation_rule: str | None = None
    share_verified_topics: bool | None = None
    onboarding_completed: bool | None = None
    author_name: str | None = None
    author_id: str | None = None
    institution: str | None = None


class ScanJobInput(BaseModel):
    job_id: str = Field(default="job-01", min_length=1)
    title: str = Field(default="Practical Report 01")
    source_path: str = Field(..., min_length=1)
    anomalies: list[dict] = Field(default_factory=list)


class ScanBatchRequest(BaseModel):
    jobs: list[ScanJobInput] = Field(..., min_length=1)


class CompileJobInput(BaseModel):
    job_id: str = Field(default="job-01", min_length=1)
    title: str = Field(default="Practical Report")
    mode: Literal["prelab", "full", "kti"] = "full"
    template: str = "academic-standard"
    style_profile: str | None = None
    source_path: str | None = None
    output_dir: str | None = None
    gdocs_url: str | None = None
    target_chapter: str | None = None
    lecturer_notes: str = ""
    clarifications: dict[str, str] = Field(default_factory=dict)


class CompilePromptRequest(BaseModel):
    target_host: Literal["cli", "web"] = "cli"
    language: Literal["id", "en", "bilingual"] = "id"
    outputs: list[str] = Field(default_factory=lambda: ["docx", "pdf"])
    citation_rule: str = "bibliography-only"
    confirmed_session_open: bool = True
    jobs: list[CompileJobInput] = Field(..., min_length=1)


class PickPathRequest(BaseModel):
    mode: Literal["folder", "zip", "files", "output_dir"] = "folder"
    initial_dir: str | None = None
    dry_run: bool = False


class OpenFolderRequest(BaseModel):
    path: str = Field(..., min_length=1)
    dry_run: bool = False


class VerifyJobRequest(BaseModel):
    pdf_path: str | None = None
    docx_path: str | None = None
    metrics_path: str | None = None
    rubric_path: str | None = None
    forbid_in_text_citations: bool = False
    check_bold_prefix_captions: bool = True
    check_orphan_headings: bool = True
    clean_hygiene: bool = False
    topic: str | None = None
    mode: Literal["prelab", "full", "kti"] = "full"
    outputs: list[str] = Field(default_factory=lambda: ["docx", "pdf"])
