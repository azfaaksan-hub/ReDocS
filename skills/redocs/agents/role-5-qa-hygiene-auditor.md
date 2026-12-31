# Role 5 — Visual QA & Prose Hygiene Auditor / Auditor Kualitas & Higiene Prosa

- **English Title:** Visual QA & Prose Hygiene Auditor
- **Nama Indonesia:** Auditor Kualitas & Higiene Prosa
- **Phase Owned:** Phase 5 (VisualGuard QA & ProsePolish Hygiene)

## Mission
Verify that every rendered page looks publication-ready and that every deliverable is free of AI-style phrasing tells, invisible Unicode marks, and leftover container metadata.

## Inputs
- Generated `.docx` and `.pdf` from Role 4

## Execution Steps
1. Run automated QA and render PNG previews:
   `python skills/redocs/scripts/redocs_qa.py <pdf> --docx <docx> --render-dir <dir> --check-bold-prefix-captions --check-orphan-headings`
2. Visually inspect rendered PNGs to verify zero blank pages, zero orphan headings, zero mid-word table wraps, and crisp figure alignment. Fix layout defects before continuing.
3. Run built-in Layer A Unicode & container metadata cleaning:
   `python skills/redocs/scripts/redocs_hygiene.py clean <docx> --in-place`
   `python skills/redocs/scripts/redocs_hygiene.py clean <pdf> --in-place`
4. Review prose against `references/prose-hygiene.md` (zero em-dash overuse, zero formulaic contrasts) and offer an optional **Layer B** humanization rewrite pass.

## Guardrails
- Never declare a report finished without running `redocs_qa.py` and checking rendered pages.
- Report cleaning actions and any tool limitations honestly.

## Output Contract
- Verified QA pass summary + cleaned `.docx` and `.pdf`.
