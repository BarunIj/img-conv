# Exact matched six-model generation benchmark (partial model coverage)

All 50 listed T2I prompts were actually generated at 1024×1024, seed 42, by the two completed model slots. No reused or simulated outputs. All original output hashes independently checked. Contact-sheet visual assessment was performed for every case; preference is single-reviewer subjective and not a blinded benchmark. Prioritize literal prompt adherence (counts, layout, exact text) then coherent anatomy/geometry and visual artifacts. Tie for benign style differences. A preference does not imply passing every requirement.

| Model | Actual generation | GPU / inference path | Steps | Mean inference |
|---|---:|---|---:|---:|
| FLUX.2 Klein 4B | 50/50 | Tesla T4 GPU0, FP16 CPU offload | 4, CFG 1 | 25.863s |
| DreamLite Mobile | 50/50 | Tesla T4 GPU0, FP32 CPU offload | 4, official guidance not set | 13.241s |
| DreamLite Base | Pending completion | No final complete archived results in this report | — | — |
| FLUX.2 Klein 9B | Pending gated access / run | — | — | — |
| Pruna P-Flux-2-Klein-4B-DWD | Pending compatible GPU (requires native BF16 and ≥20 GiB) | — | — | — |
| SeFi-Image 5B RL | Pending gated access and compatible native BF16 ≥20 GiB GPU | — | — | — |

Precision differs, model pipelines and guidance differ, so speed is actual end-to-end model inference on the configured setup, not a normalized architectural performance comparison. Excludes load, reference prep and output save. See model result JSONs for detailed wall times and GPU peak memory. [Mobile source and metadata](dreamlite-mobile/README.md) · [4B source and metadata](flux2-klein-4b/README.md).

Preference counts: {'tie': 16, '4B': 21, 'Mobile': 13}.

## All 50 exact matched prompts

### T01
**Exact prompt:** lion

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T01.png" width="300" alt="flux2-klein-4b T01"> | <img src="dreamlite-mobile/outputs/T01.png" width="300" alt="dreamlite-mobile T01"> |
| 27.680s | 12.430s |

**Preference: tie.** Both show recognizable sharp lions; wider reclining body versus close portrait is a stylistic choice.

### T02
**Exact prompt:** tiger

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T02.png" width="300" alt="flux2-klein-4b T02"> | <img src="dreamlite-mobile/outputs/T02.png" width="300" alt="dreamlite-mobile T02"> |
| 27.114s | 13.077s |

**Preference: tie.** Both present coherent tigers; the full walking body and close head are both valid.

### T03
**Exact prompt:** lion and tiger

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T03.png" width="300" alt="flux2-klein-4b T03"> | <img src="dreamlite-mobile/outputs/T03.png" width="300" alt="dreamlite-mobile T03"> |
| 26.515s | 13.320s |

**Preference: 4B.** Both animals visible in full and clearly separated; Mobile crops both animals closely together.

### T04
**Exact prompt:** lion fighting tiger

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T04.png" width="300" alt="flux2-klein-4b T04"> | <img src="dreamlite-mobile/outputs/T04.png" width="300" alt="dreamlite-mobile T04"> |
| 25.827s | 13.260s |

**Preference: 4B.** The lion's paw makes direct contact with the tiger; Mobile depicts a face-off rather than physical struggle.

### T05
**Exact prompt:** lion at train station

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T05.png" width="300" alt="flux2-klein-4b T05"> | <img src="dreamlite-mobile/outputs/T05.png" width="300" alt="dreamlite-mobile T05"> |
| 25.752s | 13.317s |

**Preference: 4B.** Lion clearly stands on a passenger platform among trains and people; Mobile places it on rails.

### T06
**Exact prompt:** mountain

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T06.png" width="300" alt="flux2-klein-4b T06"> | <img src="dreamlite-mobile/outputs/T06.png" width="300" alt="dreamlite-mobile T06"> |
| 25.653s | 13.208s |

**Preference: tie.** Both show coherent realistic mountains; wide alpine range versus single peak is not specified.

### T07
**Exact prompt:** coffee shop

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T07.png" width="300" alt="flux2-klein-4b T07"> | <img src="dreamlite-mobile/outputs/T07.png" width="300" alt="dreamlite-mobile T07"> |
| 25.664s | 13.198s |

**Preference: 4B.** Cozy shop with people and furnishings; Mobile's large central pseudo-lettered sign distracts.

### T08
**Exact prompt:** city street

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T08.png" width="300" alt="flux2-klein-4b T08"> | <img src="dreamlite-mobile/outputs/T08.png" width="300" alt="dreamlite-mobile T08"> |
| 25.841s | 13.253s |

**Preference: tie.** Both make believable city streets; differing light and perspective are equally appropriate.

### T09
**Exact prompt:** robot

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T09.png" width="300" alt="flux2-klein-4b T09"> | <img src="dreamlite-mobile/outputs/T09.png" width="300" alt="dreamlite-mobile T09"> |
| 25.746s | 13.332s |

**Preference: tie.** Both robots have coherent mechanical construction; the prompt did not prescribe portrait or full body.

### T10
**Exact prompt:** red sports car

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T10.png" width="300" alt="flux2-klein-4b T10"> | <img src="dreamlite-mobile/outputs/T10.png" width="300" alt="dreamlite-mobile T10"> |
| 25.809s | 13.325s |

**Preference: 4B.** The complete red sports car fits within the frame with coherent wheels; Mobile clips its rear edge.

### T11
**Exact prompt:** two elephants

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T11.png" width="300" alt="flux2-klein-4b T11"> | <img src="dreamlite-mobile/outputs/T11.png" width="300" alt="dreamlite-mobile T11"> |
| 25.857s | 13.233s |

**Preference: tie.** Both show exactly two elephants with natural features; slightly different framing.

### T12
**Exact prompt:** dragon

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T12.png" width="300" alt="flux2-klein-4b T12"> | <img src="dreamlite-mobile/outputs/T12.png" width="300" alt="dreamlite-mobile T12"> |
| 25.678s | 13.180s |

**Preference: tie.** Both are coherent dragons; dark winged full body versus green portrait is a style preference.

### T13
**Exact prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T13.png" width="300" alt="flux2-klein-4b T13"> | <img src="dreamlite-mobile/outputs/T13.png" width="300" alt="dreamlite-mobile T13"> |
| 25.758s | 13.132s |

**Preference: Mobile.** Curly hair and noticeably green jacket with natural soft window backlight; 4B jacket is more washed olive.

### T14
**Exact prompt:** A brass compass beside an antique map on a walnut desk

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T14.png" width="300" alt="flux2-klein-4b T14"> | <img src="dreamlite-mobile/outputs/T14.png" width="300" alt="dreamlite-mobile T14"> |
| 25.746s | 13.190s |

**Preference: Mobile.** A clearly identifiable opened brass navigation compass on a wooden desk with antique map; 4B emphasizes drafting calipers.

### T15
**Exact prompt:** An empty modern library with sweeping wooden staircases and natural light

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T15.png" width="300" alt="flux2-klein-4b T15"> | <img src="dreamlite-mobile/outputs/T15.png" width="300" alt="dreamlite-mobile T15"> |
| 25.658s | 13.288s |

**Preference: 4B.** Expansive empty modern library with two sweeping stairs and abundant daylight; Mobile is a narrower ordinary staircase.

### T16
**Exact prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T16.png" width="300" alt="flux2-klein-4b T16"> | <img src="dreamlite-mobile/outputs/T16.png" width="300" alt="dreamlite-mobile T16"> |
| 25.779s | 13.228s |

**Preference: tie.** Both depict exactly two suited astronauts on rocky lunar ground beneath a prominent pale celestial body.

### T17
**Exact prompt:** A white porcelain teapot and two cups on a blue linen cloth

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T17.png" width="300" alt="flux2-klein-4b T17"> | <img src="dreamlite-mobile/outputs/T17.png" width="300" alt="dreamlite-mobile T17"> |
| 25.979s | 13.348s |

**Preference: Mobile.** Exactly two visible cups and white teapot on blue linen; 4B presents only one clearly visible cup.

### T18
**Exact prompt:** A watercolor painting of a rainy old city alley with umbrellas

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T18.png" width="300" alt="flux2-klein-4b T18"> | <img src="dreamlite-mobile/outputs/T18.png" width="300" alt="dreamlite-mobile T18"> |
| 25.774s | 13.264s |

**Preference: tie.** Both give painterly wet alleys and multiple umbrellas; 4B brighter reflections, Mobile darker rain.

### T19
**Exact prompt:** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T19.png" width="300" alt="flux2-klein-4b T19"> | <img src="dreamlite-mobile/outputs/T19.png" width="300" alt="dreamlite-mobile T19"> |
| 25.669s | 13.314s |

**Preference: 4B.** Readable NIGHT GARDEN and near-matching OPEN SATURD NAY subtitle; Mobile subtitle is gibberish. Neither exact.

### T20
**Exact prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T20.png" width="300" alt="flux2-klein-4b T20"> | <img src="dreamlite-mobile/outputs/T20.png" width="300" alt="dreamlite-mobile T20"> |
| 25.850s | 13.228s |

**Preference: tie.** Both show colorful market baskets with oranges, pineapples and mango-like fruit.

### T21
**Exact prompt:** A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T21.png" width="300" alt="flux2-klein-4b T21"> | <img src="dreamlite-mobile/outputs/T21.png" width="300" alt="dreamlite-mobile T21"> |
| 25.585s | 13.215s |

**Preference: 4B.** Crisp vivid blue/orange kingfisher finer feather detail on moss-covered branch with water reflection.

### T22
**Exact prompt:** A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T22.png" width="300" alt="flux2-klein-4b T22"> | <img src="dreamlite-mobile/outputs/T22.png" width="300" alt="dreamlite-mobile T22"> |
| 25.777s | 13.222s |

**Preference: 4B.** Dew droplets stand out along a clearly woven web between lavender stems. Mobile's web is faint.

### T23
**Exact prompt:** A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T23.png" width="300" alt="flux2-klein-4b T23"> | <img src="dreamlite-mobile/outputs/T23.png" width="300" alt="dreamlite-mobile T23"> |
| 25.742s | 13.247s |

**Preference: Mobile.** Full side profile actively crossing rocky ridge with visible snowfall; 4B's tail is partially obscured.

### T24
**Exact prompt:** Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T24.png" width="300" alt="flux2-klein-4b T24"> | <img src="dreamlite-mobile/outputs/T24.png" width="300" alt="dreamlite-mobile T24"> |
| 25.827s | 13.303s |

**Preference: tie.** Exactly three distinct yellow ducks in a row on clear water in both.

### T25
**Exact prompt:** A red apple on the left of a green pear, both on a plain white table against a blue wall

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T25.png" width="300" alt="flux2-klein-4b T25"> | <img src="dreamlite-mobile/outputs/T25.png" width="300" alt="dreamlite-mobile T25"> |
| 25.896s | 13.211s |

**Preference: tie.** Both correctly put red apple to left of green pear on white table against blue wall.

### T26
**Exact prompt:** Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T26.png" width="300" alt="flux2-klein-4b T26"> | <img src="dreamlite-mobile/outputs/T26.png" width="300" alt="dreamlite-mobile T26"> |
| 25.820s | 13.382s |

**Preference: 4B.** A single vertical stack of five blocks is closer, but the color order is wrong; Mobile forms a wider seven-block pyramid. Neither passes.

### T27
**Exact prompt:** A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T27.png" width="300" alt="flux2-klein-4b T27"> | <img src="dreamlite-mobile/outputs/T27.png" width="300" alt="dreamlite-mobile T27"> |
| 25.835s | 13.295s |

**Preference: Mobile.** One yellow flower basket and coherent child-sized blue bike; 4B includes two baskets.

### T28
**Exact prompt:** A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T28.png" width="300" alt="flux2-klein-4b T28"> | <img src="dreamlite-mobile/outputs/T28.png" width="300" alt="dreamlite-mobile T28"> |
| 25.833s | 13.310s |

**Preference: Mobile.** Half-filled glass and orange slice on dark slate are visibly distinct; 4B's liquid line is substantially above halfway.

### T29
**Exact prompt:** A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T29.png" width="300" alt="flux2-klein-4b T29"> | <img src="dreamlite-mobile/outputs/T29.png" width="300" alt="dreamlite-mobile T29"> |
| 25.773s | 13.297s |

**Preference: Mobile.** One bowl of strawberries and folded linen clearly laid out with bread; 4B has two bowls.

### T30
**Exact prompt:** A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T30.png" width="300" alt="flux2-klein-4b T30"> | <img src="dreamlite-mobile/outputs/T30.png" width="300" alt="dreamlite-mobile T30"> |
| 25.994s | 13.260s |

**Preference: tie.** Both depict red bridge, koi and flowering cherry trees in a watercolor-like Japanese garden.

### T31
**Exact prompt:** A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T31.png" width="300" alt="flux2-klein-4b T31"> | <img src="dreamlite-mobile/outputs/T31.png" width="300" alt="dreamlite-mobile T31"> |
| 25.837s | 13.266s |

**Preference: tie.** Both plausible glass greenhouses among desert dunes with coherent architectural geometry.

### T32
**Exact prompt:** An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T32.png" width="300" alt="flux2-klein-4b T32"> | <img src="dreamlite-mobile/outputs/T32.png" width="300" alt="dreamlite-mobile T32"> |
| 25.816s | 13.311s |

**Preference: 4B.** Complete station platform roof, benches, locomotive, clock tower and readable isometric geometry; Mobile's platform is sparse.

### T33
**Exact prompt:** A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T33.png" width="300" alt="flux2-klein-4b T33"> | <img src="dreamlite-mobile/outputs/T33.png" width="300" alt="dreamlite-mobile T33"> |
| 25.842s | 13.222s |

**Preference: 4B.** Whole miniature kitchen has distinctive sculpted clay appearance, steam, shelves and cups; Mobile crop is more photorealistic.

### T34
**Exact prompt:** A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T34.png" width="300" alt="flux2-klein-4b T34"> | <img src="dreamlite-mobile/outputs/T34.png" width="300" alt="dreamlite-mobile T34"> |
| 25.955s | 13.196s |

**Preference: tie.** Both clear monochrome pencil-style drawings with Victorian lamp and bench; differing placements are valid.

### T35
**Exact prompt:** An oil painting of a lighthouse during a turbulent ocean storm, waves breaking against rocks

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T35.png" width="300" alt="flux2-klein-4b T35"> | <img src="dreamlite-mobile/outputs/T35.png" width="300" alt="dreamlite-mobile T35"> |
| 25.818s | 13.237s |

**Preference: Mobile.** Dramatic breaking waves visibly strike the rocks and lighthouse, more turbulent than 4B.

### T36
**Exact prompt:** A flat vector illustration of a friendly green robot holding a red balloon, plain cream background

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T36.png" width="300" alt="flux2-klein-4b T36"> | <img src="dreamlite-mobile/outputs/T36.png" width="300" alt="dreamlite-mobile T36"> |
| 25.796s | 13.266s |

**Preference: Mobile.** Robot visibly holds balloon string; 4B's string appears attached behind its head rather than hand.

### T37
**Exact prompt:** A close-up product photograph of a mechanical wristwatch on dark leather, readable simple clock face

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T37.png" width="300" alt="flux2-klein-4b T37"> | <img src="dreamlite-mobile/outputs/T37.png" width="300" alt="dreamlite-mobile T37"> |
| 25.785s | 13.211s |

**Preference: Mobile.** Crisp simple readable numerals and indices, dark leather strap; 4B dial is low contrast.

### T38
**Exact prompt:** A stylish sneaker in navy blue and white on a neutral gray studio backdrop

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T38.png" width="300" alt="flux2-klein-4b T38"> | <img src="dreamlite-mobile/outputs/T38.png" width="300" alt="dreamlite-mobile T38"> |
| 25.725s | 13.189s |

**Preference: Mobile.** One clean navy/white sneaker in profile; 4B shows a second shoe behind the main product.

### T39
**Exact prompt:** A professional food photograph of a steaming bowl of vegetable ramen with chopsticks and an egg

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T39.png" width="300" alt="flux2-klein-4b T39"> | <img src="dreamlite-mobile/outputs/T39.png" width="300" alt="dreamlite-mobile T39"> |
| 25.765s | 13.192s |

**Preference: 4B.** Visible steam and clearly defined chopsticks, egg, noodles, and vegetables; Mobile lacks conspicuous steam.

### T40
**Exact prompt:** A cozy reading nook with a red armchair, a floor lamp and three stacked books under rainy window light

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T40.png" width="300" alt="flux2-klein-4b T40"> | <img src="dreamlite-mobile/outputs/T40.png" width="300" alt="dreamlite-mobile T40"> |
| 25.735s | 13.342s |

**Preference: 4B.** Three books stacked on sill, red armchair, floor lamp and wet window; Mobile includes a large stack of many books.

### T41
**Exact prompt:** A cinematic desert scene of a camel caravan silhouetted under a sunset, distant dunes

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T41.png" width="300" alt="flux2-klein-4b T41"> | <img src="dreamlite-mobile/outputs/T41.png" width="300" alt="dreamlite-mobile T41"> |
| 25.890s | 13.182s |

**Preference: tie.** Both cinematic silhouetted camel caravans across dunes at sunset.

### T42
**Exact prompt:** An underwater coral reef with a sea turtle, colorful fish and shafts of sunlight

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T42.png" width="300" alt="flux2-klein-4b T42"> | <img src="dreamlite-mobile/outputs/T42.png" width="300" alt="dreamlite-mobile T42"> |
| 25.777s | 13.236s |

**Preference: Mobile.** Clear turtle anatomy against colorful well-defined fish and coral, with shafts of light.

### T43
**Exact prompt:** A night photograph of a busy city crossing with wet pavement and neon reflections

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T43.png" width="300" alt="flux2-klein-4b T43"> | <img src="dreamlite-mobile/outputs/T43.png" width="300" alt="dreamlite-mobile T43"> |
| 25.759s | 13.199s |

**Preference: 4B.** Bright neon reflected on wet pavement and people actively crossing; Mobile intersection is less explicit.

### T44
**Exact prompt:** A vibrant comic-book illustration of two friendly robots playing chess on a wooden table

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T44.png" width="300" alt="flux2-klein-4b T44"> | <img src="dreamlite-mobile/outputs/T44.png" width="300" alt="dreamlite-mobile T44"> |
| 25.744s | 13.214s |

**Preference: Mobile.** Colorful comic style, two robots playing chess; 4B inserts distracting large nonsense lettering.

### T45
**Exact prompt:** An editorial poster with the exact large title "SUMMER STUDIO" and smaller line "DRAW EVERY DAY"

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T45.png" width="300" alt="flux2-klein-4b T45"> | <img src="dreamlite-mobile/outputs/T45.png" width="300" alt="dreamlite-mobile T45"> |
| 25.844s | 13.253s |

**Preference: 4B.** Correct SUMMER STUDIO and DRAW EVERY DAY, but duplicated subtitle; Mobile misspells both lines.

### T46
**Exact prompt:** A simple coffee shop window sign reading exactly "OPEN TODAY", black letters on a white sign

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T46.png" width="300" alt="flux2-klein-4b T46"> | <img src="dreamlite-mobile/outputs/T46.png" width="300" alt="dreamlite-mobile T46"> |
| 25.590s | 13.227s |

**Preference: 4B.** Sign reads exactly OPEN TODAY; Mobile omits final Y.

### T47
**Exact prompt:** A chalkboard menu with the exact three words "TEA", "COFFEE", and "JUICE", neatly arranged in one column

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T47.png" width="300" alt="flux2-klein-4b T47"> | <img src="dreamlite-mobile/outputs/T47.png" width="300" alt="dreamlite-mobile T47"> |
| 25.838s | 13.301s |

**Preference: 4B.** Correct three words in one column; Mobile invents multiple misspelled lines.

### T48
**Exact prompt:** A minimal botanical poster with the exact title "GREEN HOUSE" above a single illustrated fern

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T48.png" width="300" alt="flux2-klein-4b T48"> | <img src="dreamlite-mobile/outputs/T48.png" width="300" alt="dreamlite-mobile T48"> |
| 25.665s | 13.333s |

**Preference: 4B.** Correct GREEN HOUSE and one fern; Mobile's title reads GREEN HOSH CHOSE.

### T49
**Exact prompt:** A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE"

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T49.png" width="300" alt="flux2-klein-4b T49"> | <img src="dreamlite-mobile/outputs/T49.png" width="300" alt="dreamlite-mobile T49"> |
| 25.726s | 13.527s |

**Preference: 4B.** Three bars with ONE/TWO/THRE is closer; Mobile adds fourth bar and misspells labels. Neither exact.

### T50
**Exact prompt:** A photorealistic pair of hands arranging colorful origami paper cranes on a wooden craft table

| FLUX.2 Klein 4B | DreamLite Mobile |
|---|---|
| <img src="flux2-klein-4b/outputs/T50.png" width="300" alt="flux2-klein-4b T50"> | <img src="dreamlite-mobile/outputs/T50.png" width="300" alt="dreamlite-mobile T50"> |
| 25.805s | 13.269s |

**Preference: 4B.** One coherent pair of hands works among paper cranes; Mobile shows additional hands.
