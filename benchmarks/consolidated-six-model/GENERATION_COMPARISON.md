# Exact matched six-model generation benchmark (four complete, two blocked)

All 50 exact T2I prompts generated at 1024×1024, seed42, by four completed models on Tesla T4 GPU0. Each output SHA-256 and dimensions verified against original PNGs and metadata; no reuse or simulated outputs. Single reviewer visually assessed all original outputs via comparison sheets; preferences prioritize literal subject/count/layout/exact text, then coherent geometry/anatomy and artifacts. Ties when the leading results are equally satisfactory, not necessarily all four. Preference does not imply pass of every requested constraint.

| Model | Actual generation | GPU / inference path | Steps | Mean inference |
|---|---:|---|---:|---:|
| FLUX.2 Klein 4B | 50/50 | Tesla T4 GPU0, FP16 CPU offload | 4, CFG1 | 25.863s |
| FLUX.2 Klein 9B | 50/50 | Tesla T4 GPU0, NF4 transformer+text encoder (double quant), FP16 compute | 4, CFG1 | 21.456s |
| DreamLite Mobile | 50/50 | Tesla T4 GPU0, FP32 CPU offload | 4, guidance not set | 13.241s |
| DreamLite Base | 50/50 | Tesla T4 GPU0, FP32 CPU offload | 28, CFG3.5/image CFG1.5 | 71.301s |
| Pruna P-Flux-2-Klein-4B-DWD | Blocked on T4 (native BF16 and ≥20 GiB required) | — | — | — |
| SeFi-Image 5B RL | Blocked on T4 (native BF16 and ≥20 GiB required) | — | — | — |

Timing excludes setup, reference prep and PNG save. Precision, pipeline, offload, guidance and steps differ so timing is measured for these configurations only, not a normalized architecture comparison. [9B original data and reproduction](flux2-klein-9b/README.md) · [4B](flux2-klein-4b/README.md) · [Mobile](dreamlite-mobile/README.md) · [Base](dreamlite-base/README.md).

Preference counts: {'tie': 25, '9B': 13, 'Base': 4, '4B': 6, 'Mobile': 2}.
Exact typography (T19, T45–T49): 9B 6/6, 4B 3/6 (T45 duplicate subtitle is not exact), Mobile 0/6 and Base 0/6. All four fail the five-block color-order test T26. Preference totals are single-reviewer judgments, not benchmark pass counts.

## All 50 exact prompts

### T01
**Exact prompt:** lion

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T01.png" width="245" alt="flux2-klein-4b T01"> | <img src="flux2-klein-9b/outputs/T01.png" width="245" alt="flux2-klein-9b T01"> | <img src="dreamlite-mobile/outputs/T01.png" width="245" alt="dreamlite-mobile T01"> | <img src="dreamlite-base/outputs/T01.png" width="245" alt="dreamlite-base T01"> |
| 27.680s | 21.425s | 12.430s | 70.424s |

**Preference: tie.** All show coherent lion anatomy and recognizable manes; portraits versus reclining body are stylistic differences.

### T02
**Exact prompt:** tiger

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T02.png" width="245" alt="flux2-klein-4b T02"> | <img src="flux2-klein-9b/outputs/T02.png" width="245" alt="flux2-klein-9b T02"> | <img src="dreamlite-mobile/outputs/T02.png" width="245" alt="dreamlite-mobile T02"> | <img src="dreamlite-base/outputs/T02.png" width="245" alt="dreamlite-base T02"> |
| 27.114s | 21.469s | 13.077s | 71.672s |

**Preference: tie.** All show recognizable tigers with plausible stripes; full-body walking and head portraits both satisfy underspecified prompt.

### T03
**Exact prompt:** lion and tiger

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T03.png" width="245" alt="flux2-klein-4b T03"> | <img src="flux2-klein-9b/outputs/T03.png" width="245" alt="flux2-klein-9b T03"> | <img src="dreamlite-mobile/outputs/T03.png" width="245" alt="dreamlite-mobile T03"> | <img src="dreamlite-base/outputs/T03.png" width="245" alt="dreamlite-base T03"> |
| 26.515s | 21.457s | 13.320s | 71.541s |

**Preference: tie.** 4B/9B both show clearly separated almost full-body lion and tiger; both DreamLite versions crop more tightly. Joint 4B/9B preference.

### T04
**Exact prompt:** lion fighting tiger

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T04.png" width="245" alt="flux2-klein-4b T04"> | <img src="flux2-klein-9b/outputs/T04.png" width="245" alt="flux2-klein-9b T04"> | <img src="dreamlite-mobile/outputs/T04.png" width="245" alt="dreamlite-mobile T04"> | <img src="dreamlite-base/outputs/T04.png" width="245" alt="dreamlite-base T04"> |
| 25.827s | 21.387s | 13.260s | 71.391s |

**Preference: 9B.** Both large cats visibly paw at one another with airborne dust and active poses; 4B contact is less dynamic and DreamLite versions mainly roar.

### T05
**Exact prompt:** lion at train station

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T05.png" width="245" alt="flux2-klein-4b T05"> | <img src="flux2-klein-9b/outputs/T05.png" width="245" alt="flux2-klein-9b T05"> | <img src="dreamlite-mobile/outputs/T05.png" width="245" alt="dreamlite-mobile T05"> | <img src="dreamlite-base/outputs/T05.png" width="245" alt="dreamlite-base T05"> |
| 25.752s | 21.409s | 13.317s | 71.132s |

**Preference: tie.** 4B/9B both show lion on a crowded passenger platform beside train; Base also has clear station but smaller subject, Mobile stands on tracks. Joint 4B/9B.

### T06
**Exact prompt:** mountain

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T06.png" width="245" alt="flux2-klein-4b T06"> | <img src="flux2-klein-9b/outputs/T06.png" width="245" alt="flux2-klein-9b T06"> | <img src="dreamlite-mobile/outputs/T06.png" width="245" alt="dreamlite-mobile T06"> | <img src="dreamlite-base/outputs/T06.png" width="245" alt="dreamlite-base T06"> |
| 25.653s | 21.459s | 13.208s | 71.254s |

**Preference: tie.** Four plausible mountain landscapes; peak shape and lighting are unspecified.

### T07
**Exact prompt:** coffee shop

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T07.png" width="245" alt="flux2-klein-4b T07"> | <img src="flux2-klein-9b/outputs/T07.png" width="245" alt="flux2-klein-9b T07"> | <img src="dreamlite-mobile/outputs/T07.png" width="245" alt="dreamlite-mobile T07"> | <img src="dreamlite-base/outputs/T07.png" width="245" alt="dreamlite-base T07"> |
| 25.664s | 21.497s | 13.198s | 71.238s |

**Preference: tie.** 4B/9B both show bustling coffee shop with seated customers and coffee service; Mobile prominent nonsense sign, Base quieter exterior-facing shop. Joint 4B/9B.

### T08
**Exact prompt:** city street

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T08.png" width="245" alt="flux2-klein-4b T08"> | <img src="flux2-klein-9b/outputs/T08.png" width="245" alt="flux2-klein-9b T08"> | <img src="dreamlite-mobile/outputs/T08.png" width="245" alt="dreamlite-mobile T08"> | <img src="dreamlite-base/outputs/T08.png" width="245" alt="dreamlite-base T08"> |
| 25.841s | 21.517s | 13.253s | 71.464s |

**Preference: tie.** Four coherent city streets with buildings and traffic; composition differences valid.

### T09
**Exact prompt:** robot

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T09.png" width="245" alt="flux2-klein-4b T09"> | <img src="flux2-klein-9b/outputs/T09.png" width="245" alt="flux2-klein-9b T09"> | <img src="dreamlite-mobile/outputs/T09.png" width="245" alt="dreamlite-mobile T09"> | <img src="dreamlite-base/outputs/T09.png" width="245" alt="dreamlite-base T09"> |
| 25.746s | 21.417s | 13.332s | 71.257s |

**Preference: tie.** Four recognizable robots; cinematic and studio/portrait framing all valid.

### T10
**Exact prompt:** red sports car

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T10.png" width="245" alt="flux2-klein-4b T10"> | <img src="flux2-klein-9b/outputs/T10.png" width="245" alt="flux2-klein-9b T10"> | <img src="dreamlite-mobile/outputs/T10.png" width="245" alt="dreamlite-mobile T10"> | <img src="dreamlite-base/outputs/T10.png" width="245" alt="dreamlite-base T10"> |
| 25.809s | 21.402s | 13.325s | 71.093s |

**Preference: tie.** 4B/9B both contain complete red sports car with plausible wheels; DreamLite crops body. 4B has fewer distracting building letters, 9B coherent glowing car paint. Joint 4B/9B.

### T11
**Exact prompt:** two elephants

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T11.png" width="245" alt="flux2-klein-4b T11"> | <img src="flux2-klein-9b/outputs/T11.png" width="245" alt="flux2-klein-9b T11"> | <img src="dreamlite-mobile/outputs/T11.png" width="245" alt="dreamlite-mobile T11"> | <img src="dreamlite-base/outputs/T11.png" width="245" alt="dreamlite-base T11"> |
| 25.857s | 21.457s | 13.233s | 70.911s |

**Preference: tie.** Exactly two elephants in all four, different terrain and perspective.

### T12
**Exact prompt:** dragon

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T12.png" width="245" alt="flux2-klein-4b T12"> | <img src="flux2-klein-9b/outputs/T12.png" width="245" alt="flux2-klein-9b T12"> | <img src="dreamlite-mobile/outputs/T12.png" width="245" alt="dreamlite-mobile T12"> | <img src="dreamlite-base/outputs/T12.png" width="245" alt="dreamlite-base T12"> |
| 25.678s | 21.420s | 13.180s | 71.350s |

**Preference: tie.** All four depict distinct recognizable dragons; no color or mythology prescribed.

### T13
**Exact prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T13.png" width="245" alt="flux2-klein-4b T13"> | <img src="flux2-klein-9b/outputs/T13.png" width="245" alt="flux2-klein-9b T13"> | <img src="dreamlite-mobile/outputs/T13.png" width="245" alt="dreamlite-mobile T13"> | <img src="dreamlite-base/outputs/T13.png" width="245" alt="dreamlite-base T13"> |
| 25.758s | 21.465s | 13.132s | 71.390s |

**Preference: Base.** Curly hair, visibly green jacket and soft window light, with more garment visible; all four broadly satisfy.

### T14
**Exact prompt:** A brass compass beside an antique map on a walnut desk

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T14.png" width="245" alt="flux2-klein-4b T14"> | <img src="flux2-klein-9b/outputs/T14.png" width="245" alt="flux2-klein-9b T14"> | <img src="dreamlite-mobile/outputs/T14.png" width="245" alt="dreamlite-mobile T14"> | <img src="dreamlite-base/outputs/T14.png" width="245" alt="dreamlite-base T14"> |
| 25.746s | 21.421s | 13.190s | 71.175s |

**Preference: 9B.** Clear brass navigation compass face beside detailed antique map on richly textured walnut desk; Mobile also clear, 4B emphasizes calipers, Base compass less distinct.

### T15
**Exact prompt:** An empty modern library with sweeping wooden staircases and natural light

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T15.png" width="245" alt="flux2-klein-4b T15"> | <img src="flux2-klein-9b/outputs/T15.png" width="245" alt="flux2-klein-9b T15"> | <img src="dreamlite-mobile/outputs/T15.png" width="245" alt="dreamlite-mobile T15"> | <img src="dreamlite-base/outputs/T15.png" width="245" alt="dreamlite-base T15"> |
| 25.658s | 21.489s | 13.288s | 71.136s |

**Preference: 9B.** Sweeping curved staircase plus a second stair, expansive library shelving and daylight; 4B close but less obviously curved, DreamLite narrower.

### T16
**Exact prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T16.png" width="245" alt="flux2-klein-4b T16"> | <img src="flux2-klein-9b/outputs/T16.png" width="245" alt="flux2-klein-9b T16"> | <img src="dreamlite-mobile/outputs/T16.png" width="245" alt="dreamlite-mobile T16"> | <img src="dreamlite-base/outputs/T16.png" width="245" alt="dreamlite-base T16"> |
| 25.779s | 21.443s | 13.228s | 71.458s |

**Preference: tie.** Four scenes depict two astronauts beneath a prominent pale celestial body on rocky moon terrain.

### T17
**Exact prompt:** A white porcelain teapot and two cups on a blue linen cloth

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T17.png" width="245" alt="flux2-klein-4b T17"> | <img src="flux2-klein-9b/outputs/T17.png" width="245" alt="flux2-klein-9b T17"> | <img src="dreamlite-mobile/outputs/T17.png" width="245" alt="dreamlite-mobile T17"> | <img src="dreamlite-base/outputs/T17.png" width="245" alt="dreamlite-base T17"> |
| 25.979s | 21.417s | 13.348s | 71.159s |

**Preference: 9B.** Clearly two plain white cups and teapot on blue linen, coherent positioning and material; Base also good, Mobile floral decoration, 4B one clear cup.

### T18
**Exact prompt:** A watercolor painting of a rainy old city alley with umbrellas

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T18.png" width="245" alt="flux2-klein-4b T18"> | <img src="flux2-klein-9b/outputs/T18.png" width="245" alt="flux2-klein-9b T18"> | <img src="dreamlite-mobile/outputs/T18.png" width="245" alt="dreamlite-mobile T18"> | <img src="dreamlite-base/outputs/T18.png" width="245" alt="dreamlite-base T18"> |
| 25.774s | 21.496s | 13.264s | 71.155s |

**Preference: tie.** All deliver watercolor-style old rainy alleys and umbrellas; 9B adds visible pedestrians, style differences valid.

### T19
**Exact prompt:** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T19.png" width="245" alt="flux2-klein-4b T19"> | <img src="flux2-klein-9b/outputs/T19.png" width="245" alt="flux2-klein-9b T19"> | <img src="dreamlite-mobile/outputs/T19.png" width="245" alt="dreamlite-mobile T19"> | <img src="dreamlite-base/outputs/T19.png" width="245" alt="dreamlite-base T19"> |
| 25.669s | 21.417s | 13.314s | 71.506s |

**Preference: 9B.** Exact NIGHT GARDEN and OPEN SATURDAY readable; 4B subtitle misspells, both DreamLite render nonsense/misspelling.

### T20
**Exact prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T20.png" width="245" alt="flux2-klein-4b T20"> | <img src="flux2-klein-9b/outputs/T20.png" width="245" alt="flux2-klein-9b T20"> | <img src="dreamlite-mobile/outputs/T20.png" width="245" alt="dreamlite-mobile T20"> | <img src="dreamlite-base/outputs/T20.png" width="245" alt="dreamlite-base T20"> |
| 25.850s | 21.482s | 13.228s | 71.140s |

**Preference: tie.** All show colorful tropical fruit market with pineapples and baskets, fruit identity not entirely definitive.

### T21
**Exact prompt:** A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T21.png" width="245" alt="flux2-klein-4b T21"> | <img src="flux2-klein-9b/outputs/T21.png" width="245" alt="flux2-klein-9b T21"> | <img src="dreamlite-mobile/outputs/T21.png" width="245" alt="dreamlite-mobile T21"> | <img src="dreamlite-base/outputs/T21.png" width="245" alt="dreamlite-base T21"> |
| 25.585s | 21.483s | 13.215s | 71.563s |

**Preference: 4B.** Most prominent crisp blue-orange kingfisher with visible fine plumage, moss and water; 9B has smaller subject, Base even smaller, Mobile less detailed feather texture.

### T22
**Exact prompt:** A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T22.png" width="245" alt="flux2-klein-4b T22"> | <img src="flux2-klein-9b/outputs/T22.png" width="245" alt="flux2-klein-9b T22"> | <img src="dreamlite-mobile/outputs/T22.png" width="245" alt="dreamlite-mobile T22"> | <img src="dreamlite-base/outputs/T22.png" width="245" alt="dreamlite-base T22"> |
| 25.777s | 21.425s | 13.222s | 71.320s |

**Preference: 4B.** Most visible dew-covered web between lavender stems, whereas 9B has faint web among dense lavender and DreamLite adds central spider.

### T23
**Exact prompt:** A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T23.png" width="245" alt="flux2-klein-4b T23"> | <img src="flux2-klein-9b/outputs/T23.png" width="245" alt="flux2-klein-9b T23"> | <img src="dreamlite-mobile/outputs/T23.png" width="245" alt="dreamlite-mobile T23"> | <img src="dreamlite-base/outputs/T23.png" width="245" alt="dreamlite-base T23"> |
| 25.742s | 21.421s | 13.247s | 70.871s |

**Preference: Base.** Clear full-body side-profile snow leopard including tail crossing rocky snowy ridge; 9B also strong, but tail curls behind body and paws less separated.

### T24
**Exact prompt:** Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T24.png" width="245" alt="flux2-klein-4b T24"> | <img src="flux2-klein-9b/outputs/T24.png" width="245" alt="flux2-klein-9b T24"> | <img src="dreamlite-mobile/outputs/T24.png" width="245" alt="dreamlite-mobile T24"> | <img src="dreamlite-base/outputs/T24.png" width="245" alt="dreamlite-base T24"> |
| 25.827s | 21.454s | 13.303s | 71.123s |

**Preference: tie.** All deliver exactly three distinct yellow ducks in a clear pond in a row.

### T25
**Exact prompt:** A red apple on the left of a green pear, both on a plain white table against a blue wall

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T25.png" width="245" alt="flux2-klein-4b T25"> | <img src="flux2-klein-9b/outputs/T25.png" width="245" alt="flux2-klein-9b T25"> | <img src="dreamlite-mobile/outputs/T25.png" width="245" alt="dreamlite-mobile T25"> | <img src="dreamlite-base/outputs/T25.png" width="245" alt="dreamlite-base T25"> |
| 25.896s | 21.459s | 13.211s | 71.381s |

**Preference: tie.** All correctly place red apple left of green pear against blue and on white table.

### T26
**Exact prompt:** Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T26.png" width="245" alt="flux2-klein-4b T26"> | <img src="flux2-klein-9b/outputs/T26.png" width="245" alt="flux2-klein-9b T26"> | <img src="dreamlite-mobile/outputs/T26.png" width="245" alt="dreamlite-mobile T26"> | <img src="dreamlite-base/outputs/T26.png" width="245" alt="dreamlite-base T26"> |
| 25.820s | 21.485s | 13.382s | 71.472s |

**Preference: 4B.** Closest to single vertical stack of five blocks but colors/order wrong; 9B four stacked levels, some split colors; Mobile pyramid, Base four levels. None pass.

### T27
**Exact prompt:** A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T27.png" width="245" alt="flux2-klein-4b T27"> | <img src="flux2-klein-9b/outputs/T27.png" width="245" alt="flux2-klein-9b T27"> | <img src="dreamlite-mobile/outputs/T27.png" width="245" alt="dreamlite-mobile T27"> | <img src="dreamlite-base/outputs/T27.png" width="245" alt="dreamlite-base T27"> |
| 25.835s | 21.461s | 13.295s | 71.268s |

**Preference: Base.** One clearly yellow flower basket on front handlebars of child-sized blue bicycle; 4B/9B have two baskets, Mobile basket rear-positioned.

### T28
**Exact prompt:** A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T28.png" width="245" alt="flux2-klein-4b T28"> | <img src="flux2-klein-9b/outputs/T28.png" width="245" alt="flux2-klein-9b T28"> | <img src="dreamlite-mobile/outputs/T28.png" width="245" alt="dreamlite-mobile T28"> | <img src="dreamlite-base/outputs/T28.png" width="245" alt="dreamlite-base T28"> |
| 25.833s | 21.429s | 13.310s | 71.220s |

**Preference: Mobile.** Clear glass with roughly halfway water level, one bright orange slice and slate; 9B water a little above half, Base adds second piece; 4B also high.

### T29
**Exact prompt:** A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T29.png" width="245" alt="flux2-klein-4b T29"> | <img src="flux2-klein-9b/outputs/T29.png" width="245" alt="flux2-klein-9b T29"> | <img src="dreamlite-mobile/outputs/T29.png" width="245" alt="dreamlite-mobile T29"> | <img src="dreamlite-base/outputs/T29.png" width="245" alt="dreamlite-base T29"> |
| 25.773s | 21.399s | 13.297s | 71.290s |

**Preference: 9B.** One whole crusty loaf, one bowl of strawberries, folded linen napkin, photographic texture and coherent composition. Base close but cut bread, Mobile extra roll, 4B two bowls.

### T30
**Exact prompt:** A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T30.png" width="245" alt="flux2-klein-4b T30"> | <img src="flux2-klein-9b/outputs/T30.png" width="245" alt="flux2-klein-9b T30"> | <img src="dreamlite-mobile/outputs/T30.png" width="245" alt="dreamlite-mobile T30"> | <img src="dreamlite-base/outputs/T30.png" width="245" alt="dreamlite-base T30"> |
| 25.994s | 21.425s | 13.260s | 71.326s |

**Preference: tie.** All depict red bridge, koi pond and cherry blossoms in watercolor; 4B/9B/Mobile fish clearer than Base.

### T31
**Exact prompt:** A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T31.png" width="245" alt="flux2-klein-4b T31"> | <img src="flux2-klein-9b/outputs/T31.png" width="245" alt="flux2-klein-9b T31"> | <img src="dreamlite-mobile/outputs/T31.png" width="245" alt="dreamlite-mobile T31"> | <img src="dreamlite-base/outputs/T31.png" width="245" alt="dreamlite-base T31"> |
| 25.837s | 21.444s | 13.266s | 71.346s |

**Preference: 9B.** Multiple connected angular glass structures give a more distinctly futuristic greenhouse among expansive dunes; all four satisfy core setting.

### T32
**Exact prompt:** An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T32.png" width="245" alt="flux2-klein-4b T32"> | <img src="flux2-klein-9b/outputs/T32.png" width="245" alt="flux2-klein-9b T32"> | <img src="dreamlite-mobile/outputs/T32.png" width="245" alt="dreamlite-mobile T32"> | <img src="dreamlite-base/outputs/T32.png" width="245" alt="dreamlite-base T32"> |
| 25.816s | 21.473s | 13.311s | 71.395s |

**Preference: 4B.** Most complete platform, multiple benches, locomotive, clock tower and coherent isometric arrangement; 9B is closer to illustrated tiles than crisp pixel art, Mobile/Base sparse.

### T33
**Exact prompt:** A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T33.png" width="245" alt="flux2-klein-4b T33"> | <img src="flux2-klein-9b/outputs/T33.png" width="245" alt="flux2-klein-9b T33"> | <img src="dreamlite-mobile/outputs/T33.png" width="245" alt="dreamlite-mobile T33"> | <img src="dreamlite-base/outputs/T33.png" width="245" alt="dreamlite-base T33"> |
| 25.842s | 21.550s | 13.222s | 71.423s |

**Preference: 4B.** Entire miniature clay kitchen visibly sculpted with kettle steam, cups and shelves; 9B also strong but less miniature-like, DreamLite crops/steam weaker.

### T34
**Exact prompt:** A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T34.png" width="245" alt="flux2-klein-4b T34"> | <img src="flux2-klein-9b/outputs/T34.png" width="245" alt="flux2-klein-9b T34"> | <img src="dreamlite-mobile/outputs/T34.png" width="245" alt="dreamlite-mobile T34"> | <img src="dreamlite-base/outputs/T34.png" width="245" alt="dreamlite-base T34"> |
| 25.955s | 21.426s | 13.196s | 71.261s |

**Preference: tie.** Four coherent monochrome pencil sketches with streetlamp and park bench.

### T35
**Exact prompt:** An oil painting of a lighthouse during a turbulent ocean storm, waves breaking against rocks

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T35.png" width="245" alt="flux2-klein-4b T35"> | <img src="flux2-klein-9b/outputs/T35.png" width="245" alt="flux2-klein-9b T35"> | <img src="dreamlite-mobile/outputs/T35.png" width="245" alt="dreamlite-mobile T35"> | <img src="dreamlite-base/outputs/T35.png" width="245" alt="dreamlite-base T35"> |
| 25.818s | 21.436s | 13.237s | 71.239s |

**Preference: 9B.** Dynamic rain and visibly breaking white waves against rocky lighthouse base with oil-painted texture. Base also dramatic; 4B less turbulent, Mobile stylized splash.

### T36
**Exact prompt:** A flat vector illustration of a friendly green robot holding a red balloon, plain cream background

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T36.png" width="245" alt="flux2-klein-4b T36"> | <img src="flux2-klein-9b/outputs/T36.png" width="245" alt="flux2-klein-9b T36"> | <img src="dreamlite-mobile/outputs/T36.png" width="245" alt="dreamlite-mobile T36"> | <img src="dreamlite-base/outputs/T36.png" width="245" alt="dreamlite-base T36"> |
| 25.796s | 21.526s | 13.266s | 71.447s |

**Preference: 9B.** Balloon string unmistakably runs from red balloon into friendly green robot's raised hand; Mobile also close, 4B appears attached behind head, Base string less visible.

### T37
**Exact prompt:** A close-up product photograph of a mechanical wristwatch on dark leather, readable simple clock face

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T37.png" width="245" alt="flux2-klein-4b T37"> | <img src="flux2-klein-9b/outputs/T37.png" width="245" alt="flux2-klein-9b T37"> | <img src="dreamlite-mobile/outputs/T37.png" width="245" alt="dreamlite-mobile T37"> | <img src="dreamlite-base/outputs/T37.png" width="245" alt="dreamlite-base T37"> |
| 25.785s | 21.491s | 13.211s | 71.603s |

**Preference: 9B.** Crisp centered simple readable watch dial against richly detailed dark leather with no distracting crop; Base/Mobile also coherent, 4B low contrast.

### T38
**Exact prompt:** A stylish sneaker in navy blue and white on a neutral gray studio backdrop

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T38.png" width="245" alt="flux2-klein-4b T38"> | <img src="flux2-klein-9b/outputs/T38.png" width="245" alt="flux2-klein-9b T38"> | <img src="dreamlite-mobile/outputs/T38.png" width="245" alt="dreamlite-mobile T38"> | <img src="dreamlite-base/outputs/T38.png" width="245" alt="dreamlite-base T38"> |
| 25.725s | 21.423s | 13.189s | 71.272s |

**Preference: tie.** 9B/Mobile/Base show single navy-white studio sneaker; 4B adds another shoe. 9B branding wasn't requested but no defect. Joint 9B/Mobile/Base preference.

### T39
**Exact prompt:** A professional food photograph of a steaming bowl of vegetable ramen with chopsticks and an egg

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T39.png" width="245" alt="flux2-klein-4b T39"> | <img src="flux2-klein-9b/outputs/T39.png" width="245" alt="flux2-klein-9b T39"> | <img src="dreamlite-mobile/outputs/T39.png" width="245" alt="dreamlite-mobile T39"> | <img src="dreamlite-base/outputs/T39.png" width="245" alt="dreamlite-base T39"> |
| 25.765s | 21.505s | 13.192s | 71.280s |

**Preference: 4B.** Clear rising steam, bowl with vegetables, egg and chopsticks; 9B also steam but extra eggs and bowls, DreamLite lacks conspicuous steam.

### T40
**Exact prompt:** A cozy reading nook with a red armchair, a floor lamp and three stacked books under rainy window light

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T40.png" width="245" alt="flux2-klein-4b T40"> | <img src="flux2-klein-9b/outputs/T40.png" width="245" alt="flux2-klein-9b T40"> | <img src="dreamlite-mobile/outputs/T40.png" width="245" alt="dreamlite-mobile T40"> | <img src="dreamlite-base/outputs/T40.png" width="245" alt="dreamlite-base T40"> |
| 25.735s | 21.423s | 13.342s | 71.391s |

**Preference: 9B.** Red armchair, floor lamp, visibly rainy window and small stacked group of books on sill; 4B also good, Mobile many books, Base books near chair.

### T41
**Exact prompt:** A cinematic desert scene of a camel caravan silhouetted under a sunset, distant dunes

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T41.png" width="245" alt="flux2-klein-4b T41"> | <img src="flux2-klein-9b/outputs/T41.png" width="245" alt="flux2-klein-9b T41"> | <img src="dreamlite-mobile/outputs/T41.png" width="245" alt="dreamlite-mobile T41"> | <img src="dreamlite-base/outputs/T41.png" width="245" alt="dreamlite-base T41"> |
| 25.890s | 21.407s | 13.182s | 71.292s |

**Preference: tie.** All show coherent silhouetted caravan and sunset/dunes; camera position differs.

### T42
**Exact prompt:** An underwater coral reef with a sea turtle, colorful fish and shafts of sunlight

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T42.png" width="245" alt="flux2-klein-4b T42"> | <img src="flux2-klein-9b/outputs/T42.png" width="245" alt="flux2-klein-9b T42"> | <img src="dreamlite-mobile/outputs/T42.png" width="245" alt="dreamlite-mobile T42"> | <img src="dreamlite-base/outputs/T42.png" width="245" alt="dreamlite-base T42"> |
| 25.777s | 21.501s | 13.236s | 71.540s |

**Preference: Mobile.** Well-defined sea turtle anatomy, colorful fish and reef with powerful rays; all four valid.

### T43
**Exact prompt:** A night photograph of a busy city crossing with wet pavement and neon reflections

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T43.png" width="245" alt="flux2-klein-4b T43"> | <img src="flux2-klein-9b/outputs/T43.png" width="245" alt="flux2-klein-9b T43"> | <img src="dreamlite-mobile/outputs/T43.png" width="245" alt="dreamlite-mobile T43"> | <img src="dreamlite-base/outputs/T43.png" width="245" alt="dreamlite-base T43"> |
| 25.759s | 21.487s | 13.199s | 71.346s |

**Preference: tie.** 4B/9B both visibly busy neon city crossing and wet reflections, DreamLite underpass less explicit. Joint 4B/9B.

### T44
**Exact prompt:** A vibrant comic-book illustration of two friendly robots playing chess on a wooden table

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T44.png" width="245" alt="flux2-klein-4b T44"> | <img src="flux2-klein-9b/outputs/T44.png" width="245" alt="flux2-klein-9b T44"> | <img src="dreamlite-mobile/outputs/T44.png" width="245" alt="dreamlite-mobile T44"> | <img src="dreamlite-base/outputs/T44.png" width="245" alt="dreamlite-base T44"> |
| 25.744s | 21.439s | 13.214s | 71.325s |

**Preference: Base.** Two expressive robots playing chess with vivid comic style; both FLUX outputs insert large nonsense lettering, Mobile good but busier composition.

### T45
**Exact prompt:** An editorial poster with the exact large title "SUMMER STUDIO" and smaller line "DRAW EVERY DAY"

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T45.png" width="245" alt="flux2-klein-4b T45"> | <img src="flux2-klein-9b/outputs/T45.png" width="245" alt="flux2-klein-9b T45"> | <img src="dreamlite-mobile/outputs/T45.png" width="245" alt="dreamlite-mobile T45"> | <img src="dreamlite-base/outputs/T45.png" width="245" alt="dreamlite-base T45"> |
| 25.844s | 21.549s | 13.253s | 71.310s |

**Preference: 9B.** Correct exact SUMMER STUDIO and DRAW EVERY DAY, once each. 4B duplicates subtitle; DreamLite missespellings.

### T46
**Exact prompt:** A simple coffee shop window sign reading exactly "OPEN TODAY", black letters on a white sign

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T46.png" width="245" alt="flux2-klein-4b T46"> | <img src="flux2-klein-9b/outputs/T46.png" width="245" alt="flux2-klein-9b T46"> | <img src="dreamlite-mobile/outputs/T46.png" width="245" alt="dreamlite-mobile T46"> | <img src="dreamlite-base/outputs/T46.png" width="245" alt="dreamlite-base T46"> |
| 25.590s | 21.516s | 13.227s | 71.397s |

**Preference: tie.** 4B/9B both read exactly OPEN TODAY in black on white coffee shop sign. Mobile drops Y, Base repeats TODAY.

### T47
**Exact prompt:** A chalkboard menu with the exact three words "TEA", "COFFEE", and "JUICE", neatly arranged in one column

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T47.png" width="245" alt="flux2-klein-4b T47"> | <img src="flux2-klein-9b/outputs/T47.png" width="245" alt="flux2-klein-9b T47"> | <img src="dreamlite-mobile/outputs/T47.png" width="245" alt="dreamlite-mobile T47"> | <img src="dreamlite-base/outputs/T47.png" width="245" alt="dreamlite-base T47"> |
| 25.838s | 21.414s | 13.301s | 71.447s |

**Preference: tie.** 4B/9B both read exact TEA COFFEE JUICE in one column. DreamLite adds wrong/extra words.

### T48
**Exact prompt:** A minimal botanical poster with the exact title "GREEN HOUSE" above a single illustrated fern

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T48.png" width="245" alt="flux2-klein-4b T48"> | <img src="flux2-klein-9b/outputs/T48.png" width="245" alt="flux2-klein-9b T48"> | <img src="dreamlite-mobile/outputs/T48.png" width="245" alt="dreamlite-mobile T48"> | <img src="dreamlite-base/outputs/T48.png" width="245" alt="dreamlite-base T48"> |
| 25.665s | 21.481s | 13.333s | 71.419s |

**Preference: tie.** 4B/9B show exact GREEN HOUSE over one fern on minimal poster; DreamLite misspells phrase.

### T49
**Exact prompt:** A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE"

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T49.png" width="245" alt="flux2-klein-4b T49"> | <img src="flux2-klein-9b/outputs/T49.png" width="245" alt="flux2-klein-9b T49"> | <img src="dreamlite-mobile/outputs/T49.png" width="245" alt="dreamlite-mobile T49"> | <img src="dreamlite-base/outputs/T49.png" width="245" alt="dreamlite-base T49"> |
| 25.726s | 21.433s | 13.527s | 71.367s |

**Preference: 9B.** Exactly three bars, correctly labeled ONE, TWO, THREE. 4B misspells THREE, DreamLite wrong counts and labels.

### T50
**Exact prompt:** A photorealistic pair of hands arranging colorful origami paper cranes on a wooden craft table

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|
| <img src="flux2-klein-4b/outputs/T50.png" width="245" alt="flux2-klein-4b T50"> | <img src="flux2-klein-9b/outputs/T50.png" width="245" alt="flux2-klein-9b T50"> | <img src="dreamlite-mobile/outputs/T50.png" width="245" alt="dreamlite-mobile T50"> | <img src="dreamlite-base/outputs/T50.png" width="245" alt="dreamlite-base T50"> |
| 25.805s | 21.496s | 13.269s | 71.246s |

**Preference: tie.** 4B/9B/Base each plausibly show one pair of hands arranging origami cranes; Mobile appears to show extra hands. Joint preference.
