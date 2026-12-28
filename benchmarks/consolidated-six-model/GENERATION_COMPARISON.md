# Exact matched six-model generation benchmark (partial model coverage)

All 50 listed T2I prompts were actually generated at 1024×1024, seed 42, by the three completed model slots. No reused or simulated outputs. All original output hashes independently checked. Contact-sheet visual assessment was performed for every case; preference is single-reviewer subjective and not a blinded benchmark. Prioritize literal prompt adherence (counts, layout, exact text) then coherent anatomy/geometry and visual artifacts. Tie for benign style differences. A preference does not imply passing every requirement.

| Model | Actual generation | GPU / inference path | Steps | Mean inference |
|---|---:|---|---:|---:|
| FLUX.2 Klein 4B | 50/50 | Tesla T4 GPU0, FP16 CPU offload | 4, CFG 1 | 25.863s |
| DreamLite Mobile | 50/50 | Tesla T4 GPU0, FP32 CPU offload | 4, official guidance not set | 13.241s |
| DreamLite Base | 50/50 | Tesla T4 GPU0, FP32 CPU offload | 28, CFG 3.5/image CFG 1.5 | 71.301s |
| FLUX.2 Klein 9B | Access denied (gated repository) | — | — | — |
| Pruna P-Flux-2-Klein-4B-DWD | Blocked on T4 (native BF16 and ≥20 GiB required) | — | — | — |
| SeFi-Image 5B RL | Blocked gated repo/native BF16 & ≥20 GiB GPU requirement | — | — | — |

Precision differs, model pipelines and guidance differ, so speed is actual end-to-end model inference on the configured setup, not a normalized architectural performance comparison. Excludes load, reference prep and output save. See model result JSONs for detailed wall times and GPU peak memory. [Base source and metadata](dreamlite-base/README.md) · [Mobile source and metadata](dreamlite-mobile/README.md) · [4B source and metadata](flux2-klein-4b/README.md).

Preference counts: {'tie': 18, '4B': 19, 'Base': 9, 'Mobile': 4}.

## All 50 exact matched prompts

### T01
**Exact prompt:** lion

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T01.png" width="300" alt="flux2-klein-4b T01"> | <img src="dreamlite-mobile/outputs/T01.png" width="300" alt="dreamlite-mobile T01"> | <img src="dreamlite-base/outputs/T01.png" width="300" alt="dreamlite-base T01"> |
| 27.680s | 12.430s | 70.424s |

**Preference: tie.** All three show coherent lions; wider reclining body versus close portraits is a style choice.

### T02
**Exact prompt:** tiger

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T02.png" width="300" alt="flux2-klein-4b T02"> | <img src="dreamlite-mobile/outputs/T02.png" width="300" alt="dreamlite-mobile T02"> | <img src="dreamlite-base/outputs/T02.png" width="300" alt="dreamlite-base T02"> |
| 27.114s | 13.077s | 71.672s |

**Preference: tie.** All three show recognizable tigers with plausible stripes and anatomy; framing is unspecified.

### T03
**Exact prompt:** lion and tiger

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T03.png" width="300" alt="flux2-klein-4b T03"> | <img src="dreamlite-mobile/outputs/T03.png" width="300" alt="dreamlite-mobile T03"> | <img src="dreamlite-base/outputs/T03.png" width="300" alt="dreamlite-base T03"> |
| 26.515s | 13.320s | 71.541s |

**Preference: 4B.** Two animals are clearly separated and shown almost full body; both DreamLite versions crop the animals closely.

### T04
**Exact prompt:** lion fighting tiger

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T04.png" width="300" alt="flux2-klein-4b T04"> | <img src="dreamlite-mobile/outputs/T04.png" width="300" alt="dreamlite-mobile T04"> | <img src="dreamlite-base/outputs/T04.png" width="300" alt="dreamlite-base T04"> |
| 25.827s | 13.260s | 71.391s |

**Preference: 4B.** Lion's paw makes physical contact with tiger, whereas both DreamLite versions mostly depict a roaring confrontation.

### T05
**Exact prompt:** lion at train station

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T05.png" width="300" alt="flux2-klein-4b T05"> | <img src="dreamlite-mobile/outputs/T05.png" width="300" alt="dreamlite-mobile T05"> | <img src="dreamlite-base/outputs/T05.png" width="300" alt="dreamlite-base T05"> |
| 25.752s | 13.317s | 71.132s |

**Preference: 4B.** Lion stands clearly on a passenger platform among people and trains; Base also meets location but has more distant subject, Mobile places lion on rails.

### T06
**Exact prompt:** mountain

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T06.png" width="300" alt="flux2-klein-4b T06"> | <img src="dreamlite-mobile/outputs/T06.png" width="300" alt="dreamlite-mobile T06"> | <img src="dreamlite-base/outputs/T06.png" width="300" alt="dreamlite-base T06"> |
| 25.653s | 13.208s | 71.254s |

**Preference: tie.** All show convincing mountains, varying terrain and illumination without a prescribed mountain geography.

### T07
**Exact prompt:** coffee shop

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T07.png" width="300" alt="flux2-klein-4b T07"> | <img src="dreamlite-mobile/outputs/T07.png" width="300" alt="dreamlite-mobile T07"> | <img src="dreamlite-base/outputs/T07.png" width="300" alt="dreamlite-base T07"> |
| 25.664s | 13.198s | 71.238s |

**Preference: 4B.** Lively cozy shop interior with people and furnishings; Mobile has prominent nonsense sign, Base is a quiet exterior-facing shop.

### T08
**Exact prompt:** city street

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T08.png" width="300" alt="flux2-klein-4b T08"> | <img src="dreamlite-mobile/outputs/T08.png" width="300" alt="dreamlite-mobile T08"> | <img src="dreamlite-base/outputs/T08.png" width="300" alt="dreamlite-base T08"> |
| 25.841s | 13.253s | 71.464s |

**Preference: tie.** All three show coherent city street perspective and traffic; differences are style.

### T09
**Exact prompt:** robot

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T09.png" width="300" alt="flux2-klein-4b T09"> | <img src="dreamlite-mobile/outputs/T09.png" width="300" alt="dreamlite-mobile T09"> | <img src="dreamlite-base/outputs/T09.png" width="300" alt="dreamlite-base T09"> |
| 25.746s | 13.332s | 71.257s |

**Preference: tie.** All three robots are recognizable and mechanically coherent; construction and framing unspecified.

### T10
**Exact prompt:** red sports car

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T10.png" width="300" alt="flux2-klein-4b T10"> | <img src="dreamlite-mobile/outputs/T10.png" width="300" alt="dreamlite-mobile T10"> | <img src="dreamlite-base/outputs/T10.png" width="300" alt="dreamlite-base T10"> |
| 25.809s | 13.325s | 71.093s |

**Preference: 4B.** Complete glossy red sports car and natural scenery; both DreamLite results crop body edges.

### T11
**Exact prompt:** two elephants

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T11.png" width="300" alt="flux2-klein-4b T11"> | <img src="dreamlite-mobile/outputs/T11.png" width="300" alt="dreamlite-mobile T11"> | <img src="dreamlite-base/outputs/T11.png" width="300" alt="dreamlite-base T11"> |
| 25.857s | 13.233s | 70.911s |

**Preference: tie.** All depict exactly two elephants with plausible details; framing is the main distinction.

### T12
**Exact prompt:** dragon

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T12.png" width="300" alt="flux2-klein-4b T12"> | <img src="dreamlite-mobile/outputs/T12.png" width="300" alt="dreamlite-mobile T12"> | <img src="dreamlite-base/outputs/T12.png" width="300" alt="dreamlite-base T12"> |
| 25.678s | 13.180s | 71.350s |

**Preference: tie.** All dragons are recognizable; different western/eastern dragon designs are valid.

### T13
**Exact prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T13.png" width="300" alt="flux2-klein-4b T13"> | <img src="dreamlite-mobile/outputs/T13.png" width="300" alt="dreamlite-mobile T13"> | <img src="dreamlite-base/outputs/T13.png" width="300" alt="dreamlite-base T13"> |
| 25.758s | 13.132s | 71.390s |

**Preference: Base.** Green jacket, well-defined curls and naturally lit face with composition that clearly shows jacket; Mobile also strong.

### T14
**Exact prompt:** A brass compass beside an antique map on a walnut desk

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T14.png" width="300" alt="flux2-klein-4b T14"> | <img src="dreamlite-mobile/outputs/T14.png" width="300" alt="dreamlite-mobile T14"> | <img src="dreamlite-base/outputs/T14.png" width="300" alt="dreamlite-base T14"> |
| 25.746s | 13.190s | 71.175s |

**Preference: Mobile.** Open brass compass with clearly visible face, map and walnut desk. Base compass is less distinct; 4B focuses on drafting calipers.

### T15
**Exact prompt:** An empty modern library with sweeping wooden staircases and natural light

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T15.png" width="300" alt="flux2-klein-4b T15"> | <img src="dreamlite-mobile/outputs/T15.png" width="300" alt="dreamlite-mobile T15"> | <img src="dreamlite-base/outputs/T15.png" width="300" alt="dreamlite-base T15"> |
| 25.658s | 13.288s | 71.136s |

**Preference: 4B.** Expansive empty library with a dramatic pair of sweeping stairs and large windows; Base and Mobile have more conventional stairs.

### T16
**Exact prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T16.png" width="300" alt="flux2-klein-4b T16"> | <img src="dreamlite-mobile/outputs/T16.png" width="300" alt="dreamlite-mobile T16"> | <img src="dreamlite-base/outputs/T16.png" width="300" alt="dreamlite-base T16"> |
| 25.779s | 13.228s | 71.458s |

**Preference: tie.** All depict two astronauts walking across rocky moon beneath a pale planet; composition differences are valid.

### T17
**Exact prompt:** A white porcelain teapot and two cups on a blue linen cloth

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T17.png" width="300" alt="flux2-klein-4b T17"> | <img src="dreamlite-mobile/outputs/T17.png" width="300" alt="dreamlite-mobile T17"> | <img src="dreamlite-base/outputs/T17.png" width="300" alt="dreamlite-base T17"> |
| 25.979s | 13.348s | 71.159s |

**Preference: Base.** Exactly two plain white cups and teapot on blue linen; Mobile adds floral decoration; 4B only one obvious cup.

### T18
**Exact prompt:** A watercolor painting of a rainy old city alley with umbrellas

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T18.png" width="300" alt="flux2-klein-4b T18"> | <img src="dreamlite-mobile/outputs/T18.png" width="300" alt="dreamlite-mobile T18"> | <img src="dreamlite-base/outputs/T18.png" width="300" alt="dreamlite-base T18"> |
| 25.774s | 13.264s | 71.155s |

**Preference: tie.** All depict watercolor-like rainy alleys with umbrellas and wet pavement.

### T19
**Exact prompt:** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T19.png" width="300" alt="flux2-klein-4b T19"> | <img src="dreamlite-mobile/outputs/T19.png" width="300" alt="dreamlite-mobile T19"> | <img src="dreamlite-base/outputs/T19.png" width="300" alt="dreamlite-base T19"> |
| 25.669s | 13.314s | 71.506s |

**Preference: 4B.** Correct title plus near-reading OPEN SATURD NAY; Base misspells title/subtitle and Mobile subtitle is nonsense. None exact.

### T20
**Exact prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T20.png" width="300" alt="flux2-klein-4b T20"> | <img src="dreamlite-mobile/outputs/T20.png" width="300" alt="dreamlite-mobile T20"> | <img src="dreamlite-base/outputs/T20.png" width="300" alt="dreamlite-base T20"> |
| 25.850s | 13.228s | 71.140s |

**Preference: tie.** All depict colorful tropical market with pineapple and orange/mango-like fruit; Fruit identity not fully definitive.

### T21
**Exact prompt:** A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T21.png" width="300" alt="flux2-klein-4b T21"> | <img src="dreamlite-mobile/outputs/T21.png" width="300" alt="dreamlite-mobile T21"> | <img src="dreamlite-base/outputs/T21.png" width="300" alt="dreamlite-base T21"> |
| 25.585s | 13.215s | 71.563s |

**Preference: 4B.** Feathers show detailed clear blue and orange plumage, with moss and water reflection; Base bird much smaller.

### T22
**Exact prompt:** A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T22.png" width="300" alt="flux2-klein-4b T22"> | <img src="dreamlite-mobile/outputs/T22.png" width="300" alt="dreamlite-mobile T22"> | <img src="dreamlite-base/outputs/T22.png" width="300" alt="dreamlite-base T22"> |
| 25.777s | 13.222s | 71.320s |

**Preference: 4B.** Crisp dew-covered web between lavender stems, whereas Mobile and Base emphasize spiders and fainter strands.

### T23
**Exact prompt:** A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T23.png" width="300" alt="flux2-klein-4b T23"> | <img src="dreamlite-mobile/outputs/T23.png" width="300" alt="dreamlite-mobile T23"> | <img src="dreamlite-base/outputs/T23.png" width="300" alt="dreamlite-base T23"> |
| 25.742s | 13.247s | 70.871s |

**Preference: Base.** Full tail and four legs clearly visible against snowy ridge, with crisp mountain atmosphere; Mobile also strong.

### T24
**Exact prompt:** Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T24.png" width="300" alt="flux2-klein-4b T24"> | <img src="dreamlite-mobile/outputs/T24.png" width="300" alt="dreamlite-mobile T24"> | <img src="dreamlite-base/outputs/T24.png" width="300" alt="dreamlite-base T24"> |
| 25.827s | 13.303s | 71.123s |

**Preference: tie.** All three show exactly three yellow rubber ducks in a row on water.

### T25
**Exact prompt:** A red apple on the left of a green pear, both on a plain white table against a blue wall

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T25.png" width="300" alt="flux2-klein-4b T25"> | <img src="dreamlite-mobile/outputs/T25.png" width="300" alt="dreamlite-mobile T25"> | <img src="dreamlite-base/outputs/T25.png" width="300" alt="dreamlite-base T25"> |
| 25.896s | 13.211s | 71.381s |

**Preference: tie.** All three satisfy left red apple, right green pear, white table and blue wall.

### T26
**Exact prompt:** Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T26.png" width="300" alt="flux2-klein-4b T26"> | <img src="dreamlite-mobile/outputs/T26.png" width="300" alt="dreamlite-mobile T26"> | <img src="dreamlite-base/outputs/T26.png" width="300" alt="dreamlite-base T26"> |
| 25.820s | 13.382s | 71.472s |

**Preference: 4B.** Closest to a single five-block stack, but wrong colors/order. Mobile has seven-block pyramid; Base has four split-colored levels. None pass.

### T27
**Exact prompt:** A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T27.png" width="300" alt="flux2-klein-4b T27"> | <img src="dreamlite-mobile/outputs/T27.png" width="300" alt="dreamlite-mobile T27"> | <img src="dreamlite-base/outputs/T27.png" width="300" alt="dreamlite-base T27"> |
| 25.835s | 13.295s | 71.268s |

**Preference: Base.** Clearly child-sized blue bicycle with single yellow front handlebar basket. Mobile basket appears rear-positioned, 4B adds second basket.

### T28
**Exact prompt:** A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T28.png" width="300" alt="flux2-klein-4b T28"> | <img src="dreamlite-mobile/outputs/T28.png" width="300" alt="dreamlite-mobile T28"> | <img src="dreamlite-base/outputs/T28.png" width="300" alt="dreamlite-base T28"> |
| 25.833s | 13.310s | 71.220s |

**Preference: Mobile.** Half-filled clear glass with one orange slice on slate; Base adds second orange piece and water line higher, 4B water line high.

### T29
**Exact prompt:** A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T29.png" width="300" alt="flux2-klein-4b T29"> | <img src="dreamlite-mobile/outputs/T29.png" width="300" alt="dreamlite-mobile T29"> | <img src="dreamlite-base/outputs/T29.png" width="300" alt="dreamlite-base T29"> |
| 25.773s | 13.297s | 71.290s |

**Preference: Base.** Exactly one loaf, one bowl of strawberries and folded linen, coherent compact composition; Mobile adds bread roll, 4B adds second bowl.

### T30
**Exact prompt:** A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T30.png" width="300" alt="flux2-klein-4b T30"> | <img src="dreamlite-mobile/outputs/T30.png" width="300" alt="dreamlite-mobile T30"> | <img src="dreamlite-base/outputs/T30.png" width="300" alt="dreamlite-base T30"> |
| 25.994s | 13.260s | 71.326s |

**Preference: tie.** All show recognizable red bridge, cherry blossoms and pond; 4B/Mobile show fish more clearly.

### T31
**Exact prompt:** A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T31.png" width="300" alt="flux2-klein-4b T31"> | <img src="dreamlite-mobile/outputs/T31.png" width="300" alt="dreamlite-mobile T31"> | <img src="dreamlite-base/outputs/T31.png" width="300" alt="dreamlite-base T31"> |
| 25.837s | 13.266s | 71.346s |

**Preference: tie.** All three glass greenhouses amid dramatic desert dunes are plausible and meet prompt.

### T32
**Exact prompt:** An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T32.png" width="300" alt="flux2-klein-4b T32"> | <img src="dreamlite-mobile/outputs/T32.png" width="300" alt="dreamlite-mobile T32"> | <img src="dreamlite-base/outputs/T32.png" width="300" alt="dreamlite-base T32"> |
| 25.816s | 13.311s | 71.395s |

**Preference: 4B.** Most detailed isometric platform, roof, clock tower and multiple benches; Base has clean pixel art but bare single bench, Mobile less structured.

### T33
**Exact prompt:** A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T33.png" width="300" alt="flux2-klein-4b T33"> | <img src="dreamlite-mobile/outputs/T33.png" width="300" alt="dreamlite-mobile T33"> | <img src="dreamlite-base/outputs/T33.png" width="300" alt="dreamlite-base T33"> |
| 25.842s | 13.222s | 71.423s |

**Preference: 4B.** Distinctive entire clay-sculpted miniature kitchen with visible steam and shelves; Base less stylized and steam unclear, Mobile crops tightly.

### T34
**Exact prompt:** A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T34.png" width="300" alt="flux2-klein-4b T34"> | <img src="dreamlite-mobile/outputs/T34.png" width="300" alt="dreamlite-mobile T34"> | <img src="dreamlite-base/outputs/T34.png" width="300" alt="dreamlite-base T34"> |
| 25.955s | 13.196s | 71.261s |

**Preference: tie.** All monochrome pencil-like lamp and bench; detail and arrangement differences are stylistic.

### T35
**Exact prompt:** An oil painting of a lighthouse during a turbulent ocean storm, waves breaking against rocks

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T35.png" width="300" alt="flux2-klein-4b T35"> | <img src="dreamlite-mobile/outputs/T35.png" width="300" alt="dreamlite-mobile T35"> | <img src="dreamlite-base/outputs/T35.png" width="300" alt="dreamlite-base T35"> |
| 25.818s | 13.237s | 71.239s |

**Preference: Base.** Dramatic waves actually break against rocky lighthouse base and sky with painted texture; Mobile also turbulent, 4B more subdued.

### T36
**Exact prompt:** A flat vector illustration of a friendly green robot holding a red balloon, plain cream background

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T36.png" width="300" alt="flux2-klein-4b T36"> | <img src="dreamlite-mobile/outputs/T36.png" width="300" alt="dreamlite-mobile T36"> | <img src="dreamlite-base/outputs/T36.png" width="300" alt="dreamlite-base T36"> |
| 25.796s | 13.266s | 71.447s |

**Preference: Mobile.** Robot visibly grips balloon string; Base string appears to terminate near raised hand, 4B string appears attached to head.

### T37
**Exact prompt:** A close-up product photograph of a mechanical wristwatch on dark leather, readable simple clock face

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T37.png" width="300" alt="flux2-klein-4b T37"> | <img src="dreamlite-mobile/outputs/T37.png" width="300" alt="dreamlite-mobile T37"> | <img src="dreamlite-base/outputs/T37.png" width="300" alt="dreamlite-base T37"> |
| 25.785s | 13.211s | 71.603s |

**Preference: Base.** Crisp simple readable watch dial and clear polished mechanical case on dark leather; Mobile also readable but upright crown detail less natural.

### T38
**Exact prompt:** A stylish sneaker in navy blue and white on a neutral gray studio backdrop

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T38.png" width="300" alt="flux2-klein-4b T38"> | <img src="dreamlite-mobile/outputs/T38.png" width="300" alt="dreamlite-mobile T38"> | <img src="dreamlite-base/outputs/T38.png" width="300" alt="dreamlite-base T38"> |
| 25.725s | 13.189s | 71.272s |

**Preference: tie.** Mobile and Base each show a single clean navy/white sneaker on gray, while 4B adds a second shoe. Joint preference.

### T39
**Exact prompt:** A professional food photograph of a steaming bowl of vegetable ramen with chopsticks and an egg

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T39.png" width="300" alt="flux2-klein-4b T39"> | <img src="dreamlite-mobile/outputs/T39.png" width="300" alt="dreamlite-mobile T39"> | <img src="dreamlite-base/outputs/T39.png" width="300" alt="dreamlite-base T39"> |
| 25.765s | 13.192s | 71.280s |

**Preference: 4B.** Clearly visible rising steam, egg, chopsticks and vegetables. Base and Mobile do not show obvious steam.

### T40
**Exact prompt:** A cozy reading nook with a red armchair, a floor lamp and three stacked books under rainy window light

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T40.png" width="300" alt="flux2-klein-4b T40"> | <img src="dreamlite-mobile/outputs/T40.png" width="300" alt="dreamlite-mobile T40"> | <img src="dreamlite-base/outputs/T40.png" width="300" alt="dreamlite-base T40"> |
| 25.735s | 13.342s | 71.391s |

**Preference: Base.** Red chair, floor lamp, rainy window and a clearly separate modest stack around three books; Mobile stacks far more books, 4B bookshelf context thinner.

### T41
**Exact prompt:** A cinematic desert scene of a camel caravan silhouetted under a sunset, distant dunes

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T41.png" width="300" alt="flux2-klein-4b T41"> | <img src="dreamlite-mobile/outputs/T41.png" width="300" alt="dreamlite-mobile T41"> | <img src="dreamlite-base/outputs/T41.png" width="300" alt="dreamlite-base T41"> |
| 25.890s | 13.182s | 71.292s |

**Preference: tie.** All show silhouettes of camel caravan, sunset and dunes, differing camera placement.

### T42
**Exact prompt:** An underwater coral reef with a sea turtle, colorful fish and shafts of sunlight

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T42.png" width="300" alt="flux2-klein-4b T42"> | <img src="dreamlite-mobile/outputs/T42.png" width="300" alt="dreamlite-mobile T42"> | <img src="dreamlite-base/outputs/T42.png" width="300" alt="dreamlite-base T42"> |
| 25.777s | 13.236s | 71.540s |

**Preference: Mobile.** Strong turtle anatomy and clearly visible fish/coral with pronounced rays; Base also coherent but turtle smaller within frame.

### T43
**Exact prompt:** A night photograph of a busy city crossing with wet pavement and neon reflections

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T43.png" width="300" alt="flux2-klein-4b T43"> | <img src="dreamlite-mobile/outputs/T43.png" width="300" alt="dreamlite-mobile T43"> | <img src="dreamlite-base/outputs/T43.png" width="300" alt="dreamlite-base T43"> |
| 25.759s | 13.199s | 71.346s |

**Preference: 4B.** People visibly cross busy neon wet intersection, whereas Base and Mobile emphasize the underpass and reflected lights.

### T44
**Exact prompt:** A vibrant comic-book illustration of two friendly robots playing chess on a wooden table

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T44.png" width="300" alt="flux2-klein-4b T44"> | <img src="dreamlite-mobile/outputs/T44.png" width="300" alt="dreamlite-mobile T44"> | <img src="dreamlite-base/outputs/T44.png" width="300" alt="dreamlite-base T44"> |
| 25.744s | 13.214s | 71.325s |

**Preference: Base.** Two expressive robots playing chess in vivid comic style; Base avoids large gibberish lettering in 4B and has cleaner arrangement than Mobile.

### T45
**Exact prompt:** An editorial poster with the exact large title "SUMMER STUDIO" and smaller line "DRAW EVERY DAY"

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T45.png" width="300" alt="flux2-klein-4b T45"> | <img src="dreamlite-mobile/outputs/T45.png" width="300" alt="dreamlite-mobile T45"> | <img src="dreamlite-base/outputs/T45.png" width="300" alt="dreamlite-base T45"> |
| 25.844s | 13.253s | 71.310s |

**Preference: 4B.** Correct SUMMER STUDIO and DRAW EVERY DAY although small subtitle duplicated. Both DreamLite versions badly misspell, none exact overall.

### T46
**Exact prompt:** A simple coffee shop window sign reading exactly "OPEN TODAY", black letters on a white sign

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T46.png" width="300" alt="flux2-klein-4b T46"> | <img src="dreamlite-mobile/outputs/T46.png" width="300" alt="dreamlite-mobile T46"> | <img src="dreamlite-base/outputs/T46.png" width="300" alt="dreamlite-base T46"> |
| 25.590s | 13.227s | 71.397s |

**Preference: 4B.** Only 4B reads exactly OPEN TODAY; Base repeats TODAY and Mobile drops final Y.

### T47
**Exact prompt:** A chalkboard menu with the exact three words "TEA", "COFFEE", and "JUICE", neatly arranged in one column

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T47.png" width="300" alt="flux2-klein-4b T47"> | <img src="dreamlite-mobile/outputs/T47.png" width="300" alt="dreamlite-mobile T47"> | <img src="dreamlite-base/outputs/T47.png" width="300" alt="dreamlite-base T47"> |
| 25.838s | 13.301s | 71.447s |

**Preference: 4B.** Exact three words in a single vertical column. Both DreamLite models add nonsense and misspellings.

### T48
**Exact prompt:** A minimal botanical poster with the exact title "GREEN HOUSE" above a single illustrated fern

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T48.png" width="300" alt="flux2-klein-4b T48"> | <img src="dreamlite-mobile/outputs/T48.png" width="300" alt="dreamlite-mobile T48"> | <img src="dreamlite-base/outputs/T48.png" width="300" alt="dreamlite-base T48"> |
| 25.665s | 13.333s | 71.419s |

**Preference: 4B.** Only 4B shows exact GREEN HOUSE title above one fern; both DreamLite outputs misspell.

### T49
**Exact prompt:** A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE"

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T49.png" width="300" alt="flux2-klein-4b T49"> | <img src="dreamlite-mobile/outputs/T49.png" width="300" alt="dreamlite-mobile T49"> | <img src="dreamlite-base/outputs/T49.png" width="300" alt="dreamlite-base T49"> |
| 25.726s | 13.527s | 71.367s |

**Preference: 4B.** Three bars, ONE/TWO/THRE, closer, but final label misspelled. DreamLite Mobile has four and Base five incoherently labeled bars. None exact.

### T50
**Exact prompt:** A photorealistic pair of hands arranging colorful origami paper cranes on a wooden craft table

| FLUX.2 Klein 4B | DreamLite Mobile | DreamLite Base |
|---|---|---|
| <img src="flux2-klein-4b/outputs/T50.png" width="300" alt="flux2-klein-4b T50"> | <img src="dreamlite-mobile/outputs/T50.png" width="300" alt="dreamlite-mobile T50"> | <img src="dreamlite-base/outputs/T50.png" width="300" alt="dreamlite-base T50"> |
| 25.805s | 13.269s | 71.246s |

**Preference: tie.** 4B and Base each show one clear pair of hands working with paper cranes; Mobile adds hands. Joint preference.
