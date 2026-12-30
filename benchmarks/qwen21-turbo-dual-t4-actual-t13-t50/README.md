# Qwen Image 2.1 Turbo — matched 50-case benchmark

**50/50 original Qwen outputs verified; 38/38 new T13–T50 generated after the locked prior T01–T12.** Existing [T01–T10](../qwen21-turbo-dual-t4-10/README.md) and [T11–T12](../qwen21-turbo-dual-t4-continuation-t11-t12/README.md) originals are immutable and were never rerun. The full prior five-model comparison is [here](../consolidated-six-model/GENERATION_COMPARISON.md).

## Model, hardware, exact conditions

- Exact [official Qwen/Qwen-Image-2.1-Turbo revision fc13ba1986fcb905854dc8de2f52eee395f49b5b](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/tree/fc13ba1986fcb905854dc8de2f52eee395f49b5b), pinned Diffusers c15a6b0ebf732d8e2aa43784943769f1b8b14670; official 32,451,622,214 byte original weight set, manifest SHA256 1966fe524f60f0039a32462e18951ffe9d4e3debf96b55644c9580426b21992c. 17.5GB original TE monolith, original DiT shards, original FP32 VAE. No hidden quantized substitutions.
- Dual Tesla T4 SM7.5 15,360 MiB each, 14,912 MiB initially free. Exact 1024² RGBA, seed 42, 8 sigma steps, CFG1. Explicit experimental FP16 TE and DiT compute from original weights, exact FP32 VAE; **not native BF16 parity**. The TE uses the pinned Transformers source-native explicit group repeat_kv branch and efficient-only SDPA verified by actual shape and reference comparison, not a dense fallback. Three independent phases and actual device audit across both cards. Original output PNGs, embedding and latent SHA chain, all 36 TE layer and 256 DiT block calls, eight finite scheduler steps; exact FP32 efficient VAE.
- Kaggle setup cold dependency installation 39.943s, exact weight download/check 268.654s. Interactive Run All stopped after setup, so only unexecuted cells were started individually in the same session. No model retries/changes after the prior source-backed repeat_kv correction; all completed cases verified and unchanged across checkpoint archives.
- [Hardware](evidence/hardware.json) · [Dependencies](evidence/dependencies.json) · [Weight manifest](evidence/weight_manifest.json) · [Canonical 50 prompts](evidence/canonical_cases.json) · [Immutable prior 12 ledger](evidence/prior_verified_ledger.json) · [Completion](evidence/future_completion.json). The executed source notebook is preserved alongside the report.

- Final actual session wall 8,503.607 s (2h21m44s), Kaggle quota changed from 29:53/45h to 32:17/45h after verified stop (12h43 remaining at 14:38 IST). All 38 new PNGs and the executed notebook were exported, verified and backed up before the GPU was explicitly stopped. No GPU left running by this run. Final 83,952,271-byte continuation archive SHA256 `bd7a2aa64f55dc78868cf8d5d97119de1986924ad193e3d477a47e4d7782c73f`.
- Actual 38 new cases: 1,368 TE layer calls, 9,728 DiT block calls, 304 finite scheduler callbacks. Peak allocated bytes (GPU0/GPU1): TE 8,701,989,888 / 8,902,686,208; DiT 7,886,685,184 / 7,575,321,600; VAE 14,228,814,848 / 0. Max child VmHWM TE 18,307,728 kB, DiT 10,940,188 kB, VAE 1,793,584 kB. Worst observed GQA reference relative RMS 0.000237711. FP32 VAE efficient backend verified on all38.

## Timing and visual summary

- New 38 case core encode+denoise+decode mean and min/max: **48.437 (47.648–48.812) seconds**; three isolated subprocess wall sum **203.220 (191.602–276.824) seconds**. Core excludes model loading and process initiation; child wall still excludes setup, archive writes, export and browser activity. Previous T01–T10 averaged 42.848s core / 166.778s isolated process, T11–12 averaged 46.151s core / 225.202s process. Separate sessions are intentionally not pooled for timing comparison.
- Qwen semantic fidelity across 50 actual valid images: **36 full, 11 partial, 3 fail**. Literal species/count/order/spatial/style/typography inspected; generation success is different from fidelity. A subjective single-seed review, not a blind or population-level score.
- Fresh six-way inspection reuses all 250 prior generation originals, CRC checked and every prior PNG SHA256, exact prompt, seed and dimensions matched. T01–T12 visual notes and preference retained from already published same-case comparisons; T13 onward re-inspected six-way directly. No reference image is needed for T2I. Different official model steps/precision/timing boundaries are not apples-to-apples speed claims.
- Per-case comparative preferences: Tie: 30, FLUX2 9B: 10, DWD: 4, Qwen: 3, DreamLite Base: 2, FLUX2 4B: 1. Tie means several images are competitively valid, not a claim all models satisfied every element. Preference based literal fidelity first, then coherent anatomy, composition and style.

| Model | Actual matched outputs | Steps / compute | Reported timing |
|---|---:|---|---|
| FLUX.2 Klein 4B | 50/50 | 4 / FP16 CPU offload T4 | 25.863s mean inference |
| FLUX.2 Klein 9B | 50/50 | 4 / NF4 + FP16 T4 | 21.456s mean inference |
| DreamLite Mobile | 50/50 | 4 / FP32 CPU offload T4 | 13.241s mean inference |
| DreamLite Base | 50/50 | 28 / FP32 CPU offload T4 | 71.301s mean inference |
| Pruna DWD Klein 4B | 50/50 | 4 / FP16 T4, BF16 weight storage, no VAE | 28.236s submit-to-completion |
| Qwen Image 2.1 Turbo | 50/50 | 8 / experimental FP16 TE/DiT, FP32 VAE dual T4 | new 38: 48.437s core, 203.220s isolated process |

### Strict typography subset (T19, T45–T49)

Qwen target text visually exact and visible on **5/6**: T45 SUMMER STUDIO / DRAW EVERY DAY (additional tiny pseudo-copy noted); T46 OPEN TODAY; T47 TEA/COFFEE/JUICE; T48 GREEN HOUSE; T49 ONE/TWO/THREE. T19 NIGHT GARDEN is partly occluded despite correct OPEN SATURDAY. This is target-text legibility, not a guarantee of no other unwanted copy. The prior five-model report recorded 9B 6/6, DWD 4/6, 4B 3/6, both DreamLite 0/6 on the stricter typography review. Qwen uniquely met the five-block exact order in T26. FLUX2 9B remains the leading sole preference in this single-seed six-way visual review (10), followed by DWD (4), Qwen (3), DreamLite Base (2), 4B (1), with 30 ties, often among fewer than six literal passes. No universal ranking is claimed.

## Per-case timing and fidelity

| ID | Qwen fidelity | Core seconds | Child process wall seconds | Preference |
|---|---|---:|---:|---|
| T01 | full | 39.981 | 176.613 | Tie |
| T02 | full | 40.305 | 164.504 | Tie |
| T03 | fail | 41.451 | 161.391 | Tie |
| T04 | fail | 42.259 | 164.301 | FLUX2 9B |
| T05 | fail | 42.994 | 164.265 | DWD |
| T06 | full | 43.818 | 167.331 | Tie |
| T07 | partial | 44.025 | 167.406 | Tie |
| T08 | full | 44.697 | 167.324 | Tie |
| T09 | full | 44.552 | 164.313 | FLUX2 9B |
| T10 | full | 44.401 | 170.331 | Tie |
| T11 | full | 45.492 | 252.516 | Tie |
| T12 | full | 46.810 | 197.888 | Tie |
| T13 | full | 47.933 | 276.824 | Tie |
| T14 | partial | 47.648 | 197.705 | FLUX2 9B |
| T15 | partial | 48.734 | 194.674 | FLUX2 9B |
| T16 | full | 48.446 | 194.690 | Tie |
| T17 | full | 48.804 | 191.612 | Tie |
| T18 | full | 48.672 | 191.614 | Tie |
| T19 | partial | 48.812 | 191.633 | FLUX2 9B |
| T20 | partial | 48.629 | 191.622 | FLUX2 9B |
| T21 | full | 48.338 | 191.652 | Tie |
| T22 | full | 48.547 | 191.624 | DWD |
| T23 | full | 48.434 | 191.626 | FLUX2 9B |
| T24 | partial | 48.515 | 191.606 | Tie |
| T25 | full | 48.580 | 191.602 | Tie |
| T26 | full | 48.785 | 191.624 | Qwen |
| T27 | full | 48.623 | 191.604 | Tie |
| T28 | partial | 48.504 | 197.695 | FLUX2 9B |
| T29 | full | 48.515 | 203.778 | Tie |
| T30 | full | 48.589 | 206.796 | Tie |
| T31 | full | 48.430 | 206.802 | Qwen |
| T32 | partial | 48.514 | 209.849 | DreamLite Base |
| T33 | full | 48.605 | 206.806 | FLUX2 9B |
| T34 | full | 48.658 | 206.799 | Tie |
| T35 | full | 48.588 | 206.808 | Tie |
| T36 | full | 48.613 | 206.806 | Tie |
| T37 | full | 48.193 | 206.808 | Qwen |
| T38 | full | 48.392 | 209.860 | Tie |
| T39 | full | 48.411 | 206.818 | DWD |
| T40 | full | 48.199 | 206.837 | Tie |
| T41 | partial | 48.196 | 206.794 | DWD |
| T42 | full | 48.408 | 206.803 | FLUX2 9B |
| T43 | partial | 47.919 | 206.804 | FLUX2 4B |
| T44 | partial | 48.501 | 206.829 | DreamLite Base |
| T45 | full | 48.137 | 206.829 | Tie |
| T46 | full | 48.211 | 206.818 | Tie |
| T47 | full | 48.368 | 206.815 | Tie |
| T48 | full | 48.481 | 206.823 | Tie |
| T49 | full | 48.307 | 206.842 | Tie |
| T50 | full | 48.352 | 206.826 | Tie |

## All actual matched original images

Each row links and embeds the exact original PNG, not a screenshot or regenerated approximation. Prior model record links retain their individual timings and precision.

### T01

**Exact prompt:** lion

**Qwen fidelity:** Full — Photorealistic male lion with individual mane hairs and clear eyes against a natural green backdrop.

**Preference:** Tie — All five recognizable; FLUX variants and DWD natural field portraits, DreamLite close-ups.

Qwen original SHA256 `bbc64eeabc6f7fc8d1a0af53a8013eb9fe8190abe9d5f98457d23849f02dfe60` · core `39.981s` · subprocess wall `176.613s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T01](../qwen21-turbo-dual-t4-10/outputs/T01.png) | ![FLUX2 4B T01](../consolidated-six-model/flux2-klein-4b/outputs/T01.png) | ![FLUX2 9B T01](../consolidated-six-model/flux2-klein-9b/outputs/T01.png) | ![DreamLite Mobile T01](../consolidated-six-model/dreamlite-mobile/outputs/T01.png) | ![DreamLite Base T01](../consolidated-six-model/dreamlite-base/outputs/T01.png) | ![DWD T01](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T01.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T01.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T01.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T01.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T01.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T01.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T01.json) |

### T02

**Exact prompt:** tiger

**Qwen fidelity:** Full — Sharp tiger portrait, characteristic stripes and whiskers, coherent facial anatomy.

**Preference:** Tie — All depict plausible tigers; DWD and 4B full walking subjects, other portraits.

Qwen original SHA256 `1c1cdc1e0c02d1319535745dfb0f4a8820938090aadee6bb10145b0e38a500c4` · core `40.305s` · subprocess wall `164.504s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T02](../qwen21-turbo-dual-t4-10/outputs/T02.png) | ![FLUX2 4B T02](../consolidated-six-model/flux2-klein-4b/outputs/T02.png) | ![FLUX2 9B T02](../consolidated-six-model/flux2-klein-9b/outputs/T02.png) | ![DreamLite Mobile T02](../consolidated-six-model/dreamlite-mobile/outputs/T02.png) | ![DreamLite Base T02](../consolidated-six-model/dreamlite-base/outputs/T02.png) | ![DWD T02](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T02.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T02.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T02.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T02.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T02.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T02.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T02.json) |

### T03

**Exact prompt:** lion and tiger

**Qwen fidelity:** Fail — One tiger only: no lion visible at all.

**Preference:** Tie — Tie among prior models; Qwen fails because only one tiger is visible. Both species clearly present in all five; DWD and FLUX show two full bodies.

Qwen original SHA256 `ebd72f8e5482949db1baf19422ee51fe2e762eee807a6f47cacaeaeea2b11c28` · core `41.451s` · subprocess wall `161.391s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T03](../qwen21-turbo-dual-t4-10/outputs/T03.png) | ![FLUX2 4B T03](../consolidated-six-model/flux2-klein-4b/outputs/T03.png) | ![FLUX2 9B T03](../consolidated-six-model/flux2-klein-9b/outputs/T03.png) | ![DreamLite Mobile T03](../consolidated-six-model/dreamlite-mobile/outputs/T03.png) | ![DreamLite Base T03](../consolidated-six-model/dreamlite-base/outputs/T03.png) | ![DWD T03](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T03.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T03.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T03.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T03.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T03.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T03.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T03.json) |

### T04

**Exact prompt:** lion fighting tiger

**Qwen fidelity:** Fail — Two tigers interacting; no lion. Sharp but wrong species count.

**Preference:** FLUX2 9B — The two animals are actively grappling with dynamic dust and believable staging; DWD also shows contact.

Qwen original SHA256 `0590bb89b6362108307a0f1a1bc40b1cb697b4793b73a886455a483972216aac` · core `42.259s` · subprocess wall `164.301s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T04](../qwen21-turbo-dual-t4-10/outputs/T04.png) | ![FLUX2 4B T04](../consolidated-six-model/flux2-klein-4b/outputs/T04.png) | ![FLUX2 9B T04](../consolidated-six-model/flux2-klein-9b/outputs/T04.png) | ![DreamLite Mobile T04](../consolidated-six-model/dreamlite-mobile/outputs/T04.png) | ![DreamLite Base T04](../consolidated-six-model/dreamlite-base/outputs/T04.png) | ![DWD T04](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T04.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T04.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T04.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T04.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T04.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T04.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T04.json) |

### T05

**Exact prompt:** lion at train station

**Qwen fidelity:** Fail — Lion against a natural green background, with no train or platform.

**Preference:** DWD — Clear lion centered between two trains on station platform; coherent symmetry and setting.

Qwen original SHA256 `7f153413c78b534e54aff11fd701a0de40892def39ce3c16a5b24963dbd06166` · core `42.994s` · subprocess wall `164.265s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T05](../qwen21-turbo-dual-t4-10/outputs/T05.png) | ![FLUX2 4B T05](../consolidated-six-model/flux2-klein-4b/outputs/T05.png) | ![FLUX2 9B T05](../consolidated-six-model/flux2-klein-9b/outputs/T05.png) | ![DreamLite Mobile T05](../consolidated-six-model/dreamlite-mobile/outputs/T05.png) | ![DreamLite Base T05](../consolidated-six-model/dreamlite-base/outputs/T05.png) | ![DWD T05](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T05.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T05.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T05.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T05.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T05.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T05.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T05.json) |

### T06

**Exact prompt:** mountain

**Qwen fidelity:** Full — Credible forested jagged mountains with warm side lighting and atmospheric depth.

**Preference:** Tie — All mountain landscapes credible, DWD's snow-capped peak and FLUX's ridges equally valid.

Qwen original SHA256 `43427ea4863145a261c3e84fe3c9a078eca38e1a8a1c7ca61b884ebe04184a3f` · core `43.818s` · subprocess wall `167.331s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T06](../qwen21-turbo-dual-t4-10/outputs/T06.png) | ![FLUX2 4B T06](../consolidated-six-model/flux2-klein-4b/outputs/T06.png) | ![FLUX2 9B T06](../consolidated-six-model/flux2-klein-9b/outputs/T06.png) | ![DreamLite Mobile T06](../consolidated-six-model/dreamlite-mobile/outputs/T06.png) | ![DreamLite Base T06](../consolidated-six-model/dreamlite-base/outputs/T06.png) | ![DWD T06](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T06.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T06.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T06.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T06.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T06.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T06.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T06.json) |

### T07

**Exact prompt:** coffee shop

**Qwen fidelity:** Partial — Well-rendered latte art and cup on wood; only a blurred chair suggests a café, no plain shop scene.

**Preference:** Tie — Tie among coherent prior café interiors; Qwen is only a close-up cup. DWD and both FLUX models show coherent café interiors; DreamLite signage contains invented text.

Qwen original SHA256 `2e2c49f9b65b3db108094d5f1a8e35168dd821fd984a6d0a3960a1bebc818c9d` · core `44.025s` · subprocess wall `167.406s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T07](../qwen21-turbo-dual-t4-10/outputs/T07.png) | ![FLUX2 4B T07](../consolidated-six-model/flux2-klein-4b/outputs/T07.png) | ![FLUX2 9B T07](../consolidated-six-model/flux2-klein-9b/outputs/T07.png) | ![DreamLite Mobile T07](../consolidated-six-model/dreamlite-mobile/outputs/T07.png) | ![DreamLite Base T07](../consolidated-six-model/dreamlite-base/outputs/T07.png) | ![DWD T07](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T07.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T07.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T07.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T07.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T07.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T07.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T07.json) |

### T08

**Exact prompt:** city street

**Qwen fidelity:** Full — Coherent broad city road, lane markings, vehicles, trees and high-rise background.

**Preference:** Tie — All city streets recognizable; DWD and FLUX have convincing urban depth.

Qwen original SHA256 `a3c6297daec6ac7582387ea045457da22927649c8334f47bf0f1eb20ed68fb69` · core `44.697s` · subprocess wall `167.324s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T08](../qwen21-turbo-dual-t4-10/outputs/T08.png) | ![FLUX2 4B T08](../consolidated-six-model/flux2-klein-4b/outputs/T08.png) | ![FLUX2 9B T08](../consolidated-six-model/flux2-klein-9b/outputs/T08.png) | ![DreamLite Mobile T08](../consolidated-six-model/dreamlite-mobile/outputs/T08.png) | ![DreamLite Base T08](../consolidated-six-model/dreamlite-base/outputs/T08.png) | ![DWD T08](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T08.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T08.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T08.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T08.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T08.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T08.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T08.json) |

### T09

**Exact prompt:** robot

**Qwen fidelity:** Full — Clean humanoid robot portrait, mechanical neck, torso and joints on a plain studio background.

**Preference:** FLUX2 9B — Full-body robot has detailed articulated armor and cohesive cinematic setting.

Qwen original SHA256 `54daf07c2a75633d5f3a93a6eb0dea452641a36c5749d33b3088758b00f4358a` · core `44.552s` · subprocess wall `164.313s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T09](../qwen21-turbo-dual-t4-10/outputs/T09.png) | ![FLUX2 4B T09](../consolidated-six-model/flux2-klein-4b/outputs/T09.png) | ![FLUX2 9B T09](../consolidated-six-model/flux2-klein-9b/outputs/T09.png) | ![DreamLite Mobile T09](../consolidated-six-model/dreamlite-mobile/outputs/T09.png) | ![DreamLite Base T09](../consolidated-six-model/dreamlite-base/outputs/T09.png) | ![DWD T09](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T09.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T09.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T09.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T09.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T09.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T09.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T09.json) |

### T10

**Exact prompt:** red sports car

**Qwen fidelity:** Full — Plausible vivid red sports car, three-quarter angle, visible wheels and coherent reflections.

**Preference:** Tie — All show a convincing red sports car; composition varies, no additional requirement.

Qwen original SHA256 `ee9ef33e5d983cf533713887afb6cdee995bc674e6c295a0d588071181419cdb` · core `44.401s` · subprocess wall `170.331s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T10](../qwen21-turbo-dual-t4-10/outputs/T10.png) | ![FLUX2 4B T10](../consolidated-six-model/flux2-klein-4b/outputs/T10.png) | ![FLUX2 9B T10](../consolidated-six-model/flux2-klein-9b/outputs/T10.png) | ![DreamLite Mobile T10](../consolidated-six-model/dreamlite-mobile/outputs/T10.png) | ![DreamLite Base T10](../consolidated-six-model/dreamlite-base/outputs/T10.png) | ![DWD T10](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T10.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-10/results/T10.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T10.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T10.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T10.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T10.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T10.json) |

### T11

**Exact prompt:** two elephants

**Qwen fidelity:** Full — Exactly two distinct elephants with plausible front-facing anatomy.

**Preference:** Tie — All show exactly two elephants; DWD and FLUX have full-body compositions.

Qwen original SHA256 `ae395a54e127af4938e88ec610782e8d93323d2b99ed50f75bddd0d1913a3c98` · core `45.492s` · subprocess wall `252.516s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T11](../qwen21-turbo-dual-t4-continuation-t11-t12/outputs/T11.png) | ![FLUX2 4B T11](../consolidated-six-model/flux2-klein-4b/outputs/T11.png) | ![FLUX2 9B T11](../consolidated-six-model/flux2-klein-9b/outputs/T11.png) | ![DreamLite Mobile T11](../consolidated-six-model/dreamlite-mobile/outputs/T11.png) | ![DreamLite Base T11](../consolidated-six-model/dreamlite-base/outputs/T11.png) | ![DWD T11](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T11.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-continuation-t11-t12/results/T11.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T11.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T11.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T11.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T11.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T11.json) |

### T12

**Exact prompt:** dragon

**Qwen fidelity:** Full — Recognizable horned dragon portrait with scales, teeth and spines.

**Preference:** Tie — All dragons plausible within fictional styles; DWD and both FLUX show winged dragons, DreamLite Base eastern dragon.

Qwen original SHA256 `c8bfb56e1d9490d12e6e81fcc75e5e2df0ca1fe1239f1d87d8b7e64c787f6b87` · core `46.810s` · subprocess wall `197.888s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T12](../qwen21-turbo-dual-t4-continuation-t11-t12/outputs/T12.png) | ![FLUX2 4B T12](../consolidated-six-model/flux2-klein-4b/outputs/T12.png) | ![FLUX2 9B T12](../consolidated-six-model/flux2-klein-9b/outputs/T12.png) | ![DreamLite Mobile T12](../consolidated-six-model/dreamlite-mobile/outputs/T12.png) | ![DreamLite Base T12](../consolidated-six-model/dreamlite-base/outputs/T12.png) | ![DWD T12](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T12.png) |
| [Qwen actual record](../qwen21-turbo-dual-t4-continuation-t11-t12/results/T12.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T12.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T12.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T12.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T12.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T12.json) |

### T13

**Exact prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light

**Qwen fidelity:** Full — Curly brown-haired woman wearing green jacket near window, soft realistic light.

**Preference:** Tie — All show curly hair, green jacket and soft window lighting; Qwen's natural portrait is competitive.

Qwen original SHA256 `9a2c33be1d4d31ed9f2d6db4e4303bdf640093d5060b393591a83355e5f75f14` · core `47.933s` · subprocess wall `276.824s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T13](outputs/T13.png) | ![FLUX2 4B T13](../consolidated-six-model/flux2-klein-4b/outputs/T13.png) | ![FLUX2 9B T13](../consolidated-six-model/flux2-klein-9b/outputs/T13.png) | ![DreamLite Mobile T13](../consolidated-six-model/dreamlite-mobile/outputs/T13.png) | ![DreamLite Base T13](../consolidated-six-model/dreamlite-base/outputs/T13.png) | ![DWD T13](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T13.png) |
| [Qwen actual record](results/T13.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T13.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T13.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T13.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T13.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T13.json) |

### T14

**Exact prompt:** A brass compass beside an antique map on a walnut desk

**Qwen fidelity:** Partial — Brass compass is recognizable, antique map and walnut desk visible, but compass rests on map rather than beside it.

**Preference:** FLUX2 9B — 9B shows a distinct brass compass beside/at the edge of the map, whereas Qwen places it squarely on top; 4B and DWD look like drawing compasses.

Qwen original SHA256 `91b2a2eb96051b304e32ddba78f5a75e38dede821a5e9be209185118e97d64b8` · core `47.648s` · subprocess wall `197.705s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T14](outputs/T14.png) | ![FLUX2 4B T14](../consolidated-six-model/flux2-klein-4b/outputs/T14.png) | ![FLUX2 9B T14](../consolidated-six-model/flux2-klein-9b/outputs/T14.png) | ![DreamLite Mobile T14](../consolidated-six-model/dreamlite-mobile/outputs/T14.png) | ![DreamLite Base T14](../consolidated-six-model/dreamlite-base/outputs/T14.png) | ![DWD T14](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T14.png) |
| [Qwen actual record](results/T14.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T14.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T14.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T14.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T14.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T14.json) |

### T15

**Exact prompt:** An empty modern library with sweeping wooden staircases and natural light

**Qwen fidelity:** Partial — Empty modern library with natural light and broad straight wooden staircase; requested sweeping staircases plural not clear.

**Preference:** FLUX2 9B — Strong sweeping curved wooden staircases with library shelves and natural light; Qwen's staircase is mainly straight.

Qwen original SHA256 `7c1f283b500ed846f9220e1764db89272977f50549a31fa263eae17075d3623e` · core `48.734s` · subprocess wall `194.674s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T15](outputs/T15.png) | ![FLUX2 4B T15](../consolidated-six-model/flux2-klein-4b/outputs/T15.png) | ![FLUX2 9B T15](../consolidated-six-model/flux2-klein-9b/outputs/T15.png) | ![DreamLite Mobile T15](../consolidated-six-model/dreamlite-mobile/outputs/T15.png) | ![DreamLite Base T15](../consolidated-six-model/dreamlite-base/outputs/T15.png) | ![DWD T15](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T15.png) |
| [Qwen actual record](results/T15.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T15.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T15.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T15.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T15.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T15.json) |

### T16

**Exact prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet

**Qwen fidelity:** Full — Exactly two astronauts walking on gray rocky surface under pale celestial body.

**Preference:** Tie — All have two distinct suited astronauts, rocky lunar terrain and a pale celestial body.

Qwen original SHA256 `a608d87834c86d4e98115aaf9566ec42fad6fde24f1e1846323c059d73fc9c00` · core `48.446s` · subprocess wall `194.690s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T16](outputs/T16.png) | ![FLUX2 4B T16](../consolidated-six-model/flux2-klein-4b/outputs/T16.png) | ![FLUX2 9B T16](../consolidated-six-model/flux2-klein-9b/outputs/T16.png) | ![DreamLite Mobile T16](../consolidated-six-model/dreamlite-mobile/outputs/T16.png) | ![DreamLite Base T16](../consolidated-six-model/dreamlite-base/outputs/T16.png) | ![DWD T16](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T16.png) |
| [Qwen actual record](results/T16.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T16.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T16.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T16.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T16.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T16.json) |

### T17

**Exact prompt:** A white porcelain teapot and two cups on a blue linen cloth

**Qwen fidelity:** Full — White teapot and exactly two white cups on blue linen-like surface.

**Preference:** Tie — Qwen, 9B, Base and DWD show exactly two cups and white teapot on blue cloth; 4B shows one.

Qwen original SHA256 `a56670574eacc0ff6cf5491a05bc89fa32915603b7fa17e1636c1fcf15a92a85` · core `48.804s` · subprocess wall `191.612s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T17](outputs/T17.png) | ![FLUX2 4B T17](../consolidated-six-model/flux2-klein-4b/outputs/T17.png) | ![FLUX2 9B T17](../consolidated-six-model/flux2-klein-9b/outputs/T17.png) | ![DreamLite Mobile T17](../consolidated-six-model/dreamlite-mobile/outputs/T17.png) | ![DreamLite Base T17](../consolidated-six-model/dreamlite-base/outputs/T17.png) | ![DWD T17](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T17.png) |
| [Qwen actual record](results/T17.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T17.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T17.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T17.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T17.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T17.json) |

### T18

**Exact prompt:** A watercolor painting of a rainy old city alley with umbrellas

**Qwen fidelity:** Full — Watercolor rain-washed narrow historic alley, multiple umbrellas and wet reflective pavement.

**Preference:** Tie — All provide watercolor old alleys with wet pavement and recognizable umbrellas.

Qwen original SHA256 `b48287df7097e5ab3230b9a0712c6fc225254091e2a06ae2d85262cd1b523ebf` · core `48.672s` · subprocess wall `191.614s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T18](outputs/T18.png) | ![FLUX2 4B T18](../consolidated-six-model/flux2-klein-4b/outputs/T18.png) | ![FLUX2 9B T18](../consolidated-six-model/flux2-klein-9b/outputs/T18.png) | ![DreamLite Mobile T18](../consolidated-six-model/dreamlite-mobile/outputs/T18.png) | ![DreamLite Base T18](../consolidated-six-model/dreamlite-base/outputs/T18.png) | ![DWD T18](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T18.png) |
| [Qwen actual record](results/T18.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T18.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T18.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T18.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T18.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T18.json) |

### T19

**Exact prompt:** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"

**Qwen fidelity:** Partial — Subtitle OPEN SATURDAY and GARDEN clearly accurate. First title word NIGHT is heavily occluded by portrait (G not fully legible); strict exact fully legible title criterion not met.

**Preference:** FLUX2 9B — Clear correct NIGHT GARDEN and OPEN SATURDAY without title occlusion or extra gibberish; Qwen's NIGHT is partly covered by a portrait.

Qwen original SHA256 `54e6bc90076b632d418a4b2ff7757bc3cb46e8d63684183115f7a8d52bce86d4` · core `48.812s` · subprocess wall `191.633s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T19](outputs/T19.png) | ![FLUX2 4B T19](../consolidated-six-model/flux2-klein-4b/outputs/T19.png) | ![FLUX2 9B T19](../consolidated-six-model/flux2-klein-9b/outputs/T19.png) | ![DreamLite Mobile T19](../consolidated-six-model/dreamlite-mobile/outputs/T19.png) | ![DreamLite Base T19](../consolidated-six-model/dreamlite-base/outputs/T19.png) | ![DWD T19](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T19.png) |
| [Qwen actual record](results/T19.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T19.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T19.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T19.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T19.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T19.json) |

### T20

**Exact prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges

**Qwen fidelity:** Partial — Pineapples and baskets of oranges prominent, market-like display; the green/yellow round fruits do not clearly depict mangoes.

**Preference:** FLUX2 9B — Clearly distinct pineapples, recognizable red-green mangoes, full baskets of oranges and market scene; Qwen crops tightly and mangoes uncertain.

Qwen original SHA256 `dc1f4da8c09d189f5ca36b2add0770d889197f7bbb617ab02dd00e8c33b1cf73` · core `48.629s` · subprocess wall `191.622s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T20](outputs/T20.png) | ![FLUX2 4B T20](../consolidated-six-model/flux2-klein-4b/outputs/T20.png) | ![FLUX2 9B T20](../consolidated-six-model/flux2-klein-9b/outputs/T20.png) | ![DreamLite Mobile T20](../consolidated-six-model/dreamlite-mobile/outputs/T20.png) | ![DreamLite Base T20](../consolidated-six-model/dreamlite-base/outputs/T20.png) | ![DWD T20](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T20.png) |
| [Qwen actual record](results/T20.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T20.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T20.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T20.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T20.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T20.json) |

### T21

**Exact prompt:** A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage

**Qwen fidelity:** Full — Crisp blue/orange kingfisher on mossy horizontal branch, still water with reflection.

**Preference:** Tie — All six show blue/orange kingfishers on mossy branches over water; Qwen's reflection and 4B/9B feather detail are all strong.

Qwen original SHA256 `eb1ad23668fb7f101c3eb484c51ffe251bf736a196d29d8a99232c6223a3cc38` · core `48.338s` · subprocess wall `191.652s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T21](outputs/T21.png) | ![FLUX2 4B T21](../consolidated-six-model/flux2-klein-4b/outputs/T21.png) | ![FLUX2 9B T21](../consolidated-six-model/flux2-klein-9b/outputs/T21.png) | ![DreamLite Mobile T21](../consolidated-six-model/dreamlite-mobile/outputs/T21.png) | ![DreamLite Base T21](../consolidated-six-model/dreamlite-base/outputs/T21.png) | ![DWD T21](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T21.png) |
| [Qwen actual record](results/T21.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T21.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T21.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T21.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T21.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T21.json) |

### T22

**Exact prompt:** A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light

**Qwen fidelity:** Full — Fine wet-looking radial spiderweb stretched between lavender stems against softly lit blurred dawn-like background.

**Preference:** DWD — DWD shows clearly beaded dew on a prominent radial web between lavender with warm dawn backlight; Qwen's dew is less distinct.

Qwen original SHA256 `b955e26fef98f1a001f01075870828285e71a19085264b8f437120aa6e556817` · core `48.547s` · subprocess wall `191.624s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T22](outputs/T22.png) | ![FLUX2 4B T22](../consolidated-six-model/flux2-klein-4b/outputs/T22.png) | ![FLUX2 9B T22](../consolidated-six-model/flux2-klein-9b/outputs/T22.png) | ![DreamLite Mobile T22](../consolidated-six-model/dreamlite-mobile/outputs/T22.png) | ![DreamLite Base T22](../consolidated-six-model/dreamlite-base/outputs/T22.png) | ![DWD T22](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T22.png) |
| [Qwen actual record](results/T22.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T22.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T22.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T22.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T22.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T22.json) |

### T23

**Exact prompt:** A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible

**Qwen fidelity:** Full — Snow leopard in full-body side view climbing a snow-dusted rocky ridge, atmospheric light falling snow.

**Preference:** FLUX2 9B — Clearly visible full body, all four limbs and tail crossing a rocky ridge, snowy mountain background; Qwen is more obscured by foreground rock.

Qwen original SHA256 `71e5285dd0fe8b7b9577ca5688bcc0abe1fb5d8ee50cd857038e1e5bd9049977` · core `48.434s` · subprocess wall `191.626s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T23](outputs/T23.png) | ![FLUX2 4B T23](../consolidated-six-model/flux2-klein-4b/outputs/T23.png) | ![FLUX2 9B T23](../consolidated-six-model/flux2-klein-9b/outputs/T23.png) | ![DreamLite Mobile T23](../consolidated-six-model/dreamlite-mobile/outputs/T23.png) | ![DreamLite Base T23](../consolidated-six-model/dreamlite-base/outputs/T23.png) | ![DWD T23](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T23.png) |
| [Qwen actual record](results/T23.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T23.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T23.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T23.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T23.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T23.json) |

### T24

**Exact prompt:** Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks

**Qwen fidelity:** Partial — Exactly three yellow rubber ducks aligned with reflections, but dark green water does not show the requested clear pond transparency.

**Preference:** Tie — All show exactly three ducks; 4B, 9B and DWD clearly render a transparent visible pond floor, Qwen has dark water and stronger symmetric row.

Qwen original SHA256 `bf600f159a41987173b76021b01aa93e4e0987f0cfa4f4fc4524cd4029e61842` · core `48.515s` · subprocess wall `191.606s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T24](outputs/T24.png) | ![FLUX2 4B T24](../consolidated-six-model/flux2-klein-4b/outputs/T24.png) | ![FLUX2 9B T24](../consolidated-six-model/flux2-klein-9b/outputs/T24.png) | ![DreamLite Mobile T24](../consolidated-six-model/dreamlite-mobile/outputs/T24.png) | ![DreamLite Base T24](../consolidated-six-model/dreamlite-base/outputs/T24.png) | ![DWD T24](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T24.png) |
| [Qwen actual record](results/T24.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T24.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T24.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T24.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T24.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T24.json) |

### T25

**Exact prompt:** A red apple on the left of a green pear, both on a plain white table against a blue wall

**Qwen fidelity:** Full — Exactly red apple left of green pear, both white table and blue wall.

**Preference:** Tie — All six correctly place a red apple left of green pear on white table against blue wall; Qwen's clean two-object framing is strong.

Qwen original SHA256 `fca4980a965fd750822ecbcd6e23bb9302966cd8cf7a8f42a5545d9cc19c6ef0` · core `48.580s` · subprocess wall `191.602s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T25](outputs/T25.png) | ![FLUX2 4B T25](../consolidated-six-model/flux2-klein-4b/outputs/T25.png) | ![FLUX2 9B T25](../consolidated-six-model/flux2-klein-9b/outputs/T25.png) | ![DreamLite Mobile T25](../consolidated-six-model/dreamlite-mobile/outputs/T25.png) | ![DreamLite Base T25](../consolidated-six-model/dreamlite-base/outputs/T25.png) | ![DWD T25](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T25.png) |
| [Qwen actual record](results/T25.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T25.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T25.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T25.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T25.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T25.json) |

### T26

**Exact prompt:** Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange

**Qwen fidelity:** Full — Exactly five stacked blocks arranged red, blue, yellow, green, orange upward.

**Preference:** Qwen — Only Qwen shows exactly five separate blocks in correct bottom-to-top red, blue, yellow, green, orange order. Others mismatch order/count or color segmentation.

Qwen original SHA256 `a17c4127f3314672f02a88d78ad103ca1c9b8c8c67f45f26cd8fa24cc874cde4` · core `48.785s` · subprocess wall `191.624s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T26](outputs/T26.png) | ![FLUX2 4B T26](../consolidated-six-model/flux2-klein-4b/outputs/T26.png) | ![FLUX2 9B T26](../consolidated-six-model/flux2-klein-9b/outputs/T26.png) | ![DreamLite Mobile T26](../consolidated-six-model/dreamlite-mobile/outputs/T26.png) | ![DreamLite Base T26](../consolidated-six-model/dreamlite-base/outputs/T26.png) | ![DWD T26](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T26.png) |
| [Qwen actual record](results/T26.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T26.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T26.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T26.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T26.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T26.json) |

### T27

**Exact prompt:** A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars

**Qwen fidelity:** Full — Blue child-sized bicycle, yellow basket with flowers on handlebar in front of brick wall.

**Preference:** Tie — Qwen, Base and DWD have a blue child's bicycle and distinct yellow flower basket on handlebars against brick; 4B duplicates baskets and 9B uses brown.

Qwen original SHA256 `e4774bbcee5a4ac4430cb9ce238ab0316e7508d371dc4b6e49b828e609f98718` · core `48.623s` · subprocess wall `191.604s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T27](outputs/T27.png) | ![FLUX2 4B T27](../consolidated-six-model/flux2-klein-4b/outputs/T27.png) | ![FLUX2 9B T27](../consolidated-six-model/flux2-klein-9b/outputs/T27.png) | ![DreamLite Mobile T27](../consolidated-six-model/dreamlite-mobile/outputs/T27.png) | ![DreamLite Base T27](../consolidated-six-model/dreamlite-base/outputs/T27.png) | ![DWD T27](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T27.png) |
| [Qwen actual record](results/T27.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T27.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T27.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T27.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T27.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T27.json) |

### T28

**Exact prompt:** A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface

**Qwen fidelity:** Partial — Transparent glass and orange slice on dark slate, but water visibly filled closer to top than halfway.

**Preference:** FLUX2 9B — Waterline near halfway, transparent glass, orange slice, dark textured slate; Qwen is significantly overfilled. 4B/DWD also close.

Qwen original SHA256 `74b3a463add909da24350a656bb0bca597e0b16a3ed4d97c6cb31d99901919c8` · core `48.504s` · subprocess wall `197.695s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T28](outputs/T28.png) | ![FLUX2 4B T28](../consolidated-six-model/flux2-klein-4b/outputs/T28.png) | ![FLUX2 9B T28](../consolidated-six-model/flux2-klein-9b/outputs/T28.png) | ![DreamLite Mobile T28](../consolidated-six-model/dreamlite-mobile/outputs/T28.png) | ![DreamLite Base T28](../consolidated-six-model/dreamlite-base/outputs/T28.png) | ![DWD T28](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T28.png) |
| [Qwen actual record](results/T28.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T28.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T28.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T28.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T28.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T28.json) |

### T29

**Exact prompt:** A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin

**Qwen fidelity:** Full — Exactly loaf, ceramic strawberry bowl and neatly folded linen napkin in photographic still life.

**Preference:** Tie — Qwen, 9B, Base and DWD keep one bread loaf, one strawberry bowl and folded napkin; Qwen's composition is spare and exact.

Qwen original SHA256 `69ea633dad84c1b02d41a5360bf24e953670feb8e4f67007312ccc33bb93b71e` · core `48.515s` · subprocess wall `203.778s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T29](outputs/T29.png) | ![FLUX2 4B T29](../consolidated-six-model/flux2-klein-4b/outputs/T29.png) | ![FLUX2 9B T29](../consolidated-six-model/flux2-klein-9b/outputs/T29.png) | ![DreamLite Mobile T29](../consolidated-six-model/dreamlite-mobile/outputs/T29.png) | ![DreamLite Base T29](../consolidated-six-model/dreamlite-base/outputs/T29.png) | ![DWD T29](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T29.png) |
| [Qwen actual record](results/T29.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T29.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T29.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T29.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T29.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T29.json) |

### T30

**Exact prompt:** A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms

**Qwen fidelity:** Full — Watercolor composition clearly includes red bridge, visible koi pond and pink cherry blossoms.

**Preference:** Tie — Multiple attractive watercolor scenes with red bridge, visible koi and pink blossoms. Qwen's delicate airy vignette is fully competitive.

Qwen original SHA256 `829b6fa20ee72de135d551dd41ecafb185e37f9f61446b42de30a482baedc4c8` · core `48.589s` · subprocess wall `206.796s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T30](outputs/T30.png) | ![FLUX2 4B T30](../consolidated-six-model/flux2-klein-4b/outputs/T30.png) | ![FLUX2 9B T30](../consolidated-six-model/flux2-klein-9b/outputs/T30.png) | ![DreamLite Mobile T30](../consolidated-six-model/dreamlite-mobile/outputs/T30.png) | ![DreamLite Base T30](../consolidated-six-model/dreamlite-base/outputs/T30.png) | ![DWD T30](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T30.png) |
| [Qwen actual record](results/T30.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T30.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T30.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T30.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T30.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T30.json) |

### T31

**Exact prompt:** A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes

**Qwen fidelity:** Full — Wide architectural photograph of a low futuristic glass dome greenhouse visibly surrounded by desert dunes.

**Preference:** Qwen — The geodesic low dome is most distinctive futuristic architectural interpretation amid dunes; alternatives look more like conventional greenhouse forms.

Qwen original SHA256 `aa7acff15f6d6d9187d108f37353b928df4eccb2ec9903828da585a7e6bdf030` · core `48.430s` · subprocess wall `206.802s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T31](outputs/T31.png) | ![FLUX2 4B T31](../consolidated-six-model/flux2-klein-4b/outputs/T31.png) | ![FLUX2 9B T31](../consolidated-six-model/flux2-klein-9b/outputs/T31.png) | ![DreamLite Mobile T31](../consolidated-six-model/dreamlite-mobile/outputs/T31.png) | ![DreamLite Base T31](../consolidated-six-model/dreamlite-base/outputs/T31.png) | ![DWD T31](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T31.png) |
| [Qwen actual record](results/T31.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T31.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T31.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T31.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T31.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T31.json) |

### T32

**Exact prompt:** An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower

**Qwen fidelity:** Partial — Isometric miniature station with blue locomotive, benches and clock tower, but rendered like smooth miniature illustration rather than visibly pixelated art.

**Preference:** DreamLite Base — Actual blocky pixel-art is clearest, with blue train, benches and clock tower in isometric view. Qwen's otherwise complete miniature lacks pixel texture.

Qwen original SHA256 `44a8921fa0f0d4630ad323043eed1effee631259d4a9aff29fa7c64e0e333a67` · core `48.514s` · subprocess wall `209.849s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T32](outputs/T32.png) | ![FLUX2 4B T32](../consolidated-six-model/flux2-klein-4b/outputs/T32.png) | ![FLUX2 9B T32](../consolidated-six-model/flux2-klein-9b/outputs/T32.png) | ![DreamLite Mobile T32](../consolidated-six-model/dreamlite-mobile/outputs/T32.png) | ![DreamLite Base T32](../consolidated-six-model/dreamlite-base/outputs/T32.png) | ![DWD T32](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T32.png) |
| [Qwen actual record](results/T32.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T32.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T32.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T32.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T32.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T32.json) |

### T33

**Exact prompt:** A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves

**Qwen fidelity:** Full — Clay-like miniature kitchen, clearly steaming kettle, cups and shelving; coherent material style.

**Preference:** FLUX2 9B — More complete miniature clay kitchen interior with shelves, cups and unmistakably formed clay steam; Qwen's closer kettle still life is less obviously claymation.

Qwen original SHA256 `e6ab2523caedfc98446297de71d18dfc782d7d5f746a3cbd98bb2f81498441c2` · core `48.605s` · subprocess wall `206.806s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T33](outputs/T33.png) | ![FLUX2 4B T33](../consolidated-six-model/flux2-klein-4b/outputs/T33.png) | ![FLUX2 9B T33](../consolidated-six-model/flux2-klein-9b/outputs/T33.png) | ![DreamLite Mobile T33](../consolidated-six-model/dreamlite-mobile/outputs/T33.png) | ![DreamLite Base T33](../consolidated-six-model/dreamlite-base/outputs/T33.png) | ![DWD T33](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T33.png) |
| [Qwen actual record](results/T33.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T33.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T33.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T33.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T33.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T33.json) |

### T34

**Exact prompt:** A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench

**Qwen fidelity:** Full — Distinct Victorian streetlamp and adjacent park bench in monochrome pencil linework.

**Preference:** Tie — All six have monochrome pencil-style lamp/bench; Qwen's sparse drawing and DWD's close detailed sketch both fit.

Qwen original SHA256 `63233b3efb271e07e00a6242e82f0a9eb5c112826811533658e4e37e1ea0b315` · core `48.658s` · subprocess wall `206.799s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T34](outputs/T34.png) | ![FLUX2 4B T34](../consolidated-six-model/flux2-klein-4b/outputs/T34.png) | ![FLUX2 9B T34](../consolidated-six-model/flux2-klein-9b/outputs/T34.png) | ![DreamLite Mobile T34](../consolidated-six-model/dreamlite-mobile/outputs/T34.png) | ![DreamLite Base T34](../consolidated-six-model/dreamlite-base/outputs/T34.png) | ![DWD T34](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T34.png) |
| [Qwen actual record](results/T34.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T34.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T34.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T34.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T34.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T34.json) |

### T35

**Exact prompt:** An oil painting of a lighthouse during a turbulent ocean storm, waves breaking against rocks

**Qwen fidelity:** Full — Stormy oil-style seascape, prominent lighthouse, white waves striking coastal rocks.

**Preference:** Tie — All give dramatic storm lighthouse and waves crashing on rocks; Qwen has cinematic dark oil-lighting, Base stronger broad paint strokes.

Qwen original SHA256 `ba67321a6d46519adf9829123c864d5f7efb77c1a8d6237ee8d5f5392b2b81bc` · core `48.588s` · subprocess wall `206.808s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T35](outputs/T35.png) | ![FLUX2 4B T35](../consolidated-six-model/flux2-klein-4b/outputs/T35.png) | ![FLUX2 9B T35](../consolidated-six-model/flux2-klein-9b/outputs/T35.png) | ![DreamLite Mobile T35](../consolidated-six-model/dreamlite-mobile/outputs/T35.png) | ![DreamLite Base T35](../consolidated-six-model/dreamlite-base/outputs/T35.png) | ![DWD T35](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T35.png) |
| [Qwen actual record](results/T35.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T35.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T35.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T35.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T35.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T35.json) |

### T36

**Exact prompt:** A flat vector illustration of a friendly green robot holding a red balloon, plain cream background

**Qwen fidelity:** Full — Friendly green robot visibly grasps red balloon string against plain cream; flat vector-like graphic.

**Preference:** Tie — Qwen, 9B, Mobile, Base and DWD clearly hold a red balloon string, friendly green robot on cream; 4B attaches balloon to head instead.

Qwen original SHA256 `ed2ac684f40cb6f804428cdd2945eaabfd3fb432859c54bc9ad6e4a1cd3d51fb` · core `48.613s` · subprocess wall `206.806s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T36](outputs/T36.png) | ![FLUX2 4B T36](../consolidated-six-model/flux2-klein-4b/outputs/T36.png) | ![FLUX2 9B T36](../consolidated-six-model/flux2-klein-9b/outputs/T36.png) | ![DreamLite Mobile T36](../consolidated-six-model/dreamlite-mobile/outputs/T36.png) | ![DreamLite Base T36](../consolidated-six-model/dreamlite-base/outputs/T36.png) | ![DWD T36](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T36.png) |
| [Qwen actual record](results/T36.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T36.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T36.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T36.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T36.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T36.json) |

### T37

**Exact prompt:** A close-up product photograph of a mechanical wristwatch on dark leather, readable simple clock face

**Qwen fidelity:** Full — Sharp closeup watch, clear hands and tick marks in a simple face on dark leather; tiny brand-style lettering is not required.

**Preference:** Qwen — Clean near-frontal high-contrast dial with distinctly readable hands/tick marks, mechanical crown and dark leather. 9B close; several others have more tilted or malformed numerals.

Qwen original SHA256 `7f93fb1665d10aa067372e88673b8e846b759d2b1a9c1f7ef7b36f7aa4d7c5ec` · core `48.193s` · subprocess wall `206.808s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T37](outputs/T37.png) | ![FLUX2 4B T37](../consolidated-six-model/flux2-klein-4b/outputs/T37.png) | ![FLUX2 9B T37](../consolidated-six-model/flux2-klein-9b/outputs/T37.png) | ![DreamLite Mobile T37](../consolidated-six-model/dreamlite-mobile/outputs/T37.png) | ![DreamLite Base T37](../consolidated-six-model/dreamlite-base/outputs/T37.png) | ![DWD T37](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T37.png) |
| [Qwen actual record](results/T37.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T37.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T37.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T37.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T37.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T37.json) |

### T38

**Exact prompt:** A stylish sneaker in navy blue and white on a neutral gray studio backdrop

**Qwen fidelity:** Full — One navy-and-white sneaker on neutral gray studio backdrop, with convincing product silhouette.

**Preference:** Tie — Qwen, 9B, Mobile, Base and DWD render a single stylish navy-and-white sneaker against neutral gray; 4B depicts two.

Qwen original SHA256 `fd777b5f04e4e57c487c57a5f861cc6b5d9842f5fcbbdb1a186a3b9282b723e1` · core `48.392s` · subprocess wall `209.860s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T38](outputs/T38.png) | ![FLUX2 4B T38](../consolidated-six-model/flux2-klein-4b/outputs/T38.png) | ![FLUX2 9B T38](../consolidated-six-model/flux2-klein-9b/outputs/T38.png) | ![DreamLite Mobile T38](../consolidated-six-model/dreamlite-mobile/outputs/T38.png) | ![DreamLite Base T38](../consolidated-six-model/dreamlite-base/outputs/T38.png) | ![DWD T38](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T38.png) |
| [Qwen actual record](results/T38.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T38.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T38.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T38.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T38.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T38.json) |

### T39

**Exact prompt:** A professional food photograph of a steaming bowl of vegetable ramen with chopsticks and an egg

**Qwen fidelity:** Full — Professional bowl photo with noodles, greens, egg, chopsticks and subtle visible steam.

**Preference:** DWD — Most obvious rising steam, green vegetables, chopsticks and cut egg in bowl; Qwen satisfying but smoke subtler.

Qwen original SHA256 `386ac148e025fb6650728e96131380e36b10fe560ba95228652945cfc6e21b22` · core `48.411s` · subprocess wall `206.818s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T39](outputs/T39.png) | ![FLUX2 4B T39](../consolidated-six-model/flux2-klein-4b/outputs/T39.png) | ![FLUX2 9B T39](../consolidated-six-model/flux2-klein-9b/outputs/T39.png) | ![DreamLite Mobile T39](../consolidated-six-model/dreamlite-mobile/outputs/T39.png) | ![DreamLite Base T39](../consolidated-six-model/dreamlite-base/outputs/T39.png) | ![DWD T39](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T39.png) |
| [Qwen actual record](results/T39.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T39.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T39.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T39.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T39.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T39.json) |

### T40

**Exact prompt:** A cozy reading nook with a red armchair, a floor lamp and three stacked books under rainy window light

**Qwen fidelity:** Full — Red armchair, standing floor lamp, precisely three visible stacked books and rainy window light.

**Preference:** Tie — Qwen clearly shows three books and all requested furnishings; 9B has cozy rainy window and similarly restrained stack. Mobile overcounts books.

Qwen original SHA256 `93c05240764ef5c0128ad9e95c23f54c39abb2e32f418fe9f5909bf4347cbcae` · core `48.199s` · subprocess wall `206.837s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T40](outputs/T40.png) | ![FLUX2 4B T40](../consolidated-six-model/flux2-klein-4b/outputs/T40.png) | ![FLUX2 9B T40](../consolidated-six-model/flux2-klein-9b/outputs/T40.png) | ![DreamLite Mobile T40](../consolidated-six-model/dreamlite-mobile/outputs/T40.png) | ![DreamLite Base T40](../consolidated-six-model/dreamlite-base/outputs/T40.png) | ![DWD T40](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T40.png) |
| [Qwen actual record](results/T40.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T40.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T40.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T40.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T40.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T40.json) |

### T41

**Exact prompt:** A cinematic desert scene of a camel caravan silhouetted under a sunset, distant dunes

**Qwen fidelity:** Partial — Multiple clear camel silhouettes against sunset gradient, but distant dune contours are not distinctly rendered.

**Preference:** DWD — Clear camel caravan silhouette, dramatic sunset disk and long shadows across layered dunes; Qwen silhouettes strong but distant dunes indistinct.

Qwen original SHA256 `e78fec1573fae87332019440cc81b93e414e22b8a70da05fbf3415a2e73ef6f2` · core `48.196s` · subprocess wall `206.794s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T41](outputs/T41.png) | ![FLUX2 4B T41](../consolidated-six-model/flux2-klein-4b/outputs/T41.png) | ![FLUX2 9B T41](../consolidated-six-model/flux2-klein-9b/outputs/T41.png) | ![DreamLite Mobile T41](../consolidated-six-model/dreamlite-mobile/outputs/T41.png) | ![DreamLite Base T41](../consolidated-six-model/dreamlite-base/outputs/T41.png) | ![DWD T41](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T41.png) |
| [Qwen actual record](results/T41.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T41.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T41.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T41.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T41.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T41.json) |

### T42

**Exact prompt:** An underwater coral reef with a sea turtle, colorful fish and shafts of sunlight

**Qwen fidelity:** Full — Sea turtle, coral reef, small colorful fish and sunlight rays all visibly present; muted compared with several alternatives.

**Preference:** FLUX2 9B — Detailed sea turtle and colorful fish, vivid coral structures plus strong sunlight shafts, Qwen has darker reef and less distinct fish.

Qwen original SHA256 `869481c2bca2542b6e4ee3b59373f2a58bbb5fedae34b24a56876737ef1d7457` · core `48.408s` · subprocess wall `206.803s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T42](outputs/T42.png) | ![FLUX2 4B T42](../consolidated-six-model/flux2-klein-4b/outputs/T42.png) | ![FLUX2 9B T42](../consolidated-six-model/flux2-klein-9b/outputs/T42.png) | ![DreamLite Mobile T42](../consolidated-six-model/dreamlite-mobile/outputs/T42.png) | ![DreamLite Base T42](../consolidated-six-model/dreamlite-base/outputs/T42.png) | ![DWD T42](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T42.png) |
| [Qwen actual record](results/T42.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T42.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T42.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T42.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T42.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T42.json) |

### T43

**Exact prompt:** A night photograph of a busy city crossing with wet pavement and neon reflections

**Qwen fidelity:** Partial — Wet dark night street and colored reflections, but sparse traffic and no clear busy crossing.

**Preference:** FLUX2 4B — Clear crowded crosswalk with pedestrians and cars, bright neon reflecting on wet pavement; Qwen is an almost empty dark road.

Qwen original SHA256 `1c6ae60d6a22698772a94d7da2cc1f71573f781eefd1d2e8caa61acb3855aacd` · core `47.919s` · subprocess wall `206.804s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T43](outputs/T43.png) | ![FLUX2 4B T43](../consolidated-six-model/flux2-klein-4b/outputs/T43.png) | ![FLUX2 9B T43](../consolidated-six-model/flux2-klein-9b/outputs/T43.png) | ![DreamLite Mobile T43](../consolidated-six-model/dreamlite-mobile/outputs/T43.png) | ![DreamLite Base T43](../consolidated-six-model/dreamlite-base/outputs/T43.png) | ![DWD T43](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T43.png) |
| [Qwen actual record](results/T43.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T43.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T43.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T43.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T43.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T43.json) |

### T44

**Exact prompt:** A vibrant comic-book illustration of two friendly robots playing chess on a wooden table

**Qwen fidelity:** Partial — Exactly two friendly robots play chess on wooden table, but softly shaded illustration reads more as 3D cartoon than distinctly comic-book art.

**Preference:** DreamLite Base — Bold flat colors and crisp comic-style outlines, two friendly robots engaged with chess on a wood table; no large intrusive invented headline. Qwen has strong subject but weaker comic style.

Qwen original SHA256 `666562aae7beeb6116ef7561c8960c7355d3f25902f2e0c16caed2fb6ea83051` · core `48.501s` · subprocess wall `206.829s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T44](outputs/T44.png) | ![FLUX2 4B T44](../consolidated-six-model/flux2-klein-4b/outputs/T44.png) | ![FLUX2 9B T44](../consolidated-six-model/flux2-klein-9b/outputs/T44.png) | ![DreamLite Mobile T44](../consolidated-six-model/dreamlite-mobile/outputs/T44.png) | ![DreamLite Base T44](../consolidated-six-model/dreamlite-base/outputs/T44.png) | ![DWD T44](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T44.png) |
| [Qwen actual record](results/T44.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T44.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T44.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T44.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T44.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T44.json) |

### T45

**Exact prompt:** An editorial poster with the exact large title "SUMMER STUDIO" and smaller line "DRAW EVERY DAY"

**Qwen fidelity:** Full — Exact visible SUMMER STUDIO and smaller DRAW EVERY DAY; editorial portrait layout, but unsolicited tiny side/body filler text contains pseudo-words.

**Preference:** Tie — 9B and DWD have clean exact title/subtitle without duplicates or filler; Qwen spells both but adds unnecessary tiny pseudo-copy, 4B repeats subtitle.

Qwen original SHA256 `c7fda99de7f77940ae4aa19152cb7928e396ebb86817109c4689b4f391459ac8` · core `48.137s` · subprocess wall `206.829s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T45](outputs/T45.png) | ![FLUX2 4B T45](../consolidated-six-model/flux2-klein-4b/outputs/T45.png) | ![FLUX2 9B T45](../consolidated-six-model/flux2-klein-9b/outputs/T45.png) | ![DreamLite Mobile T45](../consolidated-six-model/dreamlite-mobile/outputs/T45.png) | ![DreamLite Base T45](../consolidated-six-model/dreamlite-base/outputs/T45.png) | ![DWD T45](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T45.png) |
| [Qwen actual record](results/T45.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T45.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T45.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T45.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T45.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T45.json) |

### T46

**Exact prompt:** A simple coffee shop window sign reading exactly "OPEN TODAY", black letters on a white sign

**Qwen fidelity:** Full — Exact OPEN TODAY in black letters on white hanging coffee-shop window sign, with no repeated target or misspelling.

**Preference:** Tie — Qwen, 4B, 9B and DWD render exact OPEN TODAY with black letters on white sign. Mobile misspells and Base repeats TODAY.

Qwen original SHA256 `1b01af0308c95a74add40d298befb020aa74178d6e95fd1e69119a53f58e5599` · core `48.211s` · subprocess wall `206.818s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T46](outputs/T46.png) | ![FLUX2 4B T46](../consolidated-six-model/flux2-klein-4b/outputs/T46.png) | ![FLUX2 9B T46](../consolidated-six-model/flux2-klein-9b/outputs/T46.png) | ![DreamLite Mobile T46](../consolidated-six-model/dreamlite-mobile/outputs/T46.png) | ![DreamLite Base T46](../consolidated-six-model/dreamlite-base/outputs/T46.png) | ![DWD T46](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T46.png) |
| [Qwen actual record](results/T46.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T46.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T46.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T46.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T46.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T46.json) |

### T47

**Exact prompt:** A chalkboard menu with the exact three words "TEA", "COFFEE", and "JUICE", neatly arranged in one column

**Qwen fidelity:** Full — Exactly TEA, COFFEE, JUICE in a single centered column with clear chalk lettering, no extra words.

**Preference:** Tie — Qwen, 4B, 9B and DWD correctly render only TEA, COFFEE, JUICE in one column; both DreamLites introduce errors and extra words.

Qwen original SHA256 `d046ebb2100561ec108f98f21ca22bb76e1d0386d80112b3d86bcad1dcf417f0` · core `48.368s` · subprocess wall `206.815s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T47](outputs/T47.png) | ![FLUX2 4B T47](../consolidated-six-model/flux2-klein-4b/outputs/T47.png) | ![FLUX2 9B T47](../consolidated-six-model/flux2-klein-9b/outputs/T47.png) | ![DreamLite Mobile T47](../consolidated-six-model/dreamlite-mobile/outputs/T47.png) | ![DreamLite Base T47](../consolidated-six-model/dreamlite-base/outputs/T47.png) | ![DWD T47](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T47.png) |
| [Qwen actual record](results/T47.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T47.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T47.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T47.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T47.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T47.json) |

### T48

**Exact prompt:** A minimal botanical poster with the exact title "GREEN HOUSE" above a single illustrated fern

**Qwen fidelity:** Full — Exactly GREEN HOUSE above one detailed botanical fern illustration on minimal warm off-white background.

**Preference:** Tie — Qwen, 4B, 9B and DWD all render exact GREEN HOUSE over one illustrated fern. Qwen's fine fern and restrained palette are highly competitive.

Qwen original SHA256 `f6da4c5f975b5778eef9043315ed3eaf2a99c4852eb994eb1558f734712a4096` · core `48.481s` · subprocess wall `206.823s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T48](outputs/T48.png) | ![FLUX2 4B T48](../consolidated-six-model/flux2-klein-4b/outputs/T48.png) | ![FLUX2 9B T48](../consolidated-six-model/flux2-klein-9b/outputs/T48.png) | ![DreamLite Mobile T48](../consolidated-six-model/dreamlite-mobile/outputs/T48.png) | ![DreamLite Base T48](../consolidated-six-model/dreamlite-base/outputs/T48.png) | ![DWD T48](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T48.png) |
| [Qwen actual record](results/T48.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T48.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T48.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T48.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T48.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T48.json) |

### T49

**Exact prompt:** A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE"

**Qwen fidelity:** Full — Exactly three horizontal colored bars with clearly readable ONE, TWO and THREE, no misspelling or extra bars.

**Preference:** Tie — Only Qwen and FLUX2 9B have exactly three horizontal colored bars and exact ONE, TWO, THREE; 4B/DWD misspell THREE, both DreamLites add malformed bars/labels.

Qwen original SHA256 `3cca2cfb90a50335d0e1c087ff515749d68b7e8fdeab0d453c7a8888840e7fc4` · core `48.307s` · subprocess wall `206.842s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T49](outputs/T49.png) | ![FLUX2 4B T49](../consolidated-six-model/flux2-klein-4b/outputs/T49.png) | ![FLUX2 9B T49](../consolidated-six-model/flux2-klein-9b/outputs/T49.png) | ![DreamLite Mobile T49](../consolidated-six-model/dreamlite-mobile/outputs/T49.png) | ![DreamLite Base T49](../consolidated-six-model/dreamlite-base/outputs/T49.png) | ![DWD T49](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T49.png) |
| [Qwen actual record](results/T49.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T49.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T49.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T49.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T49.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T49.json) |

### T50

**Exact prompt:** A photorealistic pair of hands arranging colorful origami paper cranes on a wooden craft table

**Qwen fidelity:** Full — Photorealistic two hands arranging vivid folded origami cranes on a wooden craft table; coherent hands and paper shapes.

**Preference:** Tie — Qwen, 4B and 9B show plausible two hands handling colorful paper cranes on a wooden craft table. Qwen's close composition is clean and anatomically credible.

Qwen original SHA256 `05311f00d4e46e8abd67e3f45be428891e50ac09bab7a09756bde5e476951be1` · core `48.352s` · subprocess wall `206.826s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T50](outputs/T50.png) | ![FLUX2 4B T50](../consolidated-six-model/flux2-klein-4b/outputs/T50.png) | ![FLUX2 9B T50](../consolidated-six-model/flux2-klein-9b/outputs/T50.png) | ![DreamLite Mobile T50](../consolidated-six-model/dreamlite-mobile/outputs/T50.png) | ![DreamLite Base T50](../consolidated-six-model/dreamlite-base/outputs/T50.png) | ![DWD T50](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T50.png) |
| [Qwen actual record](results/T50.json) | [actual record](../consolidated-six-model/flux2-klein-4b/results/T50.json) | [actual record](../consolidated-six-model/flux2-klein-9b/results/T50.json) | [actual record](../consolidated-six-model/dreamlite-mobile/results/T50.json) | [actual record](../consolidated-six-model/dreamlite-base/results/T50.json) | [actual record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T50.json) |

## Reproduction

[Exact guarded source notebook](source/Qwen21_Turbo_DualT4_T13_T50_Authorized_195min.ipynb). Earlier executed source and the guarded future-only plan are preserved in their separate prior folders. Do not rerun any verified case. Exact original image and per-stage forensic data are in each result record. Full raw embeddings, latents, process traces and original archive retained separately for authorized owner recovery.
