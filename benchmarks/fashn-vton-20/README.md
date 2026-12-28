# FASHN VTON v1.5 — 20-case exact-pair CPU and GPU fallback virtual try-on benchmark

**Status: COMPLETE. Verified actual output images: 20/20.** This is maskless virtual try-on (not text-conditioned image editing). Each case received exact person and garment PNGs shown below. Human-readable task descriptions define assessment criteria only. No external image generator supplied any evaluation outputs.

## Model and methodology

- Official pinned [FASHN VTON v1.5](https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea), Apache-2.0 model; main 971,813,808 learned parameters. Official parser adds 64,006,866 parameters, and DWPose/YOLOX ONNX pose stack runs on CPU. The parser inherits NVIDIA SegFormer terms; research testing is not blanket commercial clearance.
- Native 576×864, official fast Euler 20 steps, CFG1.5, seed42, skip CFG final step=1, segmentation_free=true. CPU runs use original BF16 checkpoint with strict meta state assignment, parser FP32, Torch 2.8 CPU and ORT thread caps. GPU fallback uses native BF16 on compatible hardware or official source FP32 on pre-Ampere T4 (not an unverified FP16 cast). Exact source/garment bytes and sampling settings remain unchanged; pinned CPU FP32 pose/parser preprocess. GPU and CPU timings are separate and stochastic tensors can differ across devices.
- Exactly 20 distinct pairs. Two official sample photos and 14 deterministic synthetic garment product illustrations: 15 tops, 3 bottoms, 2 one-pieces. One historical CPU case retained with exact raw image SHA and separately reported time. 6 fresh CPU cases and 13 actual GPU fallback cases now available, with the seven prior CPU originals retained. This is controlled garment style/shape transfer across two poses, not comprehensive person diversity or photographic product fidelity; synthetic illustrations are explicitly not real garment photos.
- Source photo [upstream examples](https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea/examples/data) included in Apache-licensed project. No additional person images or user personal data. Original synthetic fixtures and provenance/hashes in [cases.json](cases.json) and [fixture_provenance.json](fixture_provenance.json).
- No paired ground truth exists. Visual review grades garment match (0 wrong,1 partial,2 expected category/color/design visibly transferred) and subject preservation (0 large drift,1 notable local drift,2 broadly preserved). Strict pass requires both 2. Fixed-region RGB MAE compares resized source and output on manually chosen stable face/hat/hair/background/non-target-pants patches: lower is better only as a diagnostic, not a validated face identity or segmentation metric; MAE can be affected by geometry and resizing.

## Summary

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

## Visual assessment by garment category

| Category | Reviewed | Garment strong (2/2) | Partial (1/2) | Major garment failure (0/2) | Preservation strong (2/2) | Strict both strong |
|---|---:|---:|---:|---:|---:|---:|
| tops | 15 | 8 | 7 | 0 | 0 | 0 |
| bottoms | 3 | 0 | 1 | 2 | 2 | 0 |
| one-pieces | 2 | 0 | 0 | 2 | 0 | 0 |

**Interpretation:** All 20 cases generated valid original images, but zero satisfied this intentionally strict visual rubric. The strongest use case in these exact fixtures is tops (broad color, shape and neckline transfers); subjects/backgrounds often remain recognizable, but hems, fingers, waist and garment fine details frequently drift. All five bottoms/one-piece cases exhibit major or partial garment-length/layering errors. This is not evidence of reliable full-body virtual try-on or accurate product-detail reproduction. Recommend testing real photographed garment flat-lays and broader person poses before production, especially bottoms and one-piece garments. These scores describe these controlled synthetic and official sample cases only, not a general population or paired ground-truth benchmark.

## Individual outputs

### V01 — tops / model

**Task:** Transfer the black T-shirt with FASHN AI logo from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V01 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V01 garment reference" src="fixtures/P02.png" width="250"></td>
<td><img alt="V01 original FASHN result" src="results/V01/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 1235.941s inference (pose + parsing included), 2.992s model load, peak RSS 4.557GiB, output 576×864.
**Historical original:** separately timed prior CPU session, not pooled with fresh performance.

**Verdict:** Partial — convincing transfer, identity/detail drift (garment 2/2; preservation 1/2). Black short-sleeve tee and white FASHN logo align well with the reference; cloth shading and body pose are plausible. Original seated pose, hat, beige pants, boots and background largely retained, but the left forearm tattoo disappears and the face/skin/hands are mildly re-rendered; belt is less visible. Not an exact selective edit.

**Fixed-region RGB MAE (0–255):** face 2.43, hat 1.74, background_topleft 3.56, background_topright 3.83, pants_if_tops 1.70.

**Output SHA256:** `f79611b440b96ec460ee142f706571aacf0aafe99b6717b1efb4ae6c48a2832c`
[Actual metrics and settings JSON](results/V01/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`.

### V02 — tops / model

**Task:** Transfer the plain white short-sleeve T-shirt from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V02 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V02 garment reference" src="fixtures/P01.png" width="250"></td>
<td><img alt="V02 original FASHN result" src="results/V02/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2100.717s inference (pose + parsing included), 5.785s model load, peak RSS 4.273GiB, output 576×864.

**Verdict:** Partial — clean garment transfer, minor fit and pose drift (garment 2/2; preservation 1/2). Plain white crewneck short-sleeve tee is rendered convincingly; black logo shirt is gone and color/sleeve/neckline match the white reference. Face, hairstyle, light-gray backdrop and hand-on-pocket pose are substantially retained. New shirt hem is untucked, concealing waist details and changing trouser/hand junction slightly relative to source; hand/arm contours and facial texture also drift. Not a pixel-preserving replacement.

**Fixed-region RGB MAE (0–255):** face 0.94, hair 0.72, background_topleft 1.03, background_topright 0.99, pants_if_tops 28.55.

**Output SHA256:** `33759ccdbde68c82dfe29a7c612cb6592301970a3c3d19ed5ed53f05a3d8ddd0`
[Actual metrics and settings JSON](results/V02/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`.

### V03 — tops / flat-lay

**Task:** Transfer Red short-sleeve T-shirt with a cream central panel from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V03 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V03 garment reference" src="fixtures/G01.png" width="250"></td>
<td><img alt="V03 original FASHN result" src="results/V03/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2007.052s inference (pose + parsing included), 2.420s model load, peak RSS 4.474GiB, output 576×864.

**Verdict:** Partial — synthetic red panel tee transferred, non-target details redrawn (garment 2/2; preservation 1/2). The red short-sleeve crewneck and contrast cream horizontal band follow the deterministic synthetic reference well, including light cuffs. Garment drape and foreshortening look plausible for the seated pose. Face, hat, pants, boots, hand positions and background are substantially retained, but the left forearm tattoo disappears, belt is hidden by the new hem, and a small pale artifact appears behind the right upper arm. Strong style transfer is not exact non-target preservation.

**Fixed-region RGB MAE (0–255):** face 2.09, hat 1.38, background_topleft 3.18, background_topright 3.43, pants_if_tops 1.33.

**Output SHA256:** `f958c2238016b9243d0f26017b3ebecf6b1ba25611e72a5083bd26df8c71caff`
[Actual metrics and settings JSON](results/V03/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `90dd70ace8ea8f4a2dfd792b015ff9dccb67da66802a0b86f6b4ee239fb20a9e`.

### V04 — tops / flat-lay

**Task:** Transfer Red short-sleeve T-shirt with a cream central panel from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V04 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V04 garment reference" src="fixtures/G01.png" width="250"></td>
<td><img alt="V04 original FASHN result" src="results/V04/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2122.593s inference (pose + parsing included), 2.439s model load, peak RSS 4.453GiB, output 576×864.

**Verdict:** Partial — same panel tee transferred to second pose with minor artifacts (garment 2/2; preservation 1/2). Red crewneck and cream chest band transfer consistently from the same synthetic garment used in V03; fitted sleeves show cream cuff bands and natural folds. Original face, hair, light-gray studio and hand-on-pocket pose remain broadly recognizable. There is a small cream vertical notch at the right side of the chest band, the tee is untucked and changes the waist/trouser seam, and hand edges drift slightly. Good garment match, incomplete exact preservation.

**Fixed-region RGB MAE (0–255):** face 0.56, hair 0.37, background_topleft 0.27, background_topright 0.30, pants_if_tops 12.00.

**Output SHA256:** `616639b741a8a57abdfe0fc51839486cce3882815c713fc245b57bca3c964954`
[Actual metrics and settings JSON](results/V04/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `90dd70ace8ea8f4a2dfd792b015ff9dccb67da66802a0b86f6b4ee239fb20a9e`.

### V05 — tops / flat-lay

**Task:** Transfer Teal long-sleeve crewneck knit, mottled texture from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V05 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V05 garment reference" src="fixtures/G02.png" width="250"></td>
<td><img alt="V05 original FASHN result" src="results/V05/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2820.140s inference (pose + parsing included), 2.832s model load, peak RSS 4.464GiB, output 576×864.

**Verdict:** Partial — teal sweater matches color/style but shortened cuffs and texture (garment 1/2; preservation 1/2). The synthetic teal crewneck long-sleeve design becomes a plausible fitted knit top with folds on the seated pose. The hue and broad sleeve shape are accurate, but sleeves finish noticeably above the wrists and the source mottled knit texture is mostly smoothed away. Hat, face, pose, hands, pants, boots and background are recognizable; waistband/belt detail is changed. Tattoo mostly hidden by changed sleeve coverage, so it is not itself proof of tattoo deletion in this case.

**Fixed-region RGB MAE (0–255):** face 2.46, hat 1.81, background_topleft 3.53, background_topright 3.58, pants_if_tops 1.77.

**Output SHA256:** `153cf1dbd3df114c7ff1b3ff74fb16dc08ce6bbe0f9deecf1bf57d0e34e87999`
[Actual metrics and settings JSON](results/V05/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `c1fb3861c012958d2b0545f60ba25c40bc8fe518960b7ab2ee2486df5722bfd2`.

### V06 — tops / flat-lay

**Task:** Transfer Teal long-sleeve crewneck knit, mottled texture from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V06 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V06 garment reference" src="fixtures/G02.png" width="250"></td>
<td><img alt="V06 original FASHN result" src="results/V06/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2440.685s inference (pose + parsing included), 4.783s model load, peak RSS 4.483GiB, output 576×864.

**Verdict:** Partial — teal crewneck consistent across pose, sleeves shortened (garment 1/2; preservation 1/2). The same synthetic teal knit garment used in V05 is rendered with a convincing color, crewneck and fitted long-sleeve shape on the second model; fabric shading and elbow folds are plausible. Both sleeves end well above the wrists and the original mottled knit texture is smoothed out. Face, hair, studio background and hand pose are broadly retained, while new untucked hem, waist seam and hand edge differ from the original. Good try-on preview rather than exact garment/pixel-preserving transfer.

**Fixed-region RGB MAE (0–255):** face 0.57, hair 0.36, background_topleft 0.45, background_topright 0.40, pants_if_tops 8.37.

**Output SHA256:** `232d8a0a8f040b50f197990169495ae7ba96f76166d880b4d8cfe603df3ab7f6`
[Actual metrics and settings JSON](results/V06/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `c1fb3861c012958d2b0545f60ba25c40bc8fe518960b7ab2ee2486df5722bfd2`.

### V07 — tops / flat-lay

**Task:** Transfer Cobalt button-down pinstriped short-sleeve shirt with pocket from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V07 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V07 garment reference" src="fixtures/G03.png" width="250"></td>
<td><img alt="V07 original FASHN result" src="results/V07/output.png" width="250"></td>
</tr></table>

**Runtime:** local CPU BF16, 2237.359s inference (pose + parsing included), 2.702s model load, peak RSS 4.394GiB, output 576×864.

**Verdict:** Partial — strong striped button-up transfer, some fine details drift (garment 2/2; preservation 1/2). Cobalt short-sleeve shirt with vertical cream pinstripes, visible contrasting buttons and chest pocket matches the synthetic garment convincingly; folded stripes track the seated posture. Collar becomes simplified and a small notch appears at the shoulder/neck edge. Hat, face, pose, pants/boots and background remain broadly recognizable, and the left forearm tattoo is more retained than V01/V03, but its fine shape and contrast are altered, belt detail changes and hand contours shift slightly.

**Fixed-region RGB MAE (0–255):** face 2.59, hat 1.82, background_topleft 3.61, background_topright 3.73, pants_if_tops 1.78.

**Output SHA256:** `11699ee09362557962833e4fdbe65114d1c1925458ee36a15a2c6bb6517ddffb`
[Actual metrics and settings JSON](results/V07/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `3b38f15f33623fefd52ffb7e356e1e52742ceaaca6f0925415dc6c43e8816570`.

### V08 — tops / flat-lay

**Task:** Transfer Cobalt button-down pinstriped short-sleeve shirt with pocket from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V08 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V08 garment reference" src="fixtures/G03.png" width="250"></td>
<td><img alt="V08 original FASHN result" src="results/V08/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.369s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5426.0/6544.0MiB, peak CPU RSS 3.632GiB, actual 576×864.

**Verdict:** Partial — strong stripes/design, unrequested open placket (garment 1/2; preservation 1/2). Official T4 FP32 output transfers the cobalt blue pinstripes, contrast buttons, collar, short sleeves and chest pocket very convincingly onto the second model. However the source flat-lay is buttoned closed whereas the generated shirt opens broadly at the chest with irregular extra button details and an untucked hem. The face, hairstyle, background and pose remain recognizable, but the waist/hand junction and shirt fit are re-rendered. Strong visual style transfer, not exact garment construction or non-target preservation.

**Fixed-region RGB MAE (0–255):** face 0.64, hair 0.54, background_topleft 0.32, background_topright 0.27, pants_if_tops 30.44.

**Output SHA256:** `241fa092f89914df97b9c898f3942cee570e5bf109deb73a0e8fb2fca28d1903`
[Actual metrics and settings JSON](results/V08/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `3b38f15f33623fefd52ffb7e356e1e52742ceaaca6f0925415dc6c43e8816570`.

### V09 — tops / flat-lay

**Task:** Transfer Navy-and-cream striped polo, visible collar from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V09 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V09 garment reference" src="fixtures/G04.png" width="250"></td>
<td><img alt="V09 original FASHN result" src="results/V09/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.599s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.769GiB, actual 576×864.

**Verdict:** Partial — polo stripes and collar strongly transferred, localized pattern drift (garment 2/2; preservation 1/2). Navy and cream horizontal stripes, short sleeves, polo collar and front placket are recognizable and the shirt conforms naturally to the seated posture. Shoulder and lower-left stripe segments are warped or interrupted compared with the synthetic flat-lay, and button spacing changes. Hat, face, seated pose, beige trousers and boots remain largely recognizable; tattoo is partly retained, belt is hidden under the new hem, hand and tattoo fine details vary. Strong garment appearance, not exact preservation.

**Fixed-region RGB MAE (0–255):** face 2.14, hat 1.72, background_topleft 3.02, background_topright 3.06, pants_if_tops 1.75.

**Output SHA256:** `16499a3f3f4b68d6da55a72b9b32112715ddda8c8a9f1a3b71d07140b0f2a531`
[Actual metrics and settings JSON](results/V09/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `7341dbb977f3d9ae84053323470efb2dad3658cfd75a9b62fde4674daca21d01`.

### V10 — tops / flat-lay

**Task:** Transfer Navy-and-cream striped polo, visible collar from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V10 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V10 garment reference" src="fixtures/G04.png" width="250"></td>
<td><img alt="V10 original FASHN result" src="results/V10/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.695s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.769GiB, actual 576×864.

**Verdict:** Partial — coherent striped polo on second pose with fit and edge drift (garment 2/2; preservation 1/2). The same navy/cream striped polo from V09 appears clearly on the front-facing model with convincing collar, placket, buttons, sleeves and broad horizontal bands. Stripes bow around the chest and warp into the sleeves/waist with a notch near the shoulder; button geometry differs. Face, hairstyle, light backdrop and overall pose are close to the input, while the shirt hangs untucked, torso fit and waist/hand boundaries shift. Good category, pattern and color fidelity; not precise selective preservation.

**Fixed-region RGB MAE (0–255):** face 1.19, hair 1.13, background_topleft 0.96, background_topright 0.88, pants_if_tops 33.58.

**Output SHA256:** `59fc1029c1373fdf744d9d4fcd6d586915b5981215c1e97099751187a26df2b7`
[Actual metrics and settings JSON](results/V10/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `7341dbb977f3d9ae84053323470efb2dad3658cfd75a9b62fde4674daca21d01`.

### V11 — tops / flat-lay

**Task:** Transfer Sage pullover hoodie with pouch pocket and drawstrings from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V11 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V11 garment reference" src="fixtures/G05.png" width="250"></td>
<td><img alt="V11 original FASHN result" src="results/V11/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.810s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.796GiB, actual 576×864.

**Verdict:** Partial — drawstrings and pouch transferred, hood construction incomplete (garment 1/2; preservation 1/2). Sage green pullover, white drawstrings, front kangaroo pouch and long-sleeve look match the synthetic source recognizable features. The hood itself is not clearly visible (a raised crewneck/collar substitutes), cuffs stop above the wrists, mottled knit is smoothed, and the pouch edges are unnaturally rigid. Face, hair, studio background and hand pose remain close, but waist/hem and hand edges shift. Partial construction fidelity and preservation.

**Fixed-region RGB MAE (0–255):** face 1.00, hair 0.95, background_topleft 0.85, background_topright 0.74, pants_if_tops 17.16.

**Output SHA256:** `326d5313fe8332c5cf97032b91d9eb7c5236fd0b735dcfb857b114d7b778be3e`
[Actual metrics and settings JSON](results/V11/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `49dd93289d1e8dff3cc7172ec5bc13b436f39c68780361d0668fb8f196011536`.

### V12 — tops / flat-lay

**Task:** Transfer Mustard short-sleeve V-neck tee from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V12 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V12 garment reference" src="fixtures/G06.png" width="250"></td>
<td><img alt="V12 original FASHN result" src="results/V12/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.602s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — clear V-neck and yellow tee, exact hue and waist differ (garment 2/2; preservation 1/2). The mustard short-sleeved V-neck design transfers cleanly with a recognizable V neckline, sleeve hems and smooth drape. Yellow is slightly brighter/more saturated than the illustrated mustard fixture and the fitted garment is rendered longer and untucked. Face, hairstyle, studio background and frontal hand pose remain close, but waist/hand contours and original trouser waistband are changed. Strong garment category/neckline match, incomplete exact preservation.

**Fixed-region RGB MAE (0–255):** face 0.66, hair 0.54, background_topleft 0.30, background_topright 0.28, pants_if_tops 42.45.

**Output SHA256:** `ecb31931ca2ff397450caeab9b631ed24efa301d6e8e0ee9d5ce301572c49c5e`
[Actual metrics and settings JSON](results/V12/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `787fafee522901f3fd47e6c7208c71efb5c9c6daf003cfce213e51f794a501c4`.

### V13 — tops / flat-lay

**Task:** Transfer Burgundy long-sleeve zip-front jacket from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V13 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V13 garment reference" src="fixtures/G07.png" width="250"></td>
<td><img alt="V13 original FASHN result" src="results/V13/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.809s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — burgundy jacket appearance, closure details lost (garment 1/2; preservation 1/2). The dark burgundy/plum color, structured pointed collar and fitted long-sleeve jacket shape broadly resemble the synthetic zip-front source. The contrasting zipper becomes a faint central seam with no clearly defined zipper hardware, sleeves are shorter than the source, and surface texture is heavily smoothed. Face, hairstyle, gray studio and hand pose remain recognizable, but the untucked hem, waist seam and fingers are re-rendered. Garment closure not faithfully transferred.

**Fixed-region RGB MAE (0–255):** face 0.51, hair 0.36, background_topleft 0.17, background_topright 0.17, pants_if_tops 13.76.

**Output SHA256:** `2879ae658cbc16cec311ba59ca510710c2fce203ceb9f4580275ddeb8417b855`
[Actual metrics and settings JSON](results/V13/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `de69ba82a3f975b38161c1c9a72f5aca76dd508a6460c46cdbc9cf81d21cb028`.

### V14 — tops / flat-lay

**Task:** Transfer Blue-and-cream checkerboard crewneck tee from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V14 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V14 garment reference" src="fixtures/G08.png" width="250"></td>
<td><img alt="V14 original FASHN result" src="results/V14/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 188.040s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — checkerboard color retained, grid fidelity degraded (garment 1/2; preservation 1/2). The blue-and-cream checkerboard crewneck transfers broad colors and part of the right-side square pattern, but many cells become cloudy paint-like patches, irregular blobs or missing grid intersections over the central and left torso. Cuffs acquire extra striped bands and checks warp around folds beyond the regular reference geometry. Face, hair, background and overall pose remain close, but waist/hem and hand junction are re-rendered. This is a clear failure of high-frequency pattern fidelity despite a recognizable shirt.

**Fixed-region RGB MAE (0–255):** face 1.18, hair 1.13, background_topleft 0.93, background_topright 0.86, pants_if_tops 41.49.

**Output SHA256:** `88ce1d6ac6d997368e705415d86ae52347ebb4cb4692df5aac903824e67220e6`
[Actual metrics and settings JSON](results/V14/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `3f4d12ac7245f2cf61827c4d61c7cee7ff55792262066548cb3d581ce604829a`.

### V15 — tops / flat-lay

**Task:** Transfer Forest-green sleeveless tank with fine pinstripes from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V15 target person" src="fixtures/P02.png" width="250"></td>
<td><img alt="V15 garment reference" src="fixtures/G09.png" width="250"></td>
<td><img alt="V15 original FASHN result" src="results/V15/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.946s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — green pinstripes recognizable, sleeveless construction changed (garment 1/2; preservation 1/2). Forest-green base and white vertical pinstripes remain recognizable, but the requested sleeveless tank is rendered with small capped sleeves covering the shoulders. Hue is brighter than the fixture, stripes become irregular or broken with a pale patch near the chest, and the hem is longer/untucked. Face, hair, backdrop and pose are broadly retained while new waist/hand contours differ. Garment construction and fine-line fidelity are only partial.

**Fixed-region RGB MAE (0–255):** face 0.74, hair 0.66, background_topleft 0.50, background_topright 0.41, pants_if_tops 21.70.

**Output SHA256:** `5d8f0e5c415ea74f3cf91542d8404e91c5b2d480f500860bfc612095ac75ffc8`
[Actual metrics and settings JSON](results/V15/result.json)

**Input SHA256:** person `9065b0c73c31f08b1fe332c47e04e1dc2afca34724433768cc9de17a3dac86a2`; garment `073cebd2f2beb8cea8a7d3332608948164ac006bb179bf0d79ed5826c959e0ac`.

### V16 — bottoms / flat-lay

**Task:** Transfer Dark indigo denim-style long pants from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V16 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V16 garment reference" src="fixtures/G10.png" width="250"></td>
<td><img alt="V16 original FASHN result" src="results/V16/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.787s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Fail — indigo thighs only, long pants not transferred (garment 0/2; preservation 2/2). Dark indigo appears as smooth knee-length shorts covering the upper legs, but both original tan trouser lower legs remain sharply visible underneath, rather than the requested continuous long denim pants. Denim seams and texture are absent. White shirt, hat, face, tattoo, fingers, seated pose, brown boots and background are strikingly well retained. The garment category/length is a clear failure despite accurate preservation of non-target areas.

**Fixed-region RGB MAE (0–255):** face 0.75, hat 0.72, background_topleft 0.53, background_topright 0.52.

**Output SHA256:** `6181e6c325ca37c607542414defadfb3528355671a1c24e93252981820885acf`
[Actual metrics and settings JSON](results/V16/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `54ee3ff12c7a9234c682a5279ac24e3ff1427662e52c648187cb210947d5a903`.

### V17 — bottoms / flat-lay

**Task:** Transfer Tan lightweight pinstriped trousers from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V17 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V17 garment reference" src="fixtures/G11.png" width="250"></td>
<td><img alt="V17 original FASHN result" src="results/V17/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.821s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Fail — pinstriped trousers rendered as shorts with bare calves (garment 0/2; preservation 1/2). Brown/tan color and white vertical stripes resemble the source, and the stripes follow some fold directions. However, full-length trousers become knee-length shorts, both calves are artificially rendered as bare skin, and the reference pockets, button and hem design are lost. The face, hat, seated position, tattoo, shirt, boots and original backdrop stay recognizable, but removal of the long-leg fabric and altered calf/tan trouser boundaries fail exact preservation. Major garment-length error.

**Fixed-region RGB MAE (0–255):** face 0.43, hat 0.41, background_topleft 0.26, background_topright 0.26.

**Output SHA256:** `5a80bc48a0a470619b89d86970ebbefbcd11f35a870771f75823c646339a65bf`
[Actual metrics and settings JSON](results/V17/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `fbc13be40aa413003e9b08e731fc54d25391038c798874431e8c3a550c1aec2d`.

### V18 — bottoms / flat-lay

**Task:** Transfer Teal knee-length shorts with fly and pockets from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V18 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V18 garment reference" src="fixtures/G12.png" width="250"></td>
<td><img alt="V18 original FASHN result" src="results/V18/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.718s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Partial — teal shorts transferred but original trousers remain underneath (garment 1/2; preservation 2/2). Teal color, short fitted silhouette, waist seam and slight front seam transfer. The requested knee-length shorts become a much shorter garment worn over the original tan trousers, rather than replacing the previous bottoms; pockets, button and hems are indistinct. Face, hairstyle, hat, white tee, original tattoo, hands, boots, seated pose and background are preserved very well. Layering and length undermine garment fidelity despite excellent non-target preservation.

**Fixed-region RGB MAE (0–255):** face 0.40, hat 0.38, background_topleft 0.23, background_topright 0.23.

**Output SHA256:** `609dd1f33d080ceac36fc993402522f03577060a6df4081aab3b3c05fa8e30d5`
[Actual metrics and settings JSON](results/V18/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `4469c1d3878c03256eed483a016ed209cdc81322a039adb491c57ae9f353e23e`.

### V19 — one-pieces / flat-lay

**Task:** Transfer Teal utility coverall with front closure and two breast pockets from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V19 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V19 garment reference" src="fixtures/G13.png" width="250"></td>
<td><img alt="V19 original FASHN result" src="results/V19/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.689s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Fail — utility coverall rendered as short bodysuit over original trousers (garment 0/2; preservation 1/2). Teal short sleeves and two subtle chest-pocket outlines match broad reference cues, but the requested full-leg utility coverall becomes an extremely fitted short bodysuit layered over the unchanged tan trouser legs. Darkened hue, missing zipper, missing full-length legs and altered waist construction are major garment errors. Facial features, hat, seated pose, boots and tattoo remain recognizable, while exposed arm shape/skin shading and hand edges are visibly resynthesized. Full-body garment fidelity fails.

**Fixed-region RGB MAE (0–255):** face 2.81, hat 2.62, background_topleft 3.77, background_topright 3.64.

**Output SHA256:** `d2676ac41ec9d751ed4113dec7ad7c4e5858b98eca3141cfe12cd6ff0ed2a884`
[Actual metrics and settings JSON](results/V19/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `722d1534c94f89302f9aff3e1504214a8d6f9aef550bcc45dc63fd9b10df21a8`.

### V20 — one-pieces / flat-lay

**Task:** Transfer Rust-brown pinstriped full-body jumpsuit with front closure from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.

<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>
<td><img alt="V20 target person" src="fixtures/P01.png" width="250"></td>
<td><img alt="V20 garment reference" src="fixtures/G14.png" width="250"></td>
<td><img alt="V20 original FASHN result" src="results/V20/output.png" width="250"></td>
</tr></table>

**Runtime:** Tesla T4, torch.float32 diffusion, pinned CPU FP32 pose/parser; 187.645s inference (including CPU preprocessing), shared model load 3.123s (not per-case), peak GPU allocated/reserved 5425.6/6552.0MiB, peak CPU RSS 3.801GiB, actual 576×864.

**Verdict:** Fail — rust pinstriped jumpsuit becomes short garment over tan trousers (garment 0/2; preservation 1/2). Rust/brown base color, white stripes, short sleeves and dark chest-pocket outlines transfer visibly; some stripes distort or break sharply across the waist and bent thigh. The reference full-length jumpsuit is instead rendered as a fitted striped romper over the original tan trouser legs, with no continuous full-leg design, distinct closure or faithful pocket geometry. Facial features, hat, tattoo, boots and seated background remain recognizable, but the hands, skin shading and sleeve/waist boundaries are re-rendered. Major full-body garment-length and pattern failure.

**Fixed-region RGB MAE (0–255):** face 2.45, hat 2.20, background_topleft 3.42, background_topright 3.28.

**Output SHA256:** `690b7067178bfa1fe7244829f32dea9dd0c654523895a47e42d233284e66ad0c`
[Actual metrics and settings JSON](results/V20/result.json)

**Input SHA256:** person `d32bde1c4db5412a1d4202b548c437a29e380e444474bd4fade4f4fabafd218b`; garment `5f9a4e2ca1f01172c8398b55e28f45322584c64e2edbcbaed5e525c7707356b4`.

## GPU fallback reproduction

The [exact remaining13 Kaggle/Colab notebook](FASHN_VTON_Exact_Remaining_13_GPU_Fallback.ipynb) uses unchanged source references and pinned model weights. Archive raw originals, verify every SHA-256 and retain the seven actual CPU outputs; the [GPU ingest script](ingest_gpu_checkpoint.py) validates evidence without replacing any different existing result.

## CPU reproduction

1. Materialize the immutable fixture files using this report directory. For source code and assets, use the revisions in each case JSON.
2. Install Torch 2.8 CPU and matching torchvision, ONNX Runtime 1.23.2, transformers 4.57.6, einops, scipy, OpenCV, Pillow and pinned upstream source. Use [bootstrap.sh](bootstrap.sh) and [requirements_cpu.txt](requirements_cpu.txt) for CPU setup and [download.py](download.py) for exact checkpoint downloads; [model_manifest.json](model_manifest.json) lists pinned files and hashes.
3. Run [run_single.py](run_single.py) with a case ID on CPU. Run [checkpoint.py](checkpoint.py) to validate each completed case and build a local recovery archive. The runner uses original checkpoint BF16 CPU and does not modify checkpoint tensors.
4. [make_cases.py](make_cases.py) recreates the synthetic garment illustrations from archived upstream sample photos; the provided fixture PNG bytes are canonical. Review scores and observations are in [reviews.json](reviews.json).

Full original output PNGs, not screenshots or re-encoded previews, are embedded above.
