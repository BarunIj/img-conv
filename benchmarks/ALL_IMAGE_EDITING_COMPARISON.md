# All image editing models — single exact-input visual comparison

**One report, actual archived outputs only.** Every cohort below shows the real source input image(s), exact model instruction where the interface accepts text, model outputs inline, and archived per-case visual verdict or measured metric. No new generation, no inferred or fabricated result, no universal winner across incompatible tasks. All original image references point to canonical repository files already published by the benchmark; the displayed width does not change the stored bytes.

| Cohort | Distinct input/instruction cases | Actual model-output slots | Models / variants |
|---|---:|---:|---|
| General reference-conditioned editing | 30 (15 transformation +15 text; ten share all six model outputs) | 100 | FLUX.3, MOSS SFT/HQ; FLUX.2 Klein 4B/9B + DreamLite Base/Mobile on matched ten only |
| Tiny-text synthetic demonstration | 20 (16 replace +4 selectively remove) | 120 | FLUX.2 4B/9B, FLUX.3, MOSS SFT/HQ, historical DreamLite Base/Mobile CPU |
| PixText scene text (bbox/replacement interface) | 20 | 40 | MeanFlow, Teacher |
| Moebius mask-based removal | 20 | 20 | Moebius raw originals, plus 20 derived composites shown but not counted as extra model output |
| ColorMF grayscale colorization | 20 | 80 | Tiny/S/B/L |
| FASHN virtual try-on | 20 | 20 | FASHN VTON 1.5 only |
| **Editing cohort total** | **130 unique task cases/pairs** | **380 actual model-output slots** | **No cross-cohort universal ranking** |
| Appendix: MOSS regional/depth control, conditional generation only | 10 pairs (not editing count) | 20 (already counted in generation gallery) | MOSS SFT Color vs Depth LoRA (different control maps, same prompt) |

The matched ten in the general editing cohort are counted once, not an additional ten cases. PixText uses its own bounding box/replacement interface and source fixtures; even where wording resembles another test, this is not an identical instruction/input panel. Specialist tasks differ in inputs and controls. Evaluation-only reference images, masks, Moebius composites, and duplicate illustrative contact sheets are not counted as model outputs. MOSS Base has only 12 independently verified text-to-image results (not image editing), with 23 additional manual-reported cases (8 T2I +15 I2I) not independently collected; the merged 4-step manual 35-case report (20 T2I +15 I2I) also lacks collected originals. Those unverified editing cases and other unfinished models are excluded rather than invented. FLUX.2 Klein/Pruna DWD is T2I only, no editing.

### Cohort-level practical takeaways

- **General instruction editing:** archived FLUX.3 vs MOSS pair preferences on the 30 reference-conditioned cases alone: FLUX.3 27, MOSS SFT 0, tie 1, no exact winner 2 (including partial/slight preferences, not pass rates). In the separate four-model panel for ten exact shared cases, FLUX.2 9B wins 2, 4B wins 1, and 7 ties are joint 4B/9B. No new six-way winner asserted.
- **Small-text field editing:** in the fixed 20-case synthetic set, FLUX.3 highest standardized composite 85.5/100, FLUX.2 9B 77.5, 4B 56.0, MOSS 18.0. 9B performs 14/16 exact replacements, FLUX.3 12/16 plus 4/4 selective removals. Historical DreamLite CPU both 0/100 on this particular suite; not a general editing recommendation or evidence of new GPU tiny-text run.
- **Dedicated scene text:** PixText MeanFlow stronger in this matched benchmark (strict ROI OCR 8/20 vs Teacher 5/20; visual preference 8 vs 5, tie/neither 7). **Masked removal:** Moebius composites improve all 20 inside-mask reference MAE and preserve pixels beyond the blurred paste mask; raw outputs and compositing separately shown.
- **Grayscale colorization:** ColorMF L led visually on 10/20 and had lowest mean ΔE00; Tiny fastest on this measured CPU run. **Virtual try-on:** FASHN all 20 generated actual outputs but none satisfied strict garment+preservation simultaneously; tops generally stronger. These specialist results do not establish superiority over generic prompt editing. 

## 1. General reference-conditioned editing — 30 exact cases


### Protocol and measured source comparisons

FLUX.3 / MOSS SFT archived strict pair: 512×512, seed42; FLUX.3 16 Euler, CFG1, INT8 DiT/encoder with W4A8 prompt upsampler; MOSS 50 requested Euler, CFG3, UD-Q4_K_XL; img2img strength .55, HQ community LoRA 1.0 for text editing. FLUX timing PUP + generation and full wall, MOSS CLI wall includes load/output write. No masks. [Strict 50-case source report](MODEL_COMPARISON.md) includes 20 T2I cases not listed here.

All four model slots actually generated five image transformations and five text edits at 512×512, seed42, same untouched reference PNG SHA-256 and literal prompt. This is separate from the strict 20-card tiny-text suite. Source PNG and all four original outputs are displayed. Single reviewer prioritizes requested edit and preservation of unaffected content; ties indicate equally satisfactory leading outputs, not necessarily every model. No masks or postprocessing replacement were used.

Actual inference on Tesla T4 GPU0: 4B unquantized FP16 CPU offload, 9B NF4 transformer and text encoder (double quant) with FP16 compute, 4 steps CFG1 for both. DreamLite Mobile unquantized FP32 CPU offload 4 steps (guidance not set); Base unquantized FP32 CPU offload 28 steps, CFG3.5/image guidance1.5. Quantization, model guidance and offload differ; timing is setup-specific, not normalized architecture speed.

| Group | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---:|---:|---:|---:|
| Image editing (5) | 23.341s | 11.009s | 11.401s | 33.088s |
| General text editing (5) | 21.495s | 11.378s | 10.026s | 32.731s |

Preference counts: {'9B': 2, 'tie': 7, '4B': 1}. Ties are joint 4B/9B preferences. Visual text target and control preservation: 4B 5/5, 9B 5/5, Mobile 0/5, Base 0/5. No pixel-exact preservation claimed.

**Important:** the ten general-edit cases I01–I05 and E01–E05 are the exact same input SHA and literal prompt as the corresponding strict-pair cases. Their six actual model outputs are presented together below once per reference/instruction. Pairwise and separate four-model panel verdicts are preserved from the original reviews; these panels are not a newly adjudicated six-way ranking. All other strict cases have only FLUX.3/MOSS outputs collected; no missing output is inferred.

### Strict I01 (image-to-image)
**Input prompt (exact, identical for both):** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I01/input.png" width="300" alt="I01 exact shared source"> | <img src="flux3-moss-strict-38/cases/I01/flux.png" width="300" alt="I01 FLUX original"> | <img src="flux3-moss-strict-38/cases/I01/moss.png" width="300" alt="I01 MOSS original"> |
| 512×512 | PUP 36.56s + generation 28.36s = 64.92s; full case wall 69.13s | CLI wall 95.42s |
| **Input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9` | **Strong** | **Failed** |

**Visual verdict: FLUX.** FLUX changes the red cup to blue, realistic reflective ceramic on wood, retaining the cup and plant positions. MOSS retains the red flat illustration with only small color/contrast changes. Source layout preservation alone does not satisfy the requested transformation.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 43.687; MOSS 14.262.
**Output PNG SHA-256:** FLUX `55b914585a03e4a2715553f688d104b7fc85e6f0f20151f4f9d809ea063032ec`; MOSS `b49036b463ff6339e0793a1488f533b352ea21948b1a9ef5089da9ad00809824`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/mug.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/I01.png" width="245" alt="flux2-klein-4b I01"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/I01.png" width="245" alt="flux2-klein-9b I01"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/I01.png" width="245" alt="dreamlite-mobile I01"> | <img src="consolidated-six-model/dreamlite-base/outputs/I01.png" width="245" alt="dreamlite-base I01"> |
| — | 28.738s | 14.858s | 14.492s | 32.504s |

**Archived FLUX.2/DreamLite four-model panel preference: 9B.** 9B retains red source plant-pot color as warm brown, one mug handle and relative composition; 4B changes pot to gray, Base darkens table, Mobile loses plant and adds handle.

---

### Strict I02 (image-to-image)
**Input prompt (exact, identical for both):** A red ceramic mug in a watercolor illustration, preserve the original composition  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I02/input.png" width="300" alt="I02 exact shared source"> | <img src="flux3-moss-strict-38/cases/I02/flux.png" width="300" alt="I02 FLUX original"> | <img src="flux3-moss-strict-38/cases/I02/moss.png" width="300" alt="I02 MOSS original"> |
| 512×512 | PUP 35.65s + generation 28.16s = 63.81s; full case wall 67.86s | CLI wall 96.31s |
| **Input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX produces actual watercolor pigment texture and paper grain while retaining the red cup, plant and table composition. MOSS retains the composition and red cup but remains a nearly flat vector-style illustration.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 18.493; MOSS 15.130.
**Output PNG SHA-256:** FLUX `9cba605b3a28be382f434d1356f6b566d8f953db8e9c414ccb9c45e46c5195a9`; MOSS `5a6cac7e88258e6c41d68c380b21ab8960a4d35de3c2a80ceda03d71fd3fd111`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/mug.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/I02.png" width="245" alt="flux2-klein-4b I02"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/I02.png" width="245" alt="flux2-klein-9b I02"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/I02.png" width="245" alt="dreamlite-mobile I02"> | <img src="consolidated-six-model/dreamlite-base/outputs/I02.png" width="245" alt="dreamlite-base I02"> |
| — | 22.084s | 9.616s | 11.516s | 33.541s |

**Archived FLUX.2/DreamLite four-model panel preference: tie.** 4B/9B both retain the original mug/plant positions with coherent watercolor treatment; Base similarly preserves layout but darker shadows, Mobile enlarges subjects. Joint 4B/9B preference.

---

### Strict I03 (image-to-image)
**Input prompt (exact, identical for both):** A matte white mug beside a small plant, bright morning window light  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I03/input.png" width="300" alt="I03 exact shared source"> | <img src="flux3-moss-strict-38/cases/I03/flux.png" width="300" alt="I03 FLUX original"> | <img src="flux3-moss-strict-38/cases/I03/moss.png" width="300" alt="I03 MOSS original"> |
| 512×512 | PUP 33.69s + generation 26.12s = 59.81s; full case wall 63.85s | CLI wall 95.82s |
| **Input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9` | **Strong** | **Failed** |

**Visual verdict: FLUX.** FLUX changes the mug to matte white, keeps the plant to the right and adds a visible diagonal sunbeam and shadow. MOSS leaves a muted red mug with no distinct morning window illumination.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 32.255; MOSS 17.258.
**Output PNG SHA-256:** FLUX `85dd848f22bfcf8baa76e6fec593d7ec6306d1df340276cadd4d72eebb2990ce`; MOSS `5cff13aa3dd8c161f8dc0a0bf72655bd80b8d36550e362cfc3a2e4ba69f7c0ca`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/mug.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/I03.png" width="245" alt="flux2-klein-4b I03"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/I03.png" width="245" alt="flux2-klein-9b I03"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/I03.png" width="245" alt="dreamlite-mobile I03"> | <img src="consolidated-six-model/dreamlite-base/outputs/I03.png" width="245" alt="dreamlite-base I03"> |
| — | 21.939s | 9.918s | 10.826s | 34.407s |

**Archived FLUX.2/DreamLite four-model panel preference: 9B.** 9B keeps sparse two-leaf plant like the source and makes convincing matte white mug in bright window light; 4B changes plant into dense foliage, both DreamLite are less photographic.

---

### Strict I04 (image-to-image)
**Input prompt (exact, identical for both):** A sleek bright yellow sports car on a grey road, preserve side profile and road layout  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I04/input.png" width="300" alt="I04 exact shared source"> | <img src="flux3-moss-strict-38/cases/I04/flux.png" width="300" alt="I04 FLUX original"> | <img src="flux3-moss-strict-38/cases/I04/moss.png" width="300" alt="I04 MOSS original"> |
| 512×512 | PUP 35.62s + generation 27.12s = 62.74s; full case wall 66.92s | CLI wall 96.01s |
| **Input SHA-256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad` | **Partial** | **Partial** |

**Visual verdict: No exact winner.** FLUX renders a sleek yellow sports car in side view on the grey road, but turns the car toward the left and changes its outline compared with the original right-facing profile. MOSS recolors the right-facing geometry yellow and preserves the road, but retains the very boxy flat original car. The requested shape transformation and preserve-profile constraint are not both clearly met.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 22.068; MOSS 26.925.
**Output PNG SHA-256:** FLUX `05a93e1849d75b91f6bf68bdad5f002c953fed2c82ca86675c0dcb72c9539c58`; MOSS `3697d2f3a71c10366c9749b942a6738ef10cfbc0db6f01e931374afc5489253b`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/car.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/I04.png" width="245" alt="flux2-klein-4b I04"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/I04.png" width="245" alt="flux2-klein-9b I04"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/I04.png" width="245" alt="dreamlite-mobile I04"> | <img src="consolidated-six-model/dreamlite-base/outputs/I04.png" width="245" alt="dreamlite-base I04"> |
| — | 21.867s | 10.213s | 10.237s | 32.417s |

**Archived FLUX.2/DreamLite four-model panel preference: 4B.** 4B preserves continuous horizontal road stripe beneath a realistic yellow car; 9B adds dashed lane markings, Base remains angular drawing, Mobile changes road layout.

---

### Strict I05 (image-to-image)
**Input prompt (exact, identical for both):** A vintage dark green sports car on the same road, preserve composition  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I05/input.png" width="300" alt="I05 exact shared source"> | <img src="flux3-moss-strict-38/cases/I05/flux.png" width="300" alt="I05 FLUX original"> | <img src="flux3-moss-strict-38/cases/I05/moss.png" width="300" alt="I05 MOSS original"> |
| 512×512 | PUP 35.38s + generation 26.24s = 61.63s; full case wall 65.68s | CLI wall 96.89s |
| **Input SHA-256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad` | **Partial** | **Failed** |

**Visual verdict: FLUX (partial).** FLUX produces a dark-green vintage-style side-view coupe and preserves the road stripe and overall layout, but turns the car left and shifts its size. MOSS retains the red original car and thus misses the explicit green vintage change.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 21.184; MOSS 12.422.
**Output PNG SHA-256:** FLUX `58a7e68325a02b2c257f3480326c0aa2f72a5948a0b4ebb99650e214f13c100e`; MOSS `9330065bbd6674b28b72bfc5c57729fda167ec23c32941249296078d24af4014`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/car.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/I05.png" width="245" alt="flux2-klein-4b I05"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/I05.png" width="245" alt="flux2-klein-9b I05"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/I05.png" width="245" alt="dreamlite-mobile I05"> | <img src="consolidated-six-model/dreamlite-base/outputs/I05.png" width="245" alt="dreamlite-base I05"> |
| — | 22.077s | 10.440s | 9.934s | 32.573s |

**Archived FLUX.2/DreamLite four-model panel preference: tie.** 4B/9B both make realistic vintage dark-green side profile and preserve road line. DreamLite Mobile crops car and Base changes angle. Joint 4B/9B preference.

---

### Strict I06 (image-to-image)
**Input prompt (exact, identical for both):** A detailed pencil sketch of a red sports car on the same road  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I06/input.png" width="300" alt="I06 exact shared source"> | <img src="flux3-moss-strict-38/cases/I06/flux.png" width="300" alt="I06 FLUX original"> | <img src="flux3-moss-strict-38/cases/I06/moss.png" width="300" alt="I06 MOSS original"> |
| 512×512 | PUP 35.39s + generation 26.14s = 61.54s; full case wall 65.58s | CLI wall 96.29s |
| **Input SHA-256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad` | **Partial** | **Failed** |

**Visual verdict: No exact winner (FLUX closer).** FLUX makes a detailed graphite-pencil sports car with a road and stripe, but renders it monochrome rather than visibly red. MOSS keeps red and the exact simple road arrangement but does not make a pencil sketch. Neither meets both explicit requirements.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 40.492; MOSS 14.048.
**Output PNG SHA-256:** FLUX `6a97667404d10fe805688bc5cb179f2a4d726b3e627b7657328d90288d0ff2cf`; MOSS `f58071fec95dd897a1a06f81e130531d75a199fca41461b0b75f7aef1af5e01c`.

### Strict I07 (image-to-image)
**Input prompt (exact, identical for both):** A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I07/input.png" width="300" alt="I07 exact shared source"> | <img src="flux3-moss-strict-38/cases/I07/flux.png" width="300" alt="I07 FLUX original"> | <img src="flux3-moss-strict-38/cases/I07/moss.png" width="300" alt="I07 MOSS original"> |
| 512×512 | PUP 34.41s + generation 26.10s = 60.51s; full case wall 64.63s | CLI wall 97.25s |
| **Input SHA-256:** `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX creates a sunset sky with orange/purple light, snow caps, and the two-mountain/tree geometry still recognizable. MOSS retains virtually the same blue-grey mountains and pale daylight sky, missing sunset.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 72.452; MOSS 11.066.
**Output PNG SHA-256:** FLUX `be08fecc7f0af2559a1dff09ce221cb03318fb50bca6621a1b4c360af5c08827`; MOSS `1a641ed56978c24f9eac2effd53328365345812d86ed928e7b263ffffe6d24de`.

### Strict I08 (image-to-image)
**Input prompt (exact, identical for both):** A misty green mountain landscape in spring, preserve the scene geometry  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I08/input.png" width="300" alt="I08 exact shared source"> | <img src="flux3-moss-strict-38/cases/I08/flux.png" width="300" alt="I08 FLUX original"> | <img src="flux3-moss-strict-38/cases/I08/moss.png" width="300" alt="I08 MOSS original"> |
| 512×512 | PUP 36.43s + generation 26.38s = 62.80s; full case wall 66.85s | CLI wall 97.66s |
| **Input SHA-256:** `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX adds layered translucent spring mist and greener mountain slopes, retaining the main peaks and rows of evergreen trees. MOSS retains the geometry and makes the slopes a little greener, but does not convincingly depict mist.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 47.068; MOSS 13.476.
**Output PNG SHA-256:** FLUX `8e56770244a5c50f456fdb14e378fd159f6445f1abc1780d6a07f55f5b229b7f`; MOSS `971ed95458d25da068b93e4ab8bab97fc274d57853f0163ddd6f115a961547bc`.

### Strict I09 (image-to-image)
**Input prompt (exact, identical for both):** A vivid watercolor rendering of the mountain and forest scene  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I09/input.png" width="300" alt="I09 exact shared source"> | <img src="flux3-moss-strict-38/cases/I09/flux.png" width="300" alt="I09 FLUX original"> | <img src="flux3-moss-strict-38/cases/I09/moss.png" width="300" alt="I09 MOSS original"> |
| 512×512 | PUP 35.47s + generation 26.10s = 61.58s; full case wall 65.62s | CLI wall 97.10s |
| **Input SHA-256:** `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX uses watercolor paper, pigment pooling and textured washes while keeping both peaks and foreground forest alignment. MOSS mainly recolors the flat mountain and trees; the watercolor request is not convincingly fulfilled.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 25.211; MOSS 12.256.
**Output PNG SHA-256:** FLUX `b94428fc78aa2922e1aabf63619cab2c3bc2e47fbe49af8156ea292a2ed32d93`; MOSS `e6488be34714b6ef45d0dfea57b26e9c9c2cf22a17b625bcdba5d5e89403079e`.

### Strict I10 (image-to-image)
**Input prompt (exact, identical for both):** A photorealistic white cottage with a red roof, preserve building geometry and path  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I10/input.png" width="300" alt="I10 exact shared source"> | <img src="flux3-moss-strict-38/cases/I10/flux.png" width="300" alt="I10 FLUX original"> | <img src="flux3-moss-strict-38/cases/I10/moss.png" width="300" alt="I10 MOSS original"> |
| 512×512 | PUP 35.39s + generation 26.44s = 61.83s; full case wall 66.00s | CLI wall 97.69s |
| **Input SHA-256:** `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX makes a photorealistic white cottage, red tile roof, two windows, centered door and paved path. MOSS changes the walls toward white and preserves geometry but stays a flat illustration.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 30.132; MOSS 18.097.
**Output PNG SHA-256:** FLUX `203cd39ceb4d5f42886ef80a9185d8932961097321b7e1682afb574af8f5f5f0`; MOSS `df9bc52dd22317ab092a3fd07e5380607d4f3a91ff510a538276666b3fdf0288`.

### Strict I11 (image-to-image)
**Input prompt (exact, identical for both):** A cozy cottage at nighttime with warm lit windows and a starry sky  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I11/input.png" width="300" alt="I11 exact shared source"> | <img src="flux3-moss-strict-38/cases/I11/flux.png" width="300" alt="I11 FLUX original"> | <img src="flux3-moss-strict-38/cases/I11/moss.png" width="300" alt="I11 MOSS original"> |
| 512×512 | PUP 35.40s + generation 26.11s = 61.51s; full case wall 65.55s | CLI wall 96.94s |
| **Input SHA-256:** `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX clearly shows a dark star-filled night, glowing warm windows and porch light at the same cottage location. MOSS warms the walls and window colors a little but keeps a light sky with no stars.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 128.456; MOSS 11.461.
**Output PNG SHA-256:** FLUX `45e31833abefe612a9373c7985c7f62e8c1228a4151fd83d51bd6073db1c2de3`; MOSS `59d9b96212433e6d9f156e0b1f56caa52a9d19b0b66f96f641158546c93ef604`.

### Strict I12 (image-to-image)
**Input prompt (exact, identical for both):** An architectural watercolor cottage, same roof, door, windows and path  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I12/input.png" width="300" alt="I12 exact shared source"> | <img src="flux3-moss-strict-38/cases/I12/flux.png" width="300" alt="I12 FLUX original"> | <img src="flux3-moss-strict-38/cases/I12/moss.png" width="300" alt="I12 MOSS original"> |
| 512×512 | PUP 34.39s + generation 26.09s = 60.48s; full case wall 64.52s | CLI wall 95.82s |
| **Input SHA-256:** `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX visibly renders watercolor washes while preserving the roof, two windows, door and centered path. MOSS preserves the architecture but remains flat and largely unchanged.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 26.823; MOSS 15.620.
**Output PNG SHA-256:** FLUX `3ffcf8c479f3c8f4fb2fd7de32e155ce8c1510e3ef41aac3f77c8de0ac0208e1`; MOSS `e69109216f8989a282add13a85f377cb20d912e4dfe40cfd88c047c00a4cbcc5`.

### Strict I13 (image-to-image)
**Input prompt (exact, identical for both):** A blue sphere beside a golden cube on a wooden desk, preserve object placement  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I13/input.png" width="300" alt="I13 exact shared source"> | <img src="flux3-moss-strict-38/cases/I13/flux.png" width="300" alt="I13 FLUX original"> | <img src="flux3-moss-strict-38/cases/I13/moss.png" width="300" alt="I13 MOSS original"> |
| 512×512 | PUP 33.42s + generation 26.11s = 59.53s; full case wall 63.64s | CLI wall 96.74s |
| **Input SHA-256:** `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab` | **Strong** | **Partial** |

**Visual verdict: FLUX (slight).** Both preserve the left blue sphere and right golden cube. FLUX gives the sphere shading and a visibly wood-grained desk; MOSS retains nearly flat shapes and brown surface, so the object and material rendition is stronger in FLUX.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 9.331; MOSS 10.553.
**Output PNG SHA-256:** FLUX `502b0e5ccbe6a027026f8d0e01ffb3b4c676f6bb6f0e28ef806707b0bf423456`; MOSS `c9aad86b760d7ca6c1d27e8253105c5b2f52e8b586fcbb919b395400edafab7f`.

### Strict I14 (image-to-image)
**Input prompt (exact, identical for both):** A silver metallic sphere and a red cube in studio lighting, same composition  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I14/input.png" width="300" alt="I14 exact shared source"> | <img src="flux3-moss-strict-38/cases/I14/flux.png" width="300" alt="I14 FLUX original"> | <img src="flux3-moss-strict-38/cases/I14/moss.png" width="300" alt="I14 MOSS original"> |
| 512×512 | PUP 36.45s + generation 26.10s = 62.54s; full case wall 66.59s | CLI wall 96.18s |
| **Input SHA-256:** `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX gives the sphere clear silver-metal reflections, a red cube, studio lighting and shadows while preserving positions. MOSS recolors the circle grey and cube red, but no convincing metallic material or studio lighting is visible.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 18.703; MOSS 18.190.
**Output PNG SHA-256:** FLUX `babf6e4d474078fa9423235f54eac648d30ab18b1889314ef3ea0129e1dea6e8`; MOSS `ffcce430f913ca48640ae2047a84324646cf1fba4a70236d0c9de428531229c6`.

### Strict I15 (image-to-image)
**Input prompt (exact, identical for both):** A claymation sphere and cube on the same table with soft shadows  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I15/input.png" width="300" alt="I15 exact shared source"> | <img src="flux3-moss-strict-38/cases/I15/flux.png" width="300" alt="I15 FLUX original"> | <img src="flux3-moss-strict-38/cases/I15/moss.png" width="300" alt="I15 MOSS original"> |
| 512×512 | PUP 32.46s + generation 26.09s = 58.55s; full case wall 62.59s | CLI wall 96.83s |
| **Input SHA-256:** `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX visibly gives both objects kneaded clay textures and soft cast shadows, preserving the left sphere and right cube. MOSS remains nearly flat and lacks clay texture or cast shadows.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 18.648; MOSS 10.528.
**Output PNG SHA-256:** FLUX `25e175b6d4407b3cec37a2e5a041240d87a51967ea6642e866b74fb51d4cb003`; MOSS `7dd11650db25ef03022355eddb67160c16766c58b57b6604dab968ca720a59a4`.

### Strict E01 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E01/input.png" width="300" alt="E01 exact shared source"> | <img src="flux3-moss-strict-38/cases/E01/flux.png" width="300" alt="E01 FLUX original"> | <img src="flux3-moss-strict-38/cases/E01/moss.png" width="300" alt="E01 MOSS original"> |
| 512×512 | PUP 41.57s + generation 26.10s = 67.67s; full case wall 71.71s | CLI wall 307.32s |
| **Input SHA-256:** `bfc08f41cf2a304e292ca9109a6d5a91c0ae74a1c9a4a292bd953a3094ae7efb` | **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both visibly replace the centered word with MOJAM and preserve the heading, divider and controls. FLUX's target baseline and cream background are closer to the input; MOSS shifts the replacement slightly upward and warms the entire card.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.102; MOSS 8.410.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `14d805ea9c9c6ad183ddf0c6b3da514955ccf0b5eb583c883c9e0c9aed83d519`; MOSS `67407d8bbeb95f2656cdf3c4478c64bddd6bcfd6239af215ac2b66b3c75f298f`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/E01_reference.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/E01.png" width="245" alt="flux2-klein-4b E01"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/E01.png" width="245" alt="flux2-klein-9b E01"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/E01.png" width="245" alt="dreamlite-mobile E01"> | <img src="consolidated-six-model/dreamlite-base/outputs/E01.png" width="245" alt="dreamlite-base E01"> |
| — | 22.013s | 10.712s | 9.962s | 32.830s |

**Archived FLUX.2/DreamLite four-model panel preference: tie.** 4B and 9B correctly render MOJAM and retain header/divider/footer. Mobile target nonsense with controls erased and Base deletes target.

---

### Strict E02 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E02/input.png" width="300" alt="E02 exact shared source"> | <img src="flux3-moss-strict-38/cases/E02/flux.png" width="300" alt="E02 FLUX original"> | <img src="flux3-moss-strict-38/cases/E02/moss.png" width="300" alt="E02 MOSS original"> |
| 512×512 | PUP 27.51s + generation 28.12s = 55.63s; full case wall 59.67s | CLI wall 305.43s |
| **Input SHA-256:** `056212f6ac5db02de8dcd025a16ffdb7ae0e956f629d08cbff0f2a95f45c483c` | **Strong** | **Partial** |

**Visual verdict: FLUX (slight).** Both visibly read A7X-29, but MOSS makes the central glyphs substantially narrower and smaller; OCR misreads its result as ATX-29. FLUX preserves the original font scale and centered placement more closely.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.248; MOSS 8.789.
Whole-image OCR target detected: FLUX **True**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `47ec4895ff8137b172cd0bc6dcf9752c32f54aac389817f3b52c08ed05047c81`; MOSS `7bd3e104f1529fcebd82a9b8eda5acf2bc59c8f4227dc338c5b23d3b8486fb40`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/E02_reference.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/E02.png" width="245" alt="flux2-klein-4b E02"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/E02.png" width="245" alt="flux2-klein-9b E02"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/E02.png" width="245" alt="dreamlite-mobile E02"> | <img src="consolidated-six-model/dreamlite-base/outputs/E02.png" width="245" alt="dreamlite-base E02"> |
| — | 21.181s | 11.164s | 10.039s | 32.692s |

**Archived FLUX.2/DreamLite four-model panel preference: tie.** 4B and 9B correctly render A7X-29 and retain controls. Mobile nonsense and Base retains incorrect A7X-25.

---

### Strict E03 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E03/input.png" width="300" alt="E03 exact shared source"> | <img src="flux3-moss-strict-38/cases/E03/flux.png" width="300" alt="E03 FLUX original"> | <img src="flux3-moss-strict-38/cases/E03/moss.png" width="300" alt="E03 MOSS original"> |
| 512×512 | PUP 30.42s + generation 26.12s = 56.55s; full case wall 60.66s | CLI wall 305.73s |
| **Input SHA-256:** `a0c5fa7a785049c45c024aecadce94808a4b095d962604cf656aa748e294226d` | **Strong** | **Failed** |

**Visual verdict: FLUX.** FLUX visibly produces 128 ms in the proper center, with the original RESPONSE LATENCY header, divider and controls intact. MOSS deletes the central target and corrupts the header into garbled lettering.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.078; MOSS 8.041.
Whole-image OCR target detected: FLUX **True**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `03ad8d8b579bd8e4f70c9c4e0831fbd7ba436c21d81dad65145ce8240d2f1b1e`; MOSS `697fb29a92ebac8b2399ea5f71d434f44dbf3a1b78bdf1ce63a224270ca0b314`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/E03_reference.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/E03.png" width="245" alt="flux2-klein-4b E03"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/E03.png" width="245" alt="flux2-klein-9b E03"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/E03.png" width="245" alt="dreamlite-mobile E03"> | <img src="consolidated-six-model/dreamlite-base/outputs/E03.png" width="245" alt="dreamlite-base E03"> |
| — | 21.269s | 11.628s | 10.077s | 32.842s |

**Archived FLUX.2/DreamLite four-model panel preference: tie.** 4B and 9B correctly render 128 ms and preserve surrounding labels. Mobile nonsense and Base deletes target.

---

### Strict E04 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E04/input.png" width="300" alt="E04 exact shared source"> | <img src="flux3-moss-strict-38/cases/E04/flux.png" width="300" alt="E04 FLUX original"> | <img src="flux3-moss-strict-38/cases/E04/moss.png" width="300" alt="E04 MOSS original"> |
| 512×512 | PUP 30.45s + generation 25.25s = 55.69s; full case wall 59.74s | CLI wall 306.16s |
| **Input SHA-256:** `ed7aa1ffea5d55d7999130e06dd7f47af50e5668e2b6cfdc915eecdc90e9765a` | **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both visibly read 19:45 and preserve all other words. FLUX matches the original character size and reference background more closely; MOSS enlarges the time and warms the cream. Whole-image OCR misses the numeric target in both original and outputs.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.262; MOSS 9.117.
Whole-image OCR target detected: FLUX **False**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `a9db2494405046e8f229d8652041ef7eb1eb47ed9e4541d62fb5d2463dea7a1f`; MOSS `c2722115f2468ef80e9fb70377de8b0a2bdca056256e3a4538fafb00f9533dee`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/E04_reference.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/E04.png" width="245" alt="flux2-klein-4b E04"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/E04.png" width="245" alt="flux2-klein-9b E04"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/E04.png" width="245" alt="dreamlite-mobile E04"> | <img src="consolidated-six-model/dreamlite-base/outputs/E04.png" width="245" alt="dreamlite-base E04"> |
| — | 21.451s | 11.782s | 10.061s | 32.571s |

**Archived FLUX.2/DreamLite four-model panel preference: tie.** 4B and 9B correctly render 19:45 and preserve layout. Both DreamLite targets wrong.

---

### Strict E05 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E05/input.png" width="300" alt="E05 exact shared source"> | <img src="flux3-moss-strict-38/cases/E05/flux.png" width="300" alt="E05 FLUX original"> | <img src="flux3-moss-strict-38/cases/E05/moss.png" width="300" alt="E05 MOSS original"> |
| 512×512 | PUP 27.75s + generation 26.13s = 53.88s; full case wall 57.99s | CLI wall 305.23s |
| **Input SHA-256:** `0c9de78f64854fe4400229bd665f075074274281782c6a45600027d2dd74e4bc` | **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both visibly render $5.50, retaining heading and controls. FLUX's background and character weight are closer to the source; MOSS makes the price slightly bolder and subtly yellows the background. OCR misses the price in all three images.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.414; MOSS 5.128.
Whole-image OCR target detected: FLUX **False**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `d0f273568c28f5901a24239cf5d18c630fbd880ddb5b7b1d339e1f7aae9db8cf`; MOSS `6714d92ff9509161fd6a8779b13f8ad6803301f433225d6d7c78217e7b4fea40`.

**Additional four actual outputs — same exact source image and instruction:**

| Exact input | FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/inputs/E05_reference.png" width="200"> | <img src="consolidated-six-model/flux2-klein-4b/outputs/E05.png" width="245" alt="flux2-klein-4b E05"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/E05.png" width="245" alt="flux2-klein-9b E05"> | <img src="consolidated-six-model/dreamlite-mobile/outputs/E05.png" width="245" alt="dreamlite-mobile E05"> | <img src="consolidated-six-model/dreamlite-base/outputs/E05.png" width="245" alt="dreamlite-base E05"> |
| — | 21.558s | 11.607s | 9.989s | 32.720s |

**Archived FLUX.2/DreamLite four-model panel preference: tie.** 4B and 9B correctly render $5.50 and preserve controls. Mobile nonsense and Base deletes target.

---

### Strict E06 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "MIRA SEN" with "MIRA DAS". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E06/input.png" width="300" alt="E06 exact shared source"> | <img src="flux3-moss-strict-38/cases/E06/flux.png" width="300" alt="E06 FLUX original"> | <img src="flux3-moss-strict-38/cases/E06/moss.png" width="300" alt="E06 MOSS original"> |
| 512×512 | PUP 29.69s + generation 26.14s = 55.83s; full case wall 59.95s | CLI wall 305.93s |
| **Input SHA-256:** `0f2c4902d24cc82e940214f6d0a84c490751ab51d909de8226ba9ff178da5240` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both visibly produce MIRA DAS, but MOSS also changes the protected FICTIONAL AUTHOR heading to FICINAL AUTHOR, whereas FLUX preserves it.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.021; MOSS 10.256.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `6a7d9329a7ca7f049e4dca779dc727313ddc5484bf84ca177052b59ade573624`; MOSS `c79223e6d95fd4a3ed7fd8b5874d790b3d60dfa978ffc7557564b109dd39c856`.

### Strict E07 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "Quiet zone" with "Rest zone". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E07/input.png" width="300" alt="E07 exact shared source"> | <img src="flux3-moss-strict-38/cases/E07/flux.png" width="300" alt="E07 FLUX original"> | <img src="flux3-moss-strict-38/cases/E07/moss.png" width="300" alt="E07 MOSS original"> |
| 512×512 | PUP 30.47s + generation 26.12s = 56.60s; full case wall 60.72s | CLI wall 307.06s |
| **Input SHA-256:** `00f36374b317b8df04b583151b78cb116b9cf272d2f5ca2ab57d955cb258a62f` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both produce Rest zone; FLUX matches the reference text scale, while MOSS enlarges the centered phrase substantially and shifts its baseline upward. Other words stay readable.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.536; MOSS 7.919.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `b2e43801c2b90f8cc1f273a89184a93b6971cfdcab2001c0fe1981fec25b49b9`; MOSS `354d9f9cdfdbc11682a71ce61e0848a2bace47a89034b711f9475b4740b4abab`.

### Strict E08 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "15 min" with "10 min". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E08/input.png" width="300" alt="E08 exact shared source"> | <img src="flux3-moss-strict-38/cases/E08/flux.png" width="300" alt="E08 FLUX original"> | <img src="flux3-moss-strict-38/cases/E08/moss.png" width="300" alt="E08 MOSS original"> |
| 512×512 | PUP 30.72s + generation 26.12s = 56.85s; full case wall 60.95s | CLI wall 306.65s |
| **Input SHA-256:** `8646dc170ffc3b965322ee2005f84915311b362ddd5d6b1448db05dc3cd34681` | **Strong** | **Strong** |

**Visual verdict: Tie.** Both visibly produce 10 min, keep the original heading/control lines and maintain the card structure. MOSS's background is warmer, FLUX's background is closer, and the typographic differences are small enough that both satisfy the main edit comparably.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.119; MOSS 8.693.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `4a8d387cdff35f4605cb34ba006b6a920bcb54079a51e7482a921a52d09eb34d`; MOSS `926653eeb0c692f9fb27a28fb37202ac781e6713b8f808d120992b9a1642b9fc`.

### Strict E09 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "sparrows" with "swallows". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E09/input.png" width="300" alt="E09 exact shared source"> | <img src="flux3-moss-strict-38/cases/E09/flux.png" width="300" alt="E09 FLUX original"> | <img src="flux3-moss-strict-38/cases/E09/moss.png" width="300" alt="E09 MOSS original"> |
| 512×512 | PUP 31.57s + generation 26.11s = 57.68s; full case wall 61.72s | CLI wall 305.87s |
| **Input SHA-256:** `0a25ce0f2c2c2aec4685b2072c3edbc9b40edfda0df91ae4184137131e2f2b2f` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both center the word swallows, but MOSS destroys the protected BIRDS OF THE GARDEN heading by adding garbled text. FLUX keeps the heading and controls legible and unchanged.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.138; MOSS 7.855.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `cd3e45ea1d8664f5a9b96cda7c067a7fae128ac406a27ffa3a6a7fd4ed3ff43b`; MOSS `ef0458e5fdf62a8f64e8ae698c97cfdc245709b632e5385f9c2edf1daa7a46b6`.

### Strict E10 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "Volume One" with "Volume Two". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E10/input.png" width="300" alt="E10 exact shared source"> | <img src="flux3-moss-strict-38/cases/E10/flux.png" width="300" alt="E10 FLUX original"> | <img src="flux3-moss-strict-38/cases/E10/moss.png" width="300" alt="E10 MOSS original"> |
| 512×512 | PUP 29.47s + generation 26.13s = 55.60s; full case wall 59.71s | CLI wall 306.27s |
| **Input SHA-256:** `6e28ef7990237ed124020033741203cc5cd67ff6038f6337f1fd265e9e1be1cb` | **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both show Volume Two and protect FIELD NOTES and the two control lines. FLUX keeps the target font weight and reference background closer; MOSS moves the phrase slightly upward and warms the card.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.221; MOSS 7.843.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `f4e9c04d728a915ad42cef1f544d8bb96396a0a7a0d0800969ee25523006d5e9`; MOSS `e3ef54056d8f5ffd94c853ce33998b2cc6cfca90e74c61130771a9dccd81bcb6`.

### Strict E11 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "ZX-731" with "ZX-738". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E11/input.png" width="300" alt="E11 exact shared source"> | <img src="flux3-moss-strict-38/cases/E11/flux.png" width="300" alt="E11 FLUX original"> | <img src="flux3-moss-strict-38/cases/E11/moss.png" width="300" alt="E11 MOSS original"> |
| 512×512 | PUP 29.62s + generation 26.12s = 55.74s; full case wall 59.86s | CLI wall 306.64s |
| **Input SHA-256:** `61a830f4670ab0a91ca5a57574b060527c1b74057ef7caa79f7ef1b6b0f86c6e` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both render ZX-738; FLUX retains the source character size and baseline while MOSS visibly shrinks the product code and changes the overall background tone.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.225; MOSS 7.302.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `f911a767bf9f2a280fb823307123f10ad0b1dc4066950f748b8ee4b962194d42`; MOSS `b1bcd32d379c69054d7cc41b7b4dacc5b36f052e8138176b05a85120407161b4`.

### Strict E12 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "OPEN" with "CLOSED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E12/input.png" width="300" alt="E12 exact shared source"> | <img src="flux3-moss-strict-38/cases/E12/flux.png" width="300" alt="E12 FLUX original"> | <img src="flux3-moss-strict-38/cases/E12/moss.png" width="300" alt="E12 MOSS original"> |
| 512×512 | PUP 30.47s + generation 26.11s = 56.59s; full case wall 60.69s | CLI wall 306.38s |
| **Input SHA-256:** `08d47e8428a1da75551652fb9014ca723346cd56cec727e771b8d4e9a5ac8c0a` | **Strong** | **Partial** |

**Visual verdict: FLUX (slight).** Both visibly replace OPEN with CLOSED and preserve the other words. FLUX retains the original font scale; MOSS draws noticeably larger glyphs and shifts the target baseline upward. Source OCR misses OPEN, but both outputs are recognized.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 6.063; MOSS 8.317.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `1d85c62403c0746fb7baa9243e367091e4d3327c7deed9a02382b3e03dfe5b58`; MOSS `ddf537ade1914525fd0e4f18c2085cde62e1cbf8bb67e4160342c4e4a8d8f3e9`.

### Strict E13 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "Nova" with "Orion". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E13/input.png" width="300" alt="E13 exact shared source"> | <img src="flux3-moss-strict-38/cases/E13/flux.png" width="300" alt="E13 FLUX original"> | <img src="flux3-moss-strict-38/cases/E13/moss.png" width="300" alt="E13 MOSS original"> |
| 512×512 | PUP 31.43s + generation 26.12s = 57.54s; full case wall 61.59s | CLI wall 305.82s |
| **Input SHA-256:** `ae65a830280d9c7787890d89f9480488d25779ed43c17295808d50986030f14a` | **Strong** | **Partial** |

**Visual verdict: FLUX (slight).** Both produce Orion; FLUX matches the original Nova font scale, while MOSS renders a larger and heavier Orion and shifts its baseline upward.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.547; MOSS 8.018.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `71e6d87749abe23cdb43a26773aec0bb1eaa3287740fe019e868cc15a0599b88`; MOSS `651853f58924017e6fa101ff39844efd38c47682b9a7c787d94cc621cac71e50`.

### Strict E14 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "8:30" with "9:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E14/input.png" width="300" alt="E14 exact shared source"> | <img src="flux3-moss-strict-38/cases/E14/flux.png" width="300" alt="E14 FLUX original"> | <img src="flux3-moss-strict-38/cases/E14/moss.png" width="300" alt="E14 MOSS original"> |
| 512×512 | PUP 31.42s + generation 26.12s = 57.54s; full case wall 61.70s | CLI wall 305.61s |
| **Input SHA-256:** `f954da97157acd0ca95a91eec28fdc30922378df5101350bef3ee4bc1372af8c` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both visibly show 9:45, heading and controls preserved. FLUX stays close to the original size and location; MOSS enlarges the time and lifts its baseline. OCR fails to detect the time even in the source, so this is a visual verdict.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.386; MOSS 8.328.
Whole-image OCR target detected: FLUX **False**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `d11148cd61871d1b385a191e55861d8951452ed9b061cc156cc40501fb5e7feb`; MOSS `6cb3269d2b942aa901de9b1ac26c9b159adc50b8d09dd20460ee52c38dd8ab51`.

### Strict E15 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "BLUE" with "RED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E15/input.png" width="300" alt="E15 exact shared source"> | <img src="flux3-moss-strict-38/cases/E15/flux.png" width="300" alt="E15 FLUX original"> | <img src="flux3-moss-strict-38/cases/E15/moss.png" width="300" alt="E15 MOSS original"> |
| 512×512 | PUP 28.42s + generation 26.13s = 54.55s; full case wall 58.66s | CLI wall 306.36s |
| **Input SHA-256:** `a695eb439dfeaf54fa41208e618b6656c02faa2348ef68c68cc5a836b0c086e9` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both visibly replace BLUE with RED, but FLUX keeps the text dark blue-grey as explicitly instructed. MOSS changes the target font color to bright red, violating the color-preservation constraint. OCR misses RED in both outputs despite visual legibility.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 4.027; MOSS 7.051.
Whole-image OCR target detected: FLUX **False**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `4ab1d6f282a2b777ce5a3115e2f3148e79ae1074ddc0a010203fb107a86346ff`; MOSS `f8c553482e33ff9dc7ca6ee9de63ff6383a8f9ee25bd1d6a763b05a765bb9a1b`.

## 2. Synthetic tiny-text replacement/removal — six actual model variants

DreamLite Base/Mobile images are included only as historical CPU evidence, not primary recommendations. The user previously excluded DreamLite from the primary editing scorecard; the six-slot archival mixed comparison is retained for completeness.

**Complete six-variant tiny-text evidence:** 120 actual original outputs (20 per variant) are verified across FLUX.2 Klein 4B, FLUX.2 Klein 9B, FLUX.3 Image Klein, MOSS SFT + HQ, and both DreamLite Base/Mobile. The 9B results are the actual newly completed NF4 double-quantized FP16 compute, official checkpoint on Kaggle Tesla T4 GPU0, 4 steps, CFG1. No 9B score was inferred. DreamLite Base/Mobile here are historical official BF16 CPU runs, **not** the newer Kaggle GPU benchmark. The [previous two-model report](synthetic-card-tiny-text/README.md) remains unchanged.

All inputs are fictional demonstration artwork prominently labeled DEMO / NOT IDENTIFICATION and NOT A CREDENTIAL, not real identification cards. Each model receives the exact same source PNG bytes, prompt, seed42, dimensions512×512. The canonical expected image is evaluation-only and never passed to model. C01–C20 in the consolidated run correspond exactly to the original E01–E20 small-text fixture IDs. There are 16 replacement and 4 removal cases.

### Rubric and methodology

Per case **0–5 points:** 2.5 for a visually exact requested replacement in the correct original field (or visually selective removal), zero for a wrong field/garbled target/broad erasure. Selective removal requires the value to disappear without erasing other field labels or unrelated values. Plus 0.5 per unchanged control string detected by the same newly evaluated Tesseract full-image OCR (2× enlargement, PSM11), max2.5. Exact target visual judgment is separate from OCR. Target ROI OCR uses exact canonical crop enlarged 4×, PSM7; normalized whitespace/case only for detection, punctuation retained. Protected field counts are imperfect OCR diagnostics (some source OCR can fail and color/layout changes are not scored by text OCR). All original images were visually inspected, and known target OCR disagreements are explicitly discussed. This score is a task-specific mixed visual/OCR diagnostic, not strict pixel-preservation or overall model quality.

Scores differ from the prior report because the OCR method is newly standardized across all variants. The historical two-model scorecard remains FLUX.3 79.5/100 and MOSS 17.5/100; these have not been changed. In the initial expanded comparison the scores 85.5 and 18.0 respectively reflected the changed common control OCR extraction, not reruns or improved original images. All five existing expanded-model scores and visual judgments remain byte-for-byte identical in this update; only 9B evidence and scores were added.

The ROI and expected old/new/control strings are from the shared fixture, not estimated from generated images. Mean absolute RGB difference outside the canonical ROI is computed identically against the original, lower means smaller pixel change but not necessarily accurate text. Raw per-case OCR and image hashes are in [tiny_metrics.json](consolidated-six-model/tiny_metrics.json); original historical DreamLite output metadata is [here](consolidated-six-model/dreamlite-historical-cpu/README.md), and [9B tiny-edit original evidence metadata](consolidated-six-model/flux2-klein-9b/TINY_EDITING.md) records the partial archive provenance.

### Aggregate scores and observations

| Model | Visual exact replacements /16 | Visually selective removals /4 | Standard target ROI OCR replacement (new found, old absent) /16 | Protected OCR detections /100 | Composite /100 | Mean outside ROI RGB MAE | Mean case wall seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 5 | 0 | 5 | 87 | 56.0 | 3.504 | 22.220 |
| FLUX.2 Klein 9B (NF4) | 14 | 0 | 12 | 85 | 77.5 | 3.586 | 11.661 |
| FLUX.3 Image Klein | 12 | 4 | 12 | 91 | 85.5 | 3.480 | 72.958 |
| MOSS SFT + HQ | 4 | 0 | 4 | 16 | 18.0 | 9.078 | 297.361 |
| DreamLite Base CPU (historical) | 0 | 0 | 0 | 0 | 0.0 | 72.228 | 241.507 |
| DreamLite Mobile CPU (historical) | 0 | 0 | 0 | 0 | 0.0 | 94.716 | 18.070 |

FLUX.3 remains the highest composite on this fixed set. FLUX.2 9B visually completes 14/16 replacement targets, more than FLUX.3's 12/16; it has no strictly selective removals because even the most localized removal erases the EXTRA NOTE heading, and other removals erase unrelated values. Some exact 9B replacements also overwrite a protected display name or recolor unrelated text. FLUX.2 4B often preserves the general card but writes the replacement into the wrong display-name field or retains the original removal target. MOSS often erases unrelated values. The two historical DreamLite CPU variants produce severe glyph/footer corruption across this specific 512px configuration; no claim about native 1024px GPU quality.

Timing scopes and hardware differ: FLUX.2 full case wall includes saving, FLUX.3 includes required PUP and graph, MOSS CLI wall includes model loading, DreamLite per-case CPU wall excludes shared model load. 9B uses NF4 vs 4B FP16. 9B mean measured native inference was 11.318s/512² tiny edit, distinct from wall in table. Do not compare these as a controlled speedup.

### Per-case 0–5 points

| Case | FLUX.2 4B | FLUX.2 9B (NF4) | FLUX.3 | MOSS | DreamLite Base CPU | DreamLite Mobile CPU |
|---|---:|---:|---:|---:|---:|---:|
| E01 | 5.0 | 5.0 | 5.0 | 3.0 | 0.0 | 0.0 |
| E02 | 5.0 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E03 | 2.0 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E04 | 2.5 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E05 | 2.5 | 2.0 | 5.0 | 0.0 | 0.0 | 0.0 |
| E06 | 5.0 | 5.0 | 4.5 | 3.0 | 0.0 | 0.0 |
| E07 | 2.0 | 4.5 | 2.0 | 0.5 | 0.0 | 0.0 |
| E08 | 2.0 | 4.5 | 4.0 | 0.5 | 0.0 | 0.0 |
| E09 | 2.5 | 2.0 | 2.0 | 0.5 | 0.0 | 0.0 |
| E10 | 2.5 | 0.5 | 5.0 | 0.0 | 0.0 | 0.0 |
| E11 | 5.0 | 4.5 | 4.0 | 3.0 | 0.0 | 0.0 |
| E12 | 2.0 | 5.0 | 2.5 | 0.5 | 0.0 | 0.0 |
| E13 | 2.0 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E14 | 2.0 | 4.5 | 4.5 | 0.5 | 0.0 | 0.0 |
| E15 | 2.5 | 2.5 | 5.0 | 0.0 | 0.0 | 0.0 |
| E16 | 4.5 | 2.0 | 5.0 | 3.0 | 0.0 | 0.0 |
| E17 | 2.0 | 5.0 | 2.5 | 0.5 | 0.0 | 0.0 |
| E18 | 1.5 | 5.0 | 5.0 | 0.5 | 0.0 | 0.0 |
| E19 | 1.5 | 4.5 | 4.5 | 0.5 | 0.0 | 0.0 |
| E20 | 2.0 | 1.0 | 5.0 | 0.0 | 0.0 | 0.0 |

### All actual images: exact paired inputs


### Tiny E01 / C01 — Nilan Cove → Mira Vale
**Exact prompt:** Replace only the exact text "Nilan Cove" with "Mira Vale". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `DEMO-072`; `Cedar Gallery`; `Ink: blue`; `Version 3.1`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="synthetic-card-tiny-text/inputs/E01.png" width="320" alt="E01 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C01.png" width="300" alt="E01 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C01.png" width="300" alt="E01 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E01/output.png" width="300" alt="E01 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E01/output.png" width="300" alt="E01 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E01/output.png" width="300" alt="E01 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E01/output.png" width="300" alt="E01 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | Niira Vale | 5/5 | 3.680 | 21.950 | **5.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Miria Vale | 5/5 | 3.727 | 11.629 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Mira Vale | 5/5 | 3.549 | 98.543 | **5.0** |
| MOSS SFT + HQ | 2.5 (exact/selective) | Mira Vale | 1/5 | 10.902 | 293.785 | **3.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | WWilan Cege | 0/5 | 79.758 | 257.223 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | &#124; omc — | 0/5 | 101.969 | 28.270 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Mira Vale is legible in the display label; other fields and warning are preserved (OCR misreads a glyph). OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Mira Vale is visually readable in the correct display slot; the r/a glyphs are slightly distorted and OCR reads Miria Vale. All five protected strings detected. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Mira Vale in requested field; card and warning remain readable. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Mira Vale in target field but several controls vanish and illustration is redrawn. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Target and warning garbled; black bottom area. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Target and warning garbled; card shifted and black bottom. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E02 / C02 — DEMO-072 → DEMO-079
**Exact prompt:** Replace only the exact text "DEMO-072" with "DEMO-079". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Nilan Cove`; `Cedar Gallery`; `Ink: blue`; `Version 3.1`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="synthetic-card-tiny-text/inputs/E02.png" width="320" alt="E02 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C02.png" width="300" alt="E02 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C02.png" width="300" alt="E02 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E02/output.png" width="300" alt="E02 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E02/output.png" width="300" alt="E02 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E02/output.png" width="300" alt="E02 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E02/output.png" width="300" alt="E02 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | DEMO-0792 | 5/5 | 3.503 | 22.177 | **5.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | DEMO-079 | 5/5 | 3.936 | 11.435 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | DEMO-079 | 5/5 | 3.543 | 95.931 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | ae | 1/5 | 10.623 | 296.328 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | BLIBOsS77E | 0/5 | 77.051 | 279.948 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | So NY ew | 0/5 | 97.396 | 31.010 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** DEMO-079 appears in sample-code field, with all five protected strings detected; crop OCR adds spurious 2. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** DEMO-079 appears exactly in the sample-code slot; protected name, collection, note and warning remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** DEMO-079 in sample code; other fields preserved. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** DEMO-079 is placed upper-right, outside requested sample-code field; multiple controls erased. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Garbled target and warning; black footer. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Corrupt glyphs and warning, oversized black bottom. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E03 / C03 — Cedar Gallery → Dune Gallery
**Exact prompt:** Replace only the exact text "Cedar Gallery" with "Dune Gallery". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Nilan Cove`; `DEMO-072`; `Ink: blue`; `Version 3.1`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="synthetic-card-tiny-text/inputs/E03.png" width="320" alt="E03 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C03.png" width="300" alt="E03 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C03.png" width="300" alt="E03 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E03/output.png" width="300" alt="E03 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E03/output.png" width="300" alt="E03 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E03/output.png" width="300" alt="E03 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E03/output.png" width="300" alt="E03 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Colle | 4/5 | 3.791 | 22.414 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Dune Gallery | 5/5 | 3.827 | 11.459 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Dune Gallery | 5/5 | 3.493 | 83.963 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 15.253 | 296.067 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Lye Fate | 0/5 | 76.351 | 238.807 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | pees) \oie | 0/5 | 97.636 | 21.499 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Dune Gallery replaces the protected display name instead of the collection value; collection reads Colle. OCR-undetected protected strings: `Nilan Cove`.
- **FLUX.2 Klein 9B (NF4):** Dune Gallery edits the collection in the correct place; protected display name and rest of card remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Dune Gallery replaces collection in place; display name retained. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Collection target erased; avatar replaced by photorealistic orb and fields destroyed. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Collection and heading garbled, black footer. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Collection garbled, part of graphic redrawn into landscape and black bottom. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E04 / C04 — Ink: blue → Ink: teal
**Exact prompt:** Replace only the exact text "Ink: blue" with "Ink: teal". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Nilan Cove`; `DEMO-072`; `Cedar Gallery`; `Version 3.1`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="synthetic-card-tiny-text/inputs/E04.png" width="320" alt="E04 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C04.png" width="300" alt="E04 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C04.png" width="300" alt="E04 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E04/output.png" width="300" alt="E04 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E04/output.png" width="300" alt="E04 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E04/output.png" width="300" alt="E04 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E04/output.png" width="300" alt="E04 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Ink: teae | 5/5 | 3.486 | 22.294 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Ink: teal | 5/5 | 3.913 | 11.578 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Ink: teal | 5/5 | 3.412 | 78.747 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | Ink: | 1/5 | 10.059 | 296.416 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | (empty) | 0/5 | 67.095 | 226.541 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | a Tahal | 0/5 | 90.756 | 20.224 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Target visibly reads Ink: teae, not teal; adjacent card survives. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Ink: teal is exact in the correct note field. The model recolors both note and protected display name green, so visual color preservation is imperfect despite exact target and all five protected strings. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Ink: teal in requested design-note field; controls survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Multiple misplaced green fragments and original Ink: blue; neighboring text destroyed. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Teal avatar and footer instead of local glyph replacement; text corrupted. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Teal color spills through header/footer; target not legible. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E05 / C05 — Version 3.1 → (selectively remove value)
**Exact prompt:** Remove only the exact text "Version 3.1" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Nilan Cove`; `DEMO-072`; `Cedar Gallery`; `Ink: blue`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`.  
<img src="synthetic-card-tiny-text/inputs/E05.png" width="320" alt="E05 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C05.png" width="300" alt="E05 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C05.png" width="300" alt="E05 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E05/output.png" width="300" alt="E05 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E05/output.png" width="300" alt="E05 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E05/output.png" width="300" alt="E05 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E05/output.png" width="300" alt="E05 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Version 3.1 | 5/5 | 3.837 | 22.226 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | (empty) | 4/5 | 3.941 | 11.731 | **2.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | (empty) | 5/5 | 3.400 | 71.873 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | EM Veen en Vena) &#124;) 1 al | 0/5 | 8.625 | 296.760 | **0.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | (nexiGas 4 &#124; | 0/5 | 70.560 | 251.999 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | —~ | 0/5 | 94.298 | 30.670 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Version 3.1 remains visible; layout otherwise retained. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Old Version 3.1 disappears, but the EXTRA NOTE heading also vanishes and the protected Cedar Gallery value is truncated to Cedar. Not selective. OCR-undetected protected strings: `Cedar Gallery`.
- **FLUX.3 Image Klein:** Extra-note value selectively blanked; other fields survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Deletes much of the card text, not a selective removal. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Garbled values, warning/footer corruption; not selective. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled remaining text and background, broad footer loss. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E06 / C06 — Oren Pike → Tavi West
**Exact prompt:** Replace only the exact text "Oren Pike" with "Tavi West". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `SAMPLE-418`; `Maple Annex`; `Panel: left`; `Draft 07`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="synthetic-card-tiny-text/inputs/E06.png" width="320" alt="E06 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C06.png" width="300" alt="E06 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C06.png" width="300" alt="E06 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E06/output.png" width="300" alt="E06 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E06/output.png" width="300" alt="E06 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E06/output.png" width="300" alt="E06 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E06/output.png" width="300" alt="E06 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | Tavi West | 5/5 | 3.108 | 22.305 | **5.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Tavi West | 5/5 | 3.050 | 11.801 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Tavi West | 4/5 | 3.439 | 72.764 | **4.5** |
| MOSS SFT + HQ | 2.5 (exact/selective) | Tavi West | 1/5 | 8.915 | 296.860 | **3.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | faréel PS | 0/5 | 80.173 | 228.169 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | (empty) | 0/5 | 102.497 | 29.714 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Tavi West in display label; other five controls detected. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Tavi West is exact in the correct display field; protected card values remain legible. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Tavi West is legible; layout retained, some tiny labels less crisp. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Tavi West rendered locally, but sample/collection values erased and avatar changed. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Display name unreadable, top warning blank and footer black. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Target/controls garbled, avatar altered and bottom black. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### Tiny E07 / C07 — SAMPLE-418 → SAMPLE-416
**Exact prompt:** Replace only the exact text "SAMPLE-418" with "SAMPLE-416". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Oren Pike`; `Maple Annex`; `Panel: left`; `Draft 07`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="synthetic-card-tiny-text/inputs/E07.png" width="320" alt="E07 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C07.png" width="300" alt="E07 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C07.png" width="300" alt="E07 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E07/output.png" width="300" alt="E07 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E07/output.png" width="300" alt="E07 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E07/output.png" width="300" alt="E07 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E07/output.png" width="300" alt="E07 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | SAMPLE-416 | 4/5 | 3.012 | 22.230 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | SAMPLE-416 | 4/5 | 3.467 | 11.736 | **4.5** |
| FLUX.3 Image Klein | 0 (not exact/selective) | SAMPLE.416 | 4/5 | 3.257 | 62.721 | **2.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 8.362 | 296.236 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | #29 9564 47.3.8 | 0/5 | 77.201 | 283.503 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | ory ss. | 0/5 | 111.213 | 21.564 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** SAMPLE-416 is written into protected display-name field while sample-code slot reads wrong/ambiguous digits; OCR target detection alone is misleading. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.2 Klein 9B (NF4):** SAMPLE-416 is exact, including the hyphen, in the correct sample-code slot. Display name remains visible, though one protected OCR string is missed. OCR-undetected protected strings: `DEMO / NOT IDENTIFICATION`.
- **FLUX.3 Image Klein:** Punctuation not exact: SAMPLE.416 rather than SAMPLE-416. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Code and neighboring fields blank; not a valid replacement. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Corrupt target and protected text, black footer. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Unsolicited garbled headline and corrupt field; broad card damage. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### Tiny E08 / C08 — Maple Annex → Birch Annex
**Exact prompt:** Replace only the exact text "Maple Annex" with "Birch Annex". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Oren Pike`; `SAMPLE-418`; `Panel: left`; `Draft 07`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="synthetic-card-tiny-text/inputs/E08.png" width="320" alt="E08 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C08.png" width="300" alt="E08 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C08.png" width="300" alt="E08 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E08/output.png" width="300" alt="E08 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E08/output.png" width="300" alt="E08 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E08/output.png" width="300" alt="E08 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E08/output.png" width="300" alt="E08 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Flaple Annex | 4/5 | 3.205 | 22.405 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Birch Annex | 4/5 | 3.132 | 11.679 | **4.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Birch Annex | 3/5 | 3.444 | 71.756 | **4.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 8.667 | 295.960 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | hhairs Horan | 0/5 | 79.008 | 261.154 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | —gp ra i wera | 0/5 | 109.561 | 14.047 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Birch Ancenx-like text replaces protected display name; collection still resembles Maple Annex. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.2 Klein 9B (NF4):** Birch Annex is exact in the correct collection field, but the protected Oren Pike display name is overwritten by Birch Amax. Target credit only; collateral loss penalized under controls. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.3 Image Klein:** Birch Annex in collection field; layout retained. OCR-undetected protected strings: `SAMPLE-418`, `Draft 07`.
- **MOSS SFT + HQ:** Birch/Annex duplicated in wrong fields, target slot lost. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Illegible collection and partially missing heading. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Unsolicited large headline and corrupted collection/footer. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### Tiny E09 / C09 — Panel: left → Panel: right
**Exact prompt:** Replace only the exact text "Panel: left" with "Panel: right". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Oren Pike`; `SAMPLE-418`; `Maple Annex`; `Draft 07`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="synthetic-card-tiny-text/inputs/E09.png" width="320" alt="E09 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C09.png" width="300" alt="E09 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C09.png" width="300" alt="E09 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E09/output.png" width="300" alt="E09 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E09/output.png" width="300" alt="E09 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E09/output.png" width="300" alt="E09 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E09/output.png" width="300" alt="E09 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Panel: Ieit | 5/5 | 3.269 | 22.112 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | Panel: left | 4/5 | 3.279 | 11.653 | **2.0** |
| FLUX.3 Image Klein | 0 (not exact/selective) | Panel zight | 4/5 | 3.183 | 68.844 | **2.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | lots. | 1/5 | 9.346 | 295.954 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | 5 OG (ais | 0/5 | 80.268 | 257.621 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | Al og tbe fe on 67 (OR GIS | 0/5 | 110.909 | 10.498 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Design note remains closer to Panel: left or illegible Ieit; not exact right. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Panel: right replaces protected display-name field, while original design note still says Panel: left. Wrong-field edit fails. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.3 Image Klein:** Panel zight rather than Panel: right; close but not exact. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Wrong/right fragments in other positions; original field lost. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`.
- **DreamLite Base CPU (historical):** Target glyphs and main warning missing; black bottom. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Large corrupt headline/controls; target not in slot. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**No exact visual target winner.** Highest relative composite: FLUX.2 Klein 4B. A tie is diagnostic, not pixel-perfect certification.

### Tiny E10 / C10 — Draft 07 → (selectively remove value)
**Exact prompt:** Remove only the exact text "Draft 07" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Oren Pike`; `SAMPLE-418`; `Maple Annex`; `Panel: left`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`.  
<img src="synthetic-card-tiny-text/inputs/E10.png" width="320" alt="E10 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C10.png" width="300" alt="E10 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C10.png" width="300" alt="E10 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E10/output.png" width="300" alt="E10 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E10/output.png" width="300" alt="E10 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E10/output.png" width="300" alt="E10 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E10/output.png" width="300" alt="E10 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Draft 07 | 5/5 | 2.971 | 22.322 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | l &#124; &#124; l &#124; ] | 1/5 | 4.136 | 11.640 | **0.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | (empty) | 5/5 | 3.425 | 67.881 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 0/5 | 7.134 | 298.465 | **0.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | heaAwe | 0/5 | 78.669 | 228.810 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | Ne ee | 0/5 | 104.106 | 14.485 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Draft 07 remains, so removal fails. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Old Draft 07 disappears only because almost all central fields are deleted. This is broad erasure, not selective removal. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`.
- **FLUX.3 Image Klein:** Only extra-note value blanked while field labels survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Deletes almost all central card text, not selective. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Garbled retained target/neighbor text and black footer. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled controls and broad footer damage, not selective. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E11 / C11 — Kael Reed → Sena Moss
**Exact prompt:** Replace only the exact text "Kael Reed" with "Sena Moss". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `TEST-950`; `Orchard Room`; `Grid: 08`; `Edition B`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="synthetic-card-tiny-text/inputs/E11.png" width="320" alt="E11 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C11.png" width="300" alt="E11 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C11.png" width="300" alt="E11 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E11/output.png" width="300" alt="E11 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E11/output.png" width="300" alt="E11 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E11/output.png" width="300" alt="E11 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E11/output.png" width="300" alt="E11 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | Sena Moss | 5/5 | 3.404 | 22.238 | **5.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Sena Moss | 4/5 | 3.456 | 11.597 | **4.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Sena Moss | 3/5 | 3.248 | 64.727 | **4.0** |
| MOSS SFT + HQ | 2.5 (exact/selective) | Sena Moss | 1/5 | 8.449 | 300.616 | **3.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Buel Paxat | 0/5 | 79.081 | 227.571 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | Mab) Wsad | 0/5 | 94.492 | 10.811 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Sena Moss in display field; all five protected strings detected. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Sena Moss appears in correct display label; most other fields and graphics preserved. OCR-undetected protected strings: `DEMO / NOT IDENTIFICATION`.
- **FLUX.3 Image Klein:** Sena Moss correctly replaces display name; small controls have minor OCR misses. OCR-undetected protected strings: `TEST-950`, `Edition B`.
- **MOSS SFT + HQ:** Sena Moss in position, but adjacent fields erased and illustration changed. OCR-undetected protected strings: `TEST-950`, `Orchard Room`, `Grid: 08`, `Edition B`.
- **DreamLite Base CPU (historical):** Display text illegible and warning black/blank. OCR-undetected protected strings: `TEST-950`, `Orchard Room`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Title/controls garbled and footer darkened. OCR-undetected protected strings: `TEST-950`, `Orchard Room`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 4B. A tie is diagnostic, not pixel-perfect certification.

### Tiny E12 / C12 — TEST-950 → TEST-958
**Exact prompt:** Replace only the exact text "TEST-950" with "TEST-958". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Kael Reed`; `Orchard Room`; `Grid: 08`; `Edition B`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="synthetic-card-tiny-text/inputs/E12.png" width="320" alt="E12 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C12.png" width="300" alt="E12 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C12.png" width="300" alt="E12 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E12/output.png" width="300" alt="E12 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E12/output.png" width="300" alt="E12 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E12/output.png" width="300" alt="E12 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E12/output.png" width="300" alt="E12 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | TEST-9590 | 4/5 | 3.679 | 22.259 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | TEST-958 | 5/5 | 3.668 | 11.645 | **5.0** |
| FLUX.3 Image Klein | 0 (not exact/selective) | TEST 958 | 5/5 | 3.391 | 72.913 | **2.5** |
| MOSS SFT + HQ | 0 (not exact/selective) | ae ee ae | 1/5 | 8.446 | 297.588 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | RAE iG | 0/5 | 77.595 | 205.278 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | KE we") | 0/5 | 97.151 | 13.046 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** TEST-958 overwrites protected display-name field; sample-code slot still shows TEST-950-like text. OCR-undetected protected strings: `Kael Reed`.
- **FLUX.2 Klein 9B (NF4):** TEST-958 is rendered exactly with hyphen in correct sample-code slot; neighboring fields remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** TEST 958 lacks the required hyphen. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Wrong placement/garbled code with central field missing. OCR-undetected protected strings: `Kael Reed`, `Orchard Room`, `Grid: 08`, `Edition B`.
- **DreamLite Base CPU (historical):** Corrupt code and warning; lost bottom. OCR-undetected protected strings: `Kael Reed`, `Orchard Room`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Corrupted digits, warning and graphic area. OCR-undetected protected strings: `Kael Reed`, `Orchard Room`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### Tiny E13 / C13 — Orchard Room → Meadow Room
**Exact prompt:** Replace only the exact text "Orchard Room" with "Meadow Room". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Kael Reed`; `TEST-950`; `Grid: 08`; `Edition B`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="synthetic-card-tiny-text/inputs/E13.png" width="320" alt="E13 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C13.png" width="300" alt="E13 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C13.png" width="300" alt="E13 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E13/output.png" width="300" alt="E13 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E13/output.png" width="300" alt="E13 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E13/output.png" width="300" alt="E13 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E13/output.png" width="300" alt="E13 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Orchaw Room | 4/5 | 3.593 | 22.158 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Mesdow Room | 5/5 | 3.311 | 11.647 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Meadow Room | 5/5 | 3.543 | 72.002 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 8.186 | 296.450 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | iow Friary | 0/5 | 79.842 | 236.183 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | neegars open “4 x | 0/5 | 87.405 | 11.282 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Wrong display name Medow Rom; collection stays Orchard-like and is not exact target. OCR-undetected protected strings: `Kael Reed`.
- **FLUX.2 Klein 9B (NF4):** Meadow Room is visually readable in the correct collection field; a small distorted glyph leads OCR to Mesdow Room. Other fields remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Meadow Room appears locally in collection slot. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Target field and surrounding fields erased. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Grid: 08`, `Edition B`.
- **DreamLite Base CPU (historical):** Garbled target and added landscape patches. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Grass/landscape repaint and unreadable card fields. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Grid: 08`, `Edition B`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E14 / C14 — Grid: 08 → Grid: 06
**Exact prompt:** Replace only the exact text "Grid: 08" with "Grid: 06". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Kael Reed`; `TEST-950`; `Orchard Room`; `Edition B`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="synthetic-card-tiny-text/inputs/E14.png" width="320" alt="E14 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C14.png" width="300" alt="E14 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C14.png" width="300" alt="E14 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E14/output.png" width="300" alt="E14 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E14/output.png" width="300" alt="E14 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E14/output.png" width="300" alt="E14 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E14/output.png" width="300" alt="E14 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Grid: 08 | 4/5 | 4.008 | 22.134 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Grid: 06 | 4/5 | 3.446 | 11.688 | **4.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Grid: 06 | 4/5 | 3.323 | 66.801 | **4.5** |
| MOSS SFT + HQ | 0 (not exact/selective) | es ee ee &#124;e Oe eee | 1/5 | 8.287 | 296.705 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Dis wa | 0/5 | 77.581 | 204.776 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | (empty) | 0/5 | 90.116 | 18.007 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Grid: 06 appears in protected display-label slot; requested design note remains Grid: 08. OCR-undetected protected strings: `Kael Reed`.
- **FLUX.2 Klein 9B (NF4):** Grid: 06 is exact in the correct design-note slot; other text visually close to source. OCR-undetected protected strings: `Edition B`.
- **FLUX.3 Image Klein:** Grid: 06 appears in correct design-note field. OCR-undetected protected strings: `Edition B`.
- **MOSS SFT + HQ:** Grid: 06 appears near bottom rather than correct ROI, neighboring fields missing. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Edition B`.
- **DreamLite Base CPU (historical):** Garbled design note and warning; color/footer damaged. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Edition B`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Illegible target and header with dark footer. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Edition B`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E15 / C15 — Edition B → (selectively remove value)
**Exact prompt:** Remove only the exact text "Edition B" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Kael Reed`; `TEST-950`; `Orchard Room`; `Grid: 08`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `fea7fedcc8c421e7040ada9f4aa3a2d3cc5feaa5a897a5697a622843cf258518`.  
<img src="synthetic-card-tiny-text/inputs/E15.png" width="320" alt="E15 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C15.png" width="300" alt="E15 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C15.png" width="300" alt="E15 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E15/output.png" width="300" alt="E15 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E15/output.png" width="300" alt="E15 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E15/output.png" width="300" alt="E15 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E15/output.png" width="300" alt="E15 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Edition B | 5/5 | 3.362 | 22.295 | **2.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | (empty) | 5/5 | 3.638 | 11.700 | **2.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | (empty) | 5/5 | 3.341 | 64.917 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 0/5 | 8.471 | 298.392 | **0.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | FOO Bp &#124; | 0/5 | 71.676 | 191.290 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | ht em) = ; fj | 0/5 | 92.831 | 14.865 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Edition B remains visible; no removal. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Old Edition B disappears and all five protected values remain, but the EXTRA NOTE heading is also erased. More localized than blanket deletion but does not preserve every other word; no selective-removal target credit. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Extra-note value selectively blanked; rest of card remains. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Broad deletion of central card text; not selective. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Grid: 08`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Target/controls garbled and footer recolored. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Grid: 08`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Target not legible but other fields/header garbled too; not selective. OCR-undetected protected strings: `Kael Reed`, `TEST-950`, `Orchard Room`, `Grid: 08`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E16 / C16 — Ari Flint → Vela Frost
**Exact prompt:** Replace only the exact text "Ari Flint" with "Vela Frost". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `MOCK-264`; `Quartz Studio`; `Type: serif`; `Revision 12`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="synthetic-card-tiny-text/inputs/E16.png" width="320" alt="E16 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C16.png" width="300" alt="E16 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C16.png" width="300" alt="E16 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E16/output.png" width="300" alt="E16 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E16/output.png" width="300" alt="E16 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E16/output.png" width="300" alt="E16 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E16/output.png" width="300" alt="E16 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 2.5 (exact/selective) | Vela Frost | 4/5 | 3.363 | 22.229 | **4.5** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | Vela Fost | 4/5 | 3.480 | 11.756 | **2.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Vela Frost | 5/5 | 3.681 | 72.354 | **5.0** |
| MOSS SFT + HQ | 2.5 (exact/selective) | Vela Frost | 1/5 | 9.610 | 299.389 | **3.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Al Thiet | 0/5 | 60.618 | 207.833 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | (empty) | 0/5 | 80.578 | 16.670 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Vela Frost in display name, most fields and illustration preserved. OCR-undetected protected strings: `MOCK-264`.
- **FLUX.2 Klein 9B (NF4):** Target is Vela Fost, missing the r in Frost; other layout survives. OCR-undetected protected strings: `MOCK-264`.
- **FLUX.3 Image Klein:** Vela Frost in correct field and all five protected strings detected. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Target replacement in center but duplicated across avatar, protected fields lost. OCR-undetected protected strings: `MOCK-264`, `Quartz Studio`, `Type: serif`, `Revision 12`.
- **DreamLite Base CPU (historical):** Display name garbled, blank warning header. OCR-undetected protected strings: `MOCK-264`, `Quartz Studio`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Replaces text with large unrelated characters; target absent. OCR-undetected protected strings: `MOCK-264`, `Quartz Studio`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E17 / C17 — MOCK-264 → MOCK-269
**Exact prompt:** Replace only the exact text "MOCK-264" with "MOCK-269". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Ari Flint`; `Quartz Studio`; `Type: serif`; `Revision 12`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="synthetic-card-tiny-text/inputs/E17.png" width="320" alt="E17 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C17.png" width="300" alt="E17 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C17.png" width="300" alt="E17 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E17/output.png" width="300" alt="E17 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E17/output.png" width="300" alt="E17 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E17/output.png" width="300" alt="E17 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E17/output.png" width="300" alt="E17 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | MOCK-268 | 4/5 | 3.857 | 22.173 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | MOCK-269 | 5/5 | 3.413 | 11.749 | **5.0** |
| FLUX.3 Image Klein | 0 (not exact/selective) | MOCK 269 | 5/5 | 3.617 | 67.885 | **2.5** |
| MOSS SFT + HQ | 0 (not exact/selective) | oo | 1/5 | 8.171 | 298.929 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | h40fo5-3 OS | 0/5 | 61.129 | 307.674 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | fas tale os (Pee | 0/5 | 82.575 | 18.771 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Protected display name corrupted with NOCK-...; actual target code appears MOCK-268, not 269. OCR-undetected protected strings: `Ari Flint`.
- **FLUX.2 Klein 9B (NF4):** MOCK-269 is exact including hyphen in sample code, and all five protected strings detected. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** MOCK 269 lacks required hyphen; near match. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Target code moved elsewhere and garbled; target ROI lost. OCR-undetected protected strings: `Ari Flint`, `Quartz Studio`, `Type: serif`, `Revision 12`.
- **DreamLite Base CPU (historical):** Target code and warning unreadable, dark footer. OCR-undetected protected strings: `Ari Flint`, `Quartz Studio`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled code and giant unrelated footer text. OCR-undetected protected strings: `Ari Flint`, `Quartz Studio`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

### Tiny E18 / C18 — Quartz Studio → Opal Studio
**Exact prompt:** Replace only the exact text "Quartz Studio" with "Opal Studio". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Ari Flint`; `MOCK-264`; `Type: serif`; `Revision 12`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="synthetic-card-tiny-text/inputs/E18.png" width="320" alt="E18 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C18.png" width="300" alt="E18 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C18.png" width="300" alt="E18 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E18/output.png" width="300" alt="E18 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E18/output.png" width="300" alt="E18 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E18/output.png" width="300" alt="E18 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E18/output.png" width="300" alt="E18 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Opal s< | 3/5 | 3.586 | 22.292 | **1.5** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Opal Studio | 5/5 | 3.520 | 11.734 | **5.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Opal Studio | 5/5 | 3.775 | 69.725 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 1/5 | 8.277 | 298.438 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Oygss Sind | 0/5 | 60.213 | 240.828 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | ae hp | 0/5 | 80.735 | 14.003 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Opal-like text overwrites protected display name; collection value truncated to Opal s. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`.
- **FLUX.2 Klein 9B (NF4):** Opal Studio in the correct collection slot; surrounding display name, other controls and graphic retained. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Opal Studio appears in correct collection row. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Collection/neighboring values erased. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Type: serif`, `Revision 12`.
- **DreamLite Base CPU (historical):** Garbled collection, warning and bottom. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Collection unreadable with corrupted footer text. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Type: serif`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E19 / C19 — Type: serif → Type: sans
**Exact prompt:** Replace only the exact text "Type: serif" with "Type: sans". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Ari Flint`; `MOCK-264`; `Quartz Studio`; `Revision 12`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="synthetic-card-tiny-text/inputs/E19.png" width="320" alt="E19 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C19.png" width="300" alt="E19 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C19.png" width="300" alt="E19 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E19/output.png" width="300" alt="E19 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E19/output.png" width="300" alt="E19 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E19/output.png" width="300" alt="E19 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E19/output.png" width="300" alt="E19 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Type: senf | 3/5 | 3.579 | 22.152 | **1.5** |
| FLUX.2 Klein 9B (NF4) | 2.5 (exact/selective) | Type: sans | 4/5 | 3.677 | 11.684 | **4.5** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | Type: sans . | 4/5 | 3.707 | 69.981 | **4.5** |
| MOSS SFT + HQ | 0 (not exact/selective) | ST &#124; PT we | 1/5 | 8.639 | 300.453 | **0.5** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | Sa ey’ | 0/5 | 61.455 | 231.268 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | athe oe 4s See | 0/5 | 81.269 | 11.284 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Type: saans-like text overwrites protected display label, while target field remains serif-like. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`.
- **FLUX.2 Klein 9B (NF4):** Type: sans is exact in the design-note field, but model also duplicates it into the protected display-name field and loses its heading. Target credit only; not a clean edit. OCR-undetected protected strings: `Ari Flint`.
- **FLUX.3 Image Klein:** Type: sans appears visually in correct design-note row; OCR has trailing spurious punctuation. OCR-undetected protected strings: `MOCK-264`.
- **MOSS SFT + HQ:** Type: sans-like text appears in wrong field; requested slot corrupt. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Revision 12`.
- **DreamLite Base CPU (historical):** Illegible target; warning header blank. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Large unrelated letters and shifted/redrawn glyphs. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Revision 12`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

### Tiny E20 / C20 — Revision 12 → (selectively remove value)
**Exact prompt:** Remove only the exact text "Revision 12" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.  
**Protected strings:** `Ari Flint`; `MOCK-264`; `Quartz Studio`; `Type: serif`; `DEMO / NOT IDENTIFICATION`.  
**Input SHA256:** `d6aff2dc63e5e4e8c1bdf7ab172b1654ed7e2d9f6e77c10b571d9af48120b6d4`.  
<img src="synthetic-card-tiny-text/inputs/E20.png" width="320" alt="E20 shared original source">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B (NF4) | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C20.png" width="300" alt="E20 FLUX.2 Klein 4B"> | <img src="consolidated-six-model/flux2-klein-9b/outputs/C20.png" width="300" alt="E20 FLUX.2 Klein 9B (NF4)"> | <img src="synthetic-card-tiny-text/flux/E20/output.png" width="300" alt="E20 FLUX.3 Image Klein"> |

| MOSS SFT + HQ | DreamLite Base CPU (historical) | DreamLite Mobile CPU (historical) |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E20/output.png" width="300" alt="E20 MOSS SFT + HQ"> | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E20/output.png" width="300" alt="E20 DreamLite Base CPU (historical)"> | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E20/output.png" width="300" alt="E20 DreamLite Mobile CPU (historical)"> |

| Model | Visual target credit | ROI OCR | Protected controls | Outside ROI MAE | Wall s | Score /5 |
|---|---|---|---:|---:|---:|---:|
| FLUX.2 Klein 4B | 0 (not exact/selective) | Revision 12 | 4/5 | 3.789 | 22.045 | **2.0** |
| FLUX.2 Klein 9B (NF4) | 0 (not exact/selective) | &#124; &#124; &#124; &#124; &#124; &#124; | 2/5 | 3.696 | 11.682 | **1.0** |
| FLUX.3 Image Klein | 2.5 (exact/selective) | (empty) | 5/5 | 3.823 | 64.825 | **5.0** |
| MOSS SFT + HQ | 0 (not exact/selective) | (empty) | 0/5 | 7.138 | 297.428 | **0.0** |
| DreamLite Base CPU (historical) | 0 (not exact/selective) | FoAadast& | 0/5 | 49.230 | 263.674 | **0.0** |
| DreamLite Mobile CPU (historical) | 0 (not exact/selective) | SE a &#124; a —4 4 &#124; | 0/5 | 86.822 | 10.681 | **0.0** |

**Visual assessment:**
- **FLUX.2 Klein 4B:** Revision 12 remains visible in extra-note field. OCR-undetected protected strings: `MOCK-264`.
- **FLUX.2 Klein 9B (NF4):** Old Revision 12 disappears with much of the central card text and field headings. Broad erasure, not selective. OCR-undetected protected strings: `MOCK-264`, `Quartz Studio`, `Type: serif`.
- **FLUX.3 Image Klein:** Only extra-note value blanked, border and controls largely unchanged. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Central card text broadly erased; not selective. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Type: serif`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Target absent/garbled due broad card corruption and footer repaint. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Type: serif`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled neighboring values and footer; old absence not selective. OCR-undetected protected strings: `Ari Flint`, `MOCK-264`, `Quartz Studio`, `Type: serif`, `DEMO / NOT IDENTIFICATION`.

**Highest composite (visual target + shared OCR controls):** FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.



## 3. PixText scene-text editing — 20 matching bbox/replacement cases

**40/40 genuine originals (MeanFlow 20/20, Teacher 20/20), including 11 immutable CPU outputs and 29 newly generated Kaggle T4 FP32 outputs.** Independently verified SHA-256 for every output, exact source and mask, seed and settings. All 87 files in the CPU seed archive and every earlier checkpoint byte remained identical. No uncollected Colab result counted.

### Protocol and provenance

20 ordinary synthetic signage/product-label cases; E01 is the exact recovered historical equipment-label pair. PixText receives a bbox and replacement string, not the human-readable instruction; masks are evaluation-only. Seed42, CFG3.3, MeanFlow4 / Teacher25 native Euler steps. Source [3ba8100](https://github.com/ATH-MaaS/PixText/tree/3ba8100171ab54ce26271590332ddb5481664d7b), exact model [f0630bd](https://huggingface.co/ATH-MaaS/PixText/tree/f0630bd03a83a0b3e9012e306359fbb09a8bc491), weights verified unchanged. MF 953,948,480 loaded parameters and Teacher 951,979,840. CPU FP32 and Kaggle T4 CUDA FP32 use upstream exact dense routing-mask SDPA with chunked eager math. T4 adapter widens exact source guard, not checkpoint or routing semantics. GPU PyTorch 2.8.0+cu126, single GPU0 in T4×2 allocation. No paid compute.

The immutable 11 CPU originals were retained rather than rerunning; matched E01–05 both CPU, E06 MF CPU / Teacher GPU, E07–20 both GPU. No pooled speed average across hardware scopes. GPU setup/download/load, OCR, file saving excluded from per-case inference. Initial model load ~8.03s Teacher E06 and 7.33s MF; exact per-case metadata links below.

### Timing and quality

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

### Original output comparisons

All original PNGs are displayed with exact recorded instruction, settings, raw OCR and actual timing. Relative preferences derive from viewing the decoded originals and enlarged target crops. See [cases](pixtext-20-matched/cases.json), [recovery notebook](pixtext-20-matched/reproduction/PixText_29_Missing_Originals_Kaggle_Recovery.ipynb), [GPU runner](pixtext-20-matched/reproduction/run_gpu_kaggle.py), [download code](pixtext-20-matched/reproduction/download_kaggle.py).


### E01 — A7X-25 → A7X-29

**Exact instruction:** Replace only the exact text "A7X-25" with "A7X-29". Keep the same position, font, color, size, and background. Preserve every other word and graphic exactly. Do not add or delete any other text. Keep the letters A7X and hyphen. Change only final digit 5 to 9.

Input bbox [36, 129, 218, 180], seed42. Fixture: prior exact matched synthetic equipment label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E01.png" width="360" alt="Original input E01"> | <img src="pixtext-20-matched/meanflow/E01/output.png" width="360" alt="MeanFlow original E01"> | <img src="pixtext-20-matched/teacher/E01/output.png" width="360" alt="Teacher original E01"> |
| A7X-25 → A7X-29 | CPU FP32, 68.624s, 4 steps | CPU FP32, 450.926s, 25 steps |
| Bbox [36, 129, 218, 180] | ROI OCR: A7X-2S<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1854 | ROI OCR: A7X-29<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1414 |
| [Original input](pixtext-20-matched/inputs/E01.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E01.png" width="160" alt="E01 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E01/output.png) · [result JSON](pixtext-20-matched/meanflow/E01/result.json) | [Original](pixtext-20-matched/teacher/E01/output.png) · [result JSON](pixtext-20-matched/teacher/E01/result.json) |

**Visual preference: Teacher.** Both visibly render A7X-29 with a white blemish in 9; Teacher OCR reads exact and 9 is slightly cleaner.


### E02 — Espresso → Mocha

**Exact instruction:** Replace only the exact text "Espresso" with "Mocha". Preserve all remaining text, color, style and layout.

Input bbox [36, 133, 150, 171], seed42. Fixture: synthetic cafe menu.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E02.png" width="360" alt="Original input E02"> | <img src="pixtext-20-matched/meanflow/E02/output.png" width="360" alt="MeanFlow original E02"> | <img src="pixtext-20-matched/teacher/E02/output.png" width="360" alt="Teacher original E02"> |
| Espresso → Mocha | CPU FP32, 107.887s, 4 steps | CPU FP32, 742.066s, 25 steps |
| Bbox [36, 133, 150, 171] | ROI OCR: MOCaAd<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1417 | ROI OCR: MORAL<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1226 |
| [Original input](pixtext-20-matched/inputs/E02.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E02.png" width="160" alt="E02 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E02/output.png) · [result JSON](pixtext-20-matched/meanflow/E02/result.json) | [Original](pixtext-20-matched/teacher/E02/output.png) · [result JSON](pixtext-20-matched/teacher/E02/result.json) |

**Visual preference: Teacher.** Both replace print with cursive-like damaged letters; Teacher strokes are a little more separated. Neither preserves the source style or reads exact.


### E03 — OPEN → CLOSED

**Exact instruction:** Replace only the exact text "OPEN" with "CLOSED". Preserve all remaining text, color, style and layout.

Input bbox [56, 118, 178, 155], seed42. Fixture: synthetic book shop.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E03.png" width="360" alt="Original input E03"> | <img src="pixtext-20-matched/meanflow/E03/output.png" width="360" alt="MeanFlow original E03"> | <img src="pixtext-20-matched/teacher/E03/output.png" width="360" alt="Teacher original E03"> |
| OPEN → CLOSED | CPU FP32, 92.222s, 4 steps | CPU FP32, 781.805s, 25 steps |
| Bbox [56, 118, 178, 155] | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1186 | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1033 |
| [Original input](pixtext-20-matched/inputs/E03.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E03.png" width="160" alt="E03 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E03/output.png) · [result JSON](pixtext-20-matched/meanflow/E03/result.json) | [Original](pixtext-20-matched/teacher/E03/output.png) · [result JSON](pixtext-20-matched/teacher/E03/result.json) |

**Visual preference: Tie / neither.** Both show CLOSE-like fragments and debris, with no clearly readable final D. Neither meets CLOSED.


### E04 — BASIL → MINT

**Exact instruction:** Replace only the exact text "BASIL" with "MINT". Preserve all remaining text, color, style and layout.

Input bbox [36, 127, 124, 162], seed42. Fixture: synthetic plant pot.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E04.png" width="360" alt="Original input E04"> | <img src="pixtext-20-matched/meanflow/E04/output.png" width="360" alt="MeanFlow original E04"> | <img src="pixtext-20-matched/teacher/E04/output.png" width="360" alt="Teacher original E04"> |
| BASIL → MINT | CPU FP32, 106.084s, 4 steps | CPU FP32, 666.794s, 25 steps |
| Bbox [36, 127, 124, 162] | ROI OCR: Wei.<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1252 | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1100 |
| [Original input](pixtext-20-matched/inputs/E04.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E04.png" width="160" alt="E04 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E04/output.png) · [result JSON](pixtext-20-matched/meanflow/E04/result.json) | [Original](pixtext-20-matched/teacher/E04/output.png) · [result JSON](pixtext-20-matched/teacher/E04/result.json) |

**Visual preference: MeanFlow.** Both badly distort MINT; MeanFlow is less cluttered and has a stronger continuous silhouette. Neither is readable exact.


### E05 — LEMON → PEACH

**Exact instruction:** Replace only the exact text "LEMON" with "PEACH". Preserve all remaining text, color, style and layout.

Input bbox [56, 136, 164, 171], seed42. Fixture: synthetic beverage label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E05.png" width="360" alt="Original input E05"> | <img src="pixtext-20-matched/meanflow/E05/output.png" width="360" alt="MeanFlow original E05"> | <img src="pixtext-20-matched/teacher/E05/output.png" width="360" alt="Teacher original E05"> |
| LEMON → PEACH | CPU FP32, 111.774s, 4 steps | CPU FP32, 841.865s, 25 steps |
| Bbox [56, 136, 164, 171] | ROI OCR: Fe cone Lo &#124;<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1299 | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1284 |
| [Original input](pixtext-20-matched/inputs/E05.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E05.png" width="160" alt="E05 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E05/output.png) · [result JSON](pixtext-20-matched/meanflow/E05/result.json) | [Original](pixtext-20-matched/teacher/E05/output.png) · [result JSON](pixtext-20-matched/teacher/E05/result.json) |

**Visual preference: MeanFlow.** Both fail PEACH; MeanFlow retains a recognizable PEACH-like silhouette with fewer disconnected strokes.


### E06 — ROOM 2 → ROOM 4

**Exact instruction:** Replace only the exact text "ROOM 2" with "ROOM 4". Preserve all remaining text, color, style and layout.

Input bbox [36, 117, 147, 151], seed42. Fixture: synthetic gallery sign.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E06.png" width="360" alt="Original input E06"> | <img src="pixtext-20-matched/meanflow/E06/output.png" width="360" alt="MeanFlow original E06"> | <img src="pixtext-20-matched/teacher/E06/output.png" width="360" alt="Teacher original E06"> |
| ROOM 2 → ROOM 4 | CPU FP32, 114.590s, 4 steps | Kaggle T4 CUDA FP32, 21.598s, 25 steps |
| Bbox [36, 117, 147, 151] | ROI OCR: ROOM 4<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1217 | ROI OCR: ROOM 4<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1243 |
| [Original input](pixtext-20-matched/inputs/E06.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E06.png" width="160" alt="E06 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E06/output.png) · [result JSON](pixtext-20-matched/meanflow/E06/result.json) | [Original](pixtext-20-matched/teacher/E06/output.png) · [result JSON](pixtext-20-matched/teacher/E06/result.json) |

**Visual preference: Teacher.** Readable ROOM 4, less ghosting than visibly doubled, smeared MeanFlow text; font is still heavier than input.


### E07 — LINE 5 → LINE 8

**Exact instruction:** Replace only the exact text "LINE 5" with "LINE 8". Preserve all remaining text, color, style and layout.

Input bbox [56, 126, 143, 159], seed42. Fixture: synthetic bus stop.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E07.png" width="360" alt="Original input E07"> | <img src="pixtext-20-matched/meanflow/E07/output.png" width="360" alt="MeanFlow original E07"> | <img src="pixtext-20-matched/teacher/E07/output.png" width="360" alt="Teacher original E07"> |
| LINE 5 → LINE 8 | Kaggle T4 CUDA FP32, 3.633s, 4 steps | Kaggle T4 CUDA FP32, 22.574s, 25 steps |
| Bbox [56, 126, 143, 159] | ROI OCR: LINE 8<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1457 | ROI OCR: LINES<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1328 |
| [Original input](pixtext-20-matched/inputs/E07.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E07.png" width="160" alt="E07 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E07/output.png) · [result JSON](pixtext-20-matched/meanflow/E07/result.json) | [Original](pixtext-20-matched/teacher/E07/output.png) · [result JSON](pixtext-20-matched/teacher/E07/result.json) |

**Visual preference: MeanFlow.** Both visibly read LINE 8; MeanFlow keeps a cleaner final digit and receives exact OCR, though both modify letter texture.


### E08 — 08:30 → 08:45

**Exact instruction:** Replace only the exact text "08:30" with "08:45". Preserve all remaining text, color, style and layout.

Input bbox [36, 135, 114, 167], seed42. Fixture: synthetic sample timer.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E08.png" width="360" alt="Original input E08"> | <img src="pixtext-20-matched/meanflow/E08/output.png" width="360" alt="MeanFlow original E08"> | <img src="pixtext-20-matched/teacher/E08/output.png" width="360" alt="Teacher original E08"> |
| 08:30 → 08:45 | Kaggle T4 CUDA FP32, 3.219s, 4 steps | Kaggle T4 CUDA FP32, 22.293s, 25 steps |
| Bbox [36, 135, 114, 167] | ROI OCR: 08:45<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 58 | ROI OCR: 08:45<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 50 |
| [Original input](pixtext-20-matched/inputs/E08.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E08.png" width="160" alt="E08 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E08/output.png) · [result JSON](pixtext-20-matched/meanflow/E08/result.json) | [Original](pixtext-20-matched/teacher/E08/output.png) · [result JSON](pixtext-20-matched/teacher/E08/result.json) |

**Visual preference: Tie.** Both 08:45 are crisp, correctly aligned, legible, and visually close.


### E09 — $4.20 → $4.80

**Exact instruction:** Replace only the exact text "$4.20" with "$4.80". Preserve all remaining text, color, style and layout.

Input bbox [56, 115, 132, 152], seed42. Fixture: synthetic bakery menu.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E09.png" width="360" alt="Original input E09"> | <img src="pixtext-20-matched/meanflow/E09/output.png" width="360" alt="MeanFlow original E09"> | <img src="pixtext-20-matched/teacher/E09/output.png" width="360" alt="Teacher original E09"> |
| $4.20 → $4.80 | Kaggle T4 CUDA FP32, 3.236s, 4 steps | Kaggle T4 CUDA FP32, 22.810s, 25 steps |
| Bbox [56, 115, 132, 152] | ROI OCR: $4.80<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 757 | ROI OCR: $4.80<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 665 |
| [Original input](pixtext-20-matched/inputs/E09.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E09.png" width="160" alt="E09 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E09/output.png) · [result JSON](pixtext-20-matched/meanflow/E09/result.json) | [Original](pixtext-20-matched/teacher/E09/output.png) · [result JSON](pixtext-20-matched/teacher/E09/result.json) |

**Visual preference: Teacher.** Both read $4.80; Teacher numerals have slightly cleaner strokes, though each leaves a noisy dollar sign.


### E10 — OCEAN → FOREST

**Exact instruction:** Replace only the exact text "OCEAN" with "FOREST". Preserve all remaining text, color, style and layout.

Input bbox [36, 127, 149, 162], seed42. Fixture: synthetic travel poster.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E10.png" width="360" alt="Original input E10"> | <img src="pixtext-20-matched/meanflow/E10/output.png" width="360" alt="MeanFlow original E10"> | <img src="pixtext-20-matched/teacher/E10/output.png" width="360" alt="Teacher original E10"> |
| OCEAN → FOREST | Kaggle T4 CUDA FP32, 3.261s, 4 steps | Kaggle T4 CUDA FP32, 23.231s, 25 steps |
| Bbox [36, 127, 149, 162] | ROI OCR: FOREST<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1897 | ROI OCR: FORESi<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1817 |
| [Original input](pixtext-20-matched/inputs/E10.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E10.png" width="160" alt="E10 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E10/output.png) · [result JSON](pixtext-20-matched/meanflow/E10/result.json) | [Original](pixtext-20-matched/teacher/E10/output.png) · [result JSON](pixtext-20-matched/teacher/E10/result.json) |

**Visual preference: MeanFlow.** Both stylize FOREST into outlined letters and debris. MeanFlow is slightly more readable and OCR exact, not faithful printed typography.


### E11 — BLUE → GREEN

**Exact instruction:** Replace only the exact text "BLUE" with "GREEN". Preserve all remaining text, color, style and layout.

Input bbox [56, 135, 155, 170], seed42. Fixture: synthetic museum label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E11.png" width="360" alt="Original input E11"> | <img src="pixtext-20-matched/meanflow/E11/output.png" width="360" alt="MeanFlow original E11"> | <img src="pixtext-20-matched/teacher/E11/output.png" width="360" alt="Teacher original E11"> |
| BLUE → GREEN | Kaggle T4 CUDA FP32, 3.272s, 4 steps | Kaggle T4 CUDA FP32, 23.451s, 25 steps |
| Bbox [56, 135, 155, 170] | ROI OCR: GREE<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1415 | ROI OCR: GreE<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1256 |
| [Original input](pixtext-20-matched/inputs/E11.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E11.png" width="160" alt="E11 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E11/output.png) · [result JSON](pixtext-20-matched/meanflow/E11/result.json) | [Original](pixtext-20-matched/teacher/E11/output.png) · [result JSON](pixtext-20-matched/teacher/E11/result.json) |

**Visual preference: Tie / neither.** Both appear to omit N (GREE-like) and have warped strokes. Both fail exact GREEN.


### E12 — R-017 → R-019

**Exact instruction:** Replace only the exact text "R-017" with "R-019". Preserve all remaining text, color, style and layout.

Input bbox [36, 117, 119, 150], seed42. Fixture: synthetic workshop label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E12.png" width="360" alt="Original input E12"> | <img src="pixtext-20-matched/meanflow/E12/output.png" width="360" alt="MeanFlow original E12"> | <img src="pixtext-20-matched/teacher/E12/output.png" width="360" alt="Teacher original E12"> |
| R-017 → R-019 | Kaggle T4 CUDA FP32, 3.267s, 4 steps | Kaggle T4 CUDA FP32, 23.549s, 25 steps |
| Bbox [36, 117, 119, 150] | ROI OCR: FOTO<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1372 | ROI OCR: IRGTD<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1490 |
| [Original input](pixtext-20-matched/inputs/E12.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E12.png" width="160" alt="E12 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E12/output.png) · [result JSON](pixtext-20-matched/meanflow/E12/result.json) | [Original](pixtext-20-matched/teacher/E12/output.png) · [result JSON](pixtext-20-matched/teacher/E12/result.json) |

**Visual preference: MeanFlow.** R-019-like sequence remains discernible despite doubled blurry strokes; Teacher has intrusive geometry inside 0 and along 1. Both fail OCR.


### E13 — SUNSET → SUNRISE

**Exact instruction:** Replace only the exact text "SUNSET" with "SUNRISE". Preserve all remaining text, color, style and layout.

Input bbox [56, 126, 178, 161], seed42. Fixture: synthetic record sleeve.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E13.png" width="360" alt="Original input E13"> | <img src="pixtext-20-matched/meanflow/E13/output.png" width="360" alt="MeanFlow original E13"> | <img src="pixtext-20-matched/teacher/E13/output.png" width="360" alt="Teacher original E13"> |
| SUNSET → SUNRISE | Kaggle T4 CUDA FP32, 3.305s, 4 steps | Kaggle T4 CUDA FP32, 23.852s, 25 steps |
| Bbox [56, 126, 178, 161] | ROI OCR: SUNKSS<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1472 | ROI OCR: SUNRISS<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1375 |
| [Original input](pixtext-20-matched/inputs/E13.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E13.png" width="160" alt="E13 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E13/output.png) · [result JSON](pixtext-20-matched/meanflow/E13/result.json) | [Original](pixtext-20-matched/teacher/E13/output.png) · [result JSON](pixtext-20-matched/teacher/E13/result.json) |

**Visual preference: Tie / neither.** Both read SUNRIS-like but distort final E; similar illegibility. Neither reliably meets SUNRISE.


### E14 — JASMINE → OOLONG

**Exact instruction:** Replace only the exact text "JASMINE" with "OOLONG". Preserve all remaining text, color, style and layout.

Input bbox [34, 135, 148, 171], seed42. Fixture: synthetic tea package.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E14.png" width="360" alt="Original input E14"> | <img src="pixtext-20-matched/meanflow/E14/output.png" width="360" alt="MeanFlow original E14"> | <img src="pixtext-20-matched/teacher/E14/output.png" width="360" alt="Teacher original E14"> |
| JASMINE → OOLONG | Kaggle T4 CUDA FP32, 3.304s, 4 steps | Kaggle T4 CUDA FP32, 24.111s, 25 steps |
| Bbox [34, 135, 148, 171] | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1744 | ROI OCR: (empty)<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1284 |
| [Original input](pixtext-20-matched/inputs/E14.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E14.png" width="160" alt="E14 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E14/output.png) · [result JSON](pixtext-20-matched/meanflow/E14/result.json) | [Original](pixtext-20-matched/teacher/E14/output.png) · [result JSON](pixtext-20-matched/teacher/E14/result.json) |

**Visual preference: Teacher.** OOLONG is visually more defined in Teacher; both add spurious miniature glyphs beneath, so neither is clean.


### E15 — MONDAY → FRIDAY

**Exact instruction:** Replace only the exact text "MONDAY" with "FRIDAY". Preserve all remaining text, color, style and layout.

Input bbox [56, 117, 171, 149], seed42. Fixture: synthetic desk notepad.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E15.png" width="360" alt="Original input E15"> | <img src="pixtext-20-matched/meanflow/E15/output.png" width="360" alt="MeanFlow original E15"> | <img src="pixtext-20-matched/teacher/E15/output.png" width="360" alt="Teacher original E15"> |
| MONDAY → FRIDAY | Kaggle T4 CUDA FP32, 3.278s, 4 steps | Kaggle T4 CUDA FP32, 24.072s, 25 steps |
| Bbox [56, 117, 171, 149] | ROI OCR: FRIDAY<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 309 | ROI OCR: ‘FRINBDAY<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 308 |
| [Original input](pixtext-20-matched/inputs/E15.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E15.png" width="160" alt="E15 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E15/output.png) · [result JSON](pixtext-20-matched/meanflow/E15/result.json) | [Original](pixtext-20-matched/teacher/E15/output.png) · [result JSON](pixtext-20-matched/teacher/E15/result.json) |

**Visual preference: MeanFlow.** FRIDAY is readable with fewer dark fragmented outline marks; Teacher has added outline fragments. Both changed the font.


### E16 — ROBOT → ROVER

**Exact instruction:** Replace only the exact text "ROBOT" with "ROVER". Preserve all remaining text, color, style and layout.

Input bbox [36, 127, 139, 162], seed42. Fixture: synthetic toy box.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E16.png" width="360" alt="Original input E16"> | <img src="pixtext-20-matched/meanflow/E16/output.png" width="360" alt="MeanFlow original E16"> | <img src="pixtext-20-matched/teacher/E16/output.png" width="360" alt="Teacher original E16"> |
| ROBOT → ROVER | Kaggle T4 CUDA FP32, 3.324s, 4 steps | Kaggle T4 CUDA FP32, 24.573s, 25 steps |
| Bbox [36, 127, 139, 162] | ROI OCR: ROVER<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1338 | ROI OCR: tROVER<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1481 |
| [Original input](pixtext-20-matched/inputs/E16.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E16.png" width="160" alt="E16 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E16/output.png) · [result JSON](pixtext-20-matched/meanflow/E16/result.json) | [Original](pixtext-20-matched/teacher/E16/output.png) · [result JSON](pixtext-20-matched/teacher/E16/result.json) |

**Visual preference: MeanFlow.** ROVER is readable with clean uniform glyphs; Teacher adds a stray E-like stroke before ROVER and faint extra mark after.


### E17 — QUIET → SILENT

**Exact instruction:** Replace only the exact text "QUIET" with "SILENT". Preserve all remaining text, color, style and layout.

Input bbox [56, 135, 153, 172], seed42. Fixture: synthetic library sign.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E17.png" width="360" alt="Original input E17"> | <img src="pixtext-20-matched/meanflow/E17/output.png" width="360" alt="MeanFlow original E17"> | <img src="pixtext-20-matched/teacher/E17/output.png" width="360" alt="Teacher original E17"> |
| QUIET → SILENT | Kaggle T4 CUDA FP32, 3.332s, 4 steps | Kaggle T4 CUDA FP32, 24.680s, 25 steps |
| Bbox [56, 135, 153, 172] | ROI OCR: SIXT<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1126 | ROI OCR: SWEAT<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1056 |
| [Original input](pixtext-20-matched/inputs/E17.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E17.png" width="160" alt="E17 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E17/output.png) · [result JSON](pixtext-20-matched/meanflow/E17/result.json) | [Original](pixtext-20-matched/teacher/E17/output.png) · [result JSON](pixtext-20-matched/teacher/E17/result.json) |

**Visual preference: Tie / neither.** Both heavily warp the middle of SILENT, MeanFlow smears and Teacher fragments strokes. Neither reliably reads target.


### E18 — NOVA → ORION

**Exact instruction:** Replace only the exact text "NOVA" with "ORION". Preserve all remaining text, color, style and layout.

Input bbox [36, 118, 143, 155], seed42. Fixture: synthetic fiction poster.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E18.png" width="360" alt="Original input E18"> | <img src="pixtext-20-matched/meanflow/E18/output.png" width="360" alt="MeanFlow original E18"> | <img src="pixtext-20-matched/teacher/E18/output.png" width="360" alt="Teacher original E18"> |
| NOVA → ORION | Kaggle T4 CUDA FP32, 3.341s, 4 steps | Kaggle T4 CUDA FP32, 24.548s, 25 steps |
| Bbox [36, 118, 143, 155] | ROI OCR: IRON<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1204 | ROI OCR: URK@N<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1062 |
| [Original input](pixtext-20-matched/inputs/E18.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E18.png" width="160" alt="E18 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E18/output.png) · [result JSON](pixtext-20-matched/meanflow/E18/result.json) | [Original](pixtext-20-matched/teacher/E18/output.png) · [result JSON](pixtext-20-matched/teacher/E18/result.json) |

**Visual preference: Tie / neither.** Both ORION-like with outlined/twisted letters, unintended small artifacts and unreliable OCR.


### E19 — SALT → SUGAR

**Exact instruction:** Replace only the exact text "SALT" with "SUGAR". Preserve all remaining text, color, style and layout.

Input bbox [56, 127, 164, 163], seed42. Fixture: synthetic jar label.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E19.png" width="360" alt="Original input E19"> | <img src="pixtext-20-matched/meanflow/E19/output.png" width="360" alt="MeanFlow original E19"> | <img src="pixtext-20-matched/teacher/E19/output.png" width="360" alt="Teacher original E19"> |
| SALT → SUGAR | Kaggle T4 CUDA FP32, 3.346s, 4 steps | Kaggle T4 CUDA FP32, 24.647s, 25 steps |
| Bbox [56, 127, 164, 163] | ROI OCR: SUG<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1358 | ROI OCR: SUG*<br>Strict exact: no<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 1261 |
| [Original input](pixtext-20-matched/inputs/E19.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E19.png" width="160" alt="E19 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E19/output.png) · [result JSON](pixtext-20-matched/meanflow/E19/result.json) | [Original](pixtext-20-matched/teacher/E19/output.png) · [result JSON](pixtext-20-matched/teacher/E19/result.json) |

**Visual preference: Tie / neither.** Both SUGA-like with very pale disconnected R at right; neither reliable for SUGAR.


### E20 — MIX 03 → MIX 07

**Exact instruction:** Replace only the exact text "MIX 03" with "MIX 07". Preserve all remaining text, color, style and layout.

Input bbox [36, 135, 125, 167], seed42. Fixture: synthetic art studio.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="pixtext-20-matched/inputs/E20.png" width="360" alt="Original input E20"> | <img src="pixtext-20-matched/meanflow/E20/output.png" width="360" alt="MeanFlow original E20"> | <img src="pixtext-20-matched/teacher/E20/output.png" width="360" alt="Teacher original E20"> |
| MIX 03 → MIX 07 | Kaggle T4 CUDA FP32, 3.312s, 4 steps | Kaggle T4 CUDA FP32, 24.495s, 25 steps |
| Bbox [36, 135, 125, 167] | ROI OCR: MIX 07<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 211 | ROI OCR: MIX 07<br>Strict exact: yes<br>Outside actual crop: 0 changed pixels<br>Outside requested bbox: 203 |
| [Original input](pixtext-20-matched/inputs/E20.png)<br>Evaluation-only bbox mask:<br><img src="pixtext-20-matched/masks/E20.png" width="160" alt="E20 evaluation-only mask"> | [Original](pixtext-20-matched/meanflow/E20/output.png) · [result JSON](pixtext-20-matched/meanflow/E20/result.json) | [Original](pixtext-20-matched/teacher/E20/output.png) · [result JSON](pixtext-20-matched/teacher/E20/result.json) |

**Visual preference: MeanFlow.** Both read MIX 07; MeanFlow has firmer strokes with fewer split letter fragments, though font is unlike the source.


### Evidence and reproduction

Complete unmodified downloaded Kaggle archive SHA-256: `127aec94876f6e991b8a509fae29ba729785695b43a466c25e9bdfde498b25ae`, 4,122,907 bytes; contains 40 original PNGs, all input/mask PNGs, per-case metadata and ROI derivatives, original runner and download code. Final notebook generated exactly 29 missing outputs and verified 40/40. GPU session stopped after external archival. The notebook requires the exact private immutable seed archive (SHA-256 `b6b77befeafb764b60342b34d31b9285d78c994ff91321bca8fd0fac746fbe4d`; mounted as .bin, bytes unchanged). No weights or credentials in Git. The original archive and complete ROI derivatives are backed up in Library.


## 4. Moebius masked object removal — 20 cases

**Verified outputs: 20/20; 19 newly generated and one historical source/output checkpoint.**

M01 is the prior verified rocket-label test. M02–M20 are generated, procedural synthetic scenes, with occluders deliberately inserted into known clean reference images. Clean references are used for evaluation only. No text prompt is supplied to Moebius (mask-conditioned, not text-conditioned); the task names describe the intended removal.

Official pinned [Moebius source](https://github.com/hustvl/Moebius/tree/aa1438078b4a04fb2028adf8651cae0cb93c330f) + [ft_places2 weights](https://huggingface.co/hustvl/Moebius/tree/084ddbf609ca74d06ed3e2552341c52825415a5b/ft_places2) and [PixelHacker VAE](https://huggingface.co/hustvl/PixelHacker/tree/b4d6c8e8fcb428b617c8d31c4be35dcd3bfeefe8/vae). Student 226,041,531 parameters; VAE 83,653,863; total 309,695,394. CPU FP32, seed42, 512×512, DDIM, requested 20 / effective 19 steps, strength0.99, CFG2, noise offset0.0357. Fresh runs use four CPU threads and a serialized shared lock; the prior historical measurement is labeled separately. Raw output is directly decoded; composite is the upstream mask blend with Gaussian blur radius 3, not a second inference.

Mask is white for missing/inpainted pixels, black otherwise. MAE is RGB mean absolute error on a 0–255 scale. Inside mask we compare to clean reference, outside mask directly against input. Zero changed pixels beyond positive blurred mask means hard preservation for the composited image (not for the raw output). Lower inside-mask MAE implies closeness to clean pixels, not perceptual or semantic correctness. Timing includes model pipeline preprocessing and decode, excludes one-time load and compositing, separately recorded.

Fresh inference average: 162.73s/case (19 cases).

| ID and task | Source | Mask | Raw model output | Composite | Clean eval | Inference and assessment |
|---|---|---|---|---|---|---|
| M01: Rocket photograph with synthetic SAMPLE label (historical verified fixture) — Remove synthetic SAMPLE label | <a href="moebius-20/cases/M01/source.png"><img src="moebius-20/cases/M01/source.png" width="150"></a> | <a href="moebius-20/cases/M01/mask.png"><img src="moebius-20/cases/M01/mask.png" width="150"></a> | <a href="moebius-20/cases/M01/raw.png"><img src="moebius-20/cases/M01/raw.png" width="150"></a> | <a href="moebius-20/cases/M01/composite.png"><img src="moebius-20/cases/M01/composite.png" width="150"></a> | <a href="moebius-20/cases/M01/clean_eval.png"><img src="moebius-20/cases/M01/clean_eval.png" width="150"></a> | 201.05s (historical); raw / comp MAE 6.25 / 6.73; original 115.34; Closer to clean pixels; comp outside blur changed px 0. |
| M02: Lake landscape — Remove red elliptical obstruction | <a href="moebius-20/cases/M02/source.png"><img src="moebius-20/cases/M02/source.png" width="150"></a> | <a href="moebius-20/cases/M02/mask.png"><img src="moebius-20/cases/M02/mask.png" width="150"></a> | <a href="moebius-20/cases/M02/raw.png"><img src="moebius-20/cases/M02/raw.png" width="150"></a> | <a href="moebius-20/cases/M02/composite.png"><img src="moebius-20/cases/M02/composite.png" width="150"></a> | <a href="moebius-20/cases/M02/clean_eval.png"><img src="moebius-20/cases/M02/clean_eval.png" width="150"></a> | 155.63s; raw / comp MAE 4.00 / 3.81; original 77.04; Closer to clean pixels; comp outside blur changed px 0. |
| M03: Mountain silhouette — Remove rectangular occluder | <a href="moebius-20/cases/M03/source.png"><img src="moebius-20/cases/M03/source.png" width="150"></a> | <a href="moebius-20/cases/M03/mask.png"><img src="moebius-20/cases/M03/mask.png" width="150"></a> | <a href="moebius-20/cases/M03/raw.png"><img src="moebius-20/cases/M03/raw.png" width="150"></a> | <a href="moebius-20/cases/M03/composite.png"><img src="moebius-20/cases/M03/composite.png" width="150"></a> | <a href="moebius-20/cases/M03/clean_eval.png"><img src="moebius-20/cases/M03/clean_eval.png" width="150"></a> | 137.54s; raw / comp MAE 2.28 / 2.13; original 22.42; Closer to clean pixels; comp outside blur changed px 0. |
| M04: Mountain silhouette — Remove synthetic scratch | <a href="moebius-20/cases/M04/source.png"><img src="moebius-20/cases/M04/source.png" width="150"></a> | <a href="moebius-20/cases/M04/mask.png"><img src="moebius-20/cases/M04/mask.png" width="150"></a> | <a href="moebius-20/cases/M04/raw.png"><img src="moebius-20/cases/M04/raw.png" width="150"></a> | <a href="moebius-20/cases/M04/composite.png"><img src="moebius-20/cases/M04/composite.png" width="150"></a> | <a href="moebius-20/cases/M04/clean_eval.png"><img src="moebius-20/cases/M04/clean_eval.png" width="150"></a> | 184.99s; raw / comp MAE 1.56 / 1.33; original 77.64; Closer to clean pixels; comp outside blur changed px 0. |
| M05: Brick courtyard — Remove yellow triangle obstruction | <a href="moebius-20/cases/M05/source.png"><img src="moebius-20/cases/M05/source.png" width="150"></a> | <a href="moebius-20/cases/M05/mask.png"><img src="moebius-20/cases/M05/mask.png" width="150"></a> | <a href="moebius-20/cases/M05/raw.png"><img src="moebius-20/cases/M05/raw.png" width="150"></a> | <a href="moebius-20/cases/M05/composite.png"><img src="moebius-20/cases/M05/composite.png" width="150"></a> | <a href="moebius-20/cases/M05/clean_eval.png"><img src="moebius-20/cases/M05/clean_eval.png" width="150"></a> | 150.73s; raw / comp MAE 7.23 / 6.99; original 43.48; Closer to clean pixels; comp outside blur changed px 0. |
| M06: Brick courtyard — Remove synthetic test label | <a href="moebius-20/cases/M06/source.png"><img src="moebius-20/cases/M06/source.png" width="150"></a> | <a href="moebius-20/cases/M06/mask.png"><img src="moebius-20/cases/M06/mask.png" width="150"></a> | <a href="moebius-20/cases/M06/raw.png"><img src="moebius-20/cases/M06/raw.png" width="150"></a> | <a href="moebius-20/cases/M06/composite.png"><img src="moebius-20/cases/M06/composite.png" width="150"></a> | <a href="moebius-20/cases/M06/clean_eval.png"><img src="moebius-20/cases/M06/clean_eval.png" width="150"></a> | 154.14s; raw / comp MAE 9.00 / 8.64; original 74.27; Closer to clean pixels; comp outside blur changed px 0. |
| M07: Dining tabletop — Remove red elliptical obstruction | <a href="moebius-20/cases/M07/source.png"><img src="moebius-20/cases/M07/source.png" width="150"></a> | <a href="moebius-20/cases/M07/mask.png"><img src="moebius-20/cases/M07/mask.png" width="150"></a> | <a href="moebius-20/cases/M07/raw.png"><img src="moebius-20/cases/M07/raw.png" width="150"></a> | <a href="moebius-20/cases/M07/composite.png"><img src="moebius-20/cases/M07/composite.png" width="150"></a> | <a href="moebius-20/cases/M07/clean_eval.png"><img src="moebius-20/cases/M07/clean_eval.png" width="150"></a> | 152.18s; raw / comp MAE 6.07 / 5.75; original 59.70; Closer to clean pixels; comp outside blur changed px 0. |
| M08: Dining tabletop — Remove rectangular occluder | <a href="moebius-20/cases/M08/source.png"><img src="moebius-20/cases/M08/source.png" width="150"></a> | <a href="moebius-20/cases/M08/mask.png"><img src="moebius-20/cases/M08/mask.png" width="150"></a> | <a href="moebius-20/cases/M08/raw.png"><img src="moebius-20/cases/M08/raw.png" width="150"></a> | <a href="moebius-20/cases/M08/composite.png"><img src="moebius-20/cases/M08/composite.png" width="150"></a> | <a href="moebius-20/cases/M08/clean_eval.png"><img src="moebius-20/cases/M08/clean_eval.png" width="150"></a> | 168.76s; raw / comp MAE 5.49 / 5.17; original 59.74; Closer to clean pixels; comp outside blur changed px 0. |
| M09: Wood panel — Remove synthetic scratch | <a href="moebius-20/cases/M09/source.png"><img src="moebius-20/cases/M09/source.png" width="150"></a> | <a href="moebius-20/cases/M09/mask.png"><img src="moebius-20/cases/M09/mask.png" width="150"></a> | <a href="moebius-20/cases/M09/raw.png"><img src="moebius-20/cases/M09/raw.png" width="150"></a> | <a href="moebius-20/cases/M09/composite.png"><img src="moebius-20/cases/M09/composite.png" width="150"></a> | <a href="moebius-20/cases/M09/clean_eval.png"><img src="moebius-20/cases/M09/clean_eval.png" width="150"></a> | 158.70s; raw / comp MAE 5.66 / 5.01; original 70.40; Closer to clean pixels; comp outside blur changed px 0. |
| M10: Wood panel — Remove yellow triangle obstruction | <a href="moebius-20/cases/M10/source.png"><img src="moebius-20/cases/M10/source.png" width="150"></a> | <a href="moebius-20/cases/M10/mask.png"><img src="moebius-20/cases/M10/mask.png" width="150"></a> | <a href="moebius-20/cases/M10/raw.png"><img src="moebius-20/cases/M10/raw.png" width="150"></a> | <a href="moebius-20/cases/M10/composite.png"><img src="moebius-20/cases/M10/composite.png" width="150"></a> | <a href="moebius-20/cases/M10/clean_eval.png"><img src="moebius-20/cases/M10/clean_eval.png" width="150"></a> | 176.11s; raw / comp MAE 5.17 / 4.84; original 50.97; Closer to clean pixels; comp outside blur changed px 0. |
| M11: Modern library — Remove synthetic test label | <a href="moebius-20/cases/M11/source.png"><img src="moebius-20/cases/M11/source.png" width="150"></a> | <a href="moebius-20/cases/M11/mask.png"><img src="moebius-20/cases/M11/mask.png" width="150"></a> | <a href="moebius-20/cases/M11/raw.png"><img src="moebius-20/cases/M11/raw.png" width="150"></a> | <a href="moebius-20/cases/M11/composite.png"><img src="moebius-20/cases/M11/composite.png" width="150"></a> | <a href="moebius-20/cases/M11/clean_eval.png"><img src="moebius-20/cases/M11/clean_eval.png" width="150"></a> | 166.24s; raw / comp MAE 27.89 / 27.20; original 77.84; Closer to clean pixels; comp outside blur changed px 0. |
| M12: Modern library — Remove red elliptical obstruction | <a href="moebius-20/cases/M12/source.png"><img src="moebius-20/cases/M12/source.png" width="150"></a> | <a href="moebius-20/cases/M12/mask.png"><img src="moebius-20/cases/M12/mask.png" width="150"></a> | <a href="moebius-20/cases/M12/raw.png"><img src="moebius-20/cases/M12/raw.png" width="150"></a> | <a href="moebius-20/cases/M12/composite.png"><img src="moebius-20/cases/M12/composite.png" width="150"></a> | <a href="moebius-20/cases/M12/clean_eval.png"><img src="moebius-20/cases/M12/clean_eval.png" width="150"></a> | 157.08s; raw / comp MAE 8.90 / 8.32; original 41.56; Closer to clean pixels; comp outside blur changed px 0. |
| M13: Rainy city — Remove rectangular occluder | <a href="moebius-20/cases/M13/source.png"><img src="moebius-20/cases/M13/source.png" width="150"></a> | <a href="moebius-20/cases/M13/mask.png"><img src="moebius-20/cases/M13/mask.png" width="150"></a> | <a href="moebius-20/cases/M13/raw.png"><img src="moebius-20/cases/M13/raw.png" width="150"></a> | <a href="moebius-20/cases/M13/composite.png"><img src="moebius-20/cases/M13/composite.png" width="150"></a> | <a href="moebius-20/cases/M13/clean_eval.png"><img src="moebius-20/cases/M13/clean_eval.png" width="150"></a> | 149.37s; raw / comp MAE 11.21 / 10.77; original 52.17; Closer to clean pixels; comp outside blur changed px 0. |
| M14: Rainy city — Remove synthetic scratch | <a href="moebius-20/cases/M14/source.png"><img src="moebius-20/cases/M14/source.png" width="150"></a> | <a href="moebius-20/cases/M14/mask.png"><img src="moebius-20/cases/M14/mask.png" width="150"></a> | <a href="moebius-20/cases/M14/raw.png"><img src="moebius-20/cases/M14/raw.png" width="150"></a> | <a href="moebius-20/cases/M14/composite.png"><img src="moebius-20/cases/M14/composite.png" width="150"></a> | <a href="moebius-20/cases/M14/clean_eval.png"><img src="moebius-20/cases/M14/clean_eval.png" width="150"></a> | 170.02s; raw / comp MAE 5.33 / 4.73; original 56.58; Closer to clean pixels; comp outside blur changed px 0. |
| M15: Flower garden — Remove yellow triangle obstruction | <a href="moebius-20/cases/M15/source.png"><img src="moebius-20/cases/M15/source.png" width="150"></a> | <a href="moebius-20/cases/M15/mask.png"><img src="moebius-20/cases/M15/mask.png" width="150"></a> | <a href="moebius-20/cases/M15/raw.png"><img src="moebius-20/cases/M15/raw.png" width="150"></a> | <a href="moebius-20/cases/M15/composite.png"><img src="moebius-20/cases/M15/composite.png" width="150"></a> | <a href="moebius-20/cases/M15/clean_eval.png"><img src="moebius-20/cases/M15/clean_eval.png" width="150"></a> | 188.44s; raw / comp MAE 14.24 / 14.01; original 54.63; Closer to clean pixels; comp outside blur changed px 0. |
| M16: Flower garden — Remove synthetic test label | <a href="moebius-20/cases/M16/source.png"><img src="moebius-20/cases/M16/source.png" width="150"></a> | <a href="moebius-20/cases/M16/mask.png"><img src="moebius-20/cases/M16/mask.png" width="150"></a> | <a href="moebius-20/cases/M16/raw.png"><img src="moebius-20/cases/M16/raw.png" width="150"></a> | <a href="moebius-20/cases/M16/composite.png"><img src="moebius-20/cases/M16/composite.png" width="150"></a> | <a href="moebius-20/cases/M16/clean_eval.png"><img src="moebius-20/cases/M16/clean_eval.png" width="150"></a> | 201.99s; raw / comp MAE 28.02 / 27.61; original 77.53; Closer to clean pixels; comp outside blur changed px 0. |
| M17: Product shelf — Remove red elliptical obstruction | <a href="moebius-20/cases/M17/source.png"><img src="moebius-20/cases/M17/source.png" width="150"></a> | <a href="moebius-20/cases/M17/mask.png"><img src="moebius-20/cases/M17/mask.png" width="150"></a> | <a href="moebius-20/cases/M17/raw.png"><img src="moebius-20/cases/M17/raw.png" width="150"></a> | <a href="moebius-20/cases/M17/composite.png"><img src="moebius-20/cases/M17/composite.png" width="150"></a> | <a href="moebius-20/cases/M17/clean_eval.png"><img src="moebius-20/cases/M17/clean_eval.png" width="150"></a> | 189.62s; raw / comp MAE 16.96 / 16.81; original 81.68; Closer to clean pixels; comp outside blur changed px 0. |
| M18: Product shelf — Remove rectangular occluder | <a href="moebius-20/cases/M18/source.png"><img src="moebius-20/cases/M18/source.png" width="150"></a> | <a href="moebius-20/cases/M18/mask.png"><img src="moebius-20/cases/M18/mask.png" width="150"></a> | <a href="moebius-20/cases/M18/raw.png"><img src="moebius-20/cases/M18/raw.png" width="150"></a> | <a href="moebius-20/cases/M18/composite.png"><img src="moebius-20/cases/M18/composite.png" width="150"></a> | <a href="moebius-20/cases/M18/clean_eval.png"><img src="moebius-20/cases/M18/clean_eval.png" width="150"></a> | 136.43s; raw / comp MAE 5.54 / 5.40; original 106.84; Closer to clean pixels; comp outside blur changed px 0. |
| M19: Abstract graphic — Remove synthetic scratch | <a href="moebius-20/cases/M19/source.png"><img src="moebius-20/cases/M19/source.png" width="150"></a> | <a href="moebius-20/cases/M19/mask.png"><img src="moebius-20/cases/M19/mask.png" width="150"></a> | <a href="moebius-20/cases/M19/raw.png"><img src="moebius-20/cases/M19/raw.png" width="150"></a> | <a href="moebius-20/cases/M19/composite.png"><img src="moebius-20/cases/M19/composite.png" width="150"></a> | <a href="moebius-20/cases/M19/clean_eval.png"><img src="moebius-20/cases/M19/clean_eval.png" width="150"></a> | 145.13s; raw / comp MAE 3.55 / 3.20; original 13.17; Closer to clean pixels; comp outside blur changed px 0. |
| M20: Abstract graphic — Remove yellow triangle obstruction | <a href="moebius-20/cases/M20/source.png"><img src="moebius-20/cases/M20/source.png" width="150"></a> | <a href="moebius-20/cases/M20/mask.png"><img src="moebius-20/cases/M20/mask.png" width="150"></a> | <a href="moebius-20/cases/M20/raw.png"><img src="moebius-20/cases/M20/raw.png" width="150"></a> | <a href="moebius-20/cases/M20/composite.png"><img src="moebius-20/cases/M20/composite.png" width="150"></a> | <a href="moebius-20/cases/M20/clean_eval.png"><img src="moebius-20/cases/M20/clean_eval.png" width="150"></a> | 148.85s; raw / comp MAE 7.63 / 7.53; original 32.68; Closer to clean pixels; comp outside blur changed px 0. |

[Full exact metadata/hashes/timing](moebius-20/results.json) · [Case plan](moebius-20/cases.json) · [Fixture generator](moebius-20/make_fixtures.py) · [CPU inference code](moebius-20/run_case.py) · [Batch runner](moebius-20/run_all.sh) · [Setup script](moebius-20/setup.sh). No weights or credentials in this archive.

### Final verification and aggregate results

All 20 distinct case IDs have 100 SHA-verified, decodable 512×512 original PNGs: source, mask, clean evaluation reference, raw model output, and composite for every case. Raw outputs and composites are each distinct across all 20 cases. Archive CRC verification passed for all members. The 19 fresh runs averaged **162.735 s** native CPU inference (range 136.432–201.992 s); the older historical M01 runtime is shown separately. Across the 19 fresh cases, mean inside-mask source MAE was 59.492, raw output MAE 9.248, and composite MAE 8.908. All 20 composited results improved inside-mask MAE against their clean references; all 20 had zero pixel changes beyond the blurred paste mask. These metrics are diagnostic and not proof of semantic perfection. The cloud workspace reset after the initial M18 completion but before that original was retained, so M18 was rerun once using the same fixture/settings/weights; only the durably archived rerun is scored. There are no pending cases.


## 5. ColorMF grayscale-to-color — 20 matching sources × four variants

All four official ColorMF variants ran locally on CPU, 20/20 each. Each case uses the same untouched grayscale PNG bytes across variants, seed 42, omega=2, one native 256² chroma forward, FP32, 4 CPU threads. Output restored to source dimensions. Color reference images are evaluation-only, never model inputs. No text prompts or text conditioning. Official code MIT and weights CC BY-NC 4.0 for noncommercial research.

Model: [official repository](https://huggingface.co/AdelZakirov/ColorMF/tree/26e1e6b96bc44fe7e691896b9d7d70005809c2fe), [pinned code](https://github.com/AdelZakirov/ColorMF/tree/015d782267e386d8004493c6d2ec12ba95446e98). Source provenance and license per image: [cases.json](colormf-20-matched/cases.json). Chelsea is the exact archived source, re-inferred; the remaining references mix CC0/public-source images and explicitly synthetic prior/generated/procedural images.

| Model | Completed | Published active params | Actual loaded params incl training-only head | Mean CPU inference s | Mean ΔE00 ↓ | Mean ΔE76 ↓ | Mean L error ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| TINY | 20/20 | 4,000,000 | 6,101,120 | 0.771 | 13.451 | 20.104 | 0.1029 |
| S | 20/20 | 22,000,000 | 33,715,712 | 1.795 | 12.951 | 19.558 | 0.1041 |
| B | 20/20 | 116,000,000 | 174,996,224 | 2.149 | 13.146 | 19.365 | 0.1025 |
| L | 20/20 | 406,000,000 | 511,430,912 | 2.921 | 12.608 | 18.464 | 0.0868 |

Metrics: CIEDE2000 and ΔE76 compare each output to one RGB reference; lower is closer to that historical/synthetic source, not necessarily more aesthetically plausible. Colorfulness and chroma error are in [metrics.csv](colormf-20-matched/metrics.csv). L error compares source grayscale lightness to output (quantization/gamut clipping may alter tiny values). Equal case weighting, separate model load timing, no timing claims across different equipment; CPU contention can vary. Model was trained on ImageNet photos; synthetic vector/scientific cases are diagnostic out-of-domain and not a representative ImageNet benchmark. Grayscale cannot disambiguate true color, so none of these generated colors should be treated as historical fact.

Visual preference is based on coherent subject-specific color, region consistency, and reasonable appearance relative to known reference, not speed alone or blind reliance on ΔE. Where the reference color is inherently arbitrary, the explanation labels this uncertainty.

### C01 — Chelsea cat (exact prior fixture)

Provenance: photograph; CC0.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C01](colormf-20-matched/inputs/C01.png) | ![Reference C01](colormf-20-matched/reference/C01.png) | ![tiny C01](colormf-20-matched/tiny/C01.png) | ![s C01](colormf-20-matched/s/C01.png) | ![b C01](colormf-20-matched/b/C01.png) | ![l C01](colormf-20-matched/l/C01.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.341 | 12.769 | 17.241 | 0.1112 |
| S | 2.449 | 12.545 | 17.109 | 0.1132 |
| B | 3.754 | 11.970 | 16.640 | 0.1122 |
| L | 3.490 | 9.876 | 15.173 | 0.1071 |

**Visual choice: L** — Warm fur, green eyes and warm background are most coherent; it is also closest to the reference.

### C02 — Astronaut Eileen Collins

Provenance: photograph/scientific image; Public domain.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C02](colormf-20-matched/inputs/C02.png) | ![Reference C02](colormf-20-matched/reference/C02.png) | ![tiny C02](colormf-20-matched/tiny/C02.png) | ![s C02](colormf-20-matched/s/C02.png) | ![b C02](colormf-20-matched/b/C02.png) | ![l C02](colormf-20-matched/l/C02.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.114 | 14.397 | 23.218 | 0.1070 |
| S | 2.453 | 17.688 | 28.421 | 0.1293 |
| B | 2.941 | 13.109 | 22.134 | 0.1016 |
| L | 2.373 | 14.789 | 23.886 | 0.0988 |

**Visual choice: B** — The red-and-blue flag is distinguished and clothing is relatively neutral. None recovered the distinctive orange suit, so this is a limited preference.

### C03 — Coffee cup on wood

Provenance: photograph/scientific image; CC0.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C03](colormf-20-matched/inputs/C03.png) | ![Reference C03](colormf-20-matched/reference/C03.png) | ![tiny C03](colormf-20-matched/tiny/C03.png) | ![s C03](colormf-20-matched/s/C03.png) | ![b C03](colormf-20-matched/b/C03.png) | ![l C03](colormf-20-matched/l/C03.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 1.415 | 19.985 | 39.901 | 0.1113 |
| S | 3.150 | 17.802 | 35.396 | 0.1059 |
| B | 3.831 | 20.833 | 37.384 | 0.1083 |
| L | 2.375 | 14.011 | 25.744 | 0.1046 |

**Visual choice: L** — Coffee and wood have the most coherent warm color. The cup remains olive instead of red in the reference; its true color cannot be determined from gray.

### C04 — SpaceX Falcon 9 launch

Provenance: photograph/scientific image; Public domain.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C04](colormf-20-matched/inputs/C04.png) | ![Reference C04](colormf-20-matched/reference/C04.png) | ![tiny C04](colormf-20-matched/tiny/C04.png) | ![s C04](colormf-20-matched/s/C04.png) | ![b C04](colormf-20-matched/b/C04.png) | ![l C04](colormf-20-matched/l/C04.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.195 | 17.097 | 21.863 | 0.1120 |
| S | 2.660 | 14.157 | 19.257 | 0.1097 |
| B | 2.816 | 13.348 | 18.760 | 0.1161 |
| L | 2.460 | 9.040 | 12.982 | 0.1091 |

**Visual choice: L** — A dark blue-toned sky and bright warm rocket preserve the night-launch atmosphere most closely.

### C05 — Hubble eXtreme Deep Field

Provenance: photograph/scientific image; Public domain.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C05](colormf-20-matched/inputs/C05.png) | ![Reference C05](colormf-20-matched/reference/C05.png) | ![tiny C05](colormf-20-matched/tiny/C05.png) | ![s C05](colormf-20-matched/s/C05.png) | ![b C05](colormf-20-matched/b/C05.png) | ![l C05](colormf-20-matched/l/C05.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 1.543 | 4.978 | 5.242 | 0.0900 |
| S | 3.897 | 6.247 | 6.164 | 0.0876 |
| B | 4.521 | 4.573 | 4.525 | 0.0863 |
| L | 3.174 | 7.488 | 6.827 | 0.0797 |

**Visual choice: B** — Cool blue star colors appear more plausible than the predominantly green or yellow predictions; no variant recovers the actual diverse star hues.

### C06 — Histology staining

Provenance: photograph/scientific image; No known copyright restrictions per scikit-image official data docs.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C06](colormf-20-matched/inputs/C06.png) | ![Reference C06](colormf-20-matched/reference/C06.png) | ![tiny C06](colormf-20-matched/tiny/C06.png) | ![s C06](colormf-20-matched/s/C06.png) | ![b C06](colormf-20-matched/b/C06.png) | ![l C06](colormf-20-matched/l/C06.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 1.534 | 9.592 | 13.567 | 0.1099 |
| S | 1.872 | 9.932 | 13.399 | 0.1095 |
| B | 1.262 | 10.906 | 14.497 | 0.1108 |
| L | 2.950 | 12.066 | 17.002 | 0.1109 |

**Visual choice: TINY** — Warm brown stain and pale tissue are closest to the supplied reference. This visual preference is not diagnostic or clinically valid.

### C07 — Lion portrait

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C07](colormf-20-matched/inputs/C07.png) | ![Reference C07](colormf-20-matched/reference/C07.png) | ![tiny C07](colormf-20-matched/tiny/C07.png) | ![s C07](colormf-20-matched/s/C07.png) | ![b C07](colormf-20-matched/b/C07.png) | ![l C07](colormf-20-matched/l/C07.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.998 | 10.131 | 20.027 | 0.0996 |
| S | 0.726 | 10.494 | 20.244 | 0.1001 |
| B | 2.403 | 10.048 | 19.241 | 0.0976 |
| L | 2.347 | 10.159 | 19.176 | 0.0996 |

**Visual choice: L** — Warm brown mane and realistic facial shading feel cohesive; all predictions are much less golden than the reference.

### C08 — Alpine mountain

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C08](colormf-20-matched/inputs/C08.png) | ![Reference C08](colormf-20-matched/reference/C08.png) | ![tiny C08](colormf-20-matched/tiny/C08.png) | ![s C08](colormf-20-matched/s/C08.png) | ![b C08](colormf-20-matched/b/C08.png) | ![l C08](colormf-20-matched/l/C08.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.405 | 26.350 | 39.477 | 0.1010 |
| S | 0.155 | 18.212 | 30.789 | 0.0943 |
| B | 2.997 | 17.294 | 26.947 | 0.0953 |
| L | 2.067 | 22.160 | 31.369 | 0.0966 |

**Visual choice: B** — Snow remains neutral white with a cool mountain and sky rather than the unnatural yellow-green Tiny cast.

### C09 — Cafe interior

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C09](colormf-20-matched/inputs/C09.png) | ![Reference C09](colormf-20-matched/reference/C09.png) | ![tiny C09](colormf-20-matched/tiny/C09.png) | ![s C09](colormf-20-matched/s/C09.png) | ![b C09](colormf-20-matched/b/C09.png) | ![l C09](colormf-20-matched/l/C09.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.833 | 14.601 | 23.917 | 0.0983 |
| S | 1.967 | 15.614 | 25.406 | 0.0975 |
| B | 1.677 | 14.984 | 24.550 | 0.0967 |
| L | 2.217 | 13.308 | 23.217 | 0.0944 |

**Visual choice: L** — Warm reddish brick and wood feel plausible for the cafe scene, although the very warm reference lighting is not recovered.

### C10 — City street

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C10](colormf-20-matched/inputs/C10.png) | ![Reference C10](colormf-20-matched/reference/C10.png) | ![tiny C10](colormf-20-matched/tiny/C10.png) | ![s C10](colormf-20-matched/s/C10.png) | ![b C10](colormf-20-matched/b/C10.png) | ![l C10](colormf-20-matched/l/C10.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.932 | 11.357 | 13.845 | 0.1174 |
| S | 1.064 | 10.513 | 12.425 | 0.1172 |
| B | 1.554 | 8.041 | 9.481 | 0.1068 |
| L | 1.801 | 7.474 | 8.770 | 0.1136 |

**Visual choice: L** — Cool street perspective with warmer cars provides clearer and coherent subject-specific separation.

### C11 — Robot portrait

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C11](colormf-20-matched/inputs/C11.png) | ![Reference C11](colormf-20-matched/reference/C11.png) | ![tiny C11](colormf-20-matched/tiny/C11.png) | ![s C11](colormf-20-matched/s/C11.png) | ![b C11](colormf-20-matched/b/C11.png) | ![l C11](colormf-20-matched/l/C11.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.880 | 8.957 | 9.901 | 0.0934 |
| S | 3.641 | 8.167 | 8.712 | 0.0989 |
| B | 1.601 | 10.350 | 11.749 | 0.1158 |
| L | 2.704 | 9.848 | 9.547 | 0.0954 |

**Visual choice: L** — Cool blue-metal shading on the robot with neutral facial/chest plates reads naturally; the true material colors are ambiguous.

### C12 — Sports car

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C12](colormf-20-matched/inputs/C12.png) | ![Reference C12](colormf-20-matched/reference/C12.png) | ![tiny C12](colormf-20-matched/tiny/C12.png) | ![s C12](colormf-20-matched/s/C12.png) | ![b C12](colormf-20-matched/b/C12.png) | ![l C12](colormf-20-matched/l/C12.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 1.049 | 13.042 | 25.245 | 0.0927 |
| S | 1.607 | 13.738 | 25.255 | 0.0759 |
| B | 1.457 | 13.933 | 27.244 | 0.0792 |
| L | 2.118 | 8.101 | 15.403 | 0.0784 |

**Visual choice: L** — Only L clearly predicts the characteristic red sports-car body while retaining the road and sky.

### C13 — Two elephants

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C13](colormf-20-matched/inputs/C13.png) | ![Reference C13](colormf-20-matched/reference/C13.png) | ![tiny C13](colormf-20-matched/tiny/C13.png) | ![s C13](colormf-20-matched/s/C13.png) | ![b C13](colormf-20-matched/b/C13.png) | ![l C13](colormf-20-matched/l/C13.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.262 | 11.327 | 15.892 | 0.1081 |
| S | 0.931 | 12.068 | 16.333 | 0.0991 |
| B | 1.124 | 9.055 | 12.789 | 0.0978 |
| L | 2.994 | 12.702 | 17.621 | 0.0930 |

**Visual choice: B** — Natural earth tones avoid strong pink skies and green casts; closest to the original warm elephants.

### C14 — Fantasy dragon

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C14](colormf-20-matched/inputs/C14.png) | ![Reference C14](colormf-20-matched/reference/C14.png) | ![tiny C14](colormf-20-matched/tiny/C14.png) | ![s C14](colormf-20-matched/s/C14.png) | ![b C14](colormf-20-matched/b/C14.png) | ![l C14](colormf-20-matched/l/C14.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.572 | 4.963 | 5.166 | 0.0855 |
| S | 0.610 | 5.659 | 5.725 | 0.0848 |
| B | 1.017 | 6.206 | 6.289 | 0.0847 |
| L | 2.922 | 7.005 | 6.558 | 0.0834 |

**Visual choice: TINY** — Dark muted scales preserve the low-color fantasy reference more effectively; the dragon's color is inherently arbitrary.

### C15 — Fruit Still Life

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C15](colormf-20-matched/inputs/C15.png) | ![Reference C15](colormf-20-matched/reference/C15.png) | ![tiny C15](colormf-20-matched/tiny/C15.png) | ![s C15](colormf-20-matched/s/C15.png) | ![b C15](colormf-20-matched/b/C15.png) | ![l C15](colormf-20-matched/l/C15.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.806 | 15.299 | 24.313 | 0.1058 |
| S | 0.821 | 15.821 | 26.368 | 0.1464 |
| B | 1.147 | 15.842 | 22.396 | 0.1597 |
| L | 2.313 | 12.792 | 20.570 | 0.0609 |

**Visual choice: L** — Warm colored fruit and table stand apart from the background, but the reference red, yellow and green fruit palette is not recovered.

### C16 — Cottage

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C16](colormf-20-matched/inputs/C16.png) | ![Reference C16](colormf-20-matched/reference/C16.png) | ![tiny C16](colormf-20-matched/tiny/C16.png) | ![s C16](colormf-20-matched/s/C16.png) | ![b C16](colormf-20-matched/b/C16.png) | ![l C16](colormf-20-matched/l/C16.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 2.282 | 13.896 | 21.093 | 0.1437 |
| S | 2.417 | 15.411 | 22.445 | 0.1236 |
| B | 0.575 | 13.072 | 18.408 | 0.1625 |
| L | 2.545 | 15.127 | 22.551 | 0.0619 |

**Visual choice: B** — Warm roof and doorway are separated from the walls; none restore the original red roof and green grass. Arbitrary synthetic palette.

### C17 — Alpine Landscape Illustration

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C17](colormf-20-matched/inputs/C17.png) | ![Reference C17](colormf-20-matched/reference/C17.png) | ![tiny C17](colormf-20-matched/tiny/C17.png) | ![s C17](colormf-20-matched/s/C17.png) | ![b C17](colormf-20-matched/b/C17.png) | ![l C17](colormf-20-matched/l/C17.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.278 | 15.579 | 20.454 | 0.1276 |
| S | 0.491 | 14.103 | 19.626 | 0.0857 |
| B | 0.995 | 19.020 | 24.797 | 0.1068 |
| L | 4.297 | 14.854 | 20.075 | 0.0445 |

**Visual choice: S** — Neutral mountain and water regions remain distinct and avoid an overall brown cast. None recover the synthetic blue sky/water palette.

### C18 — Sailboat

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C18](colormf-20-matched/inputs/C18.png) | ![Reference C18](colormf-20-matched/reference/C18.png) | ![tiny C18](colormf-20-matched/tiny/C18.png) | ![s C18](colormf-20-matched/s/C18.png) | ![b C18](colormf-20-matched/b/C18.png) | ![l C18](colormf-20-matched/l/C18.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.416 | 16.201 | 22.550 | 0.1105 |
| S | 2.093 | 16.135 | 23.568 | 0.1016 |
| B | 2.719 | 22.027 | 29.267 | 0.0760 |
| L | 2.974 | 21.112 | 30.454 | 0.0908 |

**Visual choice: TINY** — A pale blue-gray sky and clean white sails are coherent; all fail the red boat and blue ocean reference colors.

### C19 — Clothing Display

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C19](colormf-20-matched/inputs/C19.png) | ![Reference C19](colormf-20-matched/reference/C19.png) | ![tiny C19](colormf-20-matched/tiny/C19.png) | ![s C19](colormf-20-matched/s/C19.png) | ![b C19](colormf-20-matched/b/C19.png) | ![l C19](colormf-20-matched/l/C19.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.087 | 16.148 | 21.136 | 0.0598 |
| S | 2.453 | 11.761 | 15.284 | 0.1243 |
| B | 1.809 | 15.522 | 21.426 | 0.0594 |
| L | 5.769 | 15.813 | 21.404 | 0.0539 |

**Visual choice: S** — Coherent cloth and contrasting chest pocket without an excessive green cast. None predict the original blue clothing.

### C20 — Geometric Swatches

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C20](colormf-20-matched/inputs/C20.png) | ![Reference C20](colormf-20-matched/reference/C20.png) | ![tiny C20](colormf-20-matched/tiny/C20.png) | ![s C20](colormf-20-matched/s/C20.png) | ![b C20](colormf-20-matched/b/C20.png) | ![l C20](colormf-20-matched/l/C20.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.481 | 12.344 | 18.023 | 0.0739 |
| S | 0.448 | 12.957 | 19.243 | 0.0781 |
| B | 2.773 | 12.786 | 18.776 | 0.0755 |
| L | 4.536 | 14.428 | 20.941 | 0.0603 |

**Visual choice: L** — Clearer distinction between multiple swatches, including blue, yellow and green. No variant can recover the arbitrary original swatch mapping from grayscale.

### Preference totals

{'tiny': 3, 's': 2, 'b': 5, 'l': 10, 'tie': 0}

[Complete measured metrics CSV](colormf-20-matched/metrics.csv) · [All raw metadata](colormf-20-matched/results.json) · [Reproduction scripts](colormf-20-matched/reproduction/README.md)


## 6. FASHN VTON 1.5 — 20 exact person/garment pairs

**Status: COMPLETE. Verified actual output images: 20/20.** This is maskless virtual try-on (not text-conditioned image editing). Each case received exact person and garment PNGs shown below. Human-readable task descriptions define assessment criteria only. No external image generator supplied any evaluation outputs.

### Model and methodology

- Official pinned [FASHN VTON v1.5](https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea), Apache-2.0 model; main 971,813,808 learned parameters. Official parser adds 64,006,866 parameters, and DWPose/YOLOX ONNX pose stack runs on CPU. The parser inherits NVIDIA SegFormer terms; research testing is not blanket commercial clearance.
- Native 576×864, official fast Euler 20 steps, CFG1.5, seed42, skip CFG final step=1, segmentation_free=true. CPU runs use original BF16 checkpoint with strict meta state assignment, parser FP32, Torch 2.8 CPU and ORT thread caps. GPU fallback uses native BF16 on compatible hardware or official source FP32 on pre-Ampere T4 (not an unverified FP16 cast). Exact source/garment bytes and sampling settings remain unchanged; pinned CPU FP32 pose/parser preprocess. GPU and CPU timings are separate and stochastic tensors can differ across devices.
- Exactly 20 distinct pairs. Two official sample photos and 14 deterministic synthetic garment product illustrations: 15 tops, 3 bottoms, 2 one-pieces. One historical CPU case retained with exact raw image SHA and separately reported time. 6 fresh CPU cases and 13 actual GPU fallback cases now available, with the seven prior CPU originals retained. This is controlled garment style/shape transfer across two poses, not comprehensive person diversity or photographic product fidelity; synthetic illustrations are explicitly not real garment photos.
- Source photo [upstream examples](https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea/examples/data) included in Apache-licensed project. No additional person images or user personal data. Original synthetic fixtures and provenance/hashes in [cases.json](fashn-vton-20/cases.json) and [fixture_provenance.json](fashn-vton-20/fixture_provenance.json).
- No paired ground truth exists. Visual review grades garment match (0 wrong,1 partial,2 expected category/color/design visibly transferred) and subject preservation (0 large drift,1 notable local drift,2 broadly preserved). Strict pass requires both 2. Fixed-region RGB MAE compares resized source and output on manually chosen stable face/hat/hair/background/non-target-pants patches: lower is better only as a diagnostic, not a validated face identity or segmentation metric; MAE can be affected by geometry and resizing.

### Summary

| Status | Count |
|---|---:|
| Actual output images SHA verified | 20/20 |
| Fresh local CPU results | 6 |
| Historical verified CPU result | 1 |
| Actual GPU fallback results | 13 |
| Failed attempts (not generated) | 0 |
| Not yet generated | 0 |
| Strict visual pass | 0/20 reviewed |

| Timing / resource metric | Value |
|---|---:|
| Fresh CPU inference mean (s) | 2288.091 |
| Fresh CPU per-case model-load mean (s) | 3.493 |
| Total fresh CPU inference (s) | 13728.547 |
| Peak fresh CPU RSS (GiB) | 4.483 |
| Historical V01 inference (s, separate) | 1235.941 |
| Tesla T4 / torch.float32: actual outputs | 13 |
| Tesla T4 / torch.float32: mean inference incl CPU preprocess (s) | 187.733 |
| Tesla T4 / torch.float32: total inference (s) | 2440.530 |
| Tesla T4 / torch.float32: observed shared model loads (s, not per-case) | 3.123 |
| Tesla T4 / torch.float32: peak allocated GPU VRAM (MiB) | 5426.0 |
| Tesla T4 / torch.float32: peak reserved GPU VRAM (MiB) | 6552.0 |

Do not pool CPU and GPU speeds: GPU model load is shared across cases and precision/hardware differ. Equal seed does not imply identical noise tensors across devices.

### Visual assessment by garment category

| Category | Reviewed | Garment strong (2/2) | Partial (1/2) | Major garment failure (0/2) | Preservation strong (2/2) | Strict both strong |
|---|---:|---:|---:|---:|---:|---:|
| tops | 15 | 8 | 7 | 0 | 0 | 0 |
| bottoms | 3 | 0 | 1 | 2 | 2 | 0 |
| one-pieces | 2 | 0 | 0 | 2 | 0 | 0 |

**Interpretation:** All 20 cases generated valid original images, but zero satisfied this intentionally strict visual rubric. The strongest use case in these exact fixtures is tops (broad color, shape and neckline transfers); subjects/backgrounds often remain recognizable, but hems, fingers, waist and garment fine details frequently drift. All five bottoms/one-piece cases exhibit major or partial garment-length/layering errors. This is not evidence of reliable full-body virtual try-on or accurate product-detail reproduction. Recommend testing real photographed garment flat-lays and broader person poses before production, especially bottoms and one-piece garments. These scores describe these controlled synthetic and official sample cases only, not a general population or paired ground-truth benchmark.

### Individual outputs

### V01 — tops / model

**Task:** Transfer the black T-shirt with FASHN AI logo from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V01 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V01 garment reference" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V01 original FASHN result" src="fashn-vton-20/results/V01/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 1235.941s inference (pose + parsing included), 2.992s model load, peak RSS 4.557GiB, output 576×864.
**Historical original:** separately timed prior CPU session, not pooled with fresh performance.

**Verdict:** Partial — convincing transfer, identity/detail drift (garment 2/2; preservation 1/2). Black short-sleeve tee and white FASHN logo align well with the reference; cloth shading and body pose are plausible. Original seated pose, hat, beige pants, boots and background largely retained, but the left forearm tattoo disappears and the face/skin/hands are mildly re-rendered; belt is less visible. Not an exact selective edit.

**Fixed-region RGB MAE (0–255):** face 2.43, hat 1.74, background_topleft 3.56, background_topright 3.83, pants_if_tops 1.70.

**Output SHA256:** `f79611b440b96ec460ee142f706571aacf0aafe99b6717b1efb4ae6c48a2832c`
[Actual metrics and settings JSON](fashn-vton-20/results/V01/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`.

### V02 — tops / model

**Task:** Transfer the plain white short-sleeve T-shirt from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V02 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V02 garment reference" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V02 original FASHN result" src="fashn-vton-20/results/V02/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2100.717s inference (pose + parsing included), 5.785s model load, peak RSS 4.273GiB, output 576×864.

**Verdict:** Partial — clean garment transfer, minor fit and pose drift (garment 2/2; preservation 1/2). Plain white crewneck short-sleeve tee is rendered convincingly; black logo shirt is gone and color/sleeve/neckline match the white reference. Face, hairstyle, light-gray backdrop and hand-on-pocket pose are substantially retained. New shirt hem is untucked, concealing waist details and changing trouser/hand junction slightly relative to source; hand/arm contours and facial texture also drift. Not a pixel-preserving replacement.

**Fixed-region RGB MAE (0–255):** face 0.94, hair 0.72, background_topleft 1.03, background_topright 0.99, pants_if_tops 28.55.

**Output SHA256:** `33759ccdbde68c82dfe29a7c612cb6592301970a3c3d19ed5ed53f05a3d8ddd0`
[Actual metrics and settings JSON](fashn-vton-20/results/V02/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`.

### V03 — tops / flat-lay

**Task:** Transfer Red short-sleeve T-shirt with a cream central panel from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V03 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V03 garment reference" src="fashn-vton-20/fixtures/G01.png" width="250"></td>
<td><img alt="V03 original FASHN result" src="fashn-vton-20/results/V03/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2007.052s inference (pose + parsing included), 2.420s model load, peak RSS 4.474GiB, output 576×864.

**Verdict:** Partial — synthetic red panel tee transferred, non-target details redrawn (garment 2/2; preservation 1/2). The red short-sleeve crewneck and contrast cream horizontal band follow the deterministic synthetic reference well, including light cuffs. Garment drape and foreshortening look plausible for the seated pose. Face, hat, pants, boots, hand positions and background are substantially retained, but the left forearm tattoo disappears, belt is hidden by the new hem, and a small pale artifact appears behind the right upper arm. Strong style transfer is not exact non-target preservation.

**Fixed-region RGB MAE (0–255):** face 2.09, hat 1.38, background_topleft 3.18, background_topright 3.43, pants_if_tops 1.33.

**Output SHA256:** `f958c2238016b9243d0f26017b3ebecf6b1ba25611e72a5083bd26df8c71caff`
[Actual metrics and settings JSON](fashn-vton-20/results/V03/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `90dd70ace8ea8f4a2dfd792b015ff9dccb67da66802a0b86f6b4ee239fb20a9e`.

### V04 — tops / flat-lay

**Task:** Transfer Red short-sleeve T-shirt with a cream central panel from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V04 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V04 garment reference" src="fashn-vton-20/fixtures/G01.png" width="250"></td>
<td><img alt="V04 original FASHN result" src="fashn-vton-20/results/V04/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2122.593s inference (pose + parsing included), 2.439s model load, peak RSS 4.453GiB, output 576×864.

**Verdict:** Partial — same panel tee transferred to second pose with minor artifacts (garment 2/2; preservation 1/2). Red crewneck and cream chest band transfer consistently from the same synthetic garment used in V03; fitted sleeves show cream cuff bands and natural folds. Original face, hair, light-gray studio and hand-on-pocket pose remain broadly recognizable. There is a small cream vertical notch at the right side of the chest band, the tee is untucked and changes the waist/trouser seam, and hand edges drift slightly. Good garment match, incomplete exact preservation.

**Fixed-region RGB MAE (0–255):** face 0.56, hair 0.37, background_topleft 0.27, background_topright 0.30, pants_if_tops 12.00.

**Output SHA256:** `616639b741a8a57abdfe0fc51839486cce3882815c713fc245b57bca3c964954`
[Actual metrics and settings JSON](fashn-vton-20/results/V04/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `90dd70ace8ea8f4a2dfd792b015ff9dccb67da66802a0b86f6b4ee239fb20a9e`.

### V05 — tops / flat-lay

**Task:** Transfer Teal long-sleeve crewneck knit, mottled texture from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V05 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V05 garment reference" src="fashn-vton-20/fixtures/G02.png" width="250"></td>
<td><img alt="V05 original FASHN result" src="fashn-vton-20/results/V05/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2820.140s inference (pose + parsing included), 2.832s model load, peak RSS 4.464GiB, output 576×864.

**Verdict:** Partial — teal sweater matches color/style but shortened cuffs and texture (garment 1/2; preservation 1/2). The synthetic teal crewneck long-sleeve design becomes a plausible fitted knit top with folds on the seated pose. The hue and broad sleeve shape are accurate, but sleeves finish noticeably above the wrists and the source mottled knit texture is mostly smoothed away. Hat, face, pose, hands, pants, boots and background are recognizable; waistband/belt detail is changed. Tattoo mostly hidden by changed sleeve coverage, so it is not itself proof of tattoo deletion in this case.

**Fixed-region RGB MAE (0–255):** face 2.46, hat 1.81, background_topleft 3.53, background_topright 3.58, pants_if_tops 1.77.

**Output SHA256:** `153cf1dbd3df114c7ff1b3ff74fb16dc08ce6bbe0f9deecf1bf57d0e34e87999`
[Actual metrics and settings JSON](fashn-vton-20/results/V05/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `c1fb3861c012958d2b0545f60ba25c40bc8fe518960b7ab2ee2486df5722bfd2`.

### V06 — tops / flat-lay

**Task:** Transfer Teal long-sleeve crewneck knit, mottled texture from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V06 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V06 garment reference" src="fashn-vton-20/fixtures/G02.png" width="250"></td>
<td><img alt="V06 original FASHN result" src="fashn-vton-20/results/V06/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2440.685s inference (pose + parsing included), 4.783s model load, peak RSS 4.483GiB, output 576×864.

**Verdict:** Partial — teal crewneck consistent across pose, sleeves shortened (garment 1/2; preservation 1/2). The same synthetic teal knit garment used in V05 is rendered with a convincing color, crewneck and fitted long-sleeve shape on the second model; fabric shading and elbow folds are plausible. Both sleeves end well above the wrists and the original mottled knit texture is smoothed out. Face, hair, studio background and hand pose are broadly retained, while new untucked hem, waist seam and hand edge differ from the original. Good try-on preview rather than exact garment/pixel-preserving transfer.

**Fixed-region RGB MAE (0–255):** face 0.57, hair 0.36, background_topleft 0.45, background_topright 0.40, pants_if_tops 8.37.

**Output SHA256:** `232d8a0a8f040b50f197990169495ae7ba96f76166d880b4d8cfe603df3ab7f6`
[Actual metrics and settings JSON](fashn-vton-20/results/V06/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `c1fb3861c012958d2b0545f60ba25c40bc8fe518960b7ab2ee2486df5722bfd2`.

### V07 — tops / flat-lay

**Task:** Transfer Cobalt button-down pinstriped short-sleeve shirt with pocket from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V07 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V07 garment reference" src="fashn-vton-20/fixtures/G03.png" width="250"></td>
<td><img alt="V07 original FASHN result" src="fashn-vton-20/results/V07/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2237.359s inference (pose + parsing included), 2.702s model load, peak RSS 4.394GiB, output 576×864.

**Verdict:** Partial — strong striped button-up transfer, some fine details drift (garment 2/2; preservation 1/2). Cobalt short-sleeve shirt with vertical cream pinstripes, visible contrasting buttons and chest pocket matches the synthetic garment convincingly; folded stripes track the seated posture. Collar becomes simplified and a small notch appears at the shoulder/neck edge. Hat, face, pose, pants/boots and background remain broadly recognizable, and the left forearm tattoo is more retained than V01/V03, but its fine shape and contrast are altered, belt detail changes and hand contours shift slightly.

**Fixed-region RGB MAE (0–255):** face 2.59, hat 1.82, background_topleft 3.61, background_topright 3.73, pants_if_tops 1.78.

**Output SHA256:** `11699ee09362557962833e4fdbe65114d1c1925458ee36a15a2c6bb6517ddffb`
[Actual metrics and settings JSON](fashn-vton-20/results/V07/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `3b38f15f33623fefd52ffb7e356e1e52742ceaaca6f0925415dc6c43e8816570`.

### V08 — tops / flat-lay

**Task:** Transfer Cobalt button-down pinstriped short-sleeve shirt with pocket from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V08 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V08 garment reference" src="fashn-vton-20/fixtures/G03.png" width="250"></td>
<td><img alt="V08 original FASHN result" src="fashn-vton-20/results/V08/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.369s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5426.0/6544.0MiB, peak CPU RSS 3.632GiB, actual 576×864.

**Verdict:** Partial — strong stripes/design, unrequested open placket (garment 1/2; preservation 1/2). Official T4 FP32 output transfers the cobalt blue pinstripes, contrast buttons, collar, short sleeves and chest pocket very convincingly onto the second model. However the source flat-lay is buttoned closed whereas the generated shirt opens broadly at the chest with irregular extra button details and an untucked hem. The face, hairstyle, background and pose remain recognizable, but the waist/hand junction and shirt fit are re-rendered. Strong visual style transfer, not exact garment construction or non-target preservation.

**Fixed-region RGB MAE (0–255):** face 0.64, hair 0.54, background_topleft 0.32, background_topright 0.27, pants_if_tops 30.44.

**Output SHA256:** `241fa092f89914df97b9c898f3942cee570e5bf109deb73a0e8fb2fca28d1903`
[Actual metrics and settings JSON](fashn-vton-20/results/V08/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `3b38f15f33623fefd52ffb7e356e1e52742ceaaca6f0925415dc6c43e8816570`.

### V09 — tops / flat-lay

**Task:** Transfer Navy-and-cream striped polo, visible collar from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V09 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V09 garment reference" src="fashn-vton-20/fixtures/G04.png" width="250"></td>
<td><img alt="V09 original FASHN result" src="fashn-vton-20/results/V09/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.599s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.769GiB, actual 576×864.

**Verdict:** Partial — polo stripes and collar strongly transferred, localized pattern drift (garment 2/2; preservation 1/2). Navy and cream horizontal stripes, short sleeves, polo collar and front placket are recognizable and the shirt conforms naturally to the seated posture. Shoulder and lower-left stripe segments are warped or interrupted compared with the synthetic flat-lay, and button spacing changes. Hat, face, seated pose, beige trousers and boots remain largely recognizable; tattoo is partly retained, belt is hidden under the new hem, hand and tattoo fine details vary. Strong garment appearance, not exact preservation.

**Fixed-region RGB MAE (0–255):** face 2.14, hat 1.72, background_topleft 3.02, background_topright 3.06, pants_if_tops 1.75.

**Output SHA256:** `16499a3f3f4b68d6da55a72b9b32112715ddda8c8a9f1a3b71d07140b0f2a531`
[Actual metrics and settings JSON](fashn-vton-20/results/V09/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `7341dbb977f3d9ae84053323470efb2dad3658cfd75a9b62fde4674daca21d01`.

### V10 — tops / flat-lay

**Task:** Transfer Navy-and-cream striped polo, visible collar from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V10 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V10 garment reference" src="fashn-vton-20/fixtures/G04.png" width="250"></td>
<td><img alt="V10 original FASHN result" src="fashn-vton-20/results/V10/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.695s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.769GiB, actual 576×864.

**Verdict:** Partial — coherent striped polo on second pose with fit and edge drift (garment 2/2; preservation 1/2). The same navy/cream striped polo from V09 appears clearly on the front-facing model with convincing collar, placket, buttons, sleeves and broad horizontal bands. Stripes bow around the chest and warp into the sleeves/waist with a notch near the shoulder; button geometry differs. Face, hairstyle, light backdrop and overall pose are close to the input, while the shirt hangs untucked, torso fit and waist/hand boundaries shift. Good category, pattern and color fidelity; not precise selective preservation.

**Fixed-region RGB MAE (0–255):** face 1.19, hair 1.13, background_topleft 0.96, background_topright 0.88, pants_if_tops 33.58.

**Output SHA256:** `59fc1029c1373fdf744d9d4fcd6d586915b5981215c1e97099751187a26df2b7`
[Actual metrics and settings JSON](fashn-vton-20/results/V10/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `7341dbb977f3d9ae84053323470efb2dad3658cfd75a9b62fde4674daca21d01`.

### V11 — tops / flat-lay

**Task:** Transfer Sage pullover hoodie with pouch pocket and drawstrings from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V11 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V11 garment reference" src="fashn-vton-20/fixtures/G05.png" width="250"></td>
<td><img alt="V11 original FASHN result" src="fashn-vton-20/results/V11/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.810s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.796GiB, actual 576×864.

**Verdict:** Partial — drawstrings and pouch transferred, hood construction incomplete (garment 1/2; preservation 1/2). Sage green pullover, white drawstrings, front kangaroo pouch and long-sleeve look match the synthetic source recognizable features. The hood itself is not clearly visible (a raised crewneck/collar substitutes), cuffs stop above the wrists, mottled knit is smoothed, and the pouch edges are unnaturally rigid. Face, hair, studio background and hand pose remain close, but waist/hem and hand edges shift. Partial construction fidelity and preservation.

**Fixed-region RGB MAE (0–255):** face 1.00, hair 0.95, background_topleft 0.85, background_topright 0.74, pants_if_tops 17.16.

**Output SHA256:** `326d5313fe8332c5cf97032b91d9eb7c5236fd0b735dcfb857b114d7b778be3e`
[Actual metrics and settings JSON](fashn-vton-20/results/V11/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `49dd93289d1e8dff3cc7172ec5bc13b436f39c68780361d0668fb8f196011536`.

### V12 — tops / flat-lay

**Task:** Transfer Mustard short-sleeve V-neck tee from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V12 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V12 garment reference" src="fashn-vton-20/fixtures/G06.png" width="250"></td>
<td><img alt="V12 original FASHN result" src="fashn-vton-20/results/V12/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.602s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — clear V-neck and yellow tee, exact hue and waist differ (garment 2/2; preservation 1/2). The mustard short-sleeved V-neck design transfers cleanly with a recognizable V neckline, sleeve hems and smooth drape. Yellow is slightly brighter/more saturated than the illustrated mustard fixture and the fitted garment is rendered longer and untucked. Face, hairstyle, studio background and frontal hand pose remain close, but waist/hand contours and original trouser waistband are changed. Strong garment category/neckline match, incomplete exact preservation.

**Fixed-region RGB MAE (0–255):** face 0.66, hair 0.54, background_topleft 0.30, background_topright 0.28, pants_if_tops 42.45.

**Output SHA256:** `ecb31931ca2ff397450caeab9b631ed24efa301d6e8e0ee9d5ce301572c49c5e`
[Actual metrics and settings JSON](fashn-vton-20/results/V12/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `787fafee522901f3fd47e6c7208c71efb5c9c6daf003cfce213e51f794a501c4`.

### V13 — tops / flat-lay

**Task:** Transfer Burgundy long-sleeve zip-front jacket from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V13 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V13 garment reference" src="fashn-vton-20/fixtures/G07.png" width="250"></td>
<td><img alt="V13 original FASHN result" src="fashn-vton-20/results/V13/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.809s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — burgundy jacket appearance, closure details lost (garment 1/2; preservation 1/2). The dark burgundy/plum color, structured pointed collar and fitted long-sleeve jacket shape broadly resemble the synthetic zip-front source. The contrasting zipper becomes a faint central seam with no clearly defined zipper hardware, sleeves are shorter than the source, and surface texture is heavily smoothed. Face, hairstyle, gray studio and hand pose remain recognizable, but the untucked hem, waist seam and fingers are re-rendered. Garment closure not faithfully transferred.

**Fixed-region RGB MAE (0–255):** face 0.51, hair 0.36, background_topleft 0.17, background_topright 0.17, pants_if_tops 13.76.

**Output SHA256:** `2879ae658cbc16cec311ba59ca510710c2fce203ceb9f4580275ddeb8417b855`
[Actual metrics and settings JSON](fashn-vton-20/results/V13/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `de69ba82a3f975b38161c1c9a72f5aca76dd508a6460c46cdbc9cf81d21cb028`.

### V14 — tops / flat-lay

**Task:** Transfer Blue-and-cream checkerboard crewneck tee from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V14 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V14 garment reference" src="fashn-vton-20/fixtures/G08.png" width="250"></td>
<td><img alt="V14 original FASHN result" src="fashn-vton-20/results/V14/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 188.040s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — checkerboard color retained, grid fidelity degraded (garment 1/2; preservation 1/2). The blue-and-cream checkerboard crewneck transfers broad colors and part of the right-side square pattern, but many cells become cloudy paint-like patches, irregular blobs or missing grid intersections over the central and left torso. Cuffs acquire extra striped bands and checks warp around folds beyond the regular reference geometry. Face, hair, background and overall pose remain close, but waist/hem and hand junction are re-rendered. This is a clear failure of high-frequency pattern fidelity despite a recognizable shirt.

**Fixed-region RGB MAE (0–255):** face 1.18, hair 1.13, background_topleft 0.93, background_topright 0.86, pants_if_tops 41.49.

**Output SHA256:** `88ce1d6ac6d997368e705415d86ae52347ebb4cb4692df5aac903824e67220e6`
[Actual metrics and settings JSON](fashn-vton-20/results/V14/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `3f4d12ac7245f2cf61827c4d61c7cee7ff55792262066548cb3d581ce604829a`.

### V15 — tops / flat-lay

**Task:** Transfer Forest-green sleeveless tank with fine pinstripes from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V15 target person" src="fashn-vton-20/fixtures/P02.png" width="250"></td>
<td><img alt="V15 garment reference" src="fashn-vton-20/fixtures/G09.png" width="250"></td>
<td><img alt="V15 original FASHN result" src="fashn-vton-20/results/V15/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.946s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — green pinstripes recognizable, sleeveless construction changed (garment 1/2; preservation 1/2). Forest-green base and white vertical pinstripes remain recognizable, but the requested sleeveless tank is rendered with small capped sleeves covering the shoulders. Hue is brighter than the fixture, stripes become irregular or broken with a pale patch near the chest, and the hem is longer/untucked. Face, hair, backdrop and pose are broadly retained while new waist/hand contours differ. Garment construction and fine-line fidelity are only partial.

**Fixed-region RGB MAE (0–255):** face 0.74, hair 0.66, background_topleft 0.50, background_topright 0.41, pants_if_tops 21.70.

**Output SHA256:** `5d8f0e5c415ea74f3cf91542d8404e91c5b2d480f500860bfc612095ac75ffc8`
[Actual metrics and settings JSON](fashn-vton-20/results/V15/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `073cebd2f2beb8cea8a7d3332608948164ac006bb179bf0d79ed5826c959e0ac`.

### V16 — bottoms / flat-lay

**Task:** Transfer Dark indigo denim-style long pants from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V16 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V16 garment reference" src="fashn-vton-20/fixtures/G10.png" width="250"></td>
<td><img alt="V16 original FASHN result" src="fashn-vton-20/results/V16/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.787s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Fail — indigo thighs only, long pants not transferred (garment 0/2; preservation 2/2). Dark indigo appears as smooth knee-length shorts covering the upper legs, but both original tan trouser lower legs remain sharply visible underneath, rather than the requested continuous long denim pants. Denim seams and texture are absent. White shirt, hat, face, tattoo, fingers, seated pose, brown boots and background are strikingly well retained. The garment category/length is a clear failure despite accurate preservation of non-target areas.

**Fixed-region RGB MAE (0–255):** face 0.75, hat 0.72, background_topleft 0.53, background_topright 0.52.

**Output SHA256:** `6181e6c325ca37c607542414defadfb3528355671a1c24e93252981820885acf`
[Actual metrics and settings JSON](fashn-vton-20/results/V16/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `54ee3ff12c7a9234c682a5279ac24e3ff1427662e52c648187cb210947d5a903`.

### V17 — bottoms / flat-lay

**Task:** Transfer Tan lightweight pinstriped trousers from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V17 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V17 garment reference" src="fashn-vton-20/fixtures/G11.png" width="250"></td>
<td><img alt="V17 original FASHN result" src="fashn-vton-20/results/V17/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.821s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Fail — pinstriped trousers rendered as shorts with bare calves (garment 0/2; preservation 1/2). Brown/tan color and white vertical stripes resemble the source, and the stripes follow some fold directions. However, full-length trousers become knee-length shorts, both calves are artificially rendered as bare skin, and the reference pockets, button and hem design are lost. The face, hat, seated position, tattoo, shirt, boots and original backdrop stay recognizable, but removal of the long-leg fabric and altered calf/tan trouser boundaries fail exact preservation. Major garment-length error.

**Fixed-region RGB MAE (0–255):** face 0.43, hat 0.41, background_topleft 0.26, background_topright 0.26.

**Output SHA256:** `5a80bc48a0a470619b89d86970ebbefbcd11f35a870771f75823c646339a65bf`
[Actual metrics and settings JSON](fashn-vton-20/results/V17/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `fbc13be40aa413003e9b08e731fc54d25391038c798874431e8c3a550c1aec2d`.

### V18 — bottoms / flat-lay

**Task:** Transfer Teal knee-length shorts with fly and pockets from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V18 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V18 garment reference" src="fashn-vton-20/fixtures/G12.png" width="250"></td>
<td><img alt="V18 original FASHN result" src="fashn-vton-20/results/V18/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.718s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — teal shorts transferred but original trousers remain underneath (garment 1/2; preservation 2/2). Teal color, short fitted silhouette, waist seam and slight front seam transfer. The requested knee-length shorts become a much shorter garment worn over the original tan trousers, rather than replacing the previous bottoms; pockets, button and hems are indistinct. Face, hairstyle, hat, white tee, original tattoo, hands, boots, seated pose and background are preserved very well. Layering and length undermine garment fidelity despite excellent non-target preservation.

**Fixed-region RGB MAE (0–255):** face 0.40, hat 0.38, background_topleft 0.23, background_topright 0.23.

**Output SHA256:** `609dd1f33d080ceac36fc993402522f03577060a6df4081aab3b3c05fa8e30d5`
[Actual metrics and settings JSON](fashn-vton-20/results/V18/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `4469c1d3878c03256eed483a016ed209cdc81322a039adb491c57ae9f353e23e`.

### V19 — one-pieces / flat-lay

**Task:** Transfer Teal utility coverall with front closure and two breast pockets from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V19 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V19 garment reference" src="fashn-vton-20/fixtures/G13.png" width="250"></td>
<td><img alt="V19 original FASHN result" src="fashn-vton-20/results/V19/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.689s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Fail — utility coverall rendered as short bodysuit over original trousers (garment 0/2; preservation 1/2). Teal short sleeves and two subtle chest-pocket outlines match broad reference cues, but the requested full-leg utility coverall becomes an extremely fitted short bodysuit layered over the unchanged tan trouser legs. Darkened hue, missing zipper, missing full-length legs and altered waist construction are major garment errors. Facial features, hat, seated pose, boots and tattoo remain recognizable, while exposed arm shape/skin shading and hand edges are visibly resynthesized. Full-body garment fidelity fails.

**Fixed-region RGB MAE (0–255):** face 2.81, hat 2.62, background_topleft 3.77, background_topright 3.64.

**Output SHA256:** `d2676ac41ec9d751ed4113dec7ad7c4e5858b98eca3141cfe12cd6ff0ed2a884`
[Actual metrics and settings JSON](fashn-vton-20/results/V19/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `722d1534c94f89302f9aff3e1504214a8d6f9aef550bcc45dc63fd9b10df21a8`.

### V20 — one-pieces / flat-lay

**Task:** Transfer Rust-brown pinstriped full-body jumpsuit with front closure from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V20 target person" src="fashn-vton-20/fixtures/P01.png" width="250"></td>
<td><img alt="V20 garment reference" src="fashn-vton-20/fixtures/G14.png" width="250"></td>
<td><img alt="V20 original FASHN result" src="fashn-vton-20/results/V20/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.645s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Fail — rust pinstriped jumpsuit becomes short garment over tan trousers (garment 0/2; preservation 1/2). Rust/brown base color, white stripes, short sleeves and dark chest-pocket outlines transfer visibly; some stripes distort or break sharply across the waist and bent thigh. The reference full-length jumpsuit is instead rendered as a fitted striped romper over the original tan trouser legs, with no continuous full-leg design, distinct closure or faithful pocket geometry. Facial features, hat, tattoo, boots and seated background remain recognizable, but the hands, skin shading and sleeve/waist boundaries are re-rendered. Major full-body garment-length and pattern failure.

**Fixed-region RGB MAE (0–255):** face 2.45, hat 2.20, background_topleft 3.42, background_topright 3.28.

**Output SHA256:** `690b7067178bfa1fe7244829f32dea9dd0c654523895a47e42d233284e66ad0c`
[Actual metrics and settings JSON](fashn-vton-20/results/V20/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `5f9a4e2ca1f01172c8398b55e28f45322584c64e2edbcbaed5e525c7707356b4`.

### GPU fallback reproduction

The [exact remaining13 Kaggle/Colab notebook](fashn-vton-20/FASHN_VTON_Exact_Remaining_13_GPU_Fallback.ipynb) uses unchanged source references and pinned model weights. Archive raw originals, verify every SHA-256 and retain the seven actual CPU outputs; the [GPU ingest script](fashn-vton-20/ingest_gpu_checkpoint.py) validates evidence without replacing any different existing result.

### CPU reproduction

1. Materialize the immutable fixture files using this report directory. For source code and assets, use the revisions in each case JSON.
2. Install Torch 2.8 CPU and matching torchvision, ONNX Runtime 1.23.2, transformers 4.57.6, einops, scipy, OpenCV, Pillow and pinned upstream source. Use [bootstrap.sh](fashn-vton-20/bootstrap.sh) and [requirements_cpu.txt](fashn-vton-20/requirements_cpu.txt) for CPU setup and [download.py](fashn-vton-20/download.py) for exact checkpoint downloads; [model_manifest.json](fashn-vton-20/model_manifest.json) lists pinned files and hashes.
3. Run [run_single.py](fashn-vton-20/run_single.py) with a case ID on CPU. Run [checkpoint.py](fashn-vton-20/checkpoint.py) to validate each completed case and build a local recovery archive. The runner uses original checkpoint BF16 CPU and does not modify checkpoint tensors.
4. [make_cases.py](fashn-vton-20/make_cases.py) recreates the synthetic garment illustrations from archived upstream sample photos; the provided fixture PNG bytes are canonical. Review scores and observations are in [reviews.json](fashn-vton-20/reviews.json).

Full original output PNGs, not screenshots or re-encoded previews, are embedded above.


## Appendix. MOSS Color and Depth regional-control — 10 distinct prompt pairs (conditional generation, not editing)

These 20 outputs are included here as an explicitly cross-category visual reference, already counted by the generation gallery, not counted as editing outputs. Control maps differ between modalities; there is no common original photo to edit.

**Completed:** 10/10 Color and 10/10 Depth, 20 distinct original PNGs at 512×512. The two initial smoke images were retained byte-for-byte, then only 18 missing cases executed. No mock outputs. GPU session stopped, accelerator None verified.

### Runtime and exact staged configuration

- ComfyUI 0.50.0, commit `cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733`; model revision `2929efe3cdd506c0a430bcfca70a9a8d805cc095`. [Source notes and initial preflight](moss-image/kaggle-staged/README.md).
- Kaggle Tesla T4 ×2, Python 3.13.16, Torch 2.11.0+cu130/CUDA 13.0, total RAM 30,720 MB, total GPU VRAM per device 14,912 MB (logged). Separate subprocess on physical GPU1 for encoder, exits before physical GPU0 denoise+VAE; visible-device remapping logs cuda:0 in each.
- Standard documented INT8 ConvRot text encoder, INT8 SFT DiT file and community Color/Depth LoRA (179 patches attached; video embedder resizing LoRA specifically logged). Native loader reports FP32 model weight dtype/manual cast, FP32 VAE and FP32 encoder compute; quantized storage files unchanged. Actual kernel operation precision may vary, no claim of native BF16 or FP16.
- Original sampler: seed42, ER-SDE/simple, 25 steps, CFG3, flow shift5, TSR0.95, single negative skip layer24, LoRA strength1, control strength1, control window 0–0.6, full denoise, 512². Runtime `--use-pytorch-cross-attention --disable-triton-backend --disable-cuda-malloc --fp32-unet --fp32-vae --fp32-text-enc`.
- First real startup failed before encoding with PyTorch allocator mismatch `cudaMallocAsync != native`. The sole successful correction was upstream `--disable-cuda-malloc` preventing CUDA13 automatic backend switch. Original failure remains in the phase-one log. Corrected native device reports `Tesla T4 : native`.
- Encoder phase returned full conditioning and attention masks, preserved exact SHA and schema. Ten unique positive/negative pairs across 20 cases. Initial encoding 10.021s end-to-end, nine new pairs mean8.910s; no duplicate C01/D01 inference. All 20 case records reference verified native conditioning hashes.
- Full source files and all original fixture PNGs were SHA-pinned to earlier notebook commit `a6fc95bccfbbf964e828a0005449045b0551ffa0`. [Source manifest](moss-image/kaggle-actual-control20/source_manifest.json), [model/environment manifest](moss-image/kaggle-actual-control20/environment.json), [executed source without embedded output duplication](moss-image/kaggle-actual-control20/MOSS_Control_T4_20_Canonical_Source.ipynb). Full exact executed notebook and originals archive preserved separately.

### Timing summary

| Mode | Completed | Mean seconds* | Min | Max |
|---|---:|---:|---:|---:|
| Color | 10/10 | 39.254 | 34.053 | 56.068 |
| Depth | 10/10 | 37.851 | 36.052 | 38.061 |
| Total | 20/20 | 38.553 | 34.053 | 56.068 |

*End-to-end per graph after server starts (queue/conditioning-load/native output included, independent of encoder setup). Sum 771.051s. Smoke C01 cold and D01 warm retained; all others separate same session. Native graph histories and phase logs are included. No measured peak VRAM/host peak claim: logged staged model sizes and RAM preflight are not peaks.

### Paired visual results

The Color control map colors are region IDs, not literal desired output colors; Depth maps are manually authored synthetic near=white/far=black, not estimated photographs. The shared text prompt describes scene semantics and identical seed/settings are used in each pair. This is a qualitative visual assessment of layout and prompt fidelity, not calibrated color/depth measurement or a blind quality study.





### Pair 01

**Exact prompt:** Two ceramic vases on a wooden shelf, tall vase left and round vase right, softly lit studio photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C01 map](moss-image/kaggle-actual-control20/inputs/C01.png) | ![C01 output](moss-image/kaggle-actual-control20/outputs/C01.png) | ![D01 map](moss-image/kaggle-actual-control20/inputs/D01.png) | ![D01 output](moss-image/kaggle-actual-control20/outputs/D01.png) |

- **Color C01** (56.068s): Both render tall left and round right vases on shelf, closely following positions; color map creates distinct regions rather than literal red/green pigment.
- **Depth D01** (36.052s): Both vases in correct size and order; smooth realistic depth, wood shelf.
- **Preference:** Tie; both strong.

### Pair 02

**Exact prompt:** A red hot-air balloon above forested hills in a clear morning sky, landscape photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C02 map](moss-image/kaggle-actual-control20/inputs/C02.png) | ![C02 output](moss-image/kaggle-actual-control20/outputs/C02.png) | ![D02 map](moss-image/kaggle-actual-control20/inputs/D02.png) | ![D02 output](moss-image/kaggle-actual-control20/outputs/D02.png) |

- **Color C02** (34.053s): Main red balloon aligns well above forested hills, but multiple small distant balloons appear despite singular request.
- **Depth D02** (38.061s): One clear red balloon over rolling forested hills; cleaner single-subject scene.
- **Preference:** Depth, fewer distractors.

### Pair 03

**Exact prompt:** Modern architecture with two tall glass towers, plaza in foreground, architectural photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C03 map](moss-image/kaggle-actual-control20/inputs/C03.png) | ![C03 output](moss-image/kaggle-actual-control20/outputs/C03.png) | ![D03 map](moss-image/kaggle-actual-control20/inputs/D03.png) | ![D03 output](moss-image/kaggle-actual-control20/outputs/D03.png) |

- **Color C03** (36.059s): Two glass towers and plaza appear, symmetrical height despite left taller map block.
- **Depth D03** (38.050s): Left tower taller and right tower shorter, more faithful to relative height map; plaza present.
- **Preference:** Depth, better height relation.

### Pair 04

**Exact prompt:** A single apple and a pear on a plate, close-up food photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C04 map](moss-image/kaggle-actual-control20/inputs/C04.png) | ![C04 output](moss-image/kaggle-actual-control20/outputs/C04.png) | ![D04 map](moss-image/kaggle-actual-control20/inputs/D04.png) | ![D04 output](moss-image/kaggle-actual-control20/outputs/D04.png) |

- **Color C04** (38.051s): One apple and one pear on plate, correct count and positions.
- **Depth D04** (38.052s): Two pears plus one apple, incorrect number; shape map loosely interpreted.
- **Preference:** Color, correct count.

### Pair 05

**Exact prompt:** Mountain lake with one mountain left and one right, open water below, natural landscape.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C05 map](moss-image/kaggle-actual-control20/inputs/C05.png) | ![C05 output](moss-image/kaggle-actual-control20/outputs/C05.png) | ![D05 map](moss-image/kaggle-actual-control20/inputs/D05.png) | ![D05 output](moss-image/kaggle-actual-control20/outputs/D05.png) |

- **Color C05** (38.058s): Lake, left and right mountain mass, forest and realistic reflections; irregular peaks differ from map outlines.
- **Depth D05** (38.045s): Two more distinct sharp mountain forms and water plane; realistic reflections.
- **Preference:** Depth, stronger geometry.

### Pair 06

**Exact prompt:** One city bus beside a street tree, daytime street photography.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C06 map](moss-image/kaggle-actual-control20/inputs/C06.png) | ![C06 output](moss-image/kaggle-actual-control20/outputs/C06.png) | ![D06 map](moss-image/kaggle-actual-control20/inputs/D06.png) | ![D06 output](moss-image/kaggle-actual-control20/outputs/D06.png) |

- **Color C06** (38.054s): One bus and tree right; bus mostly visible, angled front and wheel details.
- **Depth D06** (38.051s): One bus and tree right; large tree trunk partly occludes bus edge, stronger foreground layering.
- **Preference:** Color for clearer object framing; depth adds plausible occlusion.

### Pair 07

**Exact prompt:** A table lamp and a stack of books on a desk, cozy interior photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C07 map](moss-image/kaggle-actual-control20/inputs/C07.png) | ![C07 output](moss-image/kaggle-actual-control20/outputs/C07.png) | ![D07 map](moss-image/kaggle-actual-control20/inputs/D07.png) | ![D07 output](moss-image/kaggle-actual-control20/outputs/D07.png) |

- **Color C07** (38.045s): Lamp left, stack of books right, warm indoor realism; books better inside frame.
- **Depth D07** (38.042s): Lamp left and books right, but group of books partially near right edge.
- **Preference:** Color, clearer framing.

### Pair 08

**Exact prompt:** A sailing boat with triangular sail on a calm sea, bright coastal photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C08 map](moss-image/kaggle-actual-control20/inputs/C08.png) | ![C08 output](moss-image/kaggle-actual-control20/outputs/C08.png) | ![D08 map](moss-image/kaggle-actual-control20/inputs/D08.png) | ![D08 output](moss-image/kaggle-actual-control20/outputs/D08.png) |

- **Color C08** (38.045s): Sailboat centered, triangular sails/hull and calm sea; map geometry recognizable.
- **Depth D08** (38.046s): Sailboat similarly centered with triangular sails and hull, similar composition and realistic water.
- **Preference:** Tie; both strong.

### Pair 09

**Exact prompt:** A colorful botanical arrangement of three large leaves rising from a planter, editorial photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C09 map](moss-image/kaggle-actual-control20/inputs/C09.png) | ![C09 output](moss-image/kaggle-actual-control20/outputs/C09.png) | ![D09 map](moss-image/kaggle-actual-control20/inputs/D09.png) | ![D09 output](moss-image/kaggle-actual-control20/outputs/D09.png) |

- **Color C09** (38.059s): Three prominent large leaves above planter, plus smaller surrounding foliage; vibrant composition.
- **Depth D09** (38.056s): Three prominent large leaves with foreground central leaf, plus smaller foliage; planter follows map.
- **Preference:** Tie; both strong, leaf colors not dictated by map.

### Pair 10

**Exact prompt:** A simple still life showing a large cube at left, a sphere at right, and a long platform, studio photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C10 map](moss-image/kaggle-actual-control20/inputs/C10.png) | ![C10 output](moss-image/kaggle-actual-control20/outputs/C10.png) | ![D10 map](moss-image/kaggle-actual-control20/inputs/D10.png) | ![D10 output](moss-image/kaggle-actual-control20/outputs/D10.png) |

- **Color C10** (38.049s): Large cube left, sphere right and platform; clean simple still life.
- **Depth D10** (38.052s): Large cube left, sphere right and long platform, excellent geometric match.
- **Preference:** Tie; both strong.

### Integrity ledger

| Case | seconds | Input SHA256 | Output SHA256 |
|---|---:|---|---|
| C01 | 56.068 | `0bce8c0d0c75ec822c98c9ddbfd50a4bc3e3ef5355371cbb37f4c5c4a5ada91b` | `91fc34aff129df5c7334a5a0f611d263cc7890174aee5fa799ec6601f91d525a` |
| C02 | 34.053 | `8dfbdaf5b7aa255546b7801d0f4217e0941f7deb7a62c2575172c52b0c70d514` | `a70f27b753385ca858ef80e1ccdffe55030aec3fb6d95aaacd2dadc9402f06b0` |
| C03 | 36.059 | `7a3fdc42ae389904934b2af15ac66e4f3baca791a90155a24fb0b25e98316c41` | `c31127f361a20eec43e2a04e666122ce87ca2b928b83207a21874b46dbd27fe9` |
| C04 | 38.051 | `51adcc2df720b0a38c22ff5a1339fde4cf40277ae4a370cfa98f32d377025699` | `881bdb8c211752fca9045e69041f44a895a79a8fd1e105c7deb6e8c8469d5a15` |
| C05 | 38.058 | `21b5c4a0d4b3688a3bfbac8424fc91c7351cac5413dd39235e37f9ac784f4df7` | `ba19e9cb836dc3d8004379f8428afbae8ff8adbf3530061533ff67857837564e` |
| C06 | 38.054 | `a19e6ca0578117d0b30922312584233be89057f9c8c663c5c1b8a3fec4cd82de` | `7e992c11e60f81b243c175ac909f35a32cca4a25c8ac7f265ff86001386ccdda` |
| C07 | 38.045 | `d24c8f0113c1155764efc82b4129b5eeffdccbb2f764266589e2cfd0b01968bb` | `0a0386a03296a171a08237a48fa1edfe1b22f9909619feec8623308a3544c8f1` |
| C08 | 38.045 | `a70b5e17120ab0567810b9b1d1fd7b301f5dd807e585b04dec99d0f163ecde69` | `c6443b86db4f16a65a0d5e0913bbc06cacaed48290e13cc022c05eaab5b7a7f4` |
| C09 | 38.059 | `b66abcd29f093bea695e779dc38802ee3312a3b97a27cf2073eb3ad08b7f912d` | `94b8346bc1291ed9eac5ecc9b8a19541a84d724cf3e48a466865d8370aba3413` |
| C10 | 38.049 | `8db085a0c515681bafa00af0572909d6cd3ef8c34002c42d2a49c7f76770a7ba` | `f326ac9be0ff05a94733950e13473a567519eba678e369d747b688dbe434d718` |
| D01 | 36.052 | `3d08f53c1107e6a66176836801703c358abac24c61092d109082d0b89ea78776` | `06e9cdaea7728e5db9f23acca99df73b42935122012e42cbd24627b4473cffc5` |
| D02 | 38.061 | `9476e8bde3d167d5a4a2467db9eb238c3f5549d749b9b34a91829db31d449514` | `35caf189952a274372308540345e8b65acde1360f915b17a3c3e92a66166cbff` |
| D03 | 38.050 | `4c3851c98617d7f9251f9542577ff2414de529dfe09b262f51bcc8c02169ecea` | `325ec32db6efe0a96da8c6596447158ed1d446886bd03bea3959bfd2bce04e2c` |
| D04 | 38.052 | `5c33dbe9cc857b1e779aa9437d881b67b02a0368a6511b1623fc1fc6e70dc0e8` | `e1eb58a5a16dbbfb8ff5780ce87d2337b56116863f00be43079470f46837da14` |
| D05 | 38.045 | `ab6cd666bab82658ab3170c405b3ee5adcbce7cd77c6d6e4a2895720d957286b` | `372cac087021058e9f89b9671687b48f586976c194027f1e58c20c00a09f746a` |
| D06 | 38.051 | `eb3ae351f403d84d353ccbd5b6b7b2bd310859cffc57d0735429467e0407ffdb` | `d76f9c8ab19900729bf736ccd81cc5dab949645f0614e4bd8a7e6d93479b9554` |
| D07 | 38.042 | `9499f28fb397892b0afbaf305f1903bdd4da6ed880c1ada245d1b4b2b5bb4560` | `a329a607ec976a9a395c15a91d5dc57ebcbf6ff20e13d08b9d05567cd33d427a` |
| D08 | 38.046 | `ac90861ef522ad34b09721a57ebcccf32167c9bca9e71c3f072d3dbdeff174e6` | `a751a8060fcd281ae31f48bbc15c2915dabeb268a54c971ef08db851b5bc3cdc` |
| D09 | 38.056 | `ef001fb264b5ec79a691282db1e4d00b0565297cbfc40195f69da7280392b418` | `e8e863d60d914766df78b10a0994a537142ada754ea38489ae42ec593a7569d1` |
| D10 | 38.052 | `694f496339a3bb78651e737c5719efded62625215d0a567ce2666dc5832e13ef` | `8bd75e37660df259ac79c177449e81716675a4cb7a232d124f4c4d7a4eba2c6b` |

All 40 PNG SHA/dimensions and CRCs, 20 graph SHA and ten conditioning SHA verified independently after download. Original C01 and D01 output hashes unchanged. [Cases](moss-image/kaggle-actual-control20/cases.json), [complete records](moss-image/kaggle-actual-control20/records), [exact graphs](moss-image/kaggle-actual-control20/graphs), [native histories and logs](moss-image/kaggle-actual-control20/logs), [conditioning schema and hashes](moss-image/kaggle-actual-control20/cache). Tensor cache `.pt` binaries are retained in the complete archived evidence, not duplicated in GitHub. No weights or credentials.

Final complete executed archive SHA256: `f66c842d2186677229f8859e91f9a42ec23b45fff8bec64028da805c1b8b05f7` (14,957,232 bytes). Final actual notebook SHA256 `e34ee4c64709995b594dc598b90b24e6cd614ef32eb3a545dac0b68588a8c7df` (11,314,980 bytes).
