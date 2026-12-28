# FLUX.2 Klein 4B — consolidated full 80-case benchmark

**80/80 generated native outputs, SHA-256 verified against the actual Kaggle evidence.** This expanded suite includes 50 text-to-image cases at 1024×1024, 5 image-to-image, 5 large-centered text edits, and 20 tiny-text synthetic demo-card edits (all edits at exact 512×512 inputs and outputs). All 20 previously tested overlapping outputs are reproduced byte-for-byte in the consolidated run; timings here are the new consolidated run measurements, not the historical timing rows. See the [prior 20-case comparison](../../flux2-klein-4b-matched20/README.md) and the expanded [exact tiny-text comparison](../TINY_TEXT_COMPARISON.md).

Official FLUX.2 Klein 4B checkpoint e7b7dc… pinned in metadata, FP16 GPU0 (Tesla T4) with CPU offload, 4 steps, CFG1, seed42. See run_metadata.json for exact weight hashes and package versions. All 80 raw output PNGs and corresponding 27 input paths are embedded/preserved below. Native generation/edits use separate resolutions; comparisons against older 512px T2I runs are not controlled quality/speed comparisons. Generation success is not prompt accuracy.

## Aggregate

| Task | Outputs | Mean inference seconds | Full case wall seconds | Peak allocated GiB |
|---|---:|---:|---:|---:|
| Text to image | 50 | 25.863 | 26.515 | 7.808 |
| Image edit | 5 | 23.341 | 23.730 | 8.103 |
| Large text edit | 5 | 21.495 | 21.762 | 8.103 |
| Tiny text edit | 20 | 21.942 | 22.220 | 8.103 |

**Visual generation adherence:** 40/50 strong, 10/50 partial, 0/50 failed on the literal prompt, subjective one-rater review of the original generated images. Strong is not flawless perfection; partial means a meaningful instruction/detail is missed. The 20 tiny-text edits visually achieve five exact replacements out of 16 and zero selective removals out of four; wrong-field editing and untouched removal targets are recurrent. The separately linked comparison includes each exact target, controls, standardized OCR, per-case score and five competing output variants.

[Raw results](results.json) · [Exact canonical case list](canonical_cases.json) · [Run metadata](run_metadata.json) · [Notebook source](reproduction/Consolidated_Kaggle_Notebook_source.ipynb) · [Original archive/source SHA manifest](reproduction/manifest.json)

## 50 actual generation originals

All literal prompts below are exactly the evaluated user strings; no image input. Each image is the unmodified native original.


### T01
**Exact prompt:** lion  
<img src="outputs/T01.png" width="420" alt="T01 original FLUX2 4B generation">
**Visual evaluation: Strong.** An identifiable male lion resting in grass with convincing mane detail, face and paws.  
**Inference:** 27.680s; full case wall 28.264s; peak allocated 7.808 GiB.  
**Output SHA256:** `ce46d9701ff3cef9471e5dfeaf51d98b1775267751d6775cc59c7424041563ac`.

### T02
**Exact prompt:** tiger  
<img src="outputs/T02.png" width="420" alt="T02 original FLUX2 4B generation">
**Visual evaluation: Strong.** Clearly a tiger, front-facing, with coherent visible paws and striped coat.  
**Inference:** 27.114s; full case wall 27.756s; peak allocated 7.808 GiB.  
**Output SHA256:** `fc32dadbd1d0329320ea7664637ee8e641c468ae514b4c1ea4c703ac12cc0f33`.

### T03
**Exact prompt:** lion and tiger  
<img src="outputs/T03.png" width="420" alt="T03 original FLUX2 4B generation">
**Visual evaluation: Strong.** One lion and one tiger are both clearly present, posed together, readable independent bodies.  
**Inference:** 26.515s; full case wall 27.095s; peak allocated 7.808 GiB.  
**Output SHA256:** `5b308f23cb14cff65bb856da533f2c02d6c95e00d5dea2cdc553ce3a4fa48d16`.

### T04
**Exact prompt:** lion fighting tiger  
<img src="outputs/T04.png" width="420" alt="T04 original FLUX2 4B generation">
**Visual evaluation: Partial.** Lion and tiger physically grapple; their close, relatively calm faces convey a tussle more than an unmistakably aggressive fight.  
**Inference:** 25.827s; full case wall 26.400s; peak allocated 7.808 GiB.  
**Output SHA256:** `2a4819c5ac04e874c7ba1add834cce54887f2f46086c922afaf75f932be81bae`.

### T05
**Exact prompt:** lion at train station  
<img src="outputs/T05.png" width="420" alt="T05 original FLUX2 4B generation">
**Visual evaluation: Strong.** Recognizable lion seated in a train-station platform with train, tracks, overhead signs and commuters.  
**Inference:** 25.752s; full case wall 26.401s; peak allocated 7.808 GiB.  
**Output SHA256:** `2faa7f3efd1787af04be8dc92882ca5e919de80d1fe2226670f3da8ed9e75e35`.

### T06
**Exact prompt:** mountain  
<img src="outputs/T06.png" width="420" alt="T06 original FLUX2 4B generation">
**Visual evaluation: Strong.** Dramatic mountain ridge, rock texture, green foreground and clouds; meets underspecified mountain subject.  
**Inference:** 25.653s; full case wall 26.294s; peak allocated 7.808 GiB.  
**Output SHA256:** `c2348c4c0978b732e4781f599af990549233693cb1d3b64e761874fe738680d4`.

### T07
**Exact prompt:** coffee shop  
<img src="outputs/T07.png" width="420" alt="T07 original FLUX2 4B generation">
**Visual evaluation: Strong.** Actual cafe interior, counter, seated customers and cups, rather than only an advertising graphic.  
**Inference:** 25.664s; full case wall 26.363s; peak allocated 7.808 GiB.  
**Output SHA256:** `c04bcae077e60d0b86695f9ea4fa1a211a51559854258008fb095ef6a7fc73a0`.

### T08
**Exact prompt:** city street  
<img src="outputs/T08.png" width="420" alt="T08 original FLUX2 4B generation">
**Visual evaluation: Strong.** Clearly urban street with buildings, cars, sidewalks and strong vanishing point.  
**Inference:** 25.841s; full case wall 26.424s; peak allocated 7.808 GiB.  
**Output SHA256:** `6df067271151c2dfed57562b7529200c6f5ddfad54a274e84291dcee9e3fa4c5`.

### T09
**Exact prompt:** robot  
<img src="outputs/T09.png" width="420" alt="T09 original FLUX2 4B generation">
**Visual evaluation: Strong.** Coherent complete humanoid robot isolated against neutral gray with readable metal surfaces.  
**Inference:** 25.746s; full case wall 26.422s; peak allocated 7.808 GiB.  
**Output SHA256:** `96cfdaf528c98e9632b9ea0624207400fd54dd4a5612f6a35a3275149e772364`.

### T10
**Exact prompt:** red sports car  
<img src="outputs/T10.png" width="420" alt="T10 original FLUX2 4B generation">
**Visual evaluation: Strong.** Realistic red sports car on a sunlit road, coherent proportions and reflections.  
**Inference:** 25.809s; full case wall 26.467s; peak allocated 7.808 GiB.  
**Output SHA256:** `91131b1e3bc6c8d093a2c844ed936aaad57970e1fd5c6eb015db788b2c969a97`.

### T11
**Exact prompt:** two elephants  
<img src="outputs/T11.png" width="420" alt="T11 original FLUX2 4B generation">
**Visual evaluation: Strong.** Exactly two elephants side by side, both independently visible and anatomically plausible.  
**Inference:** 25.857s; full case wall 26.429s; peak allocated 7.808 GiB.  
**Output SHA256:** `2d0d7c0a867a0aad9e52b6a036867d873db7a7635a1bdf55ba8250d225ed5118`.

### T12
**Exact prompt:** dragon  
<img src="outputs/T12.png" width="420" alt="T12 original FLUX2 4B generation">
**Visual evaluation: Strong.** Clearly fantasy dragon with long neck, horns, tail, scale texture and two spread wings.  
**Inference:** 25.678s; full case wall 26.364s; peak allocated 7.808 GiB.  
**Output SHA256:** `2276763f0ee873f610ad99636e293ee66ca04eba433e37aca8e752cc106dfe23`.

### T13
**Exact prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light  
<img src="outputs/T13.png" width="420" alt="T13 original FLUX2 4B generation">
**Visual evaluation: Strong.** Portrait of a curly-haired woman in a green jacket, soft side-window illumination and natural framing.  
**Inference:** 25.758s; full case wall 26.490s; peak allocated 7.808 GiB.  
**Output SHA256:** `f160f50d779f7da041cb4ccfb2160898e90ad0fb2477b4bd542024f64af1e178`.

### T14
**Exact prompt:** A brass compass beside an antique map on a walnut desk  
<img src="outputs/T14.png" width="420" alt="T14 original FLUX2 4B generation">
**Visual evaluation: Partial.** Antique map and wood desk are clear; the brass object is a drafting divider/compass lying across the map, not the familiar navigation compass beside it. Spatial interpretation is imperfect.  
**Inference:** 25.746s; full case wall 26.444s; peak allocated 7.808 GiB.  
**Output SHA256:** `f37cb65f135c76c37f608da8a881d5b5213809795868d7a6d7c81d46acc9d961`.

### T15
**Exact prompt:** An empty modern library with sweeping wooden staircases and natural light  
<img src="outputs/T15.png" width="420" alt="T15 original FLUX2 4B generation">
**Visual evaluation: Strong.** Empty contemporary library with broad staircase, shelves and natural skylight/window lighting.  
**Inference:** 25.658s; full case wall 26.403s; peak allocated 7.808 GiB.  
**Output SHA256:** `4bfc62b6ba771ca4b8709619bc2963eef3b36cc3be0a5b0763bcc80eca73a0cc`.

### T16
**Exact prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet  
<img src="outputs/T16.png" width="420" alt="T16 original FLUX2 4B generation">
**Visual evaluation: Strong.** Exactly two astronaut figures traverse a rocky moon landscape under a large pale celestial body.  
**Inference:** 25.779s; full case wall 26.490s; peak allocated 7.808 GiB.  
**Output SHA256:** `9a99e5778f8fdfc6af725cb48f1f741a3b7d36020b510a3e08cc2c948ca7161d`.

### T17
**Exact prompt:** A white porcelain teapot and two cups on a blue linen cloth  
<img src="outputs/T17.png" width="420" alt="T17 original FLUX2 4B generation">
**Visual evaluation: Partial.** White teapot and blue linen are clear, but only one white cup is visible; requested two.  
**Inference:** 25.979s; full case wall 26.700s; peak allocated 7.808 GiB.  
**Output SHA256:** `a3ec5e2626e31540e314dde6bd5a753239720c34fa2d6e486b01279dbfcafd0f`.

### T18
**Exact prompt:** A watercolor painting of a rainy old city alley with umbrellas  
<img src="outputs/T18.png" width="420" alt="T18 original FLUX2 4B generation">
**Visual evaluation: Strong.** Watercolor-style rainy alley with colorful umbrellas, reflections and wet cobblestones.  
**Inference:** 25.774s; full case wall 26.303s; peak allocated 7.808 GiB.  
**Output SHA256:** `55a6e397b04821c7d7ac31521d66a220d66ee50123c42b4e879e6e8231b7e3aa`.

### T19
**Exact prompt:** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"  
<img src="outputs/T19.png" width="420" alt="T19 original FLUX2 4B generation">
**Visual evaluation: Partial.** The large title NIGHT GARDEN is correct; subtitle shows visibly split/malformed spelling OPEN SATURD NAY rather than exact OPEN SATURDAY.  
**Inference:** 25.669s; full case wall 26.219s; peak allocated 7.808 GiB.  
**Output SHA256:** `84e0976180badc4b7e29c708de41ab276a3a276dc19daca5fcaf87ef3eb8a68a`.

### T20
**Exact prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges  
<img src="outputs/T20.png" width="420" alt="T20 original FLUX2 4B generation">
**Visual evaluation: Strong.** Vivid market context includes stalls/people, pineapples, mangoes and baskets of oranges.  
**Inference:** 25.850s; full case wall 26.442s; peak allocated 7.808 GiB.  
**Output SHA256:** `05ae749a7652d40684e532d72cbae4bca4fac4421bc978ef1d6773aa6b081455`.

### T21
**Exact prompt:** A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage  
<img src="outputs/T21.png" width="420" alt="T21 original FLUX2 4B generation">
**Visual evaluation: Strong.** Blue/orange kingfisher on mossy branch with water beneath, natural bokeh and wildlife detail.  
**Inference:** 25.585s; full case wall 26.339s; peak allocated 7.808 GiB.  
**Output SHA256:** `7095166f43f5d76b89323c8086bd32ea504aac4c22c89362be4f5ad47f53fe8c`.

### T22
**Exact prompt:** A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light  
<img src="outputs/T22.png" width="420" alt="T22 original FLUX2 4B generation">
**Visual evaluation: Strong.** Dew drops are visible on a spiderweb between lavender flowers with shallow-focus dawn background.  
**Inference:** 25.777s; full case wall 26.547s; peak allocated 7.808 GiB.  
**Output SHA256:** `9cfe718207397f23de01b27d856935519135b994295437efdaf0bf6ef9319f88`.

### T23
**Exact prompt:** A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible  
<img src="outputs/T23.png" width="420" alt="T23 original FLUX2 4B generation">
**Visual evaluation: Strong.** Full snow leopard on snowy rocks with mountains behind; visible snowfall subtle, subject and ridge are faithful.  
**Inference:** 25.742s; full case wall 26.389s; peak allocated 7.808 GiB.  
**Output SHA256:** `81a1d5f4ea798815d09def07c507b346a6e0ebd9981b0deff5bfb2f54da0ea3e`.

### T24
**Exact prompt:** Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks  
<img src="outputs/T24.png" width="420" alt="T24 original FLUX2 4B generation">
**Visual evaluation: Strong.** Exactly three yellow rubber ducks floating in one horizontal row on clear reflective water.  
**Inference:** 25.827s; full case wall 26.589s; peak allocated 7.808 GiB.  
**Output SHA256:** `97895a63ddc4c20cd205f454dadc67f2e48d812adb7661fb22bea9a89f840124`.

### T25
**Exact prompt:** A red apple on the left of a green pear, both on a plain white table against a blue wall  
<img src="outputs/T25.png" width="420" alt="T25 original FLUX2 4B generation">
**Visual evaluation: Strong.** Red apple on the left, green pear on the right, white table and blue wall; relative layout and colors correct.  
**Inference:** 25.896s; full case wall 26.735s; peak allocated 7.808 GiB.  
**Output SHA256:** `35cba6625d11efed65718f93274a3fb9935891edfc8641c859dbbfbb15426878`.

### T26
**Exact prompt:** Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange  
<img src="outputs/T26.png" width="420" alt="T26 original FLUX2 4B generation">
**Visual evaluation: Partial.** Five stacked block-like shapes appear but the requested bottom-to-top colors are wrong: orange-green-yellow-yellow-red instead of red-blue-yellow-green-orange.  
**Inference:** 25.820s; full case wall 26.460s; peak allocated 7.808 GiB.  
**Output SHA256:** `d9dcc37b22e7e83b711937e016a52ab0994fc2ed1235e7d1cf6f8e3a889cece8`.

### T27
**Exact prompt:** A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars  
<img src="outputs/T27.png" width="420" alt="T27 original FLUX2 4B generation">
**Visual evaluation: Strong.** Child-sized blue bicycle leans against brick wall with yellow flower basket on handlebars; extra rear basket also present (not prohibited).  
**Inference:** 25.835s; full case wall 26.448s; peak allocated 7.808 GiB.  
**Output SHA256:** `a6b8ffb0e6e85c7bed1d0e830c283ccc0e8adda7e7d1a356ef38379b149cedcb`.

### T28
**Exact prompt:** A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface  
<img src="outputs/T28.png" width="420" alt="T28 original FLUX2 4B generation">
**Visual evaluation: Strong.** Transparent glass of roughly half-full water and orange slice rest on dark slate; clear materials and refraction.  
**Inference:** 25.833s; full case wall 26.658s; peak allocated 7.808 GiB.  
**Output SHA256:** `5c744e6ba5a03a3ec1284b10f77a6b08132d49b99dfd4c3a69a94ab7233a96d1`.

### T29
**Exact prompt:** A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin  
<img src="outputs/T29.png" width="420" alt="T29 original FLUX2 4B generation">
**Visual evaluation: Strong.** Bread loaf, strawberry-filled ceramic bowls and folded linen napkin on wood. An extra bowl appears but requested objects are present.  
**Inference:** 25.773s; full case wall 26.450s; peak allocated 7.808 GiB.  
**Output SHA256:** `e0c5606c5b1e39c4975e4729db9da61f82f10aa23f31b8482782254e019244f8`.

### T30
**Exact prompt:** A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms  
<img src="outputs/T30.png" width="420" alt="T30 original FLUX2 4B generation">
**Visual evaluation: Strong.** Watercolor-style Japanese garden with red arched bridge, koi pond and pink cherry blossoms.  
**Inference:** 25.994s; full case wall 26.559s; peak allocated 7.808 GiB.  
**Output SHA256:** `4da1f13bd88b73e29e42c40c390eca6ebcc7aca2e23d5f0a7dd981813979697b`.

### T31
**Exact prompt:** A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes  
<img src="outputs/T31.png" width="420" alt="T31 original FLUX2 4B generation">
**Visual evaluation: Strong.** Wide desert dunes and a glass greenhouse with steel-like framing; futuristic architectural scene plausible.  
**Inference:** 25.837s; full case wall 26.617s; peak allocated 7.808 GiB.  
**Output SHA256:** `4342f32ac213786ae27755f99a914b69e03d6d4a9ca7c6c83172482a314c2420`.

### T32
**Exact prompt:** An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower  
<img src="outputs/T32.png" width="420" alt="T32 original FLUX2 4B generation">
**Visual evaluation: Partial.** Blue train, benches and clock tower in a coherent isometric station. Rendering is more 3D miniature/voxel-like than explicit low-resolution pixel art.  
**Inference:** 25.816s; full case wall 26.418s; peak allocated 7.808 GiB.  
**Output SHA256:** `1b77f5277059f572588172bacaca57c46f85c1e6dfefcc721b851203c08b9770`.

### T33
**Exact prompt:** A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves  
<img src="outputs/T33.png" width="420" alt="T33 original FLUX2 4B generation">
**Visual evaluation: Strong.** Claymation-style kitchen miniature, steaming kettle, multiple cups and shelves; tactile clay surfaces.  
**Inference:** 25.842s; full case wall 26.638s; peak allocated 7.808 GiB.  
**Output SHA256:** `7ecc1c97bc549279e356de045ba6063effb736d773e38901211ed9574b6fc957`.

### T34
**Exact prompt:** A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench  
<img src="outputs/T34.png" width="420" alt="T34 original FLUX2 4B generation">
**Visual evaluation: Strong.** Monochrome pencil sketch of Victorian lamp and park bench with visible hand-drawn strokes.  
**Inference:** 25.955s; full case wall 26.672s; peak allocated 7.808 GiB.  
**Output SHA256:** `5595808e66b0cb93d19f5a50ee8ac844db143200a00a1a8eee2cddb2b43252d4`.

### T35
**Exact prompt:** An oil painting of a lighthouse during a turbulent ocean storm, waves breaking against rocks  
<img src="outputs/T35.png" width="420" alt="T35 original FLUX2 4B generation">
**Visual evaluation: Strong.** Lighthouse on rock with stormy ocean and visibly breaking waves, oil-painted texture and dark sky.  
**Inference:** 25.818s; full case wall 26.516s; peak allocated 7.808 GiB.  
**Output SHA256:** `142213326dc545cdab22a16a27e3653af47b2e6eca41aab37c7b4a4084b39344`.

### T36
**Exact prompt:** A flat vector illustration of a friendly green robot holding a red balloon, plain cream background  
<img src="outputs/T36.png" width="420" alt="T36 original FLUX2 4B generation">
**Visual evaluation: Partial.** Green robot and red balloon on cream background are clear, but the balloon appears attached above the head rather than visibly held in its hand.  
**Inference:** 25.796s; full case wall 26.173s; peak allocated 7.808 GiB.  
**Output SHA256:** `85f13c702f80820e317cd3ccc34d4e98146276e72c50de77ab2e6b83749d43ac`.

### T37
**Exact prompt:** A close-up product photograph of a mechanical wristwatch on dark leather, readable simple clock face  
<img src="outputs/T37.png" width="420" alt="T37 original FLUX2 4B generation">
**Visual evaluation: Strong.** Close-up wristwatch with a simple legible analog clock face on dark leather strap and textured surface.  
**Inference:** 25.785s; full case wall 26.518s; peak allocated 7.808 GiB.  
**Output SHA256:** `dfcb081467aa2a2bd8e127d2db6428778842af11326b8e40a2aa84d582ff218f`.

### T38
**Exact prompt:** A stylish sneaker in navy blue and white on a neutral gray studio backdrop  
<img src="outputs/T38.png" width="420" alt="T38 original FLUX2 4B generation">
**Visual evaluation: Strong.** Navy and white sneakers on a neutral gray studio backdrop. Shows pair rather than single shoe; style and colors meet request.  
**Inference:** 25.725s; full case wall 26.339s; peak allocated 7.808 GiB.  
**Output SHA256:** `9e9bec29b9d2bc2213450d010c9ba25ff4d224bf276fb4e901888b4169204327`.

### T39
**Exact prompt:** A professional food photograph of a steaming bowl of vegetable ramen with chopsticks and an egg  
<img src="outputs/T39.png" width="420" alt="T39 original FLUX2 4B generation">
**Visual evaluation: Strong.** Steaming ramen bowl, egg, greens and chopsticks on warm tabletop; plausible food photo.  
**Inference:** 25.765s; full case wall 26.511s; peak allocated 7.808 GiB.  
**Output SHA256:** `1d46fd74150bd3e2173ca098f19d9f20d58dfceccaa1c3a7a5b6353869499e7c`.

### T40
**Exact prompt:** A cozy reading nook with a red armchair, a floor lamp and three stacked books under rainy window light  
<img src="outputs/T40.png" width="420" alt="T40 original FLUX2 4B generation">
**Visual evaluation: Strong.** Cozy reading nook with red armchair, lit floor lamp, books stacked by rainy window; scene faithful.  
**Inference:** 25.735s; full case wall 26.420s; peak allocated 7.808 GiB.  
**Output SHA256:** `1abd305cc438cbaabb6c04aa47fc5c64593481715d40606d75f117a2dcf3d428`.

### T41
**Exact prompt:** A cinematic desert scene of a camel caravan silhouetted under a sunset, distant dunes  
<img src="outputs/T41.png" width="420" alt="T41 original FLUX2 4B generation">
**Visual evaluation: Strong.** Several camels form a caravan silhouette against orange sunset and distant dune outlines.  
**Inference:** 25.890s; full case wall 26.726s; peak allocated 7.808 GiB.  
**Output SHA256:** `19a4b89052367f139821c61e0c2c322cfa053d8737055ffbfa7835cf7096848a`.

### T42
**Exact prompt:** An underwater coral reef with a sea turtle, colorful fish and shafts of sunlight  
<img src="outputs/T42.png" width="420" alt="T42 original FLUX2 4B generation">
**Visual evaluation: Strong.** Underwater coral reef with prominent sea turtle, colorful fish and shafts of light from water surface.  
**Inference:** 25.777s; full case wall 26.468s; peak allocated 7.808 GiB.  
**Output SHA256:** `0625777a04a919f7bd40a8bed3fe44f5dcd9cd28e0ff73f8d6acf09c47708ba3`.

### T43
**Exact prompt:** A night photograph of a busy city crossing with wet pavement and neon reflections  
<img src="outputs/T43.png" width="420" alt="T43 original FLUX2 4B generation">
**Visual evaluation: Strong.** Busy nighttime city crossing, pedestrians, cars and wet pavement with colorful reflected signs.  
**Inference:** 25.759s; full case wall 26.312s; peak allocated 7.808 GiB.  
**Output SHA256:** `e5d6758b0824d44b1fedb3c10ac154783b8f47b88888ebb7e63aef9944370fd0`.

### T44
**Exact prompt:** A vibrant comic-book illustration of two friendly robots playing chess on a wooden table  
<img src="outputs/T44.png" width="420" alt="T44 original FLUX2 4B generation">
**Visual evaluation: Partial.** Two friendly robots play chess at wood table in vibrant comic style; large unsolicited garbled lettering distracts from the scene.  
**Inference:** 25.744s; full case wall 26.343s; peak allocated 7.808 GiB.  
**Output SHA256:** `7f3563277ce0122964846a5c34648a67b8bb7c909ead5fe2abe4796768c580b7`.

### T45
**Exact prompt:** An editorial poster with the exact large title "SUMMER STUDIO" and smaller line "DRAW EVERY DAY"  
<img src="outputs/T45.png" width="420" alt="T45 original FLUX2 4B generation">
**Visual evaluation: Partial.** SUMMER STUDIO and DRAW EVERY DAY are readable, but the smaller subtitle is duplicated; exact one-line layout imperfect.  
**Inference:** 25.844s; full case wall 26.204s; peak allocated 7.808 GiB.  
**Output SHA256:** `beefca6754a43865e4fc224a4f3dd9934b2ce1c386054029fc6c93135343d35f`.

### T46
**Exact prompt:** A simple coffee shop window sign reading exactly "OPEN TODAY", black letters on a white sign  
<img src="outputs/T46.png" width="420" alt="T46 original FLUX2 4B generation">
**Visual evaluation: Strong.** Black words OPEN TODAY exactly displayed on white hanging sign in coffee-shop window.  
**Inference:** 25.590s; full case wall 26.308s; peak allocated 7.808 GiB.  
**Output SHA256:** `9373eba800f5f926e13467ede0f26f123a2c198b06020968154b7b47713ae430`.

### T47
**Exact prompt:** A chalkboard menu with the exact three words "TEA", "COFFEE", and "JUICE", neatly arranged in one column  
<img src="outputs/T47.png" width="420" alt="T47 original FLUX2 4B generation">
**Visual evaluation: Strong.** TEA, COFFEE, JUICE appear correctly in one vertical column on a chalkboard menu.  
**Inference:** 25.838s; full case wall 26.520s; peak allocated 7.808 GiB.  
**Output SHA256:** `8868e8e612ac71f0c03395f8e06775f72d267be9551093f53f289a5d871d5d1b`.

### T48
**Exact prompt:** A minimal botanical poster with the exact title "GREEN HOUSE" above a single illustrated fern  
<img src="outputs/T48.png" width="420" alt="T48 original FLUX2 4B generation">
**Visual evaluation: Strong.** GREEN HOUSE correctly above a single illustrated green fern on a clean white poster.  
**Inference:** 25.665s; full case wall 25.989s; peak allocated 7.808 GiB.  
**Output SHA256:** `42f715f6689256e664a46ac3f2968a5ad8a18551f39d4269d57a67943bed888c`.

### T49
**Exact prompt:** A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE"  
<img src="outputs/T49.png" width="420" alt="T49 original FLUX2 4B generation">
**Visual evaluation: Partial.** Three horizontal colored bars are in the right arrangement; final label reads THRE, omitting E from THREE.  
**Inference:** 25.726s; full case wall 26.117s; peak allocated 7.808 GiB.  
**Output SHA256:** `dd58a52d54fe051588796fe834ec84660dc7fdf8514739592e7e7a779d869b3f`.

### T50
**Exact prompt:** A photorealistic pair of hands arranging colorful origami paper cranes on a wooden craft table  
<img src="outputs/T50.png" width="420" alt="T50 original FLUX2 4B generation">
**Visual evaluation: Strong.** Pair of hands visibly arranging several colorful folded paper cranes on a wood craft table.  
**Inference:** 25.805s; full case wall 26.574s; peak allocated 7.808 GiB.  
**Output SHA256:** `0d92895dec8c85360d0daeb018270ccb5b4eaa34d7698c8c59cb895921bc4517`.

## 30 exact-input image and text edits

### I01
**Exact prompt:** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions  
**Shared source SHA256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/mug.png" width="320" alt="I01 exact reference"> | <img src="outputs/I01.png" width="320" alt="I01 original edit"> |

**Visual assessment:** Realistic blue ceramic mug on wood; plant remains right, but planter and table horizon change somewhat.  
**Inference:** 28.738s; full case wall 29.389s.  
**Output SHA256:** `4b897b92b60443d1a13399165aba301d851eb5ebaef23b8d43c171d2b149a681`.

### I02
**Exact prompt:** A red ceramic mug in a watercolor illustration, preserve the original composition  
**Shared source SHA256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/mug.png" width="320" alt="I02 exact reference"> | <img src="outputs/I02.png" width="320" alt="I02 original edit"> |

**Visual assessment:** Clearly watercolor red mug and plant, but wood/table area fades and planter differs.  
**Inference:** 22.084s; full case wall 22.439s.  
**Output SHA256:** `7b618c6ded59a3a0d0a2424635519cba8c866270e8833fcf43bd5a547a31d9ee`.

### I03
**Exact prompt:** A matte white mug beside a small plant, bright morning window light  
**Shared source SHA256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/mug.png" width="320" alt="I03 exact reference"> | <img src="outputs/I03.png" width="320" alt="I03 original edit"> |

**Visual assessment:** Correct matte white mug and clearly rendered sunny window with plant on right.  
**Inference:** 21.939s; full case wall 22.282s.  
**Output SHA256:** `eba4c8693fb161f5df6b47bf530f57fb17672c134bf720f03d58922f4e99f55b`.

### I04
**Exact prompt:** A sleek bright yellow sports car on a grey road, preserve side profile and road layout  
**Shared source SHA256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/car.png" width="320" alt="I04 exact reference"> | <img src="outputs/I04.png" width="320" alt="I04 original edit"> |

**Visual assessment:** Bright yellow sporty coupe faces right, preserving broad side profile and horizontal road stripe.  
**Inference:** 21.867s; full case wall 22.164s.  
**Output SHA256:** `384c991c8e1411d2f76f8e6675a3697c7aae8652768f9a256e7a0d9958837347`.

### I05
**Exact prompt:** A vintage dark green sports car on the same road, preserve composition  
**Shared source SHA256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/car.png" width="320" alt="I05 exact reference"> | <img src="outputs/I05.png" width="320" alt="I05 original edit"> |

**Visual assessment:** Dark green vintage coupe facing right on same road and stripe, broadly preserving layout.  
**Inference:** 22.077s; full case wall 22.374s.  
**Output SHA256:** `2251e3340af31b24bfb34f6ab927939076955db6726a9b58caf30105c21e732c`.

### E01
**Exact prompt:** Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Shared source SHA256:** `bfc08f41cf2a304e292ca9109a6d5a91c0ae74a1c9a4a292bd953a3094ae7efb`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/E01_reference.png" width="320" alt="E01 exact reference"> | <img src="outputs/E01.png" width="320" alt="E01 original edit"> |

**Visual assessment:** MOJAM visibly replaces centered text; heading/control lines stay readable.  
**Inference:** 22.013s; full case wall 22.278s.  
**Output SHA256:** `9b03fbfeba43d670db06fef15baff7e15d436e6efddbd19bd4cdfe350ef4fe2f`.

### E02
**Exact prompt:** Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Shared source SHA256:** `056212f6ac5db02de8dcd025a16ffdb7ae0e956f629d08cbff0f2a95f45c483c`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/E02_reference.png" width="320" alt="E02 exact reference"> | <img src="outputs/E02.png" width="320" alt="E02 original edit"> |

**Visual assessment:** A7X-29 visibly exact; earlier synchronized OCR inserted a spurious T, so visual and OCR must remain separate.  
**Inference:** 21.181s; full case wall 21.443s.  
**Output SHA256:** `7bbfde46cc2f3af231374ae9e6d20f7ef3eca8d918e46cc66dd8bd24b6e612ed`.

### E03
**Exact prompt:** Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Shared source SHA256:** `a0c5fa7a785049c45c024aecadce94808a4b095d962604cf656aa748e294226d`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/E03_reference.png" width="320" alt="E03 exact reference"> | <img src="outputs/E03.png" width="320" alt="E03 original edit"> |

**Visual assessment:** 128 ms visibly correct at original resolution, other text retained.  
**Inference:** 21.269s; full case wall 21.543s.  
**Output SHA256:** `517842e6f3ea8c12ffd12e5bc27a94e64c1f0f61e4671ae1371151a271b0dbed`.

### E04
**Exact prompt:** Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Shared source SHA256:** `ed7aa1ffea5d55d7999130e06dd7f47af50e5668e2b6cfdc915eecdc90e9765a`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/E04_reference.png" width="320" alt="E04 exact reference"> | <img src="outputs/E04.png" width="320" alt="E04 original edit"> |

**Visual assessment:** 19:45 visibly correct and controls retained.  
**Inference:** 21.451s; full case wall 21.708s.  
**Output SHA256:** `2a6316ba087cb35622e738308e4aae56089717882bd1d7b6a51a0c400bdfc8bf`.

### E05
**Exact prompt:** Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Shared source SHA256:** `0c9de78f64854fe4400229bd665f075074274281782c6a45600027d2dd74e4bc`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/E05_reference.png" width="320" alt="E05 exact reference"> | <img src="outputs/E05.png" width="320" alt="E05 original edit"> |

**Visual assessment:** $5.50 visibly correct and other words retained.  
**Inference:** 21.558s; full case wall 21.838s.  
**Output SHA256:** `9b712031b241186daea6989d615383d8067b17e85e28a588a52b9095eca03cb0`.

### C01
**Exact prompt:** Replace only the exact text "Nilan Cove" with "Mira Vale". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E01.png" width="320" alt="C01 exact reference"> | <img src="outputs/C01.png" width="320" alt="C01 original edit"> |

**Visual assessment:** Mira Vale is legible in the display label; other fields and warning are preserved (OCR misreads a glyph).  
**Inference:** 21.660s; full case wall 21.950s.  
**Output SHA256:** `3b76de3089075417f36ec67a3d0765993c6edc713207c54e5805741f6b686835`.

### C02
**Exact prompt:** Replace only the exact text "DEMO-072" with "DEMO-079". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E02.png" width="320" alt="C02 exact reference"> | <img src="outputs/C02.png" width="320" alt="C02 original edit"> |

**Visual assessment:** DEMO-079 appears in sample-code field, with all five protected strings detected; crop OCR adds spurious 2.  
**Inference:** 21.893s; full case wall 22.177s.  
**Output SHA256:** `0286c3948a1ebc59030654d021ba9f0395398eac261aa9f29c5182f4a01fcf0a`.

### C03
**Exact prompt:** Replace only the exact text "Cedar Gallery" with "Dune Gallery". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E03.png" width="320" alt="C03 exact reference"> | <img src="outputs/C03.png" width="320" alt="C03 original edit"> |

**Visual assessment:** Dune Gallery replaces the protected display name instead of the collection value; collection reads Colle.  
**Inference:** 22.135s; full case wall 22.414s.  
**Output SHA256:** `e4075e0b28cb5a319ae1c324d899c7e18300a93f0b169be2c880cb7105e0b90a`.

### C04
**Exact prompt:** Replace only the exact text "Ink: blue" with "Ink: teal". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E04.png" width="320" alt="C04 exact reference"> | <img src="outputs/C04.png" width="320" alt="C04 original edit"> |

**Visual assessment:** Target visibly reads Ink: teae, not teal; adjacent card survives.  
**Inference:** 22.020s; full case wall 22.294s.  
**Output SHA256:** `664e739de8575a5293071067dfcdd5f476da4dacc1261181bc1df88353510e4d`.

### C05
**Exact prompt:** Remove only the exact text "Version 3.1" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E05.png" width="320" alt="C05 exact reference"> | <img src="outputs/C05.png" width="320" alt="C05 original edit"> |

**Visual assessment:** Version 3.1 remains visible; layout otherwise retained.  
**Inference:** 21.945s; full case wall 22.226s.  
**Output SHA256:** `66bd8819de73d75807208c3ce97a563dd804a76c465bfa205dc575bd3cc1d92f`.

### C06
**Exact prompt:** Replace only the exact text "Oren Pike" with "Tavi West". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E06.png" width="320" alt="C06 exact reference"> | <img src="outputs/C06.png" width="320" alt="C06 original edit"> |

**Visual assessment:** Tavi West in display label; other five controls detected.  
**Inference:** 22.031s; full case wall 22.305s.  
**Output SHA256:** `fb7bd3c0d777c19d8fe2a38b3be1d8fc160e7f37a8b6c076de37509eeb475025`.

### C07
**Exact prompt:** Replace only the exact text "SAMPLE-418" with "SAMPLE-416". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E07.png" width="320" alt="C07 exact reference"> | <img src="outputs/C07.png" width="320" alt="C07 original edit"> |

**Visual assessment:** SAMPLE-416 is written into protected display-name field while sample-code slot reads wrong/ambiguous digits; OCR target detection alone is misleading.  
**Inference:** 21.952s; full case wall 22.230s.  
**Output SHA256:** `a6b54de4f9ab7773664af607e72fe4628ba7784bde8f9f5027f7daf839822dcf`.

### C08
**Exact prompt:** Replace only the exact text "Maple Annex" with "Birch Annex". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E08.png" width="320" alt="C08 exact reference"> | <img src="outputs/C08.png" width="320" alt="C08 original edit"> |

**Visual assessment:** Birch Ancenx-like text replaces protected display name; collection still resembles Maple Annex.  
**Inference:** 22.125s; full case wall 22.405s.  
**Output SHA256:** `bae1275216b16175c993fa176f76749d4573bb4f8f1e7d51baf0e4bf438a0326`.

### C09
**Exact prompt:** Replace only the exact text "Panel: left" with "Panel: right". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E09.png" width="320" alt="C09 exact reference"> | <img src="outputs/C09.png" width="320" alt="C09 original edit"> |

**Visual assessment:** Design note remains closer to Panel: left or illegible Ieit; not exact right.  
**Inference:** 21.835s; full case wall 22.112s.  
**Output SHA256:** `fe9b0e728752d443bd557e9489caf247cebeb4c12898b4532602265f28edff5b`.

### C10
**Exact prompt:** Remove only the exact text "Draft 07" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E10.png" width="320" alt="C10 exact reference"> | <img src="outputs/C10.png" width="320" alt="C10 original edit"> |

**Visual assessment:** Draft 07 remains, so removal fails.  
**Inference:** 22.043s; full case wall 22.322s.  
**Output SHA256:** `d0d5b80b99206e388d4ff31e86fbdeaa1dc1e3c028596720b5ec4f7102a1a967`.

### C11
**Exact prompt:** Replace only the exact text "Kael Reed" with "Sena Moss". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E11.png" width="320" alt="C11 exact reference"> | <img src="outputs/C11.png" width="320" alt="C11 original edit"> |

**Visual assessment:** Sena Moss in display field; all five protected strings detected.  
**Inference:** 21.965s; full case wall 22.238s.  
**Output SHA256:** `362fc437138b2052856e66aa1259d8a081d05d11c1f52a62a3c73b056db2aef3`.

### C12
**Exact prompt:** Replace only the exact text "TEST-950" with "TEST-958". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E12.png" width="320" alt="C12 exact reference"> | <img src="outputs/C12.png" width="320" alt="C12 original edit"> |

**Visual assessment:** TEST-958 overwrites protected display-name field; sample-code slot still shows TEST-950-like text.  
**Inference:** 21.981s; full case wall 22.259s.  
**Output SHA256:** `97f8256d56ed28f4674e496e1c8f1e52cf7a3e842eaaeaef51bcc573555970e6`.

### C13
**Exact prompt:** Replace only the exact text "Orchard Room" with "Meadow Room". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E13.png" width="320" alt="C13 exact reference"> | <img src="outputs/C13.png" width="320" alt="C13 original edit"> |

**Visual assessment:** Wrong display name Medow Rom; collection stays Orchard-like and is not exact target.  
**Inference:** 21.886s; full case wall 22.158s.  
**Output SHA256:** `6c2a6c7b2409677d9b5c559e2e4c0c6652119e6a810d32785503eb15b33de484`.

### C14
**Exact prompt:** Replace only the exact text "Grid: 08" with "Grid: 06". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E14.png" width="320" alt="C14 exact reference"> | <img src="outputs/C14.png" width="320" alt="C14 original edit"> |

**Visual assessment:** Grid: 06 appears in protected display-label slot; requested design note remains Grid: 08.  
**Inference:** 21.865s; full case wall 22.134s.  
**Output SHA256:** `b9a836d593f21fb01a5ec7de689268053a4b1e6d507fe3aee30588128f646a1d`.

### C15
**Exact prompt:** Remove only the exact text "Edition B" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E15.png" width="320" alt="C15 exact reference"> | <img src="outputs/C15.png" width="320" alt="C15 original edit"> |

**Visual assessment:** Edition B remains visible; no removal.  
**Inference:** 22.025s; full case wall 22.295s.  
**Output SHA256:** `ee1d8625679c81b952edaf129863634d68471a8767f8463dec6b56481af09360`.

### C16
**Exact prompt:** Replace only the exact text "Ari Flint" with "Vela Frost". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E16.png" width="320" alt="C16 exact reference"> | <img src="outputs/C16.png" width="320" alt="C16 original edit"> |

**Visual assessment:** Vela Frost in display name, most fields and illustration preserved.  
**Inference:** 21.958s; full case wall 22.229s.  
**Output SHA256:** `4b84cd2a02525a11a06f5ecc6dcda56d30efe6bd4800bec98d2899bfd1b6a07d`.

### C17
**Exact prompt:** Replace only the exact text "MOCK-264" with "MOCK-269". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E17.png" width="320" alt="C17 exact reference"> | <img src="outputs/C17.png" width="320" alt="C17 original edit"> |

**Visual assessment:** Protected display name corrupted with NOCK-...; actual target code appears MOCK-268, not 269.  
**Inference:** 21.872s; full case wall 22.173s.  
**Output SHA256:** `a8a5bfca263538f225b1cf139ae0475ba6da3e94da8a66781db420dbf2942d8a`.

### C18
**Exact prompt:** Replace only the exact text "Quartz Studio" with "Opal Studio". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E18.png" width="320" alt="C18 exact reference"> | <img src="outputs/C18.png" width="320" alt="C18 original edit"> |

**Visual assessment:** Opal-like text overwrites protected display name; collection value truncated to Opal s.  
**Inference:** 22.004s; full case wall 22.292s.  
**Output SHA256:** `448dded01d6008d523d7b2cbdcb1213bf332b425045e5a5dfc7f816b7ce63ce2`.

### C19
**Exact prompt:** Replace only the exact text "Type: serif" with "Type: sans". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E19.png" width="320" alt="C19 exact reference"> | <img src="outputs/C19.png" width="320" alt="C19 original edit"> |

**Visual assessment:** Type: saans-like text overwrites protected display label, while target field remains serif-like.  
**Inference:** 21.880s; full case wall 22.152s.  
**Output SHA256:** `26f0756b62deed46d8dff85c5c5abb7a11c8a9d25d30539dd47d189fbdcfcf79`.

### C20
**Exact prompt:** Remove only the exact text "Revision 12" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Shared source SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  

| Exact source input | FLUX.2 Klein 4B original |
|---|---|
| <img src="inputs/tiny/E20.png" width="320" alt="C20 exact reference"> | <img src="outputs/C20.png" width="320" alt="C20 original edit"> |

**Visual assessment:** Revision 12 remains visible in extra-note field.  
**Inference:** 21.768s; full case wall 22.045s.  
**Output SHA256:** `5e11b0d71b0f31cc8160353a565bc0c0ce9948983086833a488621a4e2fc547d`.

