# Qwen-Image 2.1 Turbo — 10 actual matched dual-T4 text-to-image tests

**Complete: 10/10 generated original PNGs (1024 × 1024), no duplicate T01.** This is a reproducible experimental FP16 encoder/DiT and FP32 VAE path with exact official BF16-storage weights, not native BF16 quality parity or a quantized substitute. It is not a finished 50-prompt benchmark. No editing case is scored.

Official [checkpoint revision](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/tree/fc13ba1986fcb905854dc8de2f52eee395f49b5b), [pinned Diffusers pipeline](https://github.com/huggingface/diffusers/blob/c15a6b0ebf732d8e2aa43784943769f1b8b14670/src/diffusers/pipelines/qwenimage21/pipeline_qwenimage21.py), [pinned Transformers GQA implementation](https://github.com/huggingface/transformers/blob/7c10499824af65dad91c0f7e0122ab6282d5994c/src/transformers/integrations/sdpa_attention.py). Original repository carries the Qwen research license; read exact terms before deployment.

## Actual runtime and guard evidence

- Two Tesla T4 SM75 cards, Python 3.13.16, actual available memory 32.153 GB at preflight. Exact model manifest 32,451,622,214 total bytes including metadata; original monolithic encoder 17,534,340,584 bytes (not sharded), DiT 9,968,332,504 + 4,261,951,904 bytes; VAE 675,508,656 bytes. All original SHA256 hashes verified. [Manifest](evidence/weight_manifest.json), [hardware](evidence/hardware.json), [dependencies](evidence/dependencies.json).
- Fixed native scheduler sigmas `[1.0,0.978453,0.95418,0.926626,0.89508,0.845148,0.704534,0.414568]`, 8 steps, true CFG 1.0, seed 42, exact case text. No prompt rewriting, no output substitution. Same runtime checkpoint cache, fresh three subprocess lifecycle per case, no simultaneous model copies.
- First startup path failure was corrected only by validating Kaggle working/input paths and creating the missing own temporary directory. Original actual encoder then loaded 750/750 weights but native GQA fused path rejected Q [1,32,23,128] and K/V [1,8,23,128] on T4 with `No available kernel`. [Initial failure](evidence/first_preflight_failure.json); [actual GQA failure](evidence/first_actual_gqa_failure.json).
- Sole substantive fix: force original Transformers `repeat_kv` branch; exact 8 KV groups expanded four times to 32 heads, no attention math fallback for TE/DiT. Every prompt used the actual 23–26 token causal length, all 36 finite encoder outputs, actual sampled original Q/K/V reference on both GPUs compared to bounded CPU FP32 with largest relative RMS error 0.000238654. Original reference weight casts and all DiT source keys verified.
- Every case recorded eight finite scheduler steps and 256 actual DiT block forwards. Phase2 split 16/16 blocks, phase1 split after layer 13; actual final packed latent [1,4096,64], SHA checked before native VAE decode. All ten VAE decodes matched input attention shape [1,1152,1,64,64], FP32 **EFFICIENT_ATTENTION**, no math fallback actually used. Peak allocated GPU0 14,228,814,848 bytes, GPU1 8,896,519,168 bytes; maximum child VmHWM 18,779,455,488 bytes (includes mmap file pages). GPUs reclaimed between phases; session stopped after archive verification.
- T01 original (SHA `bbc64eeabc6f7fc8d1a0af53a8013eb9fe8190abe9d5f98457d23849f02dfe60`) was preserved unchanged throughout. All 10 PNG byte hashes and 1024² dimensions verified, every exact prompt/seed/config matched. [Actual completion](evidence/batch_completion.json).

## Measured timing

| ID | Exact prompt | TE encode s | DiT latent s | VAE decode s | Core sum s | Isolated process wall s |
|---|---|---:|---:|---:|---:|---:|
| T01 | lion | 1.533 | 28.722 | 9.726 | 39.981 | 176.613 |
| T02 | tiger | 1.666 | 28.769 | 9.871 | 40.305 | 164.504 |
| T03 | lion and tiger | 1.551 | 29.714 | 10.186 | 41.451 | 161.391 |
| T04 | lion fighting tiger | 1.535 | 30.605 | 10.119 | 42.259 | 164.301 |
| T05 | lion at train station | 1.523 | 31.160 | 10.312 | 42.994 | 164.265 |
| T06 | mountain | 1.526 | 31.611 | 10.681 | 43.818 | 167.331 |
| T07 | coffee shop | 1.494 | 32.358 | 10.172 | 44.025 | 167.406 |
| T08 | city street | 1.875 | 32.382 | 10.439 | 44.697 | 167.324 |
| T09 | robot | 1.836 | 32.376 | 10.340 | 44.552 | 164.313 |
| T10 | red sports car | 1.735 | 32.316 | 10.350 | 44.401 | 170.331 |
| **Mean** | 10 cases | 1.627 | 31.001 | 10.220 | 42.848 | 166.778 |

Core sum excludes process startup/model loading/offload and archival. The isolated process wall time includes those overheads but excludes initial dependency installation, checkpoint download, and the earlier failed attempt. Nine-case continuation actually took 1,501.258 s; the overall Kaggle allocation stopped at about 46 min. Do not equate the core sum or wall timing with prior FLUX/DreamLite inference or DWD submission-to-completion timings.

## Subjective visual findings on the exact same first ten prompts

**Six full, one partial, three failed prompt-fidelity cases.** All ten files are valid, recognizable generated PNGs but completion success is not the same as semantic success. Qwen is strong at photorealistic single objects, fine texture and attractive simple portraits; it misses species composition and requested scene setting. The cases below inline all the originals from the five previously completed 1024² seed42 matched models. Earlier visual preferences are drawn from that existing [50-case five-model review](../consolidated-six-model/GENERATION_COMPARISON.md); no new blind six-model scoring or global best claim. Different native steps, precision, hardware/offload, and timing boundaries prevent a strict speed or architecture ranking. There is no input image for T2I.

![Ten Qwen original-image thumbnails (derived preview)](contact_sheet.jpg)

### T01 — lion

**Exact prompt:** `lion` · seed 42 · 1024×1024 · Qwen 8 steps; core 39.981s, process wall 176.613s.

**Qwen fidelity: Full.** Photorealistic male lion with individual mane hairs and clear eyes against a natural green backdrop. All prior five models also met this elementary single-subject prompt; no clear new sole winner.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T01 Qwen original](outputs/T01.png) | ![T01 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T01.png) | ![T01 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T01.png) | ![T01 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T01.png) | ![T01 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T01.png) | ![T01 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T01.png) |
| [Qwen actual record](results/T01.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T01.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T01.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T01.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T01.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T01.json) |

### T02 — tiger

**Exact prompt:** `tiger` · seed 42 · 1024×1024 · Qwen 8 steps; core 40.305s, process wall 164.504s.

**Qwen fidelity: Full.** Sharp tiger portrait, characteristic stripes and whiskers, coherent facial anatomy. Prior five all produced recognizable tigers; Qwen is another good portrait, not a unique winner.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T02 Qwen original](outputs/T02.png) | ![T02 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T02.png) | ![T02 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T02.png) | ![T02 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T02.png) | ![T02 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T02.png) | ![T02 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T02.png) |
| [Qwen actual record](results/T02.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T02.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T02.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T02.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T02.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T02.json) |

### T03 — lion and tiger

**Exact prompt:** `lion and tiger` · seed 42 · 1024×1024 · Qwen 8 steps; core 41.451s, process wall 161.391s.

**Qwen fidelity: Fail.** One tiger only: no lion visible at all. Prior report confirms both species visible for all five, so they beat this Qwen result for literal fidelity.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T03 Qwen original](outputs/T03.png) | ![T03 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T03.png) | ![T03 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T03.png) | ![T03 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T03.png) | ![T03 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T03.png) | ![T03 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T03.png) |
| [Qwen actual record](results/T03.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T03.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T03.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T03.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T03.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T03.json) |

### T04 — lion fighting tiger

**Exact prompt:** `lion fighting tiger` · seed 42 · 1024×1024 · Qwen 8 steps; core 42.259s, process wall 164.301s.

**Qwen fidelity: Fail.** Two tigers interacting; no lion. Sharp but wrong species count. Prior FLUX2 9B preference was believable two-species grappling; DWD also showed contact. Qwen loses on species fidelity.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T04 Qwen original](outputs/T04.png) | ![T04 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T04.png) | ![T04 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T04.png) | ![T04 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T04.png) | ![T04 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T04.png) | ![T04 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T04.png) |
| [Qwen actual record](results/T04.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T04.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T04.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T04.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T04.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T04.json) |

### T05 — lion at train station

**Exact prompt:** `lion at train station` · seed 42 · 1024×1024 · Qwen 8 steps; core 42.994s, process wall 164.265s.

**Qwen fidelity: Fail.** Lion against a natural green background, with no train or platform. Prior DWD best documented a lion between trains on a plausible station platform. Qwen misses the requested setting.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T05 Qwen original](outputs/T05.png) | ![T05 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T05.png) | ![T05 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T05.png) | ![T05 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T05.png) | ![T05 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T05.png) | ![T05 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T05.png) |
| [Qwen actual record](results/T05.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T05.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T05.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T05.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T05.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T05.json) |

### T06 — mountain

**Exact prompt:** `mountain` · seed 42 · 1024×1024 · Qwen 8 steps; core 43.818s, process wall 167.331s.

**Qwen fidelity: Full.** Credible forested jagged mountains with warm side lighting and atmospheric depth. Earlier five all produced plausible mountains; this is another valid interpretation rather than a sole winner.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T06 Qwen original](outputs/T06.png) | ![T06 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T06.png) | ![T06 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T06.png) | ![T06 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T06.png) | ![T06 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T06.png) | ![T06 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T06.png) |
| [Qwen actual record](results/T06.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T06.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T06.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T06.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T06.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T06.json) |

### T07 — coffee shop

**Exact prompt:** `coffee shop` · seed 42 · 1024×1024 · Qwen 8 steps; core 44.025s, process wall 167.406s.

**Qwen fidelity: Partial.** Well-rendered latte art and cup on wood; only a blurred chair suggests a café, no plain shop scene. Earlier FLUX2/DWD café interiors better express the location. The requested shop is not clearly shown here.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T07 Qwen original](outputs/T07.png) | ![T07 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T07.png) | ![T07 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T07.png) | ![T07 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T07.png) | ![T07 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T07.png) | ![T07 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T07.png) |
| [Qwen actual record](results/T07.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T07.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T07.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T07.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T07.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T07.json) |

### T08 — city street

**Exact prompt:** `city street` · seed 42 · 1024×1024 · Qwen 8 steps; core 44.697s, process wall 167.324s.

**Qwen fidelity: Full.** Coherent broad city road, lane markings, vehicles, trees and high-rise background. Prior five recognizable urban streets; Qwen satisfies the broad request, without a distinct sole win.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T08 Qwen original](outputs/T08.png) | ![T08 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T08.png) | ![T08 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T08.png) | ![T08 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T08.png) | ![T08 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T08.png) | ![T08 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T08.png) |
| [Qwen actual record](results/T08.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T08.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T08.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T08.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T08.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T08.json) |

### T09 — robot

**Exact prompt:** `robot` · seed 42 · 1024×1024 · Qwen 8 steps; core 44.552s, process wall 164.313s.

**Qwen fidelity: Full.** Clean humanoid robot portrait, mechanical neck, torso and joints on a plain studio background. Prior 9B preferred for full-body articulated armor and richer cinematic composition. Qwen satisfies the simpler prompt too.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T09 Qwen original](outputs/T09.png) | ![T09 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T09.png) | ![T09 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T09.png) | ![T09 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T09.png) | ![T09 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T09.png) | ![T09 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T09.png) |
| [Qwen actual record](results/T09.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T09.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T09.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T09.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T09.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T09.json) |

### T10 — red sports car

**Exact prompt:** `red sports car` · seed 42 · 1024×1024 · Qwen 8 steps; core 44.401s, process wall 170.331s.

**Qwen fidelity: Full.** Plausible vivid red sports car, three-quarter angle, visible wheels and coherent reflections. Earlier all five met this broad car prompt. Qwen is similarly credible, no unique winner.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T10 Qwen original](outputs/T10.png) | ![T10 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T10.png) | ![T10 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T10.png) | ![T10 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T10.png) | ![T10 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T10.png) | ![T10 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T10.png) |
| [Qwen actual record](results/T10.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T10.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T10.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T10.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T10.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T10.json) |

## Reproduce and next work

- [Corrected guarded T01 source](source/Qwen_Turbo_T01_Guarded_v3.ipynb). Run only in compatible authorized dual-T4 Kaggle runtime; fail closed on mismatch.
- [Exact remaining nine same-runtime continuation](source/Qwen_Turbo_T02_T10_Continuation.ipynb). Requires existing exact verified T01 and cache, does not rerun T01.
- T11–T50: **40 not tested**. Native BF16 larger-GPU parity and a 50-case expanded quality comparison remain future tests; no additional generation started or claimed.
