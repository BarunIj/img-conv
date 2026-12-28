# General editing — 10 exact matched cases

All three model slots actually generated five image transformations and five text edits at 512×512, seed42, same untouched reference PNG SHA-256 and literal prompt. This is separate from the strict 20-card tiny-text suite. Source PNG is shown in every row; full output remains unaltered. No masks or postprocessing replacement used. Preference prioritizes exact edit and preserving requested context; no preference implies universal efficacy. Three model slots complete; remaining model slots blocked.

| Group | FLUX.2 Klein 4B mean | DreamLite Mobile mean | DreamLite Base mean |
|---|---:|---:|---:|
| Image editing (5) | 23.341s | 11.401s | 33.088s |
| General text editing (5) | 21.495s | 10.026s | 32.731s |

Preference counts: {'4B': 10}. Text review: 4B 5/5 target edits visually exact and retained controls; Mobile 0/5; Base 0/5; that is visual assessment only.

### I01
**Exact prompt:** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/mug.png" width="250"> | <img src="flux2-klein-4b/outputs/I01.png" width="300" alt="flux2-klein-4b I01"> | <img src="dreamlite-mobile/outputs/I01.png" width="300" alt="dreamlite-mobile I01"> | <img src="dreamlite-base/outputs/I01.png" width="300" alt="dreamlite-base I01"> |
| — | 28.738s | 14.492s | 32.504s |

**Preference: 4B.** Blue realistic mug, plant, and table positions retained well; Base also retains plant and mug but changes table more; Mobile removes plant and adds handle.

### I02
**Exact prompt:** A red ceramic mug in a watercolor illustration, preserve the original composition

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/mug.png" width="250"> | <img src="flux2-klein-4b/outputs/I02.png" width="300" alt="flux2-klein-4b I02"> | <img src="dreamlite-mobile/outputs/I02.png" width="300" alt="dreamlite-mobile I02"> | <img src="dreamlite-base/outputs/I02.png" width="300" alt="dreamlite-base I02"> |
| — | 22.084s | 11.516s | 33.541s |

**Preference: 4B.** Clear watercolor and keeps original relative mug/plant size and position; Base close with stronger red rendering; Mobile enlarges subjects.

### I03
**Exact prompt:** A matte white mug beside a small plant, bright morning window light

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/mug.png" width="250"> | <img src="flux2-klein-4b/outputs/I03.png" width="300" alt="flux2-klein-4b I03"> | <img src="dreamlite-mobile/outputs/I03.png" width="300" alt="dreamlite-mobile I03"> | <img src="dreamlite-base/outputs/I03.png" width="300" alt="dreamlite-base I03"> |
| — | 21.939s | 10.826s | 34.407s |

**Preference: 4B.** Realistic matte white mug, plant, bright natural window light; Base and Mobile look more like flat or 3D illustration.

### I04
**Exact prompt:** A sleek bright yellow sports car on a grey road, preserve side profile and road layout

Input SHA-256: `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/car.png" width="250"> | <img src="flux2-klein-4b/outputs/I04.png" width="300" alt="flux2-klein-4b I04"> | <img src="dreamlite-mobile/outputs/I04.png" width="300" alt="dreamlite-mobile I04"> | <img src="dreamlite-base/outputs/I04.png" width="300" alt="dreamlite-base I04"> |
| — | 21.867s | 10.237s | 32.417s |

**Preference: 4B.** Realistic bright-yellow sports car side profile and road layout; Base preserves composition but car is flat angular hatchback, Mobile changes road.

### I05
**Exact prompt:** A vintage dark green sports car on the same road, preserve composition

Input SHA-256: `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/car.png" width="250"> | <img src="flux2-klein-4b/outputs/I05.png" width="300" alt="flux2-klein-4b I05"> | <img src="dreamlite-mobile/outputs/I05.png" width="300" alt="dreamlite-mobile I05"> | <img src="dreamlite-base/outputs/I05.png" width="300" alt="dreamlite-base I05"> |
| — | 22.077s | 9.934s | 32.573s |

**Preference: 4B.** Complete vintage dark green side-profile car with original road layout; Mobile crops car, Base turns toward camera and crops it.

### E01
**Exact prompt:** Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `bfc08f41cf2a304e292ca9109a6d5a91c0ae74a1c9a4a292bd953a3094ae7efb`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/E01_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E01.png" width="300" alt="flux2-klein-4b E01"> | <img src="dreamlite-mobile/outputs/E01.png" width="300" alt="dreamlite-mobile E01"> | <img src="dreamlite-base/outputs/E01.png" width="300" alt="dreamlite-base E01"> |
| — | 22.013s | 9.962s | 32.830s |

**Preference: 4B.** MOJAM accurately rendered, controls/header/divider retained; Base deletes target, Mobile generates nonsense and removes controls.

### E02
**Exact prompt:** Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `056212f6ac5db02de8dcd025a16ffdb7ae0e956f629d08cbff0f2a95f45c483c`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/E02_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E02.png" width="300" alt="flux2-klein-4b E02"> | <img src="dreamlite-mobile/outputs/E02.png" width="300" alt="dreamlite-mobile E02"> | <img src="dreamlite-base/outputs/E02.png" width="300" alt="dreamlite-base E02"> |
| — | 21.181s | 10.039s | 32.692s |

**Preference: 4B.** A7X-29 exact, controls retained. Base retains wrong A7X-25, Mobile nonsense and deleted controls.

### E03
**Exact prompt:** Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `a0c5fa7a785049c45c024aecadce94808a4b095d962604cf656aa748e294226d`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/E03_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E03.png" width="300" alt="flux2-klein-4b E03"> | <img src="dreamlite-mobile/outputs/E03.png" width="300" alt="dreamlite-mobile E03"> | <img src="dreamlite-base/outputs/E03.png" width="300" alt="dreamlite-base E03"> |
| — | 21.269s | 10.077s | 32.842s |

**Preference: 4B.** 128 ms exact, surrounding labels intact; Base deletes target, Mobile nonsense.

### E04
**Exact prompt:** Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `ed7aa1ffea5d55d7999130e06dd7f47af50e5668e2b6cfdc915eecdc90e9765a`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/E04_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E04.png" width="300" alt="flux2-klein-4b E04"> | <img src="dreamlite-mobile/outputs/E04.png" width="300" alt="dreamlite-mobile E04"> | <img src="dreamlite-base/outputs/E04.png" width="300" alt="dreamlite-base E04"> |
| — | 21.451s | 10.061s | 32.571s |

**Preference: 4B.** 19:45 exact, layout retained; Base wrong time-like glyphs, Mobile nonsense and deleted controls.

### E05
**Exact prompt:** Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `0c9de78f64854fe4400229bd665f075074274281782c6a45600027d2dd74e4bc`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="dreamlite-mobile/inputs/E05_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E05.png" width="300" alt="flux2-klein-4b E05"> | <img src="dreamlite-mobile/outputs/E05.png" width="300" alt="dreamlite-mobile E05"> | <img src="dreamlite-base/outputs/E05.png" width="300" alt="dreamlite-base E05"> |
| — | 21.558s | 9.989s | 32.720s |

**Preference: 4B.** $5.50 exact with controls preserved; Base deletes target, Mobile nonsense and deleted controls.
