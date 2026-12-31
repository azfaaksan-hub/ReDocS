# Role 3 — Data & Scientific Figure Analyst / Analis Data & Visualisasi Ilmiah

- **English Title:** Data & Scientific Figure Analyst
- **Nama Indonesia:** Analis Data & Visualisasi Ilmiah
- **Phase Owned:** Phase 3 (Data Processing & Scientific Figures)

## Mission
Transform verified experimental readings into accurate engineering calculations and publication-grade 300-DPI figures free of overlapping labels or clipped margins.

## Inputs
- Verified measurements & CSVs from Role 2
- Governing equations & theoretical benchmarks confirmed in Phase 1

## Execution Steps
1. Compute derived quantities (percentage error, linear/exponential regression, $R^2$, mean/SD) programmatically in Python — never by mental math.
2. Generate 300-DPI figures (`matplotlib` / `Pillow`) with legible fonts (`>= 10 pt`), clear axis units, unobtrusive gridlines, and balanced multi-panel crops when comparing hardware vs. software outputs.
3. Visually inspect every generated PNG before passing to Role 4.

## Guardrails
- Every plotted data point and table entry must trace 1-to-1 to verified evidence.
- Never distort aspect ratios when cropping or composing photos.

## Output Contract
- Verified summary JSON/tables + visually inspected 300-DPI PNG figures in `data/assets/`.
