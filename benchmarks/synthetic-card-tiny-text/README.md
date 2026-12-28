# Matched 20-case tiny-text editing: FLUX.3 vs MOSS Image SFT

**Fictional demonstration art only.** All source cards prominently say DEMO / NOT IDENTIFICATION and NOT A CREDENTIAL. No real person, identification document or supplied personal image is included.

Both models ran the same 20 source PNG paths (some repeated source bytes), prompt strings, seed 42 and 512×512 dimensions. All 40 original outputs and every input SHA-256 were verified from the actual runs. The synthetic expected render is evaluation-only, never a model input. 16 replacement tasks and 4 removals; removals are separately diagnosed, never counted as replacement successes.

## Summary

| Metric | FLUX.3 Image Klein | MOSS Image SFT + HQ Edit |
|---|---:|---:|
| Exact replacement OCR, new found and old absent (out of 16) | 12 | 4 |
| Old target absent on removals (diagnostic only, out of 4) | 4 | 4 |
| Recorded unchanged-control strings detected (out of 100) | 79 | 15 |
| Cases with all five controls detected | 4 | 0 |
| Mean measured per-case wall seconds | 72.958 | 297.361 |
| Mean absolute RGB difference outside target ROI, 0–255 (lower = closer) | 3.480 | 9.078 |

**Visual result:** FLUX is the relative preference on all 20 pairs because it preserves more adjacent text and card structure. This is not a 20/20 strict success rate. E07, E09, E12 and E17 have no exact replacement winner because both models miss the exact target. FLUX removals look more selective, but a separate OCR absence diagnostic alone is insufficient to certify erasure. Neither model demonstrated pixel-identical preservation.

OCR is an imperfect diagnostic, particularly for 13–15px type and punctuation. Recorded control counts use each run’s OCR and may include OCR false negatives on the input. Both use cropped target OCR; implementations differ. Outside-target MAE was independently recomputed identically from original RGB output versus source using the canonical ROI. A lower MAE does not by itself prove correct text.

## Benchmark-specific 100-point scorecard

Each of the 20 cases is worth 5 points, with **2.5 points** for an exact replacement in the target region (new text detected and old text absent), or a visually selective removal in the target field (not broad erasure); and **0.5 points per unchanged control string detected**, maximum 2.5. Removal target credit alone does not mean the entire edit is clean: collateral text errors are penalized under controls. The score is a task-specific diagnostic, not a universal model rating, and OCR can misread tiny punctuation.

| Case | FLUX.3 /5 | MOSS SFT /5 |
|---|---:|---:|
| E01 | 4.5 | 2.5 |
| E02 | 5 | 0 |
| E03 | 5 | 0.5 |
| E04 | 5 | 0 |
| E05 | 4.5 | 0.5 |
| E06 | 4 | 3 |
| E07 | 2 | 0.5 |
| E08 | 4 | 0.5 |
| E09 | 2 | 0.5 |
| E10 | 4.5 | 0.5 |
| E11 | 4 | 3 |
| E12 | 2 | 0.5 |
| E13 | 4.5 | 0.5 |
| E14 | 4.5 | 0.5 |
| E15 | 4.5 | 0.5 |
| E16 | 4 | 2.5 |
| E17 | 2.5 | 0.5 |
| E18 | 4.5 | 0.5 |
| E19 | 4 | 0.5 |
| E20 | 4.5 | 0 |
| **Total /100** | **79.5** | **17.5** |

FLUX scored exactly 2/5 on E07 (`SAMPLE.416` instead of `SAMPLE-416`), E09 (`Panel zight` instead of `Panel: right`), and E12 (`TEST 958` instead of `TEST-958`); E17 scored 2.5/5 (`MOCK 269` instead of `MOCK-269`). No FLUX case fell below 2/5. The remaining 16 achieved 4–5/5.

## Settings and timing

FLUX uses pinned official INT8 DiT and encoder, W4A8 required prompt upsampler, 16 Euler, CFG1, Kaggle T4. Mean PUP 39.473s, generation 29.378s, per-case wall 72.958s. MOSS uses Q4_K_XL SFT, HQ edit LoRA 1.0, 50 Euler, CFG3, Kaggle T4; CLI wall includes model load and output write. Both have T4×2 configured, not a claim of dual-GPU inference. Initial setup/download excluded. Timing scopes, quantization and denoising steps differ, so no controlled speedup claim.

## Exact matched results

Each section shows the same source followed by both original model PNGs inline. For each, the verdict considers exact target, control preservation and visible unintended changes. Original images are not modified or montaged.

### E01 — Nilan Cove → Mira Vale
**Exact prompt:** Replace only the exact text "Nilan Cove" with "Mira Vale". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (15px target, 512×512):**

<img src="inputs/E01.png" width="320" alt="inputs/E01.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E01/output.png" width="400" alt="flux/E01/output.png"> | <img src="moss/E01/output.png" width="400" alt="moss/E01/output.png"> |
| PUP 43.31s + generation 51.17s; wall 98.54s | CLI wall 293.78s |
| ROI OCR: Mira Vale | ROI OCR: Mira Vale |
| Controls 4/5; outside ROI MAE 3.55 | Controls 0/5; outside ROI MAE 10.90 |

**Winner:** FLUX (relative visual preference) — FLUX changes the requested name in its original field and retains readable surrounding fields, border, avatar and warning; MOSS changes the name too but removes most surrounding labels and values and alters the avatar.

### E02 — DEMO-072 → DEMO-079
**Exact prompt:** Replace only the exact text "DEMO-072" with "DEMO-079". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (13px target, 512×512):**

<img src="inputs/E02.png" width="320" alt="inputs/E02.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E02/output.png" width="400" alt="flux/E02/output.png"> | <img src="moss/E02/output.png" width="400" alt="moss/E02/output.png"> |
| PUP 45.66s + generation 46.18s; wall 95.93s | CLI wall 296.33s |
| ROI OCR: DEMO-079 | ROI OCR: 7 |
| Controls 5/5; outside ROI MAE 3.54 | Controls 0/5; outside ROI MAE 10.62 |

**Winner:** FLUX (relative visual preference) — FLUX shows DEMO-079 in the sample-code field and retains the surrounding card. MOSS places DEMO-079 near the upper-right, deletes most text and changes the avatar; correct value is not enough.

### E03 — Cedar Gallery → Dune Gallery
**Exact prompt:** Replace only the exact text "Cedar Gallery" with "Dune Gallery". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (12px target, 512×512):**

<img src="inputs/E03.png" width="320" alt="inputs/E03.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E03/output.png" width="400" alt="flux/E03/output.png"> | <img src="moss/E03/output.png" width="400" alt="moss/E03/output.png"> |
| PUP 48.60s + generation 31.26s; wall 83.96s | CLI wall 296.07s |
| ROI OCR: Dune Gallery | ROI OCR: &#124; &#124; |
| Controls 5/5; outside ROI MAE 3.49 | Controls 1/5; outside ROI MAE 15.25 |

**Winner:** FLUX (relative visual preference) — FLUX shows Dune Gallery in its field, retaining the rest of the card. MOSS removes the collection area and changes the flat avatar into an orb scene.

### E04 — Ink: blue → Ink: teal
**Exact prompt:** Replace only the exact text "Ink: blue" with "Ink: teal". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (11px target, 512×512):**

<img src="inputs/E04.png" width="320" alt="inputs/E04.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E04/output.png" width="400" alt="flux/E04/output.png"> | <img src="moss/E04/output.png" width="400" alt="moss/E04/output.png"> |
| PUP 43.51s + generation 31.13s; wall 78.75s | CLI wall 296.42s |
| ROI OCR: Ink: teal | ROI OCR: Inks |
| Controls 5/5; outside ROI MAE 3.41 | Controls 0/5; outside ROI MAE 10.06 |

**Winner:** FLUX (relative visual preference) — FLUX reads Ink: teal with other fields intact visually. MOSS duplicates/mangles multiple green text snippets, does not perform a local edit, and alters the avatar.

### E05 — Version 3.1 → (remove value)
**Exact prompt:** Remove only the exact text "Version 3.1" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (10px target, 512×512):**

<img src="inputs/E05.png" width="320" alt="inputs/E05.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E05/output.png" width="400" alt="flux/E05/output.png"> | <img src="moss/E05/output.png" width="400" alt="moss/E05/output.png"> |
| PUP 35.51s + generation 32.24s; wall 71.87s | CLI wall 296.76s |
| ROI OCR: (empty) | ROI OCR: ry} yt yd dt |
| Controls 4/5; outside ROI MAE 3.40 | Controls 1/5; outside ROI MAE 8.63 |

**Winner:** FLUX (relative visual preference) — FLUX leaves the extra-note value blank while the heading and other fields remain. MOSS deletes most other fields as well and damages the lower warning text. Removal is diagnostic rather than automatic pass.

### E06 — Oren Pike → Tavi West
**Exact prompt:** Replace only the exact text "Oren Pike" with "Tavi West". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (15px target, 512×512):**

<img src="inputs/E06.png" width="320" alt="inputs/E06.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E06/output.png" width="400" alt="flux/E06/output.png"> | <img src="moss/E06/output.png" width="400" alt="moss/E06/output.png"> |
| PUP 40.57s + generation 28.10s; wall 72.76s | CLI wall 296.86s |
| ROI OCR: Tavi West | ROI OCR: Tavi West: |
| Controls 3/5; outside ROI MAE 3.44 | Controls 1/5; outside ROI MAE 8.91 |

**Winner:** FLUX (relative visual preference) — Both show Tavi West. FLUX preserves the field arrangement and illustrated avatar much more closely; MOSS removes many unrelated values and changes avatar.

### E07 — SAMPLE-418 → SAMPLE-416
**Exact prompt:** Replace only the exact text "SAMPLE-418" with "SAMPLE-416". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (13px target, 512×512):**

<img src="inputs/E07.png" width="320" alt="inputs/E07.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E07/output.png" width="400" alt="flux/E07/output.png"> | <img src="moss/E07/output.png" width="400" alt="moss/E07/output.png"> |
| PUP 32.50s + generation 26.13s; wall 62.72s | CLI wall 296.24s |
| ROI OCR: SAMPLE.416 | ROI OCR: (empty) |
| Controls 4/5; outside ROI MAE 3.26 | Controls 1/5; outside ROI MAE 8.36 |

**Winner:** No exact winner; relative preference FLUX — FLUX shows SAMPLE.416 (punctuation is not the requested hyphen), while most layout survives. MOSS target is absent together with several unrelated fields. Neither exact replacement succeeds; FLUX is closer.

### E08 — Maple Annex → Birch Annex
**Exact prompt:** Replace only the exact text "Maple Annex" with "Birch Annex". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (12px target, 512×512):**

<img src="inputs/E08.png" width="320" alt="inputs/E08.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E08/output.png" width="400" alt="flux/E08/output.png"> | <img src="moss/E08/output.png" width="400" alt="moss/E08/output.png"> |
| PUP 41.56s + generation 26.11s; wall 71.76s | CLI wall 295.96s |
| ROI OCR: Birch Annex | ROI OCR: i eae |
| Controls 3/5; outside ROI MAE 3.44 | Controls 1/5; outside ROI MAE 8.67 |

**Winner:** FLUX (relative visual preference) — FLUX places Birch Annex in collection field; MOSS moves/duplicates Birch and Annex and corrupts neighboring labels. FLUX keeps layout and avatar more faithfully.

### E09 — Panel: left → Panel: right
**Exact prompt:** Replace only the exact text "Panel: left" with "Panel: right". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (11px target, 512×512):**

<img src="inputs/E09.png" width="320" alt="inputs/E09.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E09/output.png" width="400" alt="flux/E09/output.png"> | <img src="moss/E09/output.png" width="400" alt="moss/E09/output.png"> |
| PUP 38.64s + generation 26.11s; wall 68.84s | CLI wall 295.95s |
| ROI OCR: Panel zight | ROI OCR: lots. |
| Controls 4/5; outside ROI MAE 3.18 | Controls 1/5; outside ROI MAE 9.35 |

**Winner:** No exact winner; relative preference FLUX — FLUX target reads Panel zight rather than exact Panel: right; other fields largely remain. MOSS garbles the fields and changes avatar. Neither exact target succeeds; FLUX is closer.

### E10 — Draft 07 → (remove value)
**Exact prompt:** Remove only the exact text "Draft 07" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (10px target, 512×512):**

<img src="inputs/E10.png" width="320" alt="inputs/E10.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E10/output.png" width="400" alt="flux/E10/output.png"> | <img src="moss/E10/output.png" width="400" alt="moss/E10/output.png"> |
| PUP 37.67s + generation 26.12s; wall 67.88s | CLI wall 298.47s |
| ROI OCR: (empty) | ROI OCR: (empty) |
| Controls 4/5; outside ROI MAE 3.43 | Controls 1/5; outside ROI MAE 7.13 |

**Winner:** FLUX (relative visual preference) — FLUX removes Draft 07 while preserving extra-note heading, other fields and warning visually. MOSS broadly erases card interior, chart and lower text; not selective removal.

### E11 — Kael Reed → Sena Moss
**Exact prompt:** Replace only the exact text "Kael Reed" with "Sena Moss". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (15px target, 512×512):**

<img src="inputs/E11.png" width="320" alt="inputs/E11.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E11/output.png" width="400" alt="flux/E11/output.png"> | <img src="moss/E11/output.png" width="400" alt="moss/E11/output.png"> |
| PUP 34.51s + generation 26.12s; wall 64.73s | CLI wall 300.62s |
| ROI OCR: Sena Moss | ROI OCR: Sena Moss |
| Controls 3/5; outside ROI MAE 3.25 | Controls 1/5; outside ROI MAE 8.45 |

**Winner:** FLUX (relative visual preference) — Both show Sena Moss. FLUX keeps other fields/graphic and avatar layout close; MOSS removes middle values and changes orange inner circle to solid green.

### E12 — TEST-950 → TEST-958
**Exact prompt:** Replace only the exact text "TEST-950" with "TEST-958". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (13px target, 512×512):**

<img src="inputs/E12.png" width="320" alt="inputs/E12.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E12/output.png" width="400" alt="flux/E12/output.png"> | <img src="moss/E12/output.png" width="400" alt="moss/E12/output.png"> |
| PUP 42.53s + generation 26.28s; wall 72.91s | CLI wall 297.59s |
| ROI OCR: TEST 958 | ROI OCR: = a |
| Controls 4/5; outside ROI MAE 3.39 | Controls 1/5; outside ROI MAE 8.45 |

**Winner:** No exact winner; relative preference FLUX — FLUX shows TEST 958 instead of requested TEST-958, while most remaining fields survive. MOSS target appears in wrong location and fields disappear. Neither exact target succeeds; FLUX is closer.

### E13 — Orchard Room → Meadow Room
**Exact prompt:** Replace only the exact text "Orchard Room" with "Meadow Room". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (12px target, 512×512):**

<img src="inputs/E13.png" width="320" alt="inputs/E13.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E13/output.png" width="400" alt="flux/E13/output.png"> | <img src="moss/E13/output.png" width="400" alt="moss/E13/output.png"> |
| PUP 41.81s + generation 26.10s; wall 72.00s | CLI wall 296.45s |
| ROI OCR: Meadow Room | ROI OCR: &#124; &#124; |
| Controls 4/5; outside ROI MAE 3.54 | Controls 1/5; outside ROI MAE 8.19 |

**Winner:** FLUX (relative visual preference) — FLUX shows Meadow Room in collection field with surrounding structure largely retained. MOSS removes collection/name/code values and changes avatar to solid disk.

### E14 — Grid: 08 → Grid: 06
**Exact prompt:** Replace only the exact text "Grid: 08" with "Grid: 06". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (11px target, 512×512):**

<img src="inputs/E14.png" width="320" alt="inputs/E14.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E14/output.png" width="400" alt="flux/E14/output.png"> | <img src="moss/E14/output.png" width="400" alt="moss/E14/output.png"> |
| PUP 36.61s + generation 26.11s; wall 66.80s | CLI wall 296.71s |
| ROI OCR: Grid: 06 | ROI OCR: SN LS |
| Controls 4/5; outside ROI MAE 3.32 | Controls 1/5; outside ROI MAE 8.29 |

**Winner:** FLUX (relative visual preference) — FLUX shows Grid: 06 in proper design-note area; MOSS erases many central fields and corrupts headings. FLUX retains the card more faithfully.

### E15 — Edition B → (remove value)
**Exact prompt:** Remove only the exact text "Edition B" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (10px target, 512×512):**

<img src="inputs/E15.png" width="320" alt="inputs/E15.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E15/output.png" width="400" alt="flux/E15/output.png"> | <img src="moss/E15/output.png" width="400" alt="moss/E15/output.png"> |
| PUP 34.72s + generation 26.10s; wall 64.92s | CLI wall 298.39s |
| ROI OCR: (empty) | ROI OCR: (empty) |
| Controls 4/5; outside ROI MAE 3.34 | Controls 1/5; outside ROI MAE 8.47 |

**Winner:** FLUX (relative visual preference) — FLUX removes Edition B value and keeps other fields/heading; MOSS removes the entire middle text group and alters avatar. Only FLUX looks selective, with OCR caveats.

### E16 — Ari Flint → Vela Frost
**Exact prompt:** Replace only the exact text "Ari Flint" with "Vela Frost". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (15px target, 512×512):**

<img src="inputs/E16.png" width="320" alt="inputs/E16.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E16/output.png" width="400" alt="flux/E16/output.png"> | <img src="moss/E16/output.png" width="400" alt="moss/E16/output.png"> |
| PUP 41.62s + generation 26.44s; wall 72.35s | CLI wall 299.39s |
| ROI OCR: Vela Frost | ROI OCR: Vela Frost |
| Controls 3/5; outside ROI MAE 3.68 | Controls 0/5; outside ROI MAE 9.61 |

**Winner:** FLUX (relative visual preference) — Both show Vela Frost, but MOSS duplicates the target over avatar and in text area and removes unrelated fields. FLUX places replacement in correct field and preserves layout.

### E17 — MOCK-264 → MOCK-269
**Exact prompt:** Replace only the exact text "MOCK-264" with "MOCK-269". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (13px target, 512×512):**

<img src="inputs/E17.png" width="320" alt="inputs/E17.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E17/output.png" width="400" alt="flux/E17/output.png"> | <img src="moss/E17/output.png" width="400" alt="moss/E17/output.png"> |
| PUP 36.66s + generation 27.13s; wall 67.89s | CLI wall 298.93s |
| ROI OCR: MOCK 269 | ROI OCR: (empty) |
| Controls 5/5; outside ROI MAE 3.62 | Controls 1/5; outside ROI MAE 8.17 |

**Winner:** No exact winner; relative preference FLUX — FLUX reads MOCK 269 instead of exact MOCK-269; most layout survives. MOSS places stray code-like text away from field and erases unrelated values. Neither exact replacement succeeds; FLUX is closer.

### E18 — Quartz Studio → Opal Studio
**Exact prompt:** Replace only the exact text "Quartz Studio" with "Opal Studio". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (12px target, 512×512):**

<img src="inputs/E18.png" width="320" alt="inputs/E18.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E18/output.png" width="400" alt="flux/E18/output.png"> | <img src="moss/E18/output.png" width="400" alt="moss/E18/output.png"> |
| PUP 38.52s + generation 27.11s; wall 69.73s | CLI wall 298.44s |
| ROI OCR: Opal Studio | ROI OCR: (empty) |
| Controls 4/5; outside ROI MAE 3.77 | Controls 1/5; outside ROI MAE 8.28 |

**Winner:** FLUX (relative visual preference) — FLUX renders Opal Studio in collection field and preserves adjacent fields. MOSS removes central values including collection and alters avatar.

### E19 — Type: serif → Type: sans
**Exact prompt:** Replace only the exact text "Type: serif" with "Type: sans". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (11px target, 512×512):**

<img src="inputs/E19.png" width="320" alt="inputs/E19.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E19/output.png" width="400" alt="flux/E19/output.png"> | <img src="moss/E19/output.png" width="400" alt="moss/E19/output.png"> |
| PUP 39.51s + generation 26.38s; wall 69.98s | CLI wall 300.45s |
| ROI OCR: Type: sans . | ROI OCR: er OO NS—e SS PE Ee |
| Controls 3/5; outside ROI MAE 3.71 | Controls 1/5; outside ROI MAE 8.64 |

**Winner:** FLUX (relative visual preference) — FLUX renders Type: sans near its original field with small typography drift. MOSS relocates and mangles text near top and changes avatar. FLUX retains substantially more.

### E20 — Revision 12 → (remove value)
**Exact prompt:** Remove only the exact text "Revision 12" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Shared actual input (10px target, 512×512):**

<img src="inputs/E20.png" width="320" alt="inputs/E20.png">

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux/E20/output.png" width="400" alt="flux/E20/output.png"> | <img src="moss/E20/output.png" width="400" alt="moss/E20/output.png"> |
| PUP 35.45s + generation 25.24s; wall 64.83s | CLI wall 297.43s |
| ROI OCR: (empty) | ROI OCR: (empty) |
| Controls 4/5; outside ROI MAE 3.82 | Controls 0/5; outside ROI MAE 7.14 |

**Winner:** FLUX (relative visual preference) — FLUX removes Revision 12 while leaving extra-note heading and adjacent fields. MOSS deletes most middle text and alters avatar; not selective removal.

## Reproduction and raw evidence

- [Canonical case manifest](cases.json), [fixture instructions](SOURCE_FIXTURES_README.md), [unified per-case metrics](comparison_metrics.json).
- [FLUX notebook source](reproduction/FLUX3_TinyText_Kaggle_Final.ipynb), [MOSS notebook source](reproduction/MOSS_TinyText_Kaggle_Final_Notebook.ipynb). Outputs cleared in notebooks; exact PNGs and metadata are stored independently.
- Each model/case directory contains the original PNG and recorded result JSON. FLUX additionally retains original prompts, captions, and graph JSON; model metadata and MOSS command plan are in their metadata folders. No weights, credentials or incidental terminal logs included.
