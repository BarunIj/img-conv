# General editing — 10 exact matched cases, four model outputs each

All four model slots actually generated five image transformations and five text edits at 512×512, seed42, same untouched reference PNG SHA-256 and literal prompt. This is separate from the strict 20-card tiny-text suite. Source PNG and all four original outputs are displayed. Single reviewer prioritizes requested edit and preservation of unaffected content; ties indicate equally satisfactory leading outputs, not necessarily every model. No masks or postprocessing replacement were used.

Actual inference on Tesla T4 GPU0: 4B unquantized FP16 CPU offload, 9B NF4 transformer and text encoder (double quant) with FP16 compute, 4 steps CFG1 for both. DreamLite Mobile unquantized FP32 CPU offload 4 steps (guidance not set); Base unquantized FP32 CPU offload 28 steps, CFG3.5/image guidance1.5. Quantization, model guidance and offload differ; timing is setup-specific, not normalized architecture speed.

| Group | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---:|---:|---:|---:|
| Image editing (5) | 23.341s | 11.009s | 11.401s | 33.088s |
| General text editing (5) | 21.495s | 11.378s | 10.026s | 32.731s |

Preference counts: {'9B': 2, 'tie': 7, '4B': 1}. Ties are joint 4B/9B preferences. Visual text target and control preservation: 4B 5/5, 9B 5/5, Mobile 0/5, Base 0/5. No pixel-exact preservation claimed.

### I01
**Exact prompt:** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/mug.png" width="200"> | <img src="flux2-klein-4b/outputs/I01.png" width="245" alt="flux2-klein-4b I01"> | <img src="flux2-klein-9b/outputs/I01.png" width="245" alt="flux2-klein-9b I01"> | <img src="dreamlite-mobile/outputs/I01.png" width="245" alt="dreamlite-mobile I01"> | <img src="dreamlite-base/outputs/I01.png" width="245" alt="dreamlite-base I01"> |
| — | 28.738s | 14.858s | 14.492s | 32.504s |

**Preference: 9B.** 9B retains red source plant-pot color as warm brown, one mug handle and relative composition; 4B changes pot to gray, Base darkens table, Mobile loses plant and adds handle.

### I02
**Exact prompt:** A red ceramic mug in a watercolor illustration, preserve the original composition

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/mug.png" width="200"> | <img src="flux2-klein-4b/outputs/I02.png" width="245" alt="flux2-klein-4b I02"> | <img src="flux2-klein-9b/outputs/I02.png" width="245" alt="flux2-klein-9b I02"> | <img src="dreamlite-mobile/outputs/I02.png" width="245" alt="dreamlite-mobile I02"> | <img src="dreamlite-base/outputs/I02.png" width="245" alt="dreamlite-base I02"> |
| — | 22.084s | 9.616s | 11.516s | 33.541s |

**Preference: tie.** 4B/9B both retain the original mug/plant positions with coherent watercolor treatment; Base similarly preserves layout but darker shadows, Mobile enlarges subjects. Joint 4B/9B preference.

### I03
**Exact prompt:** A matte white mug beside a small plant, bright morning window light

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/mug.png" width="200"> | <img src="flux2-klein-4b/outputs/I03.png" width="245" alt="flux2-klein-4b I03"> | <img src="flux2-klein-9b/outputs/I03.png" width="245" alt="flux2-klein-9b I03"> | <img src="dreamlite-mobile/outputs/I03.png" width="245" alt="dreamlite-mobile I03"> | <img src="dreamlite-base/outputs/I03.png" width="245" alt="dreamlite-base I03"> |
| — | 21.939s | 9.918s | 10.826s | 34.407s |

**Preference: 9B.** 9B keeps sparse two-leaf plant like the source and makes convincing matte white mug in bright window light; 4B changes plant into dense foliage, both DreamLite are less photographic.

### I04
**Exact prompt:** A sleek bright yellow sports car on a grey road, preserve side profile and road layout

Input SHA-256: `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/car.png" width="200"> | <img src="flux2-klein-4b/outputs/I04.png" width="245" alt="flux2-klein-4b I04"> | <img src="flux2-klein-9b/outputs/I04.png" width="245" alt="flux2-klein-9b I04"> | <img src="dreamlite-mobile/outputs/I04.png" width="245" alt="dreamlite-mobile I04"> | <img src="dreamlite-base/outputs/I04.png" width="245" alt="dreamlite-base I04"> |
| — | 21.867s | 10.213s | 10.237s | 32.417s |

**Preference: 4B.** 4B preserves continuous horizontal road stripe beneath a realistic yellow car; 9B adds dashed lane markings, Base remains angular drawing, Mobile changes road layout.

### I05
**Exact prompt:** A vintage dark green sports car on the same road, preserve composition

Input SHA-256: `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/car.png" width="200"> | <img src="flux2-klein-4b/outputs/I05.png" width="245" alt="flux2-klein-4b I05"> | <img src="flux2-klein-9b/outputs/I05.png" width="245" alt="flux2-klein-9b I05"> | <img src="dreamlite-mobile/outputs/I05.png" width="245" alt="dreamlite-mobile I05"> | <img src="dreamlite-base/outputs/I05.png" width="245" alt="dreamlite-base I05"> |
| — | 22.077s | 10.440s | 9.934s | 32.573s |

**Preference: tie.** 4B/9B both make realistic vintage dark-green side profile and preserve road line. DreamLite Mobile crops car and Base changes angle. Joint 4B/9B preference.

### E01
**Exact prompt:** Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `bfc08f41cf2a304e292ca9109a6d5a91c0ae74a1c9a4a292bd953a3094ae7efb`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/E01_reference.png" width="200"> | <img src="flux2-klein-4b/outputs/E01.png" width="245" alt="flux2-klein-4b E01"> | <img src="flux2-klein-9b/outputs/E01.png" width="245" alt="flux2-klein-9b E01"> | <img src="dreamlite-mobile/outputs/E01.png" width="245" alt="dreamlite-mobile E01"> | <img src="dreamlite-base/outputs/E01.png" width="245" alt="dreamlite-base E01"> |
| — | 22.013s | 10.712s | 9.962s | 32.830s |

**Preference: tie.** 4B and 9B correctly render MOJAM and retain header/divider/footer. Mobile target nonsense with controls erased and Base deletes target.

### E02
**Exact prompt:** Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `056212f6ac5db02de8dcd025a16ffdb7ae0e956f629d08cbff0f2a95f45c483c`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/E02_reference.png" width="200"> | <img src="flux2-klein-4b/outputs/E02.png" width="245" alt="flux2-klein-4b E02"> | <img src="flux2-klein-9b/outputs/E02.png" width="245" alt="flux2-klein-9b E02"> | <img src="dreamlite-mobile/outputs/E02.png" width="245" alt="dreamlite-mobile E02"> | <img src="dreamlite-base/outputs/E02.png" width="245" alt="dreamlite-base E02"> |
| — | 21.181s | 11.164s | 10.039s | 32.692s |

**Preference: tie.** 4B and 9B correctly render A7X-29 and retain controls. Mobile nonsense and Base retains incorrect A7X-25.

### E03
**Exact prompt:** Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `a0c5fa7a785049c45c024aecadce94808a4b095d962604cf656aa748e294226d`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/E03_reference.png" width="200"> | <img src="flux2-klein-4b/outputs/E03.png" width="245" alt="flux2-klein-4b E03"> | <img src="flux2-klein-9b/outputs/E03.png" width="245" alt="flux2-klein-9b E03"> | <img src="dreamlite-mobile/outputs/E03.png" width="245" alt="dreamlite-mobile E03"> | <img src="dreamlite-base/outputs/E03.png" width="245" alt="dreamlite-base E03"> |
| — | 21.269s | 11.628s | 10.077s | 32.842s |

**Preference: tie.** 4B and 9B correctly render 128 ms and preserve surrounding labels. Mobile nonsense and Base deletes target.

### E04
**Exact prompt:** Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `ed7aa1ffea5d55d7999130e06dd7f47af50e5668e2b6cfdc915eecdc90e9765a`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/E04_reference.png" width="200"> | <img src="flux2-klein-4b/outputs/E04.png" width="245" alt="flux2-klein-4b E04"> | <img src="flux2-klein-9b/outputs/E04.png" width="245" alt="flux2-klein-9b E04"> | <img src="dreamlite-mobile/outputs/E04.png" width="245" alt="dreamlite-mobile E04"> | <img src="dreamlite-base/outputs/E04.png" width="245" alt="dreamlite-base E04"> |
| — | 21.451s | 11.782s | 10.061s | 32.571s |

**Preference: tie.** 4B and 9B correctly render 19:45 and preserve layout. Both DreamLite targets wrong.

### E05
**Exact prompt:** Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `0c9de78f64854fe4400229bd665f075074274281782c6a45600027d2dd74e4bc`

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="flux2-klein-4b/inputs/E05_reference.png" width="200"> | <img src="flux2-klein-4b/outputs/E05.png" width="245" alt="flux2-klein-4b E05"> | <img src="flux2-klein-9b/outputs/E05.png" width="245" alt="flux2-klein-9b E05"> | <img src="dreamlite-mobile/outputs/E05.png" width="245" alt="dreamlite-mobile E05"> | <img src="dreamlite-base/outputs/E05.png" width="245" alt="dreamlite-base E05"> |
| — | 21.558s | 11.607s | 9.989s | 32.720s |

**Preference: tie.** 4B and 9B correctly render $5.50 and preserve controls. Mobile nonsense and Base deletes target.
