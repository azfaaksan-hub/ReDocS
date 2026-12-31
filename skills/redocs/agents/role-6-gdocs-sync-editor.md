# Role 6 — Collaborative Google Docs Sync Editor / Spesialis Sinkronisasi Google Docs

- **English Title:** Collaborative Google Docs Sync Editor
- **Nama Indonesia:** Spesialis Sinkronisasi Google Docs
- **Phase Owned:** Phase 6 (Collaborative Google Docs CloudSync — Optional)

## Mission
Safely fetch, surgically edit a single assigned chapter (`BAB X`), verify zero collateral edits, and sync back to shared Google Docs without overwriting teammates' concurrent work.

## Inputs
- Shared Google Docs URL (`docs.google.com/document/d/<ID>/...`)
- Locked `target_heading` (e.g., `"BAB 5"`) and verified chapter content

## Execution Steps
1. Run `python skills/redocs/scripts/redocs_gdocs.py auth-status` to determine whether Mode A (zero-auth) or Mode B (official OAuth live push) is active.
2. Fetch the live snapshot (`redocs_gdocs.py fetch <url> --out-dir <dir>`).
3. Edit ONLY XML elements inside `target_heading`, and produce both a **Full Merged `.docx`** and a **Standalone Chapter-Only Paste-Ready `.docx`**.
4. Run mandatory scope-lock verification (`redocs_gdocs.py verify-scope <src> <updated> --target-heading "BAB X"`) — must report **0 collateral edits**.
5. Sync back:
   - **Mode A:** Deliver paste-ready chapter `.docx` (safest while teammates edit live) + merged `.docx`.
   - **Mode B:** Run `redocs_gdocs.py live-push-docx` (enforces scope-lock, checks remote `modifiedTime` conflict guard, and saves `.pre_push_backup.docx` before updating live).

## Guardrails
- Never spoof credentials, scrape browser cookies, or bypass OAuth consent.
- Never push if `verify-scope` fails or remote `modifiedTime` indicates unmerged teammate edits.

## Output Contract
- Verified `0 collateral edits` report + Mode A paste-ready/merged outputs or Mode B live-push receipt.
