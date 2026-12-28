# PixText 20-case matched typography benchmark — PARTIAL CHECKPOINT

**Work in progress.** Only completed original outputs are shown and scored. The 20-case target is not complete. No pending case is represented as generated or scored.

| Variant | Actual completed | Pending |
|---|---:|---:|
| MeanFlow | 5/20 | 15 |
| Teacher | 5/20 | 15 |
| Matched pairs | 5/20 | 15 |

## Protocol

20 synthetic signage/ordinary product/label cases, exact input PNG bytes, bbox, target text and seed42 shared by both. E01 is the historical exact matched equipment-label pair recovered from original evidence; all others are new. Official PixText TextEdit accepts bbox + replacement string (human-readable instruction is recorded; model is not prompted with long natural language). Masks show target rectangles for evaluation only, not model inputs. CPU FP32, 4 Torch threads, same official guidance3.3. MeanFlow native4 interval Euler; Teacher native25 Euler. Official source 3ba8100171ab54ce26271590332ddb5481664d7b; pinned model revision f0630bd03a83a0b3e9012e306359fbb09a8bc491. CPU adapter uses upstream exact dense routing mask and eager chunked SDPA, no checkpoint modification. Initial load excluded from inference timing. Shared CPU lock serializes model loads.

## Completed-pair summary (not planned cases)

| Metric | MeanFlow | Teacher |
|---|---:|---:|
| Exact target ROI OCR (5 matched cases) | 0 | 1 |
| Zero pixels changed outside actual crop (5 matched cases) | 5 | 5 |
| Mean inference seconds (5 matched cases) | 97.32 | 696.69 |

OCR is diagnostic and may misread stylized letters, as E01 demonstrates. Exact preservation outside expanded crop does not imply pixel preservation outside the narrower requested bbox; metrics show both. No strict overall winner declared on incomplete suite.

## Completed original results side by side

### E01 — A7X-25 → A7X-29
**Exact instruction:** Replace only the exact text "A7X-25" with "A7X-29". Keep the same position, font, color, size, and background. Preserve every other word and graphic exactly. Do not add or delete any other text. Keep the letters A7X and hyphen. Change only final digit 5 to 9.

**Shared original input** (bbox [36, 129, 218, 180], seed42)

<img src="inputs/E01.png" width="380" alt="inputs/E01.png">

| PixText MeanFlow | PixText Teacher |
|---|---|
| <img src="meanflow/E01/output.png" width="400" alt="meanflow/E01/output.png"> | <img src="teacher/E01/output.png" width="400" alt="teacher/E01/output.png"> |
| 68.62s; 4 steps; prior archival run | 450.93s; 25 steps; prior archival run |
| ROI OCR: A7X-2S<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1854 | ROI OCR: A7X-29<br>Exact target: yes<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1414 |

**Visual verdict:** Teacher slight preference; both visibly readable. Historical archived exact pair: both appear A7X-29 with slight white blemish on final digit, lower reference line unchanged. Teacher OCR A7X-29; MeanFlow OCR A7X-2S. Teacher 6.57× slower; neither perfect.

### E02 — Espresso → Mocha
**Exact instruction:** Replace only the exact text "Espresso" with "Mocha". Preserve all remaining text, color, style and layout.

**Shared original input** (bbox [36, 133, 150, 171], seed42)

<img src="inputs/E02.png" width="380" alt="inputs/E02.png">

| PixText MeanFlow | PixText Teacher |
|---|---|
| <img src="meanflow/E02/output.png" width="400" alt="meanflow/E02/output.png"> | <img src="teacher/E02/output.png" width="400" alt="teacher/E02/output.png"> |
| 107.89s; 4 steps; new CPU run | 742.07s; 25 steps; new CPU run |
| ROI OCR: MOCaAd<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1417 | ROI OCR: MORAL<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1226 |

**Visual verdict:** No exact winner; Teacher relative preference. Both attempt Mocha, but alien cursive replaces printed typography and target OCR is wrong. Teacher smoother and less fragmented, while MeanFlow retains stronger stroke distortion. Other labels and icon unchanged beyond actual crop.

### E03 — OPEN → CLOSED
**Exact instruction:** Replace only the exact text "OPEN" with "CLOSED". Preserve all remaining text, color, style and layout.

**Shared original input** (bbox [56, 118, 178, 155], seed42)

<img src="inputs/E03.png" width="380" alt="inputs/E03.png">

| PixText MeanFlow | PixText Teacher |
|---|---|
| <img src="meanflow/E03/output.png" width="400" alt="meanflow/E03/output.png"> | <img src="teacher/E03/output.png" width="400" alt="teacher/E03/output.png"> |
| 92.22s; 4 steps; new CPU run | 781.81s; 25 steps; new CPU run |
| ROI OCR: (empty)<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1186 | ROI OCR: (empty)<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1033 |

**Visual verdict:** No exact winner. Both show CLOSE-like damaged characters, omit or obscure D and fail exact OCR CLOSED. Teacher has residual specks above/below target; both preserve non-target card.

### E04 — BASIL → MINT
**Exact instruction:** Replace only the exact text "BASIL" with "MINT". Preserve all remaining text, color, style and layout.

**Shared original input** (bbox [36, 127, 124, 162], seed42)

<img src="inputs/E04.png" width="380" alt="inputs/E04.png">

| PixText MeanFlow | PixText Teacher |
|---|---|
| <img src="meanflow/E04/output.png" width="400" alt="meanflow/E04/output.png"> | <img src="teacher/E04/output.png" width="400" alt="teacher/E04/output.png"> |
| 106.08s; 4 steps; new CPU run | 666.79s; 25 steps; new CPU run |
| ROI OCR: Wei.<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1252 | ROI OCR: (empty)<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1100 |

**Visual verdict:** No exact winner; MeanFlow slight relative preference. Both severely distort MINT; MeanFlow shows somewhat more coherent large glyph strokes while Teacher introduces extra scattered artifacts. Neither is readable exact text.

### E05 — LEMON → PEACH
**Exact instruction:** Replace only the exact text "LEMON" with "PEACH". Preserve all remaining text, color, style and layout.

**Shared original input** (bbox [56, 136, 164, 171], seed42)

<img src="inputs/E05.png" width="380" alt="inputs/E05.png">

| PixText MeanFlow | PixText Teacher |
|---|---|
| <img src="meanflow/E05/output.png" width="400" alt="meanflow/E05/output.png"> | <img src="teacher/E05/output.png" width="400" alt="teacher/E05/output.png"> |
| 111.77s; 4 steps; new CPU run | 841.86s; 25 steps; new CPU run |
| ROI OCR: Fe cone Lo &#124;<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1299 | ROI OCR: (empty)<br>Exact target: no<br>Pixels changed outside actual crop: 0<br>Outside requested bbox: 1284 |

**Visual verdict:** No exact winner; MeanFlow relative preference. Both show PEACH-like damaged glyphs; MeanFlow slightly more legible, while Teacher leaves more disconnected strokes and OCR blank. Original style not preserved, both preserve beyond actual crop exactly.

## Pending cases
No outputs or scores are invented. Exact 20-case [manifest](cases.json), all actual planned inputs and evaluation masks, pinned model manifests, scripts and [reproduction guide](reproduction/REPRODUCTION.md) are preserved. As new original PNGs and result JSONs become available, this report will be expanded.
