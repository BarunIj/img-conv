# MOSS SFT Color and Depth: actual staged T4 benchmark — 20/20

**Completed:** 10/10 Color and 10/10 Depth, 20 distinct original PNGs at 512×512. The two initial smoke images were retained byte-for-byte, then only 18 missing cases executed. No mock outputs. GPU session stopped, accelerator None verified.

## Runtime and exact staged configuration

- ComfyUI 0.50.0, commit `cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733`; model revision `2929efe3cdd506c0a430bcfca70a9a8d805cc095`. [Source notes and initial preflight](../kaggle-staged/README.md).
- Kaggle Tesla T4 ×2, Python 3.13.16, Torch 2.11.0+cu130/CUDA 13.0, total RAM 30,720 MB, total GPU VRAM per device 14,912 MB (logged). Separate subprocess on physical GPU1 for encoder, exits before physical GPU0 denoise+VAE; visible-device remapping logs cuda:0 in each.
- Standard documented INT8 ConvRot text encoder, INT8 SFT DiT file and community Color/Depth LoRA (179 patches attached; video embedder resizing LoRA specifically logged). Native loader reports FP32 model weight dtype/manual cast, FP32 VAE and FP32 encoder compute; quantized storage files unchanged. Actual kernel operation precision may vary, no claim of native BF16 or FP16.
- Original sampler: seed42, ER-SDE/simple, 25 steps, CFG3, flow shift5, TSR0.95, single negative skip layer24, LoRA strength1, control strength1, control window 0–0.6, full denoise, 512². Runtime `--use-pytorch-cross-attention --disable-triton-backend --disable-cuda-malloc --fp32-unet --fp32-vae --fp32-text-enc`.
- First real startup failed before encoding with PyTorch allocator mismatch `cudaMallocAsync != native`. The sole successful correction was upstream `--disable-cuda-malloc` preventing CUDA13 automatic backend switch. Original failure remains in the phase-one log. Corrected native device reports `Tesla T4 : native`.
- Encoder phase returned full conditioning and attention masks, preserved exact SHA and schema. Ten unique positive/negative pairs across 20 cases. Initial encoding 10.021s end-to-end, nine new pairs mean8.910s; no duplicate C01/D01 inference. All 20 case records reference verified native conditioning hashes.
- Full source files and all original fixture PNGs were SHA-pinned to earlier notebook commit `a6fc95bccfbbf964e828a0005449045b0551ffa0`. [Source manifest](source_manifest.json), [model/environment manifest](environment.json), [executed source without embedded output duplication](MOSS_Control_T4_20_Canonical_Source.ipynb). Full exact executed notebook and originals archive preserved separately.

## Timing summary

| Mode | Completed | Mean seconds* | Min | Max |
|---|---:|---:|---:|---:|
| Color | 10/10 | 39.254 | 34.053 | 56.068 |
| Depth | 10/10 | 37.851 | 36.052 | 38.061 |
| Total | 20/20 | 38.553 | 34.053 | 56.068 |

*End-to-end per graph after server starts (queue/conditioning-load/native output included, independent of encoder setup). Sum 771.051s. Smoke C01 cold and D01 warm retained; all others separate same session. Native graph histories and phase logs are included. No measured peak VRAM/host peak claim: logged staged model sizes and RAM preflight are not peaks.

## Paired visual results

The Color control map colors are region IDs, not literal desired output colors; Depth maps are manually authored synthetic near=white/far=black, not estimated photographs. The shared text prompt describes scene semantics and identical seed/settings are used in each pair. This is a qualitative visual assessment of layout and prompt fidelity, not calibrated color/depth measurement or a blind quality study.

![Paired comparison cases 1–5](paired_cases_01_05.png)

![Paired comparison cases 6–10](paired_cases_06_10.png)

### Pair 01

**Exact prompt:** Two ceramic vases on a wooden shelf, tall vase left and round vase right, softly lit studio photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C01 map](inputs/C01.png) | ![C01 output](outputs/C01.png) | ![D01 map](inputs/D01.png) | ![D01 output](outputs/D01.png) |

- **Color C01** (56.068s): Both render tall left and round right vases on shelf, closely following positions; color map creates distinct regions rather than literal red/green pigment.
- **Depth D01** (36.052s): Both vases in correct size and order; smooth realistic depth, wood shelf.
- **Preference:** Tie; both strong.

### Pair 02

**Exact prompt:** A red hot-air balloon above forested hills in a clear morning sky, landscape photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C02 map](inputs/C02.png) | ![C02 output](outputs/C02.png) | ![D02 map](inputs/D02.png) | ![D02 output](outputs/D02.png) |

- **Color C02** (34.053s): Main red balloon aligns well above forested hills, but multiple small distant balloons appear despite singular request.
- **Depth D02** (38.061s): One clear red balloon over rolling forested hills; cleaner single-subject scene.
- **Preference:** Depth, fewer distractors.

### Pair 03

**Exact prompt:** Modern architecture with two tall glass towers, plaza in foreground, architectural photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C03 map](inputs/C03.png) | ![C03 output](outputs/C03.png) | ![D03 map](inputs/D03.png) | ![D03 output](outputs/D03.png) |

- **Color C03** (36.059s): Two glass towers and plaza appear, symmetrical height despite left taller map block.
- **Depth D03** (38.050s): Left tower taller and right tower shorter, more faithful to relative height map; plaza present.
- **Preference:** Depth, better height relation.

### Pair 04

**Exact prompt:** A single apple and a pear on a plate, close-up food photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C04 map](inputs/C04.png) | ![C04 output](outputs/C04.png) | ![D04 map](inputs/D04.png) | ![D04 output](outputs/D04.png) |

- **Color C04** (38.051s): One apple and one pear on plate, correct count and positions.
- **Depth D04** (38.052s): Two pears plus one apple, incorrect number; shape map loosely interpreted.
- **Preference:** Color, correct count.

### Pair 05

**Exact prompt:** Mountain lake with one mountain left and one right, open water below, natural landscape.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C05 map](inputs/C05.png) | ![C05 output](outputs/C05.png) | ![D05 map](inputs/D05.png) | ![D05 output](outputs/D05.png) |

- **Color C05** (38.058s): Lake, left and right mountain mass, forest and realistic reflections; irregular peaks differ from map outlines.
- **Depth D05** (38.045s): Two more distinct sharp mountain forms and water plane; realistic reflections.
- **Preference:** Depth, stronger geometry.

### Pair 06

**Exact prompt:** One city bus beside a street tree, daytime street photography.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C06 map](inputs/C06.png) | ![C06 output](outputs/C06.png) | ![D06 map](inputs/D06.png) | ![D06 output](outputs/D06.png) |

- **Color C06** (38.054s): One bus and tree right; bus mostly visible, angled front and wheel details.
- **Depth D06** (38.051s): One bus and tree right; large tree trunk partly occludes bus edge, stronger foreground layering.
- **Preference:** Color for clearer object framing; depth adds plausible occlusion.

### Pair 07

**Exact prompt:** A table lamp and a stack of books on a desk, cozy interior photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C07 map](inputs/C07.png) | ![C07 output](outputs/C07.png) | ![D07 map](inputs/D07.png) | ![D07 output](outputs/D07.png) |

- **Color C07** (38.045s): Lamp left, stack of books right, warm indoor realism; books better inside frame.
- **Depth D07** (38.042s): Lamp left and books right, but group of books partially near right edge.
- **Preference:** Color, clearer framing.

### Pair 08

**Exact prompt:** A sailing boat with triangular sail on a calm sea, bright coastal photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C08 map](inputs/C08.png) | ![C08 output](outputs/C08.png) | ![D08 map](inputs/D08.png) | ![D08 output](outputs/D08.png) |

- **Color C08** (38.045s): Sailboat centered, triangular sails/hull and calm sea; map geometry recognizable.
- **Depth D08** (38.046s): Sailboat similarly centered with triangular sails and hull, similar composition and realistic water.
- **Preference:** Tie; both strong.

### Pair 09

**Exact prompt:** A colorful botanical arrangement of three large leaves rising from a planter, editorial photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C09 map](inputs/C09.png) | ![C09 output](outputs/C09.png) | ![D09 map](inputs/D09.png) | ![D09 output](outputs/D09.png) |

- **Color C09** (38.059s): Three prominent large leaves above planter, plus smaller surrounding foliage; vibrant composition.
- **Depth D09** (38.056s): Three prominent large leaves with foreground central leaf, plus smaller foliage; planter follows map.
- **Preference:** Tie; both strong, leaf colors not dictated by map.

### Pair 10

**Exact prompt:** A simple still life showing a large cube at left, a sphere at right, and a long platform, studio photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C10 map](inputs/C10.png) | ![C10 output](outputs/C10.png) | ![D10 map](inputs/D10.png) | ![D10 output](outputs/D10.png) |

- **Color C10** (38.049s): Large cube left, sphere right and platform; clean simple still life.
- **Depth D10** (38.052s): Large cube left, sphere right and long platform, excellent geometric match.
- **Preference:** Tie; both strong.

## Integrity ledger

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

All 40 PNG SHA/dimensions and CRCs, 20 graph SHA and ten conditioning SHA verified independently after download. Original C01 and D01 output hashes unchanged. [Cases](cases.json), [complete records](records/), [exact graphs](graphs/), [native histories and logs](logs/), [conditioning schema and hashes](cache/). Tensor cache `.pt` binaries are retained in the complete archived evidence, not duplicated in GitHub. No weights or credentials.

Final complete executed archive SHA256: `f66c842d2186677229f8859e91f9a42ec23b45fff8bec64028da805c1b8b05f7` (14,957,232 bytes). Final actual notebook SHA256 `e34ee4c64709995b594dc598b90b24e6cd614ef32eb3a545dac0b68588a8c7df` (11,314,980 bytes).
