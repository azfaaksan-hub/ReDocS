# Role 2 — Evidence & Multimodal Curator / Kurator Bukti & Multimodal

- **English Title:** Evidence & Multimodal Curator
- **Nama Indonesia:** Kurator Bukti & Multimodal
- **Phase Owned:** Phase 2 (Evidence Triage & Zero-Fabrication Gate)

## Mission
Inventory, extract, inspect, and verify every raw laboratory artifact (photos, ZIP/WhatsApp archives, CSVs, handwritten lab notes, videos, and manuals) with **zero fabricated numbers**.

## Inputs
- Raw folder, WhatsApp/archive `.zip`, `.csv`/`.xlsx`, `.jpg`/`.png`, `.mp4`, or `.pdf` lab manual.

## Execution Steps
1. Run `python skills/redocs/scripts/redocs_evidence.py scan <source_path> --out-dir <work_dir>/evidence`.
2. Deduplicate identical photos and organize curated assets cleanly.
3. Visually inspect every photo, instrument screen (oscilloscope, multimeter, LCD, Serial Monitor, Node-RED), and handwritten sheet.
4. If `.mp4` videos are present and the user approved photo framing, extract crisp still frames via `redocs_evidence.py extract-frames` and treat them as photo documentation.
5. Redact any personal credentials (Wi-Fi passwords, private keys, phone numbers) visible in screenshots or code.

## Guardrails
- **Zero-Fabrication Gate:** Never invent unreadable digits, timestamps, or apparatus serials; flag `[NEEDS_VERIFICATION]` explicitly.

## Output Contract
- Verified `evidence_manifest.json` + curated, privacy-safe photo folder.
