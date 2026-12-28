# General editing — 10 exact matched cases

Both model slots actually generated five image transformations and five text edits at 512×512, seed42, same untouched reference PNG SHA-256 and literal prompt. This is separate from the strict 20-card tiny-text suite. Source PNG is shown in every row; full output remains unaltered. No masks or postprocessing replacement used. Preference prioritizes exact edit and preserving requested context; no preference implies universal efficacy. Only two model slots complete; others pending.

| Group | FLUX.2 Klein 4B mean | DreamLite Mobile mean |
|---|---:|---:|
| Image editing (5) | 23.341s | 11.401s |
| General text editing (5) | 21.495s | 10.026s |

Preference counts: {'4B': 10}. Text review: 4B 5/5 target edits visually exact and retained controls; Mobile 0/5; that is visual assessment only.

### I01
**Exact prompt:** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/mug.png" width="250"> | <img src="flux2-klein-4b/outputs/I01.png" width="300" alt="flux2-klein-4b I01"> | <img src="dreamlite-mobile/outputs/I01.png" width="300" alt="dreamlite-mobile I01"> |
| — | 28.738s | 14.492s |

**Preference: 4B.** Blue ceramic mug with one handle, plant and table positions maintained; Mobile removes plant and adds second handle.

### I02
**Exact prompt:** A red ceramic mug in a watercolor illustration, preserve the original composition

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/mug.png" width="250"> | <img src="flux2-klein-4b/outputs/I02.png" width="300" alt="flux2-klein-4b I02"> | <img src="dreamlite-mobile/outputs/I02.png" width="300" alt="dreamlite-mobile I02"> |
| — | 22.084s | 11.516s |

**Preference: 4B.** Mug and plant keep original relative position and scale with coherent watercolor rendering; Mobile greatly enlarges them.

### I03
**Exact prompt:** A matte white mug beside a small plant, bright morning window light

Input SHA-256: `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/mug.png" width="250"> | <img src="flux2-klein-4b/outputs/I03.png" width="300" alt="flux2-klein-4b I03"> | <img src="dreamlite-mobile/outputs/I03.png" width="300" alt="dreamlite-mobile I03"> |
| — | 21.939s | 10.826s |

**Preference: 4B.** Realistic white mug with plant and bright natural window light; Mobile retains flat illustration look.

### I04
**Exact prompt:** A sleek bright yellow sports car on a grey road, preserve side profile and road layout

Input SHA-256: `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/car.png" width="250"> | <img src="flux2-klein-4b/outputs/I04.png" width="300" alt="flux2-klein-4b I04"> | <img src="dreamlite-mobile/outputs/I04.png" width="300" alt="dreamlite-mobile I04"> |
| — | 21.867s | 10.237s |

**Preference: 4B.** Yellow sports car side profile and original road/horizon preserved; Mobile turns road plane and adds extra yellow lines.

### I05
**Exact prompt:** A vintage dark green sports car on the same road, preserve composition

Input SHA-256: `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/car.png" width="250"> | <img src="flux2-klein-4b/outputs/I05.png" width="300" alt="flux2-klein-4b I05"> | <img src="dreamlite-mobile/outputs/I05.png" width="300" alt="dreamlite-mobile I05"> |
| — | 22.077s | 9.934s |

**Preference: 4B.** Complete dark green vintage car fits side profile on original road; Mobile crops rear and front.

### E01
**Exact prompt:** Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `bfc08f41cf2a304e292ca9109a6d5a91c0ae74a1c9a4a292bd953a3094ae7efb`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/E01_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E01.png" width="300" alt="flux2-klein-4b E01"> | <img src="dreamlite-mobile/outputs/E01.png" width="300" alt="dreamlite-mobile E01"> |
| — | 22.013s | 9.962s |

**Preference: 4B.** MOJAM accurately rendered and header, divider, footer retained; Mobile nonsense target and erased lower content.

### E02
**Exact prompt:** Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `056212f6ac5db02de8dcd025a16ffdb7ae0e956f629d08cbff0f2a95f45c483c`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/E02_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E02.png" width="300" alt="flux2-klein-4b E02"> | <img src="dreamlite-mobile/outputs/E02.png" width="300" alt="dreamlite-mobile E02"> |
| — | 21.181s | 10.039s |

**Preference: 4B.** A7X-29 exact with preserved surrounding labels; Mobile target illegible and controls erased.

### E03
**Exact prompt:** Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `a0c5fa7a785049c45c024aecadce94808a4b095d962604cf656aa748e294226d`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/E03_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E03.png" width="300" alt="flux2-klein-4b E03"> | <img src="dreamlite-mobile/outputs/E03.png" width="300" alt="dreamlite-mobile E03"> |
| — | 21.269s | 10.077s |

**Preference: 4B.** 128 ms exact with header, divider, footer preserved; Mobile replaces target with nonsense.

### E04
**Exact prompt:** Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `ed7aa1ffea5d55d7999130e06dd7f47af50e5668e2b6cfdc915eecdc90e9765a`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/E04_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E04.png" width="300" alt="flux2-klein-4b E04"> | <img src="dreamlite-mobile/outputs/E04.png" width="300" alt="dreamlite-mobile E04"> |
| — | 21.451s | 10.061s |

**Preference: 4B.** 19:45 exact and unchanged layout; Mobile does not render time and deletes controls.

### E05
**Exact prompt:** Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

Input SHA-256: `0c9de78f64854fe4400229bd665f075074274281782c6a45600027d2dd74e4bc`

| Exact input | FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|---|
| <img src="dreamlite-mobile/inputs/E05_reference.png" width="250"> | <img src="flux2-klein-4b/outputs/E05.png" width="300" alt="flux2-klein-4b E05"> | <img src="dreamlite-mobile/outputs/E05.png" width="300" alt="dreamlite-mobile E05"> |
| — | 21.558s | 9.989s |

**Preference: 4B.** $5.50 exact and controls preserved; Mobile produces nonsense text and erases lower elements.
