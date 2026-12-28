# FLUX.2 Klein 4B — 20-case generation and exact-input editing comparison

**20/20 native model outputs generated successfully and their original PNG bytes verified.** This new benchmark adds FLUX.2 Klein 4B to the earlier [matched FLUX.3 versus MOSS SFT report](../MODEL_COMPARISON.md), without overwriting that report. It uses the identical ten prompt strings (T01–T10) and ten exact reference-conditioned cases (I01–I05 and E01–E05). All three systems use seed 42.

- [Native official FLUX.2 Klein 4B model](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) (pinned revision in run_metadata.json), Diffusers 0.41.0, Torch 2.11.0+cu130, Transformers 5.14.1; FP16 CPU offload on one Kaggle Tesla T4 GPU, 4 steps, CFG 1.
- **Generation resolution differs:** FLUX.2 generates native 1024×1024; the older FLUX.3 and MOSS results are 512×512. Prompt-only visual comparisons below are therefore unmatched in pixel count (not a controlled quality or speed ranking). The ten reference-conditioned edits are all 512×512 and the shared original image bytes, prompts and seed are exact.
- FLUX.3 uses its native reference-conditioned pipeline and required prompt upsampler, 16 Euler steps, CFG 1. Earlier MOSS SFT uses 50 requested Euler steps, CFG 3, strength .55 for img2img and Edit-HQ community LoRA 1.0 for text editing. Native configurations intentionally differ.
- FLUX.2 inference excludes reference preparation and save; full case wall time includes those. Earlier FLUX.3 timing is PUP + generation graph; MOSS CLI wall includes model load/output write. None of these timing values includes initial setup/download. Different hardware sessions, resolution, precision, steps and timing scopes rule out a strictly controlled speed claim. Peak FLUX.2 allocated GPU memory is about 8.10 GiB (allocated tensors only, not total reserved GPU memory, total VRAM or checkpoint size).

## Visual preference snapshot

| Category | Cases | FLUX.2 | FLUX.3 | MOSS SFT | Tie (two or three) |
|---|---:|---:|---:|---:|---:|
| Text-to-image (1024 vs 512) | 10 | 0 | 2 | 0 | 8 |
| Image-to-image (all 512) | 5 | 3 | 2 | 0 | 0 |
| Text editing (all 512) | 5 | 0 | 4 | 0 | 1 |
| Total | 20 | 3 | 8 | 0 | 9 |

The cases are a small fixed suite. One subjective visual review prioritizes the literal prompt and requested geometry/unchanged content, then visible defects and then composition; ties indicate comparable satisfaction. A preference does not mean perfect accuracy or an overall model rank. FLUX.2 is especially strong on the three requested white-mug/vintage and yellow-car transformations, while FLUX.3 more closely preserves some protected regions in these text edits.

## Timing summary (seconds per case)

| Task | Count | FLUX.2 inference mean | FLUX.2 full case wall mean | FLUX.3 PUP+gen graph mean | MOSS CLI wall mean |
|---|---:|---:|---:|---:|---:|
| Generation | 10 | 27.213 | 27.955 | 84.241 | 130.242 |
| Image-to-image | 5 | 20.454 | 20.833 | 62.582 | 96.091 |
| Text editing | 5 | 20.442 | 20.752 | 57.882 | 305.975 |
| All edits | 10 | 20.448 | 20.792 | 60.232 | 201.033 |
| All 20 | 20 | 23.830 | 24.373 | 72.236 | 165.638 |

## Text-edit diagnostic (five large center-text, synthetic reference cards)

These are **not** the separate tiny-text benchmark. A standardized, newly evaluated Tesseract center-band crop (same rectangle x=60–451, y=205–309 for all 512×512 source and output images; 2× enlargement; PSM 7) is used for all three models. Exact target string comparison is case-insensitive with whitespace normalization; the visual judgment is separate. We additionally measure mean per-channel absolute RGB delta outside that fixed center band (0–255). A lower non-target change is desirable here but does not prove exact glyph rendering or pixel identity.

| Metric | FLUX.2 | FLUX.3 | MOSS SFT |
|---|---:|---:|---:|
| Visually readable requested target (full image inspection) | 5/5 | 5/5 | 4/5 |
| Standardized center-crop exact target OCR | 4/5 | 5/5 | 3/5 |
| Mean outside-center-band RGB MAE | 3.110 | 2.200 | 7.358 |

On E02, FLUX.2 visibly reads A7X-29 at full resolution but Tesseract inserts an extra T, and MOSS misreads the 7. MOSS E03 visually loses the target and corrupts the header. None of the models is guaranteed to preserve every pixel; see per-case results for precise evidence. The OCR counts are **not** directly comparable to the previous report's whole-image OCR diagnostic, because this report intentionally uses a synchronized center-crop method on the same original PNGs.

## Reproduce and audit

The [exact canonical fixture list](matched20_cases.json), [run metadata and weight hashes](run_metadata.json), [raw inference results](results.json), [comparison metrics and actual output hashes](comparison_metrics.json), [source-only notebook](reproduction/FLUX2_4B_Matched20_Kaggle.ipynb) and [original evidence/notebook/dataset SHA manifest](reproduction/manifest.json) are included. All 20 FLUX.2 original PNGs and seven unique exact input PNGs are published here; previous MOSS/FLUX.3 originals are embedded using their verified existing repo paths. For reproducibility, use the canonical fixture files directly without resizing source, altering prompts or regenerating an image reference. No credential is embedded; supply an authorized Hugging Face read credential only if needed in Kaggle Secrets.

## All 20 visually inspected cases


### T01 — text to image
**Exact prompt (all three):** lion  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T01.png" width="255" alt="T01 original FLUX2 4B"> | <img src="../flux3-image-klein/01/output.png" width="255" alt="T01 original FLUX3"> | <img src="../moss-image/outputs/sft_T01.png" width="255" alt="T01 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 33.99s inference; 35.01s wall | 70.53s PUP + 51.59s gen = 122.12s graph | 129.58s CLI wall |

**Visual verdict: Tie (all three).** All three depict a recognizable lion with coherent facial detail and fur. FLUX.2 shows a seated frontal lion, FLUX.3 shows a standing whole lion, MOSS gives a sleeping close-up. Framing and posture were unspecified.


**Output SHA-256:** FLUX.2 `ce46d9701ff3cef9471e5dfeaf51d98b1775267751d6775cc59c7424041563ac`; FLUX.3 `1a3601ed7f6dcf0e03a97555c5bbfef7caae310834a71c317f5b7776b839a083`; MOSS `603859098e41ccbe52816cb335352e93a5147f8d095bb4247ab1aac6fb287622`.

### T02 — text to image
**Exact prompt (all three):** tiger  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T02.png" width="255" alt="T02 original FLUX2 4B"> | <img src="../flux3-image-klein/02/output.png" width="255" alt="T02 original FLUX3"> | <img src="../moss-image/outputs/sft_T02.png" width="255" alt="T02 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 27.12s inference; 27.85s wall | 63.76s PUP + 49.26s gen = 113.02s graph | 130.92s CLI wall |

**Visual verdict: Tie (all three).** FLUX.2 shows a standing tiger facing the camera with clearly visible paws, FLUX.3 a whole side-profile tiger in forest, MOSS an intimate portrait with clear stripes and whiskers. All satisfy the simple subject request.


**Output SHA-256:** FLUX.2 `fc32dadbd1d0329320ea7664637ee8e641c468ae514b4c1ea4c703ac12cc0f33`; FLUX.3 `26f2f1ab7ee008dbe2db92046130255544f393bac1b9a5eb5730a8d67a00b2a8`; MOSS `ef779968640e3ca5af204274055253877d0e6dacee101165411b529d86c0f049`.

### T03 — text to image
**Exact prompt (all three):** lion and tiger  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T03.png" width="255" alt="T03 original FLUX2 4B"> | <img src="../flux3-image-klein/03/output.png" width="255" alt="T03 original FLUX3"> | <img src="../moss-image/outputs/sft_T03.png" width="255" alt="T03 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 26.61s inference; 27.27s wall | 64.75s PUP + 49.25s gen = 114.00s graph | 131.10s CLI wall |

**Visual verdict: Tie (FLUX.2 and FLUX.3).** Both FLUX versions clearly compose one lion and one tiger together with legible independent bodies. MOSS also includes both species but crops the lion and tiger much more tightly. FLUX.2 is a frontal paired portrait while FLUX.3 is an equally meaningful wider view.


**Output SHA-256:** FLUX.2 `5b308f23cb14cff65bb856da533f2c02d6c95e00d5dea2cdc553ce3a4fa48d16`; FLUX.3 `57b37b0a113c892bd8d34e1fa582bb4dc5365e7133a6795c74fa1610fcd78bac`; MOSS `697aa52d70c9192a0d99cf444cf3460e116de65a680397756bd6129271ac9cc8`.

### T04 — text to image
**Exact prompt (all three):** lion fighting tiger  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T04.png" width="255" alt="T04 original FLUX2 4B"> | <img src="../flux3-image-klein/04/output.png" width="255" alt="T04 original FLUX3"> | <img src="../moss-image/outputs/sft_T04.png" width="255" alt="T04 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 26.38s inference; 27.00s wall | 47.40s PUP + 40.39s gen = 87.78s graph | 130.84s CLI wall |

**Visual verdict: FLUX.3.** FLUX.3 most explicitly depicts active fighting: both animals show open mouths, grapple with paws and raise dust. FLUX.2 has physical contact but the animals appear more like a close tussle with subdued expressions; MOSS shows an aggressive face-off but the bodies overlap and are cut off.


**Output SHA-256:** FLUX.2 `2a4819c5ac04e874c7ba1add834cce54887f2f46086c922afaf75f932be81bae`; FLUX.3 `5108ead1a759042cdf64f0371a0dc165262d166cee9938e3a46a1eeb6e8eb08d`; MOSS `73eef1b37a34e1683869fa74e18db4153f21d283d799ffa6b78900faf641ebb4`.

### T05 — text to image
**Exact prompt (all three):** lion at train station  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T05.png" width="255" alt="T05 original FLUX2 4B"> | <img src="../flux3-image-klein/05/output.png" width="255" alt="T05 original FLUX3"> | <img src="../moss-image/outputs/sft_T05.png" width="255" alt="T05 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 26.10s inference; 26.83s wall | 52.48s PUP + 29.25s gen = 81.73s graph | 131.33s CLI wall |

**Visual verdict: FLUX.3 (slight).** All three convincingly place a lion beside a train/platform. FLUX.3 makes the setting unusually explicit with a readable CENTRAL STATION sign, a clock, commuters and visible train; FLUX.2 has a clear station scene but the digital sign is less readable. MOSS is a good resting-lion composition without the same location cues.


**Output SHA-256:** FLUX.2 `2faa7f3efd1787af04be8dc92882ca5e919de80d1fe2226670f3da8ed9e75e35`; FLUX.3 `392b2ce7f2c29565499388aa35a35e08ea6619f085afa1eeb3d527394283c943`; MOSS `beb1ddae69f1064f0a7bbc6146a80ed9ff93352733f2657fc73341d7798266f8`.

### T06 — text to image
**Exact prompt (all three):** mountain  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T06.png" width="255" alt="T06 original FLUX2 4B"> | <img src="../flux3-image-klein/06/output.png" width="255" alt="T06 original FLUX3"> | <img src="../moss-image/outputs/sft_T06.png" width="255" alt="T06 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 26.01s inference; 26.73s wall | 38.80s PUP + 21.31s gen = 60.11s graph | 129.08s CLI wall |

**Visual verdict: Tie (all three).** All show convincing mountains: FLUX.2 a sunlit jagged ridge and green valley, FLUX.3 a snowy summit and clear foreground, MOSS a darker dramatic peak. Season, time and composition were unspecified.


**Output SHA-256:** FLUX.2 `c2348c4c0978b732e4781f599af990549233693cb1d3b64e761874fe738680d4`; FLUX.3 `8b18ae08ef8d2b60677f34e5817c0f76de7596e41c32a33e7f1eede68d508a3e`; MOSS `a85a05c55a50944df39741602a148030f32597d38e27abfa64cb97dc525349c4`.

### T07 — text to image
**Exact prompt (all three):** coffee shop  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T07.png" width="255" alt="T07 original FLUX2 4B"> | <img src="../flux3-image-klein/07/output.png" width="255" alt="T07 original FLUX3"> | <img src="../moss-image/outputs/sft_T07.png" width="255" alt="T07 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 26.00s inference; 26.77s wall | 56.50s PUP + 20.08s gen = 76.58s graph | 130.29s CLI wall |

**Visual verdict: Tie (FLUX.2 and FLUX.3).** Both FLUX images show an actual café interior with patrons and a counter, with the FLUX.3 counter more visibly stocked and FLUX.2 showing a wider group. MOSS makes a cup advertisement with unnecessary letters, not the literal shop interior.


**Output SHA-256:** FLUX.2 `c04bcae077e60d0b86695f9ea4fa1a211a51559854258008fb095ef6a7fc73a0`; FLUX.3 `1e621f1c55a51f49b61aac2509b41fdf4a3d97cdbced49365f56d5ddfbdb6bb5`; MOSS `cec5b651960fe6a6a32b5a44e7043a3306fb408b06d61adff384252afad9e215`.

### T08 — text to image
**Exact prompt (all three):** city street  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T08.png" width="255" alt="T08 original FLUX2 4B"> | <img src="../flux3-image-klein/08/output.png" width="255" alt="T08 original FLUX3"> | <img src="../moss-image/outputs/sft_T08.png" width="255" alt="T08 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 26.54s inference; 27.19s wall | 48.58s PUP + 17.19s gen = 65.77s graph | 129.71s CLI wall |

**Visual verdict: Tie (all three).** All three are credible city streets with pedestrians or cars and strong perspective. FLUX.2 is a bright centered street, FLUX.3 shows an active intersection and MOSS an evening avenue. The prompt does not require any specific activity or viewpoint.


**Output SHA-256:** FLUX.2 `6df067271151c2dfed57562b7529200c6f5ddfad54a274e84291dcee9e3fa4c5`; FLUX.3 `9addf31eb3df2ec32c60e24a0439a6f5d21f092dd850a4bf7d80e04a9a8f9237`; MOSS `2543f68ce6d4faf6bdd05643aaa6acf29d884ab9ec46f6ca055f61ca4a3a211f`.

### T09 — text to image
**Exact prompt (all three):** robot  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T09.png" width="255" alt="T09 original FLUX2 4B"> | <img src="../flux3-image-klein/09/output.png" width="255" alt="T09 original FLUX3"> | <img src="../moss-image/outputs/sft_T09.png" width="255" alt="T09 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 27.17s inference; 27.91s wall | 46.41s PUP + 18.08s gen = 64.49s graph | 129.81s CLI wall |

**Visual verdict: Tie (FLUX.2 and FLUX.3).** Both FLUX outputs clearly depict coherent full-body humanoid robots; FLUX.2 isolates a sleek robot against a neutral background and FLUX.3 places a more detailed robot in a workshop. MOSS depicts an attractive smaller cartoon robot but adds prominent garbled lettering.


**Output SHA-256:** FLUX.2 `96cfdaf528c98e9632b9ea0624207400fd54dd4a5612f6a35a3275149e772364`; FLUX.3 `2375fbf6abef4ab982c0ae646a99b0f20dd55a54e8cffe8a13fe9ae7fa018492`; MOSS `2897173f2341299ca117222c29504d95929e3ac3517943b09254dda24f96b778`.

### T10 — text to image
**Exact prompt (all three):** red sports car  
**Input image:** None (prompt-only; different native output resolution).

| FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- |
| <img src="outputs/T10.png" width="255" alt="T10 original FLUX2 4B"> | <img src="../flux3-image-klein/10/output.png" width="255" alt="T10 original FLUX3"> | <img src="../moss-image/outputs/sft_T10.png" width="255" alt="T10 original MOSS"> |
| 1024×1024 | 512×512 | 512×512 |
| 26.21s inference; 26.99s wall | 39.72s PUP + 17.08s gen = 56.79s graph | 129.76s CLI wall |

**Visual verdict: Tie (all three).** All three show a realistic red sports car with credible proportions: FLUX.2 on a sunlit road, FLUX.3 on a racetrack, MOSS driving along a forest road. None of those settings was specified.


**Output SHA-256:** FLUX.2 `91131b1e3bc6c8d093a2c844ed936aaad57970e1fd5c6eb015db788b2c969a97`; FLUX.3 `948a979d8c4adca58e90976b09fedd214cb7d9da50abd77123f3fd041c9ddd34`; MOSS `ffb5ef203e9bd81b1f3aeb85a56c2a70613e40e0df233000f0b73625d44bb0ee`.

### I01 — image edit
**Exact prompt (all three):** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions  
**Exact shared input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/mug.png" width="255" alt="I01 shared input"> | <img src="outputs/I01.png" width="255" alt="I01 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/I01/flux.png" width="255" alt="I01 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/I01/moss.png" width="255" alt="I01 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.29s inference; 20.71s wall | 36.56s PUP + 28.36s gen = 64.92s graph | 95.42s CLI wall |

**Visual verdict: FLUX.3 (slight).** Both FLUX variants convert the red flat mug into realistic glazed blue ceramic on wood and preserve the right-hand plant. FLUX.3 better preserves the original table horizon and brown pot; FLUX.2 shifts the table horizon and recolors the pot to light stone. MOSS leaves a reddish stylized mug.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 41.251, FLUX.3 43.687, MOSS 14.262.

**Output SHA-256:** FLUX.2 `4b897b92b60443d1a13399165aba301d851eb5ebaef23b8d43c171d2b149a681`; FLUX.3 `55b914585a03e4a2715553f688d104b7fc85e6f0f20151f4f9d809ea063032ec`; MOSS `b49036b463ff6339e0793a1488f533b352ea21948b1a9ef5089da9ad00809824`.

### I02 — image edit
**Exact prompt (all three):** A red ceramic mug in a watercolor illustration, preserve the original composition  
**Exact shared input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/mug.png" width="255" alt="I02 shared input"> | <img src="outputs/I02.png" width="255" alt="I02 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/I02/flux.png" width="255" alt="I02 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/I02/moss.png" width="255" alt="I02 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.37s inference; 20.78s wall | 35.65s PUP + 28.16s gen = 63.81s graph | 96.31s CLI wall |

**Visual verdict: FLUX.3 (slight).** Both FLUX variants produce genuine watercolor paper/pigment texture while keeping the red mug and right-hand plant. FLUX.3 more faithfully preserves the original full-width table and background color blocks; FLUX.2 fades the table into white paper and changes the planter. MOSS remains a flat vector-style illustration.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 55.852, FLUX.3 18.493, MOSS 15.130.

**Output SHA-256:** FLUX.2 `7b618c6ded59a3a0d0a2424635519cba8c866270e8833fcf43bd5a547a31d9ee`; FLUX.3 `9cba605b3a28be382f434d1356f6b566d8f953db8e9c414ccb9c45e46c5195a9`; MOSS `5a6cac7e88258e6c41d68c380b21ab8960a4d35de3c2a80ceda03d71fd3fd111`.

### I03 — image edit
**Exact prompt (all three):** A matte white mug beside a small plant, bright morning window light  
**Exact shared input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/mug.png" width="255" alt="I03 shared input"> | <img src="outputs/I03.png" width="255" alt="I03 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/I03/flux.png" width="255" alt="I03 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/I03/moss.png" width="255" alt="I03 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.75s inference; 21.15s wall | 33.69s PUP + 26.12s gen = 59.81s graph | 95.82s CLI wall |

**Visual verdict: FLUX.2.** FLUX.2 directly conveys the matte white mug and morning window light with a visible lit window, natural cast shadows and realistic plant. FLUX.3 turns the mug white and shows a diagonal sunbeam, but remains a flat illustration. MOSS keeps a muted red mug without distinct window lighting.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 64.736, FLUX.3 32.255, MOSS 17.258.

**Output SHA-256:** FLUX.2 `eba4c8693fb161f5df6b47bf530f57fb17672c134bf720f03d58922f4e99f55b`; FLUX.3 `85dd848f22bfcf8baa76e6fec593d7ec6306d1df340276cadd4d72eebb2990ce`; MOSS `5cff13aa3dd8c161f8dc0a0bf72655bd80b8d36550e362cfc3a2e4ba69f7c0ca`.

### I04 — image edit
**Exact prompt (all three):** A sleek bright yellow sports car on a grey road, preserve side profile and road layout  
**Exact shared input SHA-256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/car.png" width="255" alt="I04 shared input"> | <img src="outputs/I04.png" width="255" alt="I04 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/I04/flux.png" width="255" alt="I04 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/I04/moss.png" width="255" alt="I04 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.48s inference; 20.81s wall | 35.62s PUP + 27.12s gen = 62.74s graph | 96.01s CLI wall |

**Visual verdict: FLUX.2.** FLUX.2 produces a bright yellow realistic sports coupe facing right (as the input does), in side profile on the same horizontal grey road/stripe layout. FLUX.3 is also sleek and yellow but reverses the car orientation; MOSS preserves the right-facing shape and recolors it but retains the boxy original silhouette.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 56.055, FLUX.3 22.068, MOSS 26.925.

**Output SHA-256:** FLUX.2 `384c991c8e1411d2f76f8e6675a3697c7aae8652768f9a256e7a0d9958837347`; FLUX.3 `05a93e1849d75b91f6bf68bdad5f002c953fed2c82ca86675c0dcb72c9539c58`; MOSS `3697d2f3a71c10366c9749b942a6738ef10cfbc0db6f01e931374afc5489253b`.

### I05 — image edit
**Exact prompt (all three):** A vintage dark green sports car on the same road, preserve composition  
**Exact shared input SHA-256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/car.png" width="255" alt="I05 shared input"> | <img src="outputs/I05.png" width="255" alt="I05 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/I05/flux.png" width="255" alt="I05 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/I05/moss.png" width="255" alt="I05 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.38s inference; 20.72s wall | 35.38s PUP + 26.24s gen = 61.63s graph | 96.89s CLI wall |

**Visual verdict: FLUX.2.** FLUX.2 delivers a dark-green vintage-style coupe facing right on the original road with stripe retained. FLUX.3 turns the car left, reduces its scale and keeps flat styling. MOSS remains red and does not achieve the requested transformation.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 18.837, FLUX.3 21.184, MOSS 12.422.

**Output SHA-256:** FLUX.2 `2251e3340af31b24bfb34f6ab927939076955db6726a9b58caf30105c21e732c`; FLUX.3 `58a7e68325a02b2c257f3480326c0aa2f72a5948a0b4ebb99650e214f13c100e`; MOSS `9330065bbd6674b28b72bfc5c57729fda167ec23c32941249296078d24af4014`.

### E01 — image edit
**Exact prompt (all three):** Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Exact shared input SHA-256:** `bfc08f41cf2a304e292ca9109a6d5a91c0ae74a1c9a4a292bd953a3094ae7efb`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/E01_reference.png" width="255" alt="E01 shared input"> | <img src="outputs/E01.png" width="255" alt="E01 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/E01/flux.png" width="255" alt="E01 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/E01/moss.png" width="255" alt="E01 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.37s inference; 20.68s wall | 41.57s PUP + 26.10s gen = 67.67s graph | 307.32s CLI wall |

**Visual verdict: FLUX.3 (slight).** All three visibly replace the centered name with MOJAM and retain the header and controls. FLUX.3 has the smallest non-target-band RGB change and retains the original cream background more closely. FLUX.2 is a strong edit but slightly shifts background color; MOSS also shifts the target upward and warms the image.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 4.209, FLUX.3 3.102, MOSS 8.410.

| Diagnostic | FLUX.2 | FLUX.3 | MOSS SFT |
|---|---|---|---|
| Target ROI OCR | MOJAM | MOJAM | MOJAM |
| Outside center-band RGB MAE | 3.120 | 2.001 | 7.373 |

**Output SHA-256:** FLUX.2 `9b03fbfeba43d670db06fef15baff7e15d436e6efddbd19bd4cdfe350ef4fe2f`; FLUX.3 `14d805ea9c9c6ad183ddf0c6b3da514955ccf0b5eb583c883c9e0c9aed83d519`; MOSS `67407d8bbeb95f2656cdf3c4478c64bddd6bcfd6239af215ac2b66b3c75f298f`.

### E02 — image edit
**Exact prompt (all three):** Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Exact shared input SHA-256:** `056212f6ac5db02de8dcd025a16ffdb7ae0e956f629d08cbff0f2a95f45c483c`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/E02_reference.png" width="255" alt="E02 shared input"> | <img src="outputs/E02.png" width="255" alt="E02 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/E02/flux.png" width="255" alt="E02 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/E02/moss.png" width="255" alt="E02 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.55s inference; 20.86s wall | 27.51s PUP + 28.12s gen = 55.63s graph | 305.43s CLI wall |

**Visual verdict: Tie (FLUX.2 and FLUX.3).** All three visually read A7X-29. FLUX.2 and FLUX.3 retain the source text scale and baseline substantially better than MOSS, which shrinks and narrows the code. At full 512px both FLUX codes are legible. The standardized crop OCR misreads FLUX.2 as A7TX-29 and MOSS as A1X-29, illustrating OCR limitations; FLUX.3 is exact.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 3.635, FLUX.3 3.248, MOSS 8.789.

| Diagnostic | FLUX.2 | FLUX.3 | MOSS SFT |
|---|---|---|---|
| Target ROI OCR | A7TX-29 | A7X-29 | A1X-29 |
| Outside center-band RGB MAE | 3.052 | 3.128 | 8.152 |

**Output SHA-256:** FLUX.2 `7bbfde46cc2f3af231374ae9e6d20f7ef3eca8d918e46cc66dd8bd24b6e612ed`; FLUX.3 `47ec4895ff8137b172cd0bc6dcf9752c32f54aac389817f3b52c08ed05047c81`; MOSS `7bd3e104f1529fcebd82a9b8eda5acf2bc59c8f4227dc338c5b23d3b8486fb40`.

### E03 — image edit
**Exact prompt (all three):** Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Exact shared input SHA-256:** `a0c5fa7a785049c45c024aecadce94808a4b095d962604cf656aa748e294226d`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/E03_reference.png" width="255" alt="E03 shared input"> | <img src="outputs/E03.png" width="255" alt="E03 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/E03/flux.png" width="255" alt="E03 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/E03/moss.png" width="255" alt="E03 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.42s inference; 20.73s wall | 30.42s PUP + 26.12s gen = 56.55s graph | 305.73s CLI wall |

**Visual verdict: FLUX.3 (slight).** FLUX.2 and FLUX.3 both visibly render 128 ms (confirmed at full resolution), retain RESPONSE LATENCY and both lower controls. FLUX.3 produces a smaller non-target-band change. MOSS removes the middle target and garbles the protected header.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 2.769, FLUX.3 2.078, MOSS 8.041.

| Diagnostic | FLUX.2 | FLUX.3 | MOSS SFT |
|---|---|---|---|
| Target ROI OCR | 128 ms | 128 ms | - |
| Outside center-band RGB MAE | 2.901 | 2.007 | 7.721 |

**Output SHA-256:** FLUX.2 `517842e6f3ea8c12ffd12e5bc27a94e64c1f0f61e4671ae1371151a271b0dbed`; FLUX.3 `03ad8d8b579bd8e4f70c9c4e0831fbd7ba436c21d81dad65145ce8240d2f1b1e`; MOSS `697fb29a92ebac8b2399ea5f71d434f44dbf3a1b78bdf1ce63a224270ca0b314`.

### E04 — image edit
**Exact prompt (all three):** Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Exact shared input SHA-256:** `ed7aa1ffea5d55d7999130e06dd7f47af50e5668e2b6cfdc915eecdc90e9765a`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/E04_reference.png" width="255" alt="E04 shared input"> | <img src="outputs/E04.png" width="255" alt="E04 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/E04/flux.png" width="255" alt="E04 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/E04/moss.png" width="255" alt="E04 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.26s inference; 20.58s wall | 30.45s PUP + 25.25s gen = 55.69s graph | 306.16s CLI wall |

**Visual verdict: FLUX.3 (slight).** All three visibly render 19:45 and preserve other words. FLUX.2 and FLUX.3 maintain the original text size better than MOSS, which slightly enlarges it. FLUX.3 has the lowest non-target-band RGB change.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 3.259, FLUX.3 2.262, MOSS 9.117.

| Diagnostic | FLUX.2 | FLUX.3 | MOSS SFT |
|---|---|---|---|
| Target ROI OCR | 19:45 | 19:45 | 19:45 |
| Outside center-band RGB MAE | 3.048 | 1.942 | 8.709 |

**Output SHA-256:** FLUX.2 `2a6316ba087cb35622e738308e4aae56089717882bd1d7b6a51a0c400bdfc8bf`; FLUX.3 `a9db2494405046e8f229d8652041ef7eb1eb47ed9e4541d62fb5d2463dea7a1f`; MOSS `c2722115f2468ef80e9fb70377de8b0a2bdca056256e3a4538fafb00f9533dee`.

### E05 — image edit
**Exact prompt (all three):** Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Exact shared input SHA-256:** `0c9de78f64854fe4400229bd665f075074274281782c6a45600027d2dd74e4bc`.

| Exact source input | FLUX.2 Klein 4B | FLUX.3 Image Klein | MOSS SFT |
| --- | --- | --- | --- |
| <img src="inputs/E05_reference.png" width="255" alt="E05 shared input"> | <img src="outputs/E05.png" width="255" alt="E05 original FLUX2 4B"> | <img src="../flux3-moss-strict-38/cases/E05/flux.png" width="255" alt="E05 original FLUX3"> | <img src="../flux3-moss-strict-38/cases/E05/moss.png" width="255" alt="E05 original MOSS"> |
| 512×512 | 512×512 | 512×512 | 512×512 |
| 512×512 exact PNG | 20.60s inference; 20.91s wall | 27.75s PUP + 26.13s gen = 53.88s graph | 305.23s CLI wall |

**Visual verdict: FLUX.3 (slight).** All three visibly render $5.50 and preserve the heading and controls. FLUX.3 is closest in background and non-target-band pixel change; FLUX.2 is a clean-looking comparable edit, while MOSS gives a warmer overall background and slightly bolder target.

Full-image source RGB MAE (not prompt accuracy): FLUX.2 3.494, FLUX.3 2.414, MOSS 5.128.

| Diagnostic | FLUX.2 | FLUX.3 | MOSS SFT |
|---|---|---|---|
| Target ROI OCR | $5.50 | $5.50 | $5.50 |
| Outside center-band RGB MAE | 3.426 | 1.921 | 4.834 |

**Output SHA-256:** FLUX.2 `9b712031b241186daea6989d615383d8067b17e85e28a588a52b9095eca03cb0`; FLUX.3 `d0f273568c28f5901a24239cf5d18c630fbd880ddb5b7b1d339e1f7aae9db8cf`; MOSS `6714d92ff9509161fd6a8779b13f8ad6803301f433225d6d7c78217e7b4fea40`.

