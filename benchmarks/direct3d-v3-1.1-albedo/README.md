# Direct3D-V3 1.1 albedo benchmark — FINAL 10/10 verified actual textures

**Current result: 10/10 genuine textured GLBs and original 2048² UV maps (A01–A10), each from actual model-produced colors, no substitutes.** A01, A04 and A07 recovered after genuine prior OOMs by exact color persistence and fresh model-free native bake. A07 succeeded on the materially distinct fresh-only native expandable T4 allocator route, identical original parameters. [Final A07 recovery proof](A07_Fresh_Expandable_Exact_Actual_Recovery_FINAL_10of10.md). Both final GPU sessions stopped.

**First pass complete:** all ten categories actually attempted: 7 genuine model outputs (A02, A03, A05, A06, A08, A09, A10), 3 genuine inference OOMs (A01, A04, A07). This is 7/10 generated, not 10/10. First-pass GPU session stopped after original archive verification. No generated geometry is claimed: each texture-only test receives the exact original untextured source mesh and matching color reference. [Prior preflight and first HTTP403 history](PREFLIGHT_GATE_HISTORY.md) are preserved.

## Verified original release and runtime

- [Official pinned source](https://github.com/DreamTechAI/Direct3D-V3/tree/9e5dbb7604f8e641735939c6b53a68f8d451c610), [Direct3D V3 1.1 checkpoint](https://huggingface.co/wushuang98/Direct3D-V3-1.1/tree/f0054d67677fdc33b627d7420092ea44764421fa), [official required gated Meta DINOv3 encoder](https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m/tree/c807c9eeea853df70aec4069e6f56b28ddc82acc). User-approved official DINO gate now passed. Both exact checkpoints downloaded and SHA256 verified ([weight provenance](actual_checkpoint_A03_A01/weights_verified.json)). No mirror/stub/substitute.
- Experimental T4 FP16 + source-scoped PyTorch SDPA adapter (three upstream packed attention calls, full-key softmax); not native BF16 or stock upstream T4 compatibility. [Adapter provenance](actual_checkpoint_A03_A01/adapter_provenance.json), [original numerical tests](test_t4_sdpa_adapter.py).
- Actual CUDA0 Tesla T4 compute capability7.5, 14.562GiB VRAM; Torch2.11.0+cu130, CUDA13.0, Python3.13.16. Texture voxelization and nvdiffrast compiled successfully; original model loaded in 14.789s. The Kaggle accelerator setting is T4×2; this checkpoint used one device for inference and does not claim pooled VRAM/dual-card speedup. [Hardware](actual_checkpoint_A03_A01/hardware.json).
- Same native model settings for every category: texture-only, voxel grid1024³, UV texture2048², 15 steps, CFG2, shift2, seed42. No resolution reduction.

## Actual case A03 — wooden chair

Reference: wooden seat/legs and blue back. Exact supplied 1,312-face mesh was preserved; actual model returned UV texture and baked GLB, and orthographic front/back diagnostic renders were made from the returned UV (these diagnostic images are unlit, whereas the input reference is shaded).

| Exact color-reference input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original reference](actual_checkpoint_A03_A01/A03/input_reference.png) | ![Actual front render](actual_checkpoint_A03_A01/A03/model_front_albedo.png) | ![Actual back render](actual_checkpoint_A03_A01/A03/model_back_albedo.png) |

**Actual UV map (2048², original PNG):**

![Actual original UV texture](actual_checkpoint_A03_A01/A03/model_albedo.png)

- [Original supplied OBJ](actual_checkpoint_A03_A01/A03/input_mesh.obj) · [Actual original baked GLB](actual_checkpoint_A03_A01/A03/model_textured.glb) · [Full machine-readable result and source/output SHA256 values](actual_checkpoint_A03_A01/A03/result.json).
- Real texture inference elapsed **508.401s**, all 15 denoise steps completed. Peak CUDA allocated 7.252GiB, reserved 10.966GiB; UV RGB standard deviation43.5368 (nonconstant). Geometry assertion verified exact source face positions and face count; no generated geometry claim.
- Qualitative front/back preview: coherent blue back and wood-seat/leg color placement; back is a model result rather than input fill. This is one observed category, not a universal quality score.

## Actual case A01 — ceramic mug (failed, no texture output)

| Exact input | Output |
|---|---|
| ![Original mug reference](actual_checkpoint_A03_A01/A01/input_reference.png) | **No model output.** Real CUDA OOM after 3/15 denoise steps at native sparse shape80920×1536. Attempted allocation950.00MiB; GPU0 had690.81MiB free, 10.59GiB allocated and3.17GiB reserved/unallocated. |

[Original supplied OBJ](actual_checkpoint_A03_A01/A01/input_mesh.obj) · [Exact sanitized failure and source SHA](actual_checkpoint_A03_A01/A01/result.json). Reserved/unallocated memory may indicate fragmentation, but not proven. Failure retained; no fake texture or lower-resolution substitution.

## Actual case A02 — sneaker

Exact simple synthetic blue toe, red heel, white sole reference and matching supplied mesh. Model generated original 2048² UV and baked GLB; all 1,996 exact source faces survived.

| Exact color-reference input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original sneaker reference](actual_checkpoint_A02_A04/A02/input_reference.png) | ![Actual sneaker front](actual_checkpoint_A02_A04/A02/model_front_albedo.png) | ![Actual sneaker back](actual_checkpoint_A02_A04/A02/model_back_albedo.png) |

![Original sneaker model UV map](actual_checkpoint_A02_A04/A02/model_albedo.png)

- [Supplied original OBJ](actual_checkpoint_A02_A04/A02/input_mesh.obj) · [Baked original GLB](actual_checkpoint_A02_A04/A02/model_textured.glb) · [Original result/timings/hashes](actual_checkpoint_A02_A04/A02/result.json).
- Genuine 15/15 denoise steps, **1815.050s** inference (30.25min), peak allocated9.866GiB and reserved13.848GiB; UV RGB std45.3753, nonconstant. The actual reference color regions are reproduced coherently from front and back, but sole is light gray rather than pure white; a few small light spots remain. This is a simple supplied geometry, not generated shape.

## Actual case A04 — potted plant (failed, no texture output)

| Exact input | Output |
|---|---|
| ![Original potted plant reference](actual_checkpoint_A02_A04/A04/input_reference.png) | **No model output.** Real CUDA OOM following 1/15 denoising step at sparse shape99,317×1,536. Attempted438.00MiB allocation;348.81MiB free,13.29GiB allocated and820.84MiB reserved/unallocated, total14.56GiB. |

[Original supplied OBJ](actual_checkpoint_A02_A04/A04/input_mesh.obj) · [Exact sanitized failure and source hashes](actual_checkpoint_A02_A04/A04/result.json). No replacement, resolution reduction, or generation claim.

## Actual case A05 — toy robot

| Exact color-reference input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original robot reference](actual_checkpoint_A05_A06/A05/input_reference.png) | ![Actual robot front](actual_checkpoint_A05_A06/A05/model_front_albedo.png) | ![Actual robot back](actual_checkpoint_A05_A06/A05/model_back_albedo.png) |

![Original model UV texture](actual_checkpoint_A05_A06/A05/model_albedo.png)

- Genuine **811.711s**, full15/15 steps, native2048² UV and baked GLB, exact geometry passed on 3,740 faces. Peak allocated8.416GiB/reserved12.052GiB; RGB std57.9957. Visually coherent yellow head, blue torso, red arms, gray hands and legs, dark shoes, white chest and black eyes; same color regions continue across unseen back.
- [Original source OBJ](actual_checkpoint_A05_A06/A05/input_mesh.obj) · [Actual original baked GLB](actual_checkpoint_A05_A06/A05/model_textured.glb) · [Exact result and input/output hashes](actual_checkpoint_A05_A06/A05/result.json).

## Actual case A06 — toy vehicle

| Exact color-reference input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original vehicle reference](actual_checkpoint_A05_A06/A06/input_reference.png) | ![Actual vehicle front](actual_checkpoint_A05_A06/A06/model_front_albedo.png) | ![Actual vehicle back](actual_checkpoint_A05_A06/A06/model_back_albedo.png) |

![Original model UV texture](actual_checkpoint_A05_A06/A06/model_albedo.png)

- Genuine **1143.878s**, full15/15 steps, native2048² UV and baked GLB, exact geometry passed on 2,868 faces. Peak allocated10.241GiB/reserved14.344GiB; RGB std59.2437. Correct red chassis, blue cabin, dark wheels with light hubs and two light front-headlights; coherent unseen rear color placement. Diagnostic renders are unlit; original color reference is shaded.
- [Original source OBJ](actual_checkpoint_A05_A06/A06/input_mesh.obj) · [Actual original baked GLB](actual_checkpoint_A05_A06/A06/model_textured.glb) · [Exact result and input/output hashes](actual_checkpoint_A05_A06/A06/result.json).

## Actual case A07 — fruit (failed, no texture output)

| Exact input | Output |
|---|---|
| ![Original fruit reference](actual_checkpoint_A07_A08/A07/input_reference.png) | **No model texture.** Real CUDA OOM before first denoise step (0/15) at native sparse shape104,268×1,536. Tried 2.00MiB allocation; 2.81MiB free,13.16GiB allocated,1.27GiB reserved/unallocated, total14.56GiB. |

[Original supplied OBJ](actual_checkpoint_A07_A08/A07/input_mesh.obj) · [Exact sanitized failure and original source hashes](actual_checkpoint_A07_A08/A07/result.json). No lower-resolution or substitute result.

## Actual case A08 — animal figurine

| Exact color-reference input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original animal figurine](actual_checkpoint_A07_A08/A08/input_reference.png) | ![Actual figurine front](actual_checkpoint_A07_A08/A08/model_front_albedo.png) | ![Actual figurine back](actual_checkpoint_A07_A08/A08/model_back_albedo.png) |

![Original model UV texture](actual_checkpoint_A07_A08/A08/model_albedo.png)

- Genuine **533.918s**, full15/15 steps, native2048² UV and baked GLB, exact source geometry passed on 4,412 faces. Peak allocated7.213GiB/reserved10.939GiB; UV RGB std59.7769. Coherent orange coat, dark legs and eyes, light muzzle and tail markings in the original model views. 
- [Original source OBJ](actual_checkpoint_A07_A08/A08/input_mesh.obj) · [Actual original baked GLB](actual_checkpoint_A07_A08/A08/model_textured.glb) · [Exact result and source/output hashes](actual_checkpoint_A07_A08/A08/result.json).

## Actual case A09 — travel bag

| Exact color-reference input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original bag reference](actual_first_pass_A09_A10/A09/input_reference.png) | ![Actual bag front](actual_first_pass_A09_A10/A09/model_front_albedo.png) | ![Actual bag back](actual_first_pass_A09_A10/A09/model_back_albedo.png) |

![Original model UV texture](actual_first_pass_A09_A10/A09/model_albedo.png)

- Genuine **1020.711s**, full15/15 steps, native2048² UV and baked GLB, exact source geometry passed on 2,092 faces. Peak allocated11.095GiB/reserved14.399GiB; UV RGB std48.0881. Coherent green bag, brown pocket, gold trim and dark handle/straps, consistent green model back.
- [Original supplied OBJ](actual_first_pass_A09_A10/A09/input_mesh.obj) · [Actual original baked GLB](actual_first_pass_A09_A10/A09/model_textured.glb) · [Exact result and source/output hashes](actual_first_pass_A09_A10/A09/result.json).

## Actual case A10 — stone sculpture

| Exact color-reference input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original sculpture reference](actual_first_pass_A09_A10/A10/input_reference.png) | ![Actual sculpture front](actual_first_pass_A09_A10/A10/model_front_albedo.png) | ![Actual sculpture back](actual_first_pass_A09_A10/A10/model_back_albedo.png) |

![Original model UV texture](actual_first_pass_A09_A10/A10/model_albedo.png)

- Genuine **1134.710s**, full15/15 steps, native2048² UV and baked GLB, exact source geometry passed on 2,364 faces. Peak allocated10.485GiB/reserved14.253GiB; RGB std38.5151. Cyan circular stone sculpture and lower form, gold inner sphere and gray plinth coherently preserved through both views.
- [Original supplied OBJ](actual_first_pass_A09_A10/A10/input_mesh.obj) · [Actual original baked GLB](actual_first_pass_A09_A10/A10/model_textured.glb) · [Exact result and source/output hashes](actual_first_pass_A09_A10/A10/result.json).

## First-pass measured comparison

| ID | Category | Seconds (actual) | Outcome |
|---|---|---:|---|
| A01 | Ceramic mug | — | CUDA OOM, no UV/GLB |
| A02 | Sneaker | 1815.050 | Genuine albedo |
| A03 | Chair | 508.401 | Genuine albedo |
| A04 | Potted plant | — | CUDA OOM, no UV/GLB |
| A05 | Robot | 811.711 | Genuine albedo |
| A06 | Vehicle | 1143.878 | Genuine albedo |
| A07 | Fruit | — | CUDA OOM, no UV/GLB |
| A08 | Animal figurine | 533.918 | Genuine albedo |
| A09 | Bag | 1020.711 | Genuine albedo |
| A10 | Stone sculpture | 1134.710 | Genuine albedo |

**7 successes mean 995.483s (~16m35s), range508.401–1815.050s.** The seven actual generated textures were all native2048² and nonconstant; all exact supplied mesh faces/positions preserved. All 20 original input hashes plus 28 generated-file hashes were reverified. Failed cases retained their real error, input, and no fabricated image. The fixture complexity/native sparse count contributes to memory pressure; this is not a universal quality or performance claim. 
## Ten category status (first pass complete)

| ID | Category | Outcome |
|---|---|---|
| A01 | Ceramic mug | Actual inference OOM; no generated asset |
| A02 | Sneaker | Actual PNG/GLB/both renders, geometry preserved |
| A03 | Wooden chair | Actual PNG/GLB/both renders, geometry preserved |
| A04 | Potted plant | Actual inference OOM; no generated asset |
| A05 | Toy robot | Actual PNG/GLB/both renders, geometry preserved |
| A06 | Toy vehicle | Actual PNG/GLB/both renders, geometry preserved |
| A07 | Fruit | Actual inference OOM; no generated asset |
| A08 | Animal figurine | Actual PNG/GLB/both renders, geometry preserved |
| A09 | Travel bag | Actual PNG/GLB/both renders, geometry preserved |
| A10 | Stone sculpture | Actual PNG/GLB/both renders, geometry preserved |

![Ten original synthetic reference fixtures, not model outputs](original_fixture_contact_sheet.jpg)

[Exact fixture manifest](fixtures/cases.json) · Private original input dataset (owner’s Kaggle account; URL omitted) · [Fixture generation source](make_fixtures.py).

## Reproducibility and evidence

- [Native official Ampere+ BF16 route](Direct3D_V3_1_1_Official_Albedo10_Native.ipynb) not executed on this T4 run; stock source requires BF16/FlashAttention2 and exact toolchain. 
- Actual experimental Kaggle smoke notebook (owner’s draft; URL omitted) · [Clean independent 10-case experimental T4 source](Direct3D_Albedo10_Independent_RunAll_v2.ipynb), handles errors per fixture while keeping exact model settings. Attach exact fixtures, official masked token, enable Internet, execute required cells. 
- [Original archive status](actual_checkpoint_A03_A01/status.json). Durable actual A03+A01 archive SHA256 `12ef1e3faf7a6417519b011ef3c0d4a7eb868ab76298375918c4c406cca31ff4`; each original asset stored separately in this repository and verified Git blob identity against exact archive bytes. Prior [gate failure archive](Direct3D_Albedo_T4_Gate403_Actual_Evidence.zip) remains a historical reproduction record. 

**Second checkpoint:** all exact A01–A04 original input/output hashes verified; cumulative evidence ZIP SHA256 `7771c7b2f8802d225a2f8e4ea50cee7d65d49ec298bcbcca5f5deca0d6f2de41`. A05 onward continue independently on same original runtime.

**Third checkpoint:** all A01–A06 exact input/output hashes verified. Six outcomes (four genuine originals and two actual OOMs). Cumulative archive SHA256 `06f3fac9e5428d067265f2578c663b0026bb39382cd0daa428e978bef7081fca`. A07 onward continue independently.

**Fourth checkpoint:** all original A01–A08 input and output hashes verified. Eight outcomes (five genuine originals, three actual OOMs). Cumulative archive SHA256 `92cf62be65bac2038042c5ed2a3f47ace4c74b95ee9af8b1064e24feb14183a4`. A09/A10 still pending/in progress.

**Final first-pass archive:** 33,568,580 bytes, SHA256 `38b209e218031160045083746fbe29c68b75a6c4bf8badf9d2be2d86a3334144`. [Final runtime status](actual_first_pass_A09_A10/status.json). [Executed first-pass complete notebook](Direct3D_Albedo_Live_FirstPass_Completed.ipynb), SHA256 `654aa2673ac0221e4a1fa49bd8e8ee49ac0743eb9b9d7ba05ea0d23546fe22d1`. Fresh A01-only dual T4 layer-split experiment is a separate attempt, not counted here.

## Separate actual A01 dual-device retry (no new texture)

[Actual two-T4 execution and bake failure report](A01_Dual_T4_Actual_Attempt.md): original mug sparse80,920 completed15/15 denoise at native1024³ on both actual T4 cards, but native bake failed `Cuda error: 2[cudaMalloc(&m_gpuPtr, bytes);]` after unwrapping3,072 triangles. CUDA event first-forward stages21.003s/25.856s; exact tensor map and per-card peak records linked. No new PNG/GLB or persisted color tensors. First-pass score remains **7/10**. Both GPUs were stopped after that attempt. The staged capture and original model-free bake recovery were subsequently executed successfully below.

## Actual A01 recovered mug (8th generated texture)

**Eighth distinct genuine textured object.** A01 ceramic mug previously failed one-card denoising and then dual-card native bake after all steps. This recovery reran exact original dual denoising once with a pre-bake checkpoint, preserving actual full normalized voxel RGB and full Surface arrays before the host-RAM guard stopped attempted model offload. A separate fresh process restored those exact original model-generated arrays and called unchanged native original xatlas/nvdiffrast bake, with no model weights or diffusion in that process.

| Exact input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original mug input](actual_recovery_A01/A01/input_reference.png) | ![Actual recovered mug front](actual_recovery_A01/A01/model_front_albedo.png) | ![Actual recovered mug back](actual_recovery_A01/A01/model_back_albedo.png) |

![Actual original UV map 2048×2048](actual_recovery_A01/A01/model_albedo.png)

[Original supplied OBJ](actual_recovery_A01/A01/input_mesh.obj) · [Actual original generated baked GLB](actual_recovery_A01/A01/model_textured.glb) · [Exact machine-readable result, input/output hashes](actual_recovery_A01/A01/result.json).

- Native original denoise settings: 1024³ grid, 2048² intended texture, 15 steps, seed42, CFG2, shift2; exact original official checkpoint/encoder and source SHA. Actual 15/15 denoise display **21:11**, real sparse shape80,920×1,536. The first forward actual CUDA events measured GPU0 27.122s + GPU1 24.277s sequential. Exact dual parameter map remains 22 blocks split12/10, 1,553,144,832 B/1,592,552,086 B original FP16 tensors.
- After denoise, capture actual 5,222,860×3 float32 normalized RGB plus 11 Surface/geometry arrays (12 total), actual capture+roundtrip validation8.449s. RGB min0.0561523, max0.989258, std0.195567. Every actual array file/raw SHA, dtype and shape independently verified. Exact [manifest](actual_staged_A01/A01/exact_post_denoise/manifest.json) SHA256 `d1334b68313a07a3f5ec755a606d55e5f66022297aa5eb55466d9905aaaf6f3c`, original RGB raw SHA256 `fdd5b7953d81a1c0dbaad78a3e3a04bbeb76b618b3569f15c1ed92db421fb310`; [real capture status](actual_staged_A01/A01/post_denoise_status.json).
- Host RAM safety guard stopped in model-heavy process before bake. [Actual staged result](actual_staged_A01/A01/result.json) with exact failure `Insufficient host RAM for exact transformer offload`, not an inference/texture output claim. Original full captured array ZIP SHA256 `488ce3daea3a0d44c5d5a8809adaa0e16726047713f9db7e04027005c7981d3b` 81,970,477 bytes, retained in private actual saved input dataset (owner’s private Kaggle account; URL omitted).
- Fresh original native bake-only process independently revalidated all exact saved arrays and original source geometry, no model initialization/weight download, no new denoising/color prediction. Restore **3.276s**, native bake **2.551s** (NOT full model inference). Original 3,072 faces/positions preserved, generated 2048² UV texture nonconstant RGB std52.8348. Peak CUDA allocated690,284,544 B, reserved725,614,592 B, vastly below prior combined denoise/raster failure. Genuine four output SHA values and source bytes reverified. 
- Visual: coherent blue mug and reddish handle in both views, small red artifact inside mug visible from backside. Source geometry is supplied, not generated.

Actual recovered output evidence ZIP SHA256 `b427d7cc6d6cd5fcfb6754cce605b6e7ba12abff2ee15df78bc0a0597cc4c1a3` 5,057,297 bytes. [Actual staged run notebook](Direct3D_A01_Staged_Actual_PostDenoiseSaved_HostRAMGuard.ipynb) and [actual successful bake-only executed notebook](Direct3D_A01_Actual_Native_BakeOnly_Success_Executed.ipynb). [Pinned staged helper](Direct3D_Exact_Staged_Native_Bake.py) and [offline array hash/roundtrip tests](test_direct3d_staged_bake_roundtrip.py). 

Historical checkpoint: 8/10 actual original textures after A01. A04 and A07 have since recovered; prior OOMs retained.


## Final A04 recovery — ninth genuine texture

| Exact A04 input | Actual front | Actual back |
|---|---|---|
| ![Original potted-plant reference](actual_recovery_A04/A04/input_reference.png) | ![Actual A04 front](actual_recovery_A04/A04/model_front_albedo.png) | ![Actual A04 back](actual_recovery_A04/A04/model_back_albedo.png) |

![Actual original A04 UV texture, 2048²](actual_recovery_A04/A04/model_albedo.png)

[Original mesh](actual_recovery_A04/A04/input_mesh.obj) · [Actual textured GLB](actual_recovery_A04/A04/model_textured.glb) · [Exact result](actual_recovery_A04/A04/result.json). A04 actual dual T4 denoise 15/15 32:05, capture1970.149s, 12 exact arrays persisted. Original native fresh model-free restore3.980s, bake2.765s not end-to-end; exact 5,712 faces and native2048² UV. No denoise rerun, no substitution. Coherent soft green plants/terracotta pot both views. A07 actual dual GPU OOM at 2/15, no texture. [Full final A04/A07 result, exact hashes, original telemetry and native A100 manual continuation](A04_Exact_Staged_Bake_Actual_Recovery_A07_OOM.md). Historical status 9/10 actual textures after A04; A07 subsequently recovered, see below. T4 GPU OFF.


## Final A07 recovery — tenth genuine texture (10/10)

| Exact A07 input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original red apple reference](actual_recovery_A07/A07/input_reference.png) | ![Actual A07 front](actual_recovery_A07/A07/model_front_albedo.png) | ![Actual A07 back](actual_recovery_A07/A07/model_back_albedo.png) |

![Actual original A07 UV map, 2048²](actual_recovery_A07/A07/model_albedo.png)

[Original supplied OBJ](actual_recovery_A07/A07/input_mesh.obj) · [Actual original baked GLB](actual_recovery_A07/A07/model_textured.glb) · [Exact result and verified output hashes](actual_recovery_A07/A07/result.json). A07 fresh-only exact dual T4 native expandable allocator proof passed on both cards; genuine 15/15 denoise in 33:41, capture2068.256s; 6,821,288×3 actual normalized float32 color values and all12 Surface arrays verified. Fresh original model-free native bake restored4.128s and baked2.549s (not end-to-end inference), 2,268 exact source faces/positions preserved. Vivid red fruit, green leaf and olive/brown stem coherent through both views. [Full final A07 fresh allocator recovery, exact telemetry, arrays, originals and notebooks](A07_Fresh_Expandable_Exact_Actual_Recovery_FINAL_10of10.md). No completed-case rerun or substitute. Both GPU sessions explicitly stopped; final free quota 25:26/30h used.

## Final verified category status

| ID | Category | Outcome |
|---|---|---|
| A01 | Ceramic mug | Genuine original recovered texture, GLB and previews |
| A02 | Sneaker | Genuine original texture, GLB and previews |
| A03 | Wooden chair | Genuine original texture, GLB and previews |
| A04 | Potted plant | Genuine original recovered texture, GLB and previews |
| A05 | Toy robot | Genuine original texture, GLB and previews |
| A06 | Toy vehicle | Genuine original texture, GLB and previews |
| A07 | Fruit | Genuine original recovered texture, GLB and previews |
| A08 | Animal figurine | Genuine original texture, GLB and previews |
| A09 | Travel bag | Genuine original texture, GLB and previews |
| A10 | Stone sculpture | Genuine original texture, GLB and previews |

**10/10 actual originals; all are native 2048² albedo on supplied, geometry-preserved source meshes.** First-pass and later actual failed attempts remain preserved above; these are ten distinct successes after recovery, not ten first-pass successes or a generated-geometry benchmark.
