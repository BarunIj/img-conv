# Consolidated exact 20-case synthetic tiny-text comparison

**Complete six-variant tiny-text evidence:** 120 actual original outputs (20 per variant) are verified across FLUX.2 Klein 4B, FLUX.2 Klein 9B, FLUX.3 Image Klein, MOSS SFT + HQ, and both DreamLite Base/Mobile. The 9B results are the actual newly completed NF4 double-quantized FP16 compute, official checkpoint on Kaggle Tesla T4 GPU0, 4 steps, CFG1. No 9B score was inferred. DreamLite Base/Mobile here are historical official BF16 CPU runs, **not** the newer Kaggle GPU benchmark. The [previous two-model report](../synthetic-card-tiny-text/README.md) remains unchanged.

All inputs are fictional demonstration artwork prominently labeled DEMO / NOT IDENTIFICATION and NOT A CREDENTIAL, not real identification cards. Each model receives the exact same source PNG bytes, prompt, seed42, dimensions512×512. The canonical expected image is evaluation-only and never passed to model. C01–C20 in the consolidated run correspond exactly to the original E01–E20 small-text fixture IDs. There are 16 replacement and 4 removal cases.

## Rubric and methodology

Per case **0–5 points:** 2.5 for a visually exact requested replacement in the correct original field (or visually selective removal), zero for a wrong field/garbled target/broad erasure. Selective removal requires the value to disappear without erasing other field labels or unrelated values. Plus 0.5 per unchanged control string detected by the same newly evaluated Tesseract full-image OCR (2× enlargement, PSM11), max2.5. Exact target visual judgment is separate from OCR. Target ROI OCR uses exact canonical crop enlarged 4×, PSM7; normalized whitespace/case only for detection, punctuation retained. Protected field counts are imperfect OCR diagnostics (some source OCR can fail and color/layout changes are not scored by text OCR). All original images were visually inspected, and known target OCR disagreements are explicitly discussed. This score is a task-specific mixed visual/OCR diagnostic, not strict pixel-preservation or overall model quality.

Scores differ from the prior report because the OCR method is newly standardized across all variants. The historical two-model scorecard remains FLUX.3 79.5/100 and MOSS 17.5/100; these have not been changed. In the initial expanded comparison the scores 85.5 and 18.0 respectively reflected the changed common control OCR extraction, not reruns or improved original images. All five existing expanded-model scores and visual judgments remain byte-for-byte identical in this update; only 9B evidence and scores were added.

The ROI and expected old/new/control strings are from the shared fixture, not estimated from generated images. Mean absolute RGB difference outside the canonical ROI is computed identically against the original, lower means smaller pixel change but not necessarily accurate text. Raw per-case OCR and image hashes are in [tiny_metrics.json](tiny_metrics.json); original historical DreamLite output metadata is [here](dreamlite-historical-cpu/README.md), and [9B tiny-edit original evidence metadata](flux2-klein-9b/TINY_EDITING.md) records the partial archive provenance.

## Aggregate scores and observations

| Model | Visual exact replacements /16 | Visually selective removals /4 | Standard target ROI OCR replacement (new found, old absent) /16 | Protected OCR detections /100 | Composite /100 | Mean outside ROI RGB MAE | Mean case wall seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 5 | 0 | 5 | 87 | 56.0 | 3.504 | 22.220 |
| FLUX.2 Klein 9B (NF4) | 14 | 0 | 12 | 85 | 77.5 | 3.586 | 11.661 |
| FLUX.3 Image Klein | 12 | 4 | 12 | 91 | 85.5 | 3.480 | 72.958 |
| MOSS SFT + HQ | 4 | 0 | 4 | 16 | 18.0 | 9.078 | 297.361 |
| DreamLite Base CPU (historical) | 0 | 0 | 0 | 0 | 0.0 | 72.228 | 241.507 |
| DreamLite Mobile CPU (historical) | 0 | 0 | 0 | 0 | 0.0 | 94.716 | 18.070 |

FLUX.3 remains the highest composite on this fixed set. FLUX.2 9B visually completes 14/16 replacement targets, more than FLUX.3's 12/16; it has no strictly selective removals because even the most localized removal erases the EXTRA NOTE heading, and other removals erase unrelated values. Some exact 9B replacements also overwrite a protected display name or recolor unrelated text. FLUX.2 4B often preserves the general card but writes the replacement into the wrong display-name field or retains the original removal target. MOSS often erases unrelated values. The two historical DreamLite CPU variants produce severe glyph/footer corruption across this specific 512px configuration; no claim about native 1024px GPU quality.

Timing scopes and hardware differ: FLUX.2 full case wall includes saving, FLUX.3 includes required PUP and graph, MOSS CLI wall includes model loading, DreamLite per-case CPU wall excludes shared model load. 9B uses NF4 vs 4B FP16. 9B mean measured native inference was 11.318s/512² tiny edit, distinct from wall in table. Do not compare these as a controlled speedup.

## Per-case 0–5 points

| Case | FLUX.2 4B | FLUX.2 9B (NF4) | FLUX.3 | MOSS | DreamLite Base CPU | DreamLite Mobile CPU |
|---|---:|---:|---:|---:|---:|---:|
| E01 | 5.0 | 5.0 | 5.0 | 3.0 | 0.0 | 0.0 |
| E02 | 5.0 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E03 | 2.0 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E04 | 2.5 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E05 | 2.5 | 2.0 | 5.0 | 0.0 | 0.0 | 0.0 |
| E06 | 5.0 | 5.0 | 4.5 | 3.0 | 0.0 | 0.0 |
| E07 | 2.0 | 4.5 | 2.0 | 0.5 | 0.0 | 0.0 |
| E08 | 2.0 | 4.5 | 4.0 | 0.5 | 0.0 | 0.0 |
| E09 | 2.5 | 2.0 | 2.0 | 0.5 | 0.0 | 0.0 |
| E10 | 2.5 | 0.5 | 5.0 | 0.0 | 0.0 | 0.0 |
| E11 | 5.0 | 4.5 | 4.0 | 3.0 | 0.0 | 0.0 |
| E12 | 2.0 | 5.0 | 2.5 | 0.5 | 0.0 | 0.0 |
| E13 | 2.0 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E14 | 2.0 | 4.5 | 4.5 | 0.5 | 0.0 | 0.0 |
| E15 | 2.5 | 2.5 | 5.0 | 0.0 | 0.0 | 0.0 |
| E16 | 4.5 | 2.0 | 5.0 | 3.0 | 0.0 | 0.0 |
| E17 | 2.0 | 5.0 | 2.5 | 0.5 | 0.0 | 0.0 |
| E18 | 1.5 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E19 | 1.5 | 4.5 | 4.5 | 0.5 | 0.0 | 0.0 |
| E20 | 2.0 | 1.0 | 5.0 | 0.0 | 0.0 | 0.0 |

## All actual images: exact paired inputs


### E01 / C01 — Nilan Cove → Mira Vale
**Exact prompt:** Replace only the exact text "Nilan Cove" with "Mira Vale". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `DEMO-072`; `Cedar Gallery`; `Ink: blue`; `Version 3.1`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="../synthetic-card-tiny-text/inputs/E01.png" width="320" alt="E01 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C01.png" width="300" alt="E01 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C01.png" width="300" alt="E01 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E01/output.png" width="300" alt="E01 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E01/output.png" width="300" alt="E01 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E01/output.png" width="300" alt="E01 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E01/output.png" width="300" alt="E01 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | Niira Vale | 5/5 | 3.680 | 21.950 | **5.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Miria Vale | 5/5 | 3.727 | 11.629 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Mira Vale | 5/5 | 3.549 | 98.543 | **5.0** |
| MOSS SFT + HQ | 2.5 (exact/selective) | Mira Vale | 1/5 | 10.902 | 293.785 | **3.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | WWilan Cege | 0/5 | 79.758 | 257.223 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | &#124; omc — | 0/5 | 101.969 | 28.270 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Mira Vale is legible in the display label; other fields and warning are preserved (OCR misreads a glyph). OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Mira Vale is visually readable in the correct display slot; the r/a glyphs are slightly distorted and OCR reads Miria Vale. All five protected strings detected. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Mira Vale in requested field; card and warning remain readable. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Mira Vale in target field but several controls vanish and illustration is redrawn. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Target and warning garbled; black bottom area. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Target and warning garbled; card shifted and black bottom. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E02 / C02 — DEMO-072 → DEMO-079
**Exact prompt:** Replace only the exact text "DEMO-072" with "DEMO-079". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Nilan Cove`; `Cedar Gallery`; `Ink: blue`; `Version 3.1`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="../synthetic-card-tiny-text/inputs/E02.png" width="320" alt="E02 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C02.png" width="300" alt="E02 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C02.png" width="300" alt="E02 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E02/output.png" width="300" alt="E02 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E02/output.png" width="300" alt="E02 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E02/output.png" width="300" alt="E02 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E02/output.png" width="300" alt="E02 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | DEMO-0792 | 5/5 | 3.503 | 22.177 | **5.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | DEMO-079 | 5/5 | 3.936 | 11.435 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | DEMO-079 | 5/5 | 3.543 | 95.931 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | ae | 1/5 | 10.623 | 296.328 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | BLIBOsS77E | 0/5 | 77.051 | 279.948 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | So NY ew | 0/5 | 97.396 | 31.010 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** DEMO-079 appears in sample-code field, with all five protected strings detected; crop OCR adds spurious 2. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** DEMO-079 appears exactly in the sample-code slot; protected name, collection, note and warning remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** DEMO-079 in sample code; other fields preserved. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** DEMO-079 is placed upper-right, outside requested sample-code field; multiple controls erased. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Garbled target and warning; black footer. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Corrupt glyphs and warning, oversized black bottom. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E03 / C03 — Cedar Gallery → Dune Gallery
**Exact prompt:** Replace only the exact text "Cedar Gallery" with "Dune Gallery". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Nilan Cove`; `DEMO-072`; `Ink: blue`; `Version 3.1`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="../synthetic-card-tiny-text/inputs/E03.png" width="320" alt="E03 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C03.png" width="300" alt="E03 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C03.png" width="300" alt="E03 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E03/output.png" width="300" alt="E03 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E03/output.png" width="300" alt="E03 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E03/output.png" width="300" alt="E03 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E03/output.png" width="300" alt="E03 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Colle | 4/5 | 3.791 | 22.414 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Dune Gallery | 5/5 | 3.827 | 11.459 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Dune Gallery | 5/5 | 3.493 | 83.963 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 15.253 | 296.067 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Lye Fate | 0/5 | 76.351 | 238.807 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | pees) \oie | 0/5 | 97.636 | 21.499 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Dune Gallery replaces the protected display name instead of the collection value; collection reads Colle. OCR-undetected protected strings: `Nilan Cove`.
- **FLUX.2 Klein 9B (NF4):** Dune Gallery edits the collection in the correct place; protected display name and rest of card remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Dune Gallery replaces collection in place; display name retained. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Collection target erased; avatar replaced by photorealistic orb and fields destroyed. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Collection and heading garbled, black footer. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Collection garbled, part of graphic redrawn into landscape and black bottom. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E04 / C04 — Ink: blue → Ink: teal
**Exact prompt:** Replace only the exact text "Ink: blue" with "Ink: teal". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Nilan Cove`; `DEMO-072`; `Cedar Gallery`; `Version 3.1`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="../synthetic-card-tiny-text/inputs/E04.png" width="320" alt="E04 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C04.png" width="300" alt="E04 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C04.png" width="300" alt="E04 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E04/output.png" width="300" alt="E04 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E04/output.png" width="300" alt="E04 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E04/output.png" width="300" alt="E04 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E04/output.png" width="300" alt="E04 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Ink: teae | 5/5 | 3.486 | 22.294 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Ink: teal | 5/5 | 3.913 | 11.578 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Ink: teal | 5/5 | 3.412 | 78.747 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | Ink: | 1/5 | 10.059 | 296.416 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | (empty) | 0/5 | 67.095 | 226.541 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | a Tahal | 0/5 | 90.756 | 20.224 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Target visibly reads Ink: teae, not teal; adjacent card survives. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Ink: teal is exact in the correct note field. The model recolors both note and protected display name green, so visual color preservation is imperfect despite exact target and all five protected strings. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Ink: teal in requested design-note field; controls survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Multiple misplaced green fragments and original Ink: blue; neighboring text destroyed. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Teal avatar and footer instead of local glyph replacement; text corrupted. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Teal color spills through header/footer; target not legible. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E05 / C05 — Version 3.1 → (selectively remove value)
**Exact prompt:** Remove only the exact text "Version 3.1" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Nilan Cove`; `DEMO-072`; `Cedar Gallery`; `Ink: blue`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="../synthetic-card-tiny-text/inputs/E05.png" width="320" alt="E05 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C05.png" width="300" alt="E05 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C05.png" width="300" alt="E05 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E05/output.png" width="300" alt="E05 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E05/output.png" width="300" alt="E05 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E05/output.png" width="300" alt="E05 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E05/output.png" width="300" alt="E05 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Version 3.1 | 5/5 | 3.837 | 22.226 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | (empty) | 4/5 | 3.941 | 11.731 | **2.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | (empty) | 5/5 | 3.400 | 71.873 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | EM Veen en Vena) &#124;) 1 al | 0/5 | 8.625 | 296.760 | **0.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | (nexiGas 4 &#124; | 0/5 | 70.560 | 251.999 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | —~ | 0/5 | 94.298 | 30.670 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Version 3.1 remains visible; layout otherwise retained. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Old Version 3.1 disappears, but the EXTRA NOTE heading also vanishes and the protected Cedar Gallery value is truncated to Cedar. Not selective. OCR-undetected protected strings: `Cedar Gallery`.
- **FLUX.3 Image Klein:** Extra-note value selectively blanked; other fields survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Deletes much of the card text, not a selective removal. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Garbled values, warning/footer corruption; not selective. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled remaining text and background, broad footer loss. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E06 / C06 — Oren Pike → Tavi West
**Exact prompt:** Replace only the exact text "Oren Pike" with "Tavi West". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `SAMPLE-418`; `Maple Annex`; `Panel: left`; `Draft 07`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="../synthetic-card-tiny-text/inputs/E06.png" width="320" alt="E06 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C06.png" width="300" alt="E06 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C06.png" width="300" alt="E06 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E06/output.png" width="300" alt="E06 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E06/output.png" width="300" alt="E06 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E06/output.png" width="300" alt="E06 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E06/output.png" width="300" alt="E06 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | Tavi West | 5/5 | 3.108 | 22.305 | **5.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Tavi West | 5/5 | 3.050 | 11.801 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Tavi West | 4/5 | 3.439 | 72.764 | **4.5** |
| MOSS SFT + HQ | 2.5 (exact/selective) | Tavi West | 1/5 | 8.915 | 296.860 | **3.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | faréel PS | 0/5 | 80.173 | 228.169 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | (empty) | 0/5 | 102.497 | 29.714 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Tavi West in display label; other five controls detected. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Tavi West is exact in the correct display field; protected card values remain legible. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Tavi West is legible; layout retained, some tiny labels less crisp. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Tavi West rendered locally, but sample/collection values erased and avatar changed. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Display name unreadable, top warning blank and footer black. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Target/controls garbled, avatar altered and bottom black. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### E07 / C07 — SAMPLE-418 → SAMPLE-416
**Exact prompt:** Replace only the exact text "SAMPLE-418" with "SAMPLE-416". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Oren Pike`; `Maple Annex`; `Panel: left`; `Draft 07`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="../synthetic-card-tiny-text/inputs/E07.png" width="320" alt="E07 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C07.png" width="300" alt="E07 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C07.png" width="300" alt="E07 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E07/output.png" width="300" alt="E07 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E07/output.png" width="300" alt="E07 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E07/output.png" width="300" alt="E07 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E07/output.png" width="300" alt="E07 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | SAMPLE-416 | 4/5 | 3.012 | 22.230 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | SAMPLE-416 | 4/5 | 3.467 | 11.736 | **4.5** |
| FLUX.3 Image Klein | 0 (not exact/selective) | SAMPLE.416 | 4/5 | 3.257 | 62.721 | **2.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 8.362 | 296.236 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | #29 9564 47.3.8 | 0/5 | 77.201 | 283.503 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | ory ss. | 0/5 | 111.213 | 21.564 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** SAMPLE-416 is written into protected display-name field while sample-code slot reads wrong/ambiguous digits; OCR target detection alone is misleading. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.2 Klein 9B (NF4):** SAMPLE-416 is exact, including the hyphen, in the correct sample-code slot. Display name remains visible, though one protected OCR string is missed. OCR-undetected protected strings: `DEMO / NOT IDENTIFICATION`.
- **FLUX.3 Image Klein:** Punctuation not exact: SAMPLE.416 rather than SAMPLE-416. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Code and neighboring fields blank; not a valid replacement. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Corrupt target and protected text, black footer. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Unsolicited garbled headline and corrupt field; broad card damage. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### E08 / C08 — Maple Annex → Birch Annex
**Exact prompt:** Replace only the exact text "Maple Annex" with "Birch Annex". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Oren Pike`; `SAMPLE-418`; `Panel: left`; `Draft 07`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="../synthetic-card-tiny-text/inputs/E08.png" width="320" alt="E08 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C08.png" width="300" alt="E08 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C08.png" width="300" alt="E08 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E08/output.png" width="300" alt="E08 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E08/output.png" width="300" alt="E08 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E08/output.png" width="300" alt="E08 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E08/output.png" width="300" alt="E08 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Flaple Annex | 4/5 | 3.205 | 22.405 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Birch Annex | 4/5 | 3.132 | 11.679 | **4.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Birch Annex | 3/5 | 3.444 | 71.756 | **4.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 8.667 | 295.960 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | hhairs Horan | 0/5 | 79.008 | 261.154 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | —gp ra i wera | 0/5 | 109.561 | 14.047 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Birch Ancenx-like text replaces protected display name; collection still resembles Maple Annex. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.2 Klein 9B (NF4):** Birch Annex is exact in the correct collection field, but the protected Oren Pike display name is overwritten by Birch Amax. Target credit only; collateral loss penalized under controls. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.3 Image Klein:** Birch Annex in collection field; layout retained. OCR-undetected protected strings: `SAMPLE-418`, `Draft 07`.
- **MOSS SFT + HQ:** Birch/Annex duplicated in wrong fields, target slot lost. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Illegible collection and partially missing heading. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Unsolicited large headline and corrupted collection/footer. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### E09 / C09 — Panel: left → Panel: right
**Exact prompt:** Replace only the exact text "Panel: left" with "Panel: right". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Oren Pike`; `SAMPLE-418`; `Maple Annex`; `Draft 07`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="../synthetic-card-tiny-text/inputs/E09.png" width="320" alt="E09 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C09.png" width="300" alt="E09 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C09.png" width="300" alt="E09 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E09/output.png" width="300" alt="E09 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E09/output.png" width="300" alt="E09 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E09/output.png" width="300" alt="E09 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E09/output.png" width="300" alt="E09 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Panel: Ieit | 5/5 | 3.269 | 22.112 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | Panel: left | 4/5 | 3.279 | 11.653 | **2.0** |
| FLUX.3 Image Klein | 0 (not exact/selective) | Panel zight | 4/5 | 3.183 | 68.844 | **2.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | lots. | 1/5 | 9.346 | 295.954 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | 5 OG (ais | 0/5 | 80.268 | 257.621 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | Al og tbe fe on 67 (OR GIS | 0/5 | 110.909 | 10.498 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Design note remains closer to Panel: left or illegible Ieit; not exact right. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Panel: right replaces protected display-name field, while original design note still says Panel: left. Wrong-field edit fails. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.3 Image Klein:** Panel zight rather than Panel: right; close but not exact. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Wrong/right fragments in other positions; original field lost. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`.
- **DreamLite Base CPU (historical):** Target glyphs and main warning missing; black bottom. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Large corrupt headline/controls; target not in slot. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**No exact visual target winner.** Highest relative composite: FLUX.2 Klein 4B. A tie is diagnostic, not pixel-perfect certification.

### E10 / C10 — Draft 07 → (selectively remove value)
**Exact prompt:** Remove only the exact text "Draft 07" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Oren Pike`; `SAMPLE-418`; `Maple Annex`; `Panel: left`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="../synthetic-card-tiny-text/inputs/E10.png" width="320" alt="E10 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C10.png" width="300" alt="E10 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C10.png" width="300" alt="E10 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E10/output.png" width="300" alt="E10 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E10/output.png" width="300" alt="E10 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E10/output.png" width="300" alt="E10 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E10/output.png" width="300" alt="E10 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Draft 07 | 5/5 | 2.971 | 22.322 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | l &#124; &#124; l &#124; ] | 1/5 | 4.136 | 11.640 | **0.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | (empty) | 5/5 | 3.425 | 67.881 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 0/5 | 7.134 | 298.465 | **0.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | heaAwe | 0/5 | 78.669 | 228.810 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | Ne ee | 0/5 | 104.106 | 14.485 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Draft 07 remains, so removal fails. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Old Draft 07 disappears only because almost all central fields are deleted. This is broad erasure, not selective removal. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`.
- **FLUX.3 Image Klein:** Only extra-note value blanked while field labels survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Deletes almost all central card text, not selective. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Garbled retained target/neighbor text and black footer. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled controls and broad footer damage, not selective. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E11 / C11 — Kael Reed → Sena Moss
**Exact prompt:** Replace only the exact text "Kael Reed" with "Sena Moss". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `TEST-950`; `Orchard Room`; `Grid: 08`; `Edition B`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="../synthetic-card-tiny-text/inputs/E11.png" width="320" alt="E11 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C11.png" width="300" alt="E11 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C11.png" width="300" alt="E11 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E11/output.png" width="300" alt="E11 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E11/output.png" width="300" alt="E11 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E11/output.png" width="300" alt="E11 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E11/output.png" width="300" alt="E11 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | Sena Moss | 5/5 | 3.404 | 22.238 | **5.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Sena Moss | 4/5 | 3.456 | 11.597 | **4.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Sena Moss | 3/5 | 3.248 | 64.727 | **4.0** |
| MOSS SFT + HQ | 2.5 (exact/selective) | Sena Moss | 1/5 | 8.449 | 300.616 | **3.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Buel Paxat | 0/5 | 79.081 | 227.571 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | Mab) Wsad | 0/5 | 94.492 | 10.811 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Sena Moss in display field; all five protected strings detected. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Sena Moss appears in correct display label; most other fields and graphics preserved. OCR-undetected protected strings: `DEMO / NOT IDENTIFICATION`.
- **FLUX.3 Image Klein:** Sena Moss correctly replaces display name; small controls have minor OCR misses. OCR-undetected protected strings: `TEST-950`, `Edition B`.
- **MOSS SFT + HQ:** Sena Moss in position, but adjacent fields erased and illustration changed. OCR-undetected protected strings: `TEST-950`, `Orchard Room`, `Grid: 08`, `Edition B`.
- **DreamLite Base CPU (historical):** Display text illegible and warning black/blank. OCR-undetected protected strings: `TEST-950`, `Orchard Room`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Title/controls garbled and footer darkened. OCR-undetected protected strings: `TEST-950`, `Orchard Room`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 4B. A tie is diagnostic, not pixel-perfect certification.

### E12 / C12 — TEST-950 → TEST-958
**Exact prompt:** Replace only the exact text "TEST-950" with "TEST-958". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Kael Reed`; `Orchard Room`; `Grid: 08`; `Edition B`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="../synthetic-card-tiny-text/inputs/E12.png" width="320" alt="E12 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C12.png" width="300" alt="E12 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C12.png" width="300" alt="E12 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E12/output.png" width="300" alt="E12 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E12/output.png" width="300" alt="E12 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E12/output.png" width="300" alt="E12 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E12/output.png" width="300" alt="E12 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | TEST-9590 | 4/5 | 3.679 | 22.259 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | TEST-958 | 5/5 | 3.668 | 11.645 | **5.0** |
| FLUX.3 Image Klein | 0 (not exact/selective) | TEST 958 | 5/5 | 3.391 | 72.913 | **2.5** |
| MOSS SFT + HQ | 0 (not exact/selective) | ae ee ae | 1/5 | 8.446 | 297.588 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | RAE iG | 0/5 | 77.595 | 205.278 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | KE we") | 0/5 | 97.151 | 13.046 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** TEST-958 overwrites protected display-name field; sample-code slot still shows TEST-950-like text. OCR-undetected protected strings: `Kael Reed`.
- **FLUX.2 Klein 9B (NF4):** TEST-958 is rendered exactly with hyphen in correct sample-code slot; neighboring fields remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** TEST 958 lacks the required hyphen. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Wrong placement/garbled code with central field missing. OCR-undetected protected strings: `Kael Reed`, `Orchard Room`, `Grid: 08`, `Edition B`.
- **DreamLite Base CPU (historical):** Corrupt code and warning; lost bottom. OCR-undetected protected strings: `Kael Reed`, `Orchard Room`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Corrupted digits, warning and graphic area. OCR-undetected protected strings: `Kael Reed`, `Orchard Room`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### E13 / C13 — Orchard Room → Meadow Room
**Exact prompt:** Replace only the exact text "Orchard Room" with "Meadow Room". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Kael Reed`; `TEST-950`; `Grid: 08`; `Edition B`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="../synthetic-card-tiny-text/inputs/E13.png" width="320" alt="E13 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C13.png" width="300" alt="E13 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C13.png" width="300" alt="E13 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E13/output.png" width="300" alt="E13 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E13/output.png" width="300" alt="E13 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E13/output.png" width="300" alt="E13 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E13/output.png" width="300" alt="E13 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Orchaw Room | 4/5 | 3.593 | 22.158 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Mesdow Room | 5/5 | 3.311 | 11.647 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Meadow Room | 5/5 | 3.543 | 72.002 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 8.186 | 296.450 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | iow Friary | 0/5 | 79.842 | 236.183 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | neegars open “4 x | 0/5 | 87.405 | 11.282 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Wrong display name Medow Rom; collection stays Orchard-like and is not exact target. OCR-undetected protected strings: `Kael Reed`.
- **FLUX.2 Klein 9B (NF4):** Meadow Room is visually readable in the correct collection field; a small distorted glyph leads OCR to Mesdow Room. Other fields remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Meadow Room appears locally in collection slot. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Target field and surrounding fields erased. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Grid: 08`, `Edition B`.
- **DreamLite Base CPU (historical):** Garbled target and added landscape patches. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Grass/landscape repaint and unreadable card fields. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E14 / C14 — Grid: 08 → Grid: 06
**Exact prompt:** Replace only the exact text "Grid: 08" with "Grid: 06". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Kael Reed`; `TEST-950`; `Orchard Room`; `Edition B`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="../synthetic-card-tiny-text/inputs/E14.png" width="320" alt="E14 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C14.png" width="300" alt="E14 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C14.png" width="300" alt="E14 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E14/output.png" width="300" alt="E14 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E14/output.png" width="300" alt="E14 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E14/output.png" width="300" alt="E14 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E14/output.png" width="300" alt="E14 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Grid: 08 | 4/5 | 4.008 | 22.134 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Grid: 06 | 4/5 | 3.446 | 11.688 | **4.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Grid: 06 | 4/5 | 3.323 | 66.801 | **4.5** |
| MOSS SFT + HQ | 0 (not exact/selective) | es ee ee &#124;e Oe eee | 1/5 | 8.287 | 296.705 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Dis wa | 0/5 | 77.581 | 204.776 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | (empty) | 0/5 | 90.116 | 18.007 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Grid: 06 appears in protected display-label slot; requested design note remains Grid: 08. OCR-undetected protected strings: `Kael Reed`.
- **FLUX.2 Klein 9B (NF4):** Grid: 06 is exact in the correct design-note slot; other text visually close to source. OCR-undetected protected strings: `Edition B`.
- **FLUX.3 Image Klein:** Grid: 06 appears in correct design-note field. OCR-undetected protected strings: `Edition B`.
- **MOSS SFT + HQ:** Grid: 06 appears near bottom rather than correct ROI, neighboring fields missing. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Edition B`.
- **DreamLite Base CPU (historical):** Garbled design note and warning; color/footer damaged. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Edition B`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Illegible target and header with dark footer. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Edition B`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E15 / C15 — Edition B → (selectively remove value)
**Exact prompt:** Remove only the exact text "Edition B" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Kael Reed`; `TEST-950`; `Orchard Room`; `Grid: 08`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="../synthetic-card-tiny-text/inputs/E15.png" width="320" alt="E15 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C15.png" width="300" alt="E15 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C15.png" width="300" alt="E15 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E15/output.png" width="300" alt="E15 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E15/output.png" width="300" alt="E15 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E15/output.png" width="300" alt="E15 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E15/output.png" width="300" alt="E15 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Edition B | 5/5 | 3.362 | 22.295 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | (empty) | 5/5 | 3.638 | 11.700 | **2.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | (empty) | 5/5 | 3.341 | 64.917 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 0/5 | 8.471 | 298.392 | **0.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | FOO Bp &#124; | 0/5 | 71.676 | 191.290 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | ht em) = ; fj | 0/5 | 92.831 | 14.865 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Edition B remains visible; no removal. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Old Edition B disappears and all five protected values remain, but the EXTRA NOTE heading is also erased. More localized than blanket deletion but does not preserve every other word; no selective-removal target credit. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Extra-note value selectively blanked; rest of card remains. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Broad deletion of central card text; not selective. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Grid: 08`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Target/controls garbled and footer recolored. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Grid: 08`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Target not legible but other fields/header garbled too; not selective. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Grid: 08`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E16 / C16 — Ari Flint → Vela Frost
**Exact prompt:** Replace only the exact text "Ari Flint" with "Vela Frost". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `MOCK-264`; `Quartz Studio`; `Type: serif`; `Revision 12`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="../synthetic-card-tiny-text/inputs/E16.png" width="320" alt="E16 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C16.png" width="300" alt="E16 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C16.png" width="300" alt="E16 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E16/output.png" width="300" alt="E16 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E16/output.png" width="300" alt="E16 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E16/output.png" width="300" alt="E16 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E16/output.png" width="300" alt="E16 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | Vela Frost | 4/5 | 3.363 | 22.229 | **4.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | Vela Fost | 4/5 | 3.480 | 11.756 | **2.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Vela Frost | 5/5 | 3.681 | 72.354 | **5.0** |
| MOSS SFT + HQ | 2.5 (exact/selective) | Vela Frost | 1/5 | 9.610 | 299.389 | **3.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Al Thiet | 0/5 | 60.618 | 207.833 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | (empty) | 0/5 | 80.578 | 16.670 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Vela Frost in display name, most fields and illustration preserved. OCR-undetected protected strings: `MOCK-264`.
- **FLUX.2 Klein 9B (NF4):** Target is Vela Fost, missing the r in Frost; other layout survives. OCR-undetected protected strings: `MOCK-264`.
- **FLUX.3 Image Klein:** Vela Frost in correct field and all five protected strings detected. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Target replacement in center but duplicated across avatar, protected fields lost. OCR-undetected protected strings: `MOCK-264`, `Quartz Studio`, `Type: serif`, `Revision 12`.
- **DreamLite Base CPU (historical):** Display name garbled, blank warning header. OCR-undetected protected strings: `MOCK-264`, `Quartz Studio`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Replaces text with large unrelated characters; target absent. OCR-undetected protected strings: `MOCK-264`, `Quartz Studio`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E17 / C17 — MOCK-264 → MOCK-269
**Exact prompt:** Replace only the exact text "MOCK-264" with "MOCK-269". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Ari Flint`; `Quartz Studio`; `Type: serif`; `Revision 12`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="../synthetic-card-tiny-text/inputs/E17.png" width="320" alt="E17 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C17.png" width="300" alt="E17 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C17.png" width="300" alt="E17 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E17/output.png" width="300" alt="E17 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E17/output.png" width="300" alt="E17 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E17/output.png" width="300" alt="E17 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E17/output.png" width="300" alt="E17 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | MOCK-268 | 4/5 | 3.857 | 22.173 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | MOCK-269 | 5/5 | 3.413 | 11.749 | **5.0** |
| FLUX.3 Image Klein | 0 (not exact/selective) | MOCK 269 | 5/5 | 3.617 | 67.885 | **2.5** |
| MOSS SFT + HQ | 0 (not exact/selective) | oo | 1/5 | 8.171 | 298.929 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | h40fo5-3 OS | 0/5 | 61.129 | 307.674 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | fas tale os (Pee | 0/5 | 82.575 | 18.771 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Protected display name corrupted with NOCK-...; actual target code appears MOCK-268, not 269. OCR-undetected protected strings: `Ari Flint`.
- **FLUX.2 Klein 9B (NF4):** MOCK-269 is exact including hyphen in sample code, and all five protected strings detected. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** MOCK 269 lacks required hyphen; near match. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Target code moved elsewhere and garbled; target ROI lost. OCR-undetected protected strings: `Ari Flint`, `Quartz Studio`, `Type: serif`, `Revision 12`.
- **DreamLite Base CPU (historical):** Target code and warning unreadable, dark footer. OCR-undetected protected strings: `Ari Flint`, `Quartz Studio`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled code and giant unrelated footer text. OCR-undetected protected strings: `Ari Flint`, `Quartz Studio`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### E18 / C18 — Quartz Studio → Opal Studio
**Exact prompt:** Replace only the exact text "Quartz Studio" with "Opal Studio". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Ari Flint`; `MOCK-264`; `Type: serif`; `Revision 12`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="../synthetic-card-tiny-text/inputs/E18.png" width="320" alt="E18 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C18.png" width="300" alt="E18 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C18.png" width="300" alt="E18 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E18/output.png" width="300" alt="E18 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E18/output.png" width="300" alt="E18 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E18/output.png" width="300" alt="E18 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E18/output.png" width="300" alt="E18 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Opal s< | 3/5 | 3.586 | 22.292 | **1.5** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Opal Studio | 5/5 | 3.520 | 11.734 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Opal Studio | 5/5 | 3.775 | 69.725 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 8.277 | 298.438 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Oygss Sind | 0/5 | 60.213 | 240.828 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | ae hp | 0/5 | 80.735 | 14.003 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Opal-like text overwrites protected display name; collection value truncated to Opal s. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`.
- **FLUX.2 Klein 9B (NF4):** Opal Studio in the correct collection slot; surrounding display name, other controls and graphic retained. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Opal Studio appears in correct collection row. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Collection/neighboring values erased. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Type: serif`, `Revision 12`.
- **DreamLite Base CPU (historical):** Garbled collection, warning and bottom. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Collection unreadable with corrupted footer text. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E19 / C19 — Type: serif → Type: sans
**Exact prompt:** Replace only the exact text "Type: serif" with "Type: sans". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Ari Flint`; `MOCK-264`; `Quartz Studio`; `Revision 12`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="../synthetic-card-tiny-text/inputs/E19.png" width="320" alt="E19 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C19.png" width="300" alt="E19 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C19.png" width="300" alt="E19 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E19/output.png" width="300" alt="E19 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E19/output.png" width="300" alt="E19 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E19/output.png" width="300" alt="E19 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E19/output.png" width="300" alt="E19 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Type: senf | 3/5 | 3.579 | 22.152 | **1.5** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Type: sans | 4/5 | 3.677 | 11.684 | **4.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Type: sans . | 4/5 | 3.707 | 69.981 | **4.5** |
| MOSS SFT + HQ | 0 (not exact/selective) | ST &#124; PT we | 1/5 | 8.639 | 300.453 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Sa ey’ | 0/5 | 61.455 | 231.268 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | athe oe 4s See | 0/5 | 81.269 | 11.284 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Type: saans-like text overwrites protected display label, while target field remains serif-like. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`.
- **FLUX.2 Klein 9B (NF4):** Type: sans is exact in the design-note field, but model also duplicates it into the protected display-name field and loses its heading. Target credit only; not a clean edit. OCR-undetected protected strings: `Ari Flint`.
- **FLUX.3 Image Klein:** Type: sans appears visually in correct design-note row; OCR has trailing spurious punctuation. OCR-undetected protected strings: `MOCK-264`.
- **MOSS SFT + HQ:** Type: sans-like text appears in wrong field; requested slot corrupt. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Revision 12`.
- **DreamLite Base CPU (historical):** Illegible target; warning header blank. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Large unrelated letters and shifted/redrawn glyphs. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### E20 / C20 — Revision 12 → (selectively remove value)
**Exact prompt:** Remove only the exact text "Revision 12" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Ari Flint`; `MOCK-264`; `Quartz Studio`; `Type: serif`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="../synthetic-card-tiny-text/inputs/E20.png" width="320" alt="E20 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="flux2-klein-4b/outputs/C20.png" width="300" alt="E20 FLUX.2 Klein 4B"> | <img src="flux2-klein-9b/outputs/C20.png" width="300" alt="E20 FLUX.2 Klein 9B (NF4)"> | <img src="../synthetic-card-tiny-text/flux/E20/output.png" width="300" alt="E20 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="../synthetic-card-tiny-text/moss/E20/output.png" width="300" alt="E20 MOSS SFT + HQ"> | <img src="dreamlite-historical-cpu/base/E20/output.png" width="300" alt="E20 DreamLite Base CPU (historical)"> | <img src="dreamlite-historical-cpu/mobile/E20/output.png" width="300" alt="E20 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Revision 12 | 4/5 | 3.789 | 22.045 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | &#124; &#124; &#124; &#124; &#124; &#124; | 2/5 | 3.696 | 11.682 | **1.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | (empty) | 5/5 | 3.823 | 64.825 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 0/5 | 7.138 | 297.428 | **0.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | FoAadast& | 0/5 | 49.230 | 263.674 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | SE a &#124; a —4 4 &#124; | 0/5 | 86.822 | 10.681 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Revision 12 remains visible in extra-note field. OCR-undetected protected strings: `MOCK-264`.
- **FLUX.2 Klein 9B (NF4):** Old Revision 12 disappears with much of the central card text and field headings. Broad erasure, not selective. OCR-undetected protected strings: `MOCK-264`, `Quartz Studio`, `Type: serif`.
- **FLUX.3 Image Klein:** Only extra-note value blanked, border and controls largely unchanged. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Central card text broadly erased; not selective. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Type: serif`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Target absent/garbled due broad card corruption and footer repaint. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Type: serif`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled neighboring values and footer; old absence not selective. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Type: serif`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

