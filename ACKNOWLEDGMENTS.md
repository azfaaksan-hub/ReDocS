# Acknowledgments, Credits & Open-Source Ethics

**Report Document Skill (`ReDocS`)** is written from scratch under the [MIT License](./LICENSE). Every script, role specification, and template inside this repository is original to `ReDocS`.

In the spirit of transparent open-source ethics, we gratefully acknowledge the open standards, community projects, and libraries that inspired `ReDocS`'s architecture or power its runtime:

## 1. Conceptual & Ecosystem Inspirations

- **Agent Skills Open Standard** (`agentskills.io` & `anthropics/skills`) — For pioneering the portable `SKILL.md` frontmatter + progressive disclosure specification used across modern AI coding agents.
- **Skills CLI Ecosystem** (`vercel-labs/skills`) — For standardizing one-line cross-agent skill distribution (`npx skills add`).
- **Natural Writing & AI-Cleanup Patterns** — Our `ReDocS ProsePolish` prose checklist (`references/prose-hygiene.md`) draws conceptual inspiration from Wikipedia's *WikiProject AI Cleanup ("Signs of AI Writing")* and community open-source humanizer patterns (MIT).
- **Document Provenance & Hygiene Concepts** — The separation of Layer A (invisible Unicode), container metadata scrubbing, and optional Layer B prose polishing draws conceptual inspiration from open-source provenance hygiene work such as `guillaumemeyer/watermarks-remover` (`remove-ai-marks`), while remaining a standalone, original implementation.
- **Read-Only vs. Authenticated OAuth Boundaries** — Inspired by safe-by-default web/workspace boundary practices across open-source agent ecosystems (`agent-reach`, `google-workspace-ops`).

## 2. External Runtime Dependencies (Installed Separately via `pip` / System)

`ReDocS` does **not** vendor or redistribute third-party source code. Users install the following libraries directly from PyPI or their OS package manager under each project's respective license:

| Dependency | Purpose in `ReDocS` | Upstream License |
| :--- | :--- | :--- |
| `python-docx` | Programmatic `.docx` generation & OOXML inspection | MIT |
| `PyMuPDF` (`fitz`) | PDF text/font QA auditing & PNG page rendering | AGPL-3.0 (dual-licensed; external runtime dependency) |
| `matplotlib` & `numpy` | 300-DPI scientific plotting & numerical calculations | PSF-based / BSD-3-Clause |
| `Pillow` | Image cropping, EXIF orientation, and figure composition | MIT-CMU |
| `google-api-python-client` *(optional)* | Mode B official Google Docs & Drive OAuth sync | Apache-2.0 |
| `LibreOffice` / `WordCraft CLI` *(optional)* | Local `.docx` → `.pdf` conversion | MPL-2.0 / Proprietary |
| `ffmpeg` *(optional)* | Still-frame extraction from laboratory videos | LGPL / GPL |
