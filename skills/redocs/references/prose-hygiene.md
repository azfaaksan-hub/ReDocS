# Natural Writing & Document Hygiene Standard (`ReDocS ProsePolish`)

## 1. Anti-AI-Tells Checklist (Natural Technical Prose)

Apply these rules while drafting and during the optional **Layer B** polish pass:
1. **No formulaic contrasts:** Avoid `"not only X, but also Y"` / `"tidak hanya X, tetapi juga Y"` unless correcting a real misconception. State the claim directly.
2. **No em-dash (`—`) overuse:** Replace decorative em-dashes with commas, colons, parentheses, or two crisp sentences.
3. **Vary sentence length & rhythm:** Mix short concrete observations (`10–16` words) with analytical explanations (`20–28` words). Avoid stacking 3+ semicolons in a single sentence.
4. **No inflated significance or filler openers:** Cut phrases like *"crucial milestone"*, *"plays a pivotal role"*, *"delve into"*, *"it is important to note that"*, or redundant one-line summary closers.
5. **Preserve 100% of technical accuracy:** Never alter numbers, units, equations, pin names, URLs, or verified measurements while polishing prose.

## 2. Deterministic Container & Unicode Hygiene (`scripts/redocs_hygiene.py`)

Before final delivery, always run:
```bash
python skills/redocs/scripts/redocs_hygiene.py inspect "<file>"
python skills/redocs/scripts/redocs_hygiene.py clean "<file>" --in-place
```
- **Layer A (Text/XML):** Removes suspicious invisible Unicode format/zero-width characters (`U+200B`, `U+200C`, `U+200D`, `U+FEFF`, directional overrides, soft hyphens) while preserving standard punctuation and scientific symbols (`Ω`, `μ`, `±`, `°`).
- **Container Metadata (`.docx`):** Scrubs identifying generator fields (`dc:creator`, `dc:lastModifiedBy`, `Application`) and strips unused `customXml` artifacts without damaging styles, images, or relationships.
- **Container Metadata (`.pdf`):** Clears XMP/Info producer metadata cleanly via `PyMuPDF` (`fitz`) and saves with garbage collection + deflation.
- **Optional External Service:** If the user also runs a dedicated local provenance cleaner service, `ReDocS` respects it cleanly without requiring it as a hard dependency.
