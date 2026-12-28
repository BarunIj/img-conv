# PixText 20-case matched typography benchmark — COMPLETE

**40/40 genuine originals (MeanFlow 20/20, Teacher 20/20), including 11 immutable CPU outputs and 29 newly generated Kaggle T4 FP32 outputs.** Independently verified SHA-256 for every output, exact source and mask, seed and settings. All 87 files in the CPU seed archive and every earlier checkpoint byte remained identical. No uncollected Colab result counted.

## Protocol and provenance

20 ordinary synthetic signage/product-label cases; E01 is the exact recovered historical equipment-label pair. PixText receives a bbox and replacement string, not the human-readable instruction; masks are evaluation-only. Seed42, CFG3.3, MeanFlow4 / Teacher25 native Euler steps. Source [3ba8100](https://github.com/ATH-MaaS/PixText/tree/3ba8100171ab54ce26271590332ddb5481664d7b), exact model [f0630bd](https://huggingface.co/ATH-MaaS/PixText/tree/f0630bd03a83a0b3e9012e306359fbb09a8bc491), weights verified unchanged. MF 953,948,480 loaded parameters and Teacher 951,979,840. CPU FP32 and Kaggle T4 CUDA FP32 use upstream exact dense routing-mask SDPA with chunked eager math. T4 adapter widens exact source guard, not checkpoint or routing semantics. GPU PyTorch 2.8.0+cu126, single GPU0 in T4×2 allocation. No paid compute.

The immutable 11 CPU originals were retained rather than rerunning; matched E01–05 both CPU, E06 MF CPU / Teacher GPU, E07–20 both GPU. No pooled speed average across hardware scopes. GPU setup/download/load, OCR, file saving excluded from per-case inference. Initial model load ~8.03s Teacher E06 and 7.33s MF; exact per-case metadata links below.

## Timing and quality

| Metric | MeanFlow | Teacher |
|---|---:|---:|
| All actual originals | 20/20 | 20/20 |
| CPU scope | E01–06 (6) | E01–05 (5) |
| CPU mean inference | 100.197s | 696.691s |
| T4 GPU scope | E07–20 (14) | E06–20 (15) |
| T4 GPU mean inference | 3.316s | 23.632s |
| Matched T4 E07–20 mean | 3.316s | 23.778s |
| T4 range | 3.219–3.633s | 21.598–24.680s |
| Peak CUDA allocated | 3.953 GB | 3.945 GB |
| Stored OCR substring success | 8/20 | 6/20 |
| Strict complete ROI OCR equality | 8/20 | 5/20 |
| Strict ROI OCR equality, matched GPU E07–20 | 7/14 | 3/14 |
| Zero changed pixels outside actual expanded crop | 20/20 | 20/20 |
| Mean changed pixels outside requested bbox | 1197.15 | 1096.80 |
| Visual relative preferences (including imperfect) | 8 | 5 |

**Practical recommendation:** MeanFlow. On the same 14 GPU cases Teacher is 7.17× slower and does not consistently improve quality. MeanFlow yields more strict OCR matches; subjective visual review favors MeanFlow 8, Teacher 5, ties/neither 7. Relative preference does not imply a successful edit. Both preserve every pixel outside the actual expanded crop but may modify pixels beyond the target rectangle and often distort typography; exact font-preservation and OCR verification should gate production. E01 is an OCR false-negative while E16 Teacher substring ROVER hides a malformed extra prefix; strict OCR equality is separately reported. Full-image control OCR did not read every control on any image, but an OCR failure is not proof of changed text. Pixel comparisons establish exterior preservation, not semantic correctness inside crop.

## Original output comparisons

All original PNGs are displayed with exact recorded instruction, settings, raw OCR and actual timing. Relative preferences derive from viewing the decoded originals and enlarged target crops. See [cases](cases.json), [recovery notebook](reproduction/PixText_29_Missing_Originals_Kaggle_Recovery.ipynb), [GPU runner](reproduction/run_gpu_kaggle.py), [download code](reproduction/download_kaggle.py).


### E01 — A7X-25 → A7X-29

**Exact instruction:** Replace only the exact text "A7X-25" with "A7X-29". Keep the same position, font, color, size, and background. Preserve every other word and graphic exactly. Do not add or delete any other text. Keep the letters A7X and hyphen. Change only final digit 5 to 9.

Input bbox [36, 129, 218, 180], seed42. Fixture: prior exact matched synthetic equipment label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E01.png" width="360" alt="Original input E01"> | <img src="meanflow/E01/output.png" width="360" alt="MeanFlow original E01"> | <img src="teacher/E01/output.png" width="360" alt="Teacher original E01"> |
| A7X-25 → A7X-29 | CPU FP32, 68.624s, 4 steps | CPU FP32, 450.926s, 25 steps |
| Bbox [36, 129, 218, 180] | ROI OCR: A7X-2S<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1854 | ROI OCR: A7X-29<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1414 |
| [Input](inputs/E01.png) / [mask](masks/E01.png) | [Original](meanflow/E01/output.png) · [result JSON](meanflow/E01/result.json) | [Original](teacher/E01/output.png) · [result JSON](teacher/E01/result.json) |

**Visual preference: Teacher.** Both visibly render A7X-29 with a white blemish in 9; Teacher OCR reads exact and 9 is slightly cleaner.


### E02 — Espresso → Mocha

**Exact instruction:** Replace only the exact text "Espresso" with "Mocha". Preserve all remaining text, color, style and layout.

Input bbox [36, 133, 150, 171], seed42. Fixture: synthetic cafe menu.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E02.png" width="360" alt="Original input E02"> | <img src="meanflow/E02/output.png" width="360" alt="MeanFlow original E02"> | <img src="teacher/E02/output.png" width="360" alt="Teacher original E02"> |
| Espresso → Mocha | CPU FP32, 107.887s, 4 steps | CPU FP32, 742.066s, 25 steps |
| Bbox [36, 133, 150, 171] | ROI OCR: MOCaAd<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1417 | ROI OCR: MORAL<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1226 |
| [Input](inputs/E02.png) / [mask](masks/E02.png) | [Original](meanflow/E02/output.png) · [result JSON](meanflow/E02/result.json) | [Original](teacher/E02/output.png) · [result JSON](teacher/E02/result.json) |

**Visual preference: Teacher.** Both replace print with cursive-like damaged letters; Teacher strokes are a little more separated. Neither preserves the source style or reads exact.


### E03 — OPEN → CLOSED

**Exact instruction:** Replace only the exact text "OPEN" with "CLOSED". Preserve all remaining text, color, style and layout.

Input bbox [56, 118, 178, 155], seed42. Fixture: synthetic book shop.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E03.png" width="360" alt="Original input E03"> | <img src="meanflow/E03/output.png" width="360" alt="MeanFlow original E03"> | <img src="teacher/E03/output.png" width="360" alt="Teacher original E03"> |
| OPEN → CLOSED | CPU FP32, 92.222s, 4 steps | CPU FP32, 781.805s, 25 steps |
| Bbox [56, 118, 178, 155] | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1186 | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1033 |
| [Input](inputs/E03.png) / [mask](masks/E03.png) | [Original](meanflow/E03/output.png) · [result JSON](meanflow/E03/result.json) | [Original](teacher/E03/output.png) · [result JSON](teacher/E03/result.json) |

**Visual preference: Tie / neither.** Both show CLOSE-like fragments and debris, with no clearly readable final D. Neither meets CLOSED.


### E04 — BASIL → MINT

**Exact instruction:** Replace only the exact text "BASIL" with "MINT". Preserve all remaining text, color, style and layout.

Input bbox [36, 127, 124, 162], seed42. Fixture: synthetic plant pot.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E04.png" width="360" alt="Original input E04"> | <img src="meanflow/E04/output.png" width="360" alt="MeanFlow original E04"> | <img src="teacher/E04/output.png" width="360" alt="Teacher original E04"> |
| BASIL → MINT | CPU FP32, 106.084s, 4 steps | CPU FP32, 666.794s, 25 steps |
| Bbox [36, 127, 124, 162] | ROI OCR: Wei.<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1252 | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1100 |
| [Input](inputs/E04.png) / [mask](masks/E04.png) | [Original](meanflow/E04/output.png) · [result JSON](meanflow/E04/result.json) | [Original](teacher/E04/output.png) · [result JSON](teacher/E04/result.json) |

**Visual preference: MeanFlow.** Both badly distort MINT; MeanFlow is less cluttered and has a stronger continuous silhouette. Neither is readable exact.


### E05 — LEMON → PEACH

**Exact instruction:** Replace only the exact text "LEMON" with "PEACH". Preserve all remaining text, color, style and layout.

Input bbox [56, 136, 164, 171], seed42. Fixture: synthetic beverage label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E05.png" width="360" alt="Original input E05"> | <img src="meanflow/E05/output.png" width="360" alt="MeanFlow original E05"> | <img src="teacher/E05/output.png" width="360" alt="Teacher original E05"> |
| LEMON → PEACH | CPU FP32, 111.774s, 4 steps | CPU FP32, 841.865s, 25 steps |
| Bbox [56, 136, 164, 171] | ROI OCR: Fe cone Lo &#124;<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1299 | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1284 |
| [Input](inputs/E05.png) / [mask](masks/E05.png) | [Original](meanflow/E05/output.png) · [result JSON](meanflow/E05/result.json) | [Original](teacher/E05/output.png) · [result JSON](teacher/E05/result.json) |

**Visual preference: MeanFlow.** Both fail PEACH; MeanFlow retains a recognizable PEACH-like silhouette with fewer disconnected strokes.


### E06 — ROOM 2 → ROOM 4

**Exact instruction:** Replace only the exact text "ROOM 2" with "ROOM 4". Preserve all remaining text, color, style and layout.

Input bbox [36, 117, 147, 151], seed42. Fixture: synthetic gallery sign.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E06.png" width="360" alt="Original input E06"> | <img src="meanflow/E06/output.png" width="360" alt="MeanFlow original E06"> | <img src="teacher/E06/output.png" width="360" alt="Teacher original E06"> |
| ROOM 2 → ROOM 4 | CPU FP32, 114.590s, 4 steps | Kaggle T4 CUDA FP32, 21.598s, 25 steps |
| Bbox [36, 117, 147, 151] | ROI OCR: ROOM 4<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1217 | ROI OCR: ROOM 4<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1243 |
| [Input](inputs/E06.png) / [mask](masks/E06.png) | [Original](meanflow/E06/output.png) · [result JSON](meanflow/E06/result.json) | [Original](teacher/E06/output.png) · [result JSON](teacher/E06/result.json) |

**Visual preference: Teacher.** Readable ROOM 4, less ghosting than visibly doubled, smeared MeanFlow text; font is still heavier than input.


### E07 — LINE 5 → LINE 8

**Exact instruction:** Replace only the exact text "LINE 5" with "LINE 8". Preserve all remaining text, color, style and layout.

Input bbox [56, 126, 143, 159], seed42. Fixture: synthetic bus stop.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E07.png" width="360" alt="Original input E07"> | <img src="meanflow/E07/output.png" width="360" alt="MeanFlow original E07"> | <img src="teacher/E07/output.png" width="360" alt="Teacher original E07"> |
| LINE 5 → LINE 8 | Kaggle T4 CUDA FP32, 3.633s, 4 steps | Kaggle T4 CUDA FP32, 22.574s, 25 steps |
| Bbox [56, 126, 143, 159] | ROI OCR: LINE 8<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1457 | ROI OCR: LINES<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1328 |
| [Input](inputs/E07.png) / [mask](masks/E07.png) | [Original](meanflow/E07/output.png) · [result JSON](meanflow/E07/result.json) | [Original](teacher/E07/output.png) · [result JSON](teacher/E07/result.json) |

**Visual preference: MeanFlow.** Both visibly read LINE 8; MeanFlow keeps a cleaner final digit and receives exact OCR, though both modify letter texture.


### E08 — 08:30 → 08:45

**Exact instruction:** Replace only the exact text "08:30" with "08:45". Preserve all remaining text, color, style and layout.

Input bbox [36, 135, 114, 167], seed42. Fixture: synthetic sample timer.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E08.png" width="360" alt="Original input E08"> | <img src="meanflow/E08/output.png" width="360" alt="MeanFlow original E08"> | <img src="teacher/E08/output.png" width="360" alt="Teacher original E08"> |
| 08:30 → 08:45 | Kaggle T4 CUDA FP32, 3.219s, 4 steps | Kaggle T4 CUDA FP32, 22.293s, 25 steps |
| Bbox [36, 135, 114, 167] | ROI OCR: 08:45<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 58 | ROI OCR: 08:45<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 50 |
| [Input](inputs/E08.png) / [mask](masks/E08.png) | [Original](meanflow/E08/output.png) · [result JSON](meanflow/E08/result.json) | [Original](teacher/E08/output.png) · [result JSON](teacher/E08/result.json) |

**Visual preference: Tie.** Both 08:45 are crisp, correctly aligned, legible, and visually close.


### E09 — $4.20 → $4.80

**Exact instruction:** Replace only the exact text "$4.20" with "$4.80". Preserve all remaining text, color, style and layout.

Input bbox [56, 115, 132, 152], seed42. Fixture: synthetic bakery menu.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E09.png" width="360" alt="Original input E09"> | <img src="meanflow/E09/output.png" width="360" alt="MeanFlow original E09"> | <img src="teacher/E09/output.png" width="360" alt="Teacher original E09"> |
| $4.20 → $4.80 | Kaggle T4 CUDA FP32, 3.236s, 4 steps | Kaggle T4 CUDA FP32, 22.810s, 25 steps |
| Bbox [56, 115, 132, 152] | ROI OCR: $4.80<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 757 | ROI OCR: $4.80<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 665 |
| [Input](inputs/E09.png) / [mask](masks/E09.png) | [Original](meanflow/E09/output.png) · [result JSON](meanflow/E09/result.json) | [Original](teacher/E09/output.png) · [result JSON](teacher/E09/result.json) |

**Visual preference: Teacher.** Both read $4.80; Teacher numerals have slightly cleaner strokes, though each leaves a noisy dollar sign.


### E10 — OCEAN → FOREST

**Exact instruction:** Replace only the exact text "OCEAN" with "FOREST". Preserve all remaining text, color, style and layout.

Input bbox [36, 127, 149, 162], seed42. Fixture: synthetic travel poster.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E10.png" width="360" alt="Original input E10"> | <img src="meanflow/E10/output.png" width="360" alt="MeanFlow original E10"> | <img src="teacher/E10/output.png" width="360" alt="Teacher original E10"> |
| OCEAN → FOREST | Kaggle T4 CUDA FP32, 3.261s, 4 steps | Kaggle T4 CUDA FP32, 23.231s, 25 steps |
| Bbox [36, 127, 149, 162] | ROI OCR: FOREST<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1897 | ROI OCR: FORESi<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1817 |
| [Input](inputs/E10.png) / [mask](masks/E10.png) | [Original](meanflow/E10/output.png) · [result JSON](meanflow/E10/result.json) | [Original](teacher/E10/output.png) · [result JSON](teacher/E10/result.json) |

**Visual preference: MeanFlow.** Both stylize FOREST into outlined letters and debris. MeanFlow is slightly more readable and OCR exact, not faithful printed typography.


### E11 — BLUE → GREEN

**Exact instruction:** Replace only the exact text "BLUE" with "GREEN". Preserve all remaining text, color, style and layout.

Input bbox [56, 135, 155, 170], seed42. Fixture: synthetic museum label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E11.png" width="360" alt="Original input E11"> | <img src="meanflow/E11/output.png" width="360" alt="MeanFlow original E11"> | <img src="teacher/E11/output.png" width="360" alt="Teacher original E11"> |
| BLUE → GREEN | Kaggle T4 CUDA FP32, 3.272s, 4 steps | Kaggle T4 CUDA FP32, 23.451s, 25 steps |
| Bbox [56, 135, 155, 170] | ROI OCR: GREE<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1415 | ROI OCR: GreE<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1256 |
| [Input](inputs/E11.png) / [mask](masks/E11.png) | [Original](meanflow/E11/output.png) · [result JSON](meanflow/E11/result.json) | [Original](teacher/E11/output.png) · [result JSON](teacher/E11/result.json) |

**Visual preference: Tie / neither.** Both appear to omit N (GREE-like) and have warped strokes. Both fail exact GREEN.


### E12 — R-017 → R-019

**Exact instruction:** Replace only the exact text "R-017" with "R-019". Preserve all remaining text, color, style and layout.

Input bbox [36, 117, 119, 150], seed42. Fixture: synthetic workshop label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E12.png" width="360" alt="Original input E12"> | <img src="meanflow/E12/output.png" width="360" alt="MeanFlow original E12"> | <img src="teacher/E12/output.png" width="360" alt="Teacher original E12"> |
| R-017 → R-019 | Kaggle T4 CUDA FP32, 3.267s, 4 steps | Kaggle T4 CUDA FP32, 23.549s, 25 steps |
| Bbox [36, 117, 119, 150] | ROI OCR: FOTO<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1372 | ROI OCR: IRGTD<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1490 |
| [Input](inputs/E12.png) / [mask](masks/E12.png) | [Original](meanflow/E12/output.png) · [result JSON](meanflow/E12/result.json) | [Original](teacher/E12/output.png) · [result JSON](teacher/E12/result.json) |

**Visual preference: MeanFlow.** R-019-like sequence remains discernible despite doubled blurry strokes; Teacher has intrusive geometry inside 0 and along 1. Both fail OCR.


### E13 — SUNSET → SUNRISE

**Exact instruction:** Replace only the exact text "SUNSET" with "SUNRISE". Preserve all remaining text, color, style and layout.

Input bbox [56, 126, 178, 161], seed42. Fixture: synthetic record sleeve.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E13.png" width="360" alt="Original input E13"> | <img src="meanflow/E13/output.png" width="360" alt="MeanFlow original E13"> | <img src="teacher/E13/output.png" width="360" alt="Teacher original E13"> |
| SUNSET → SUNRISE | Kaggle T4 CUDA FP32, 3.305s, 4 steps | Kaggle T4 CUDA FP32, 23.852s, 25 steps |
| Bbox [56, 126, 178, 161] | ROI OCR: SUNKSS<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1472 | ROI OCR: SUNRISS<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1375 |
| [Input](inputs/E13.png) / [mask](masks/E13.png) | [Original](meanflow/E13/output.png) · [result JSON](meanflow/E13/result.json) | [Original](teacher/E13/output.png) · [result JSON](teacher/E13/result.json) |

**Visual preference: Tie / neither.** Both read SUNRIS-like but distort final E; similar illegibility. Neither reliably meets SUNRISE.


### E14 — JASMINE → OOLONG

**Exact instruction:** Replace only the exact text "JASMINE" with "OOLONG". Preserve all remaining text, color, style and layout.

Input bbox [34, 135, 148, 171], seed42. Fixture: synthetic tea package.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E14.png" width="360" alt="Original input E14"> | <img src="meanflow/E14/output.png" width="360" alt="MeanFlow original E14"> | <img src="teacher/E14/output.png" width="360" alt="Teacher original E14"> |
| JASMINE → OOLONG | Kaggle T4 CUDA FP32, 3.304s, 4 steps | Kaggle T4 CUDA FP32, 24.111s, 25 steps |
| Bbox [34, 135, 148, 171] | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1744 | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1284 |
| [Input](inputs/E14.png) / [mask](masks/E14.png) | [Original](meanflow/E14/output.png) · [result JSON](meanflow/E14/result.json) | [Original](teacher/E14/output.png) · [result JSON](teacher/E14/result.json) |

**Visual preference: Teacher.** OOLONG is visually more defined in Teacher; both add spurious miniature glyphs beneath, so neither is clean.


### E15 — MONDAY → FRIDAY

**Exact instruction:** Replace only the exact text "MONDAY" with "FRIDAY". Preserve all remaining text, color, style and layout.

Input bbox [56, 117, 171, 149], seed42. Fixture: synthetic desk notepad.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E15.png" width="360" alt="Original input E15"> | <img src="meanflow/E15/output.png" width="360" alt="MeanFlow original E15"> | <img src="teacher/E15/output.png" width="360" alt="Teacher original E15"> |
| MONDAY → FRIDAY | Kaggle T4 CUDA FP32, 3.278s, 4 steps | Kaggle T4 CUDA FP32, 24.072s, 25 steps |
| Bbox [56, 117, 171, 149] | ROI OCR: FRIDAY<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 309 | ROI OCR: ‘FRINBDAY<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 308 |
| [Input](inputs/E15.png) / [mask](masks/E15.png) | [Original](meanflow/E15/output.png) · [result JSON](meanflow/E15/result.json) | [Original](teacher/E15/output.png) · [result JSON](teacher/E15/result.json) |

**Visual preference: MeanFlow.** FRIDAY is readable with fewer dark fragmented outline marks; Teacher has added outline fragments. Both changed the font.


### E16 — ROBOT → ROVER

**Exact instruction:** Replace only the exact text "ROBOT" with "ROVER". Preserve all remaining text, color, style and layout.

Input bbox [36, 127, 139, 162], seed42. Fixture: synthetic toy box.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E16.png" width="360" alt="Original input E16"> | <img src="meanflow/E16/output.png" width="360" alt="MeanFlow original E16"> | <img src="teacher/E16/output.png" width="360" alt="Teacher original E16"> |
| ROBOT → ROVER | Kaggle T4 CUDA FP32, 3.324s, 4 steps | Kaggle T4 CUDA FP32, 24.573s, 25 steps |
| Bbox [36, 127, 139, 162] | ROI OCR: ROVER<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1338 | ROI OCR: tROVER<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1481 |
| [Input](inputs/E16.png) / [mask](masks/E16.png) | [Original](meanflow/E16/output.png) · [result JSON](meanflow/E16/result.json) | [Original](teacher/E16/output.png) · [result JSON](teacher/E16/result.json) |

**Visual preference: MeanFlow.** ROVER is readable with clean uniform glyphs; Teacher adds a stray E-like stroke before ROVER and faint extra mark after.


### E17 — QUIET → SILENT

**Exact instruction:** Replace only the exact text "QUIET" with "SILENT". Preserve all remaining text, color, style and layout.

Input bbox [56, 135, 153, 172], seed42. Fixture: synthetic library sign.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E17.png" width="360" alt="Original input E17"> | <img src="meanflow/E17/output.png" width="360" alt="MeanFlow original E17"> | <img src="teacher/E17/output.png" width="360" alt="Teacher original E17"> |
| QUIET → SILENT | Kaggle T4 CUDA FP32, 3.332s, 4 steps | Kaggle T4 CUDA FP32, 24.680s, 25 steps |
| Bbox [56, 135, 153, 172] | ROI OCR: SIXT<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1126 | ROI OCR: SWEAT<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1056 |
| [Input](inputs/E17.png) / [mask](masks/E17.png) | [Original](meanflow/E17/output.png) · [result JSON](meanflow/E17/result.json) | [Original](teacher/E17/output.png) · [result JSON](teacher/E17/result.json) |

**Visual preference: Tie / neither.** Both heavily warp the middle of SILENT, MeanFlow smears and Teacher fragments strokes. Neither reliably reads target.


### E18 — NOVA → ORION

**Exact instruction:** Replace only the exact text "NOVA" with "ORION". Preserve all remaining text, color, style and layout.

Input bbox [36, 118, 143, 155], seed42. Fixture: synthetic fiction poster.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E18.png" width="360" alt="Original input E18"> | <img src="meanflow/E18/output.png" width="360" alt="MeanFlow original E18"> | <img src="teacher/E18/output.png" width="360" alt="Teacher original E18"> |
| NOVA → ORION | Kaggle T4 CUDA FP32, 3.341s, 4 steps | Kaggle T4 CUDA FP32, 24.548s, 25 steps |
| Bbox [36, 118, 143, 155] | ROI OCR: IRON<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1204 | ROI OCR: URK@N<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1062 |
| [Input](inputs/E18.png) / [mask](masks/E18.png) | [Original](meanflow/E18/output.png) · [result JSON](meanflow/E18/result.json) | [Original](teacher/E18/output.png) · [result JSON](teacher/E18/result.json) |

**Visual preference: Tie / neither.** Both ORION-like with outlined/twisted letters, unintended small artifacts and unreliable OCR.


### E19 — SALT → SUGAR

**Exact instruction:** Replace only the exact text "SALT" with "SUGAR". Preserve all remaining text, color, style and layout.

Input bbox [56, 127, 164, 163], seed42. Fixture: synthetic jar label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E19.png" width="360" alt="Original input E19"> | <img src="meanflow/E19/output.png" width="360" alt="MeanFlow original E19"> | <img src="teacher/E19/output.png" width="360" alt="Teacher original E19"> |
| SALT → SUGAR | Kaggle T4 CUDA FP32, 3.346s, 4 steps | Kaggle T4 CUDA FP32, 24.647s, 25 steps |
| Bbox [56, 127, 164, 163] | ROI OCR: SUG<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1358 | ROI OCR: SUG*<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1261 |
| [Input](inputs/E19.png) / [mask](masks/E19.png) | [Original](meanflow/E19/output.png) · [result JSON](meanflow/E19/result.json) | [Original](teacher/E19/output.png) · [result JSON](teacher/E19/result.json) |

**Visual preference: Tie / neither.** Both SUGA-like with very pale disconnected R at right; neither reliable for SUGAR.


### E20 — MIX 03 → MIX 07

**Exact instruction:** Replace only the exact text "MIX 03" with "MIX 07". Preserve all remaining text, color, style and layout.

Input bbox [36, 135, 125, 167], seed42. Fixture: synthetic art studio.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/E20.png" width="360" alt="Original input E20"> | <img src="meanflow/E20/output.png" width="360" alt="MeanFlow original E20"> | <img src="teacher/E20/output.png" width="360" alt="Teacher original E20"> |
| MIX 03 → MIX 07 | Kaggle T4 CUDA FP32, 3.312s, 4 steps | Kaggle T4 CUDA FP32, 24.495s, 25 steps |
| Bbox [36, 135, 125, 167] | ROI OCR: MIX 07<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 211 | ROI OCR: MIX 07<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 203 |
| [Input](inputs/E20.png) / [mask](masks/E20.png) | [Original](meanflow/E20/output.png) · [result JSON](meanflow/E20/result.json) | [Original](teacher/E20/output.png) · [result JSON](teacher/E20/result.json) |

**Visual preference: MeanFlow.** Both read MIX 07; MeanFlow has firmer strokes with fewer split letter fragments, though font is unlike the source.


## Evidence and reproduction

Complete unmodified downloaded Kaggle archive SHA-256: `127aec94876f6e991b8a509fae29ba729785695b43a466c25e9bdfde498b25ae`, 4,122,907 bytes; contains 40 original PNGs, all input/mask PNGs, per-case metadata and ROI derivatives, original runner and download code. Final notebook generated exactly 29 missing outputs and verified 40/40. GPU session stopped after external archival. The notebook requires the exact private immutable seed archive (SHA-256 `b6b77befeafb764b60342b34d31b9285d78c994ff91321bca8fd0fac746fbe4d`; mounted as .bin, bytes unchanged). No weights or credentials in Git. The original archive and complete ROI derivatives are backed up in Library.
