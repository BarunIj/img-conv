# Complete benchmark status — 31 December 2026, 19:47 IST

> **Historical snapshot, not current status.** See the [live strict matched benchmark](STRICT_MATCHED_40_CASE_BENCHMARK.md) and [live SeFi 5B report](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md) for current verified results. The earlier 236/114 counts and zero-quota observation below are historical only.

**Strict same-input 40-case benchmark (1 January):** [Four tasks × 10 distinct prompts](STRICT_MATCHED_40_CASE_BENCHMARK.md) · [Machine-readable ledger](strict-matched-40-cases.json). 236 exact archived outputs; 114 known-compatible cells pending, including the separate manual/optional/gated generation entries; 90 additional capability-validation cells and 240 N/A. No new inference. Latest Kaggle dialog showed 0 hours remaining, session left off.

**Complete single-file visual galleries (published 1 January 2027):** [All image generation — 431 actual outputs](ALL_IMAGE_GENERATION_COMPARISON.md) · [All image editing — 130 cases, 380 actual outputs](ALL_IMAGE_EDITING_COMPARISON.md). Exact prompts, inputs and outputs inline. Controlled-generation appendix in editing repeats the 20 MOSS control outputs for context, not included in editing count. No new model tests were run.

**Current evidence checkpoint.** This is the consolidated handoff for the entire image, editing, texture, and world-model campaign. It reconciles the chronological [master report](MASTER_BENCHMARK_REPORT.md), [historical status/evidence ledger](BENCHMARK_STATUS.md), and the newest geometry handoff. All numbers below represent verified actual outputs unless explicitly marked **reported by user**, **prepared only**, or **optional**. GitHub main was checked through commit `1afda7bce40f18274ea3449d3adecb0b3deaeff0`; no newer results were published before this snapshot. This is not a fresh GPU-runtime or quota check.

## 1. Done — verified execution coverage

The linked galleries contain the exact prompts, same input images/masks where applicable, original outputs displayed inline, per-case comparisons or measurements, model settings, and hashes. No invented results; image generation success does not mean all instructions were satisfied. Different precision, resolution, timing and scenario cohorts remain separate.

### Image generation and editing

| Model / exact variant | Verified outputs | Completed task coverage | Key result / evidence | Remaining in that cohort |
|---|---:|---|---|---|
| GenFirst Variant A | 24 | 12 CPU + 12 GPU, exact 384² generation cases | [Originals and settings](historical-models/README.md) | 0 in these panels; older transcript-only outputs not counted |
| MOSS Image SFT | 50/50 + 20/20 separate tiny edits | 20 T2I, 15 image-to-image, 15 HQ text edits; separate 20 tiny-text edits | [SFT originals](moss-image/MOSS_BENCHMARK_REPORT.md), [matched 50](MODEL_COMPARISON.md), [tiny text](consolidated-six-model/TINY_TEXT_COMPARISON.md) | 0 |
| FLUX.3 Image Klein | 50/50 original mixed-mode; corrected 38 new outputs; 20/20 tiny edits | 50 exact pairs against MOSS (first 12 reused, 38 corrected); separate tiny panel | [Original FLUX](flux3-image-klein/README.md), [50 pairs](MODEL_COMPARISON.md), [tiny text](consolidated-six-model/TINY_TEXT_COMPARISON.md) | 0; do not double-count reused first 12 |
| FLUX.2 Klein 4B | 80/80 | 50 T2I 1024²; 5 image edits, 5 large text edits, 20 tiny edits 512² | [All 80 originals](consolidated-six-model/flux2-klein-4b/README.md) | 0 |
| FLUX.2 Klein 9B | 80/80 | Same exact 50+10+20 cases | [All 80 originals](consolidated-six-model/flux2-klein-9b/README.md) | 0 |
| DreamLite Mobile | 60/60 GPU + 20/20 historical CPU tiny edits | 50 T2I + 10 general edits; separate CPU tiny panel | [GPU originals](consolidated-six-model/dreamlite-mobile/README.md), [tiny historical](consolidated-six-model/TINY_TEXT_COMPARISON.md) | 0 requested; historical tiny cohort excluded from main recommendation |
| DreamLite Base | 60/60 GPU + 20/20 historical CPU tiny edits | Same matched suite | [GPU originals](consolidated-six-model/dreamlite-base/README.md), [tiny historical](consolidated-six-model/TINY_TEXT_COMPARISON.md) | 0 requested |
| Pruna DWD FLUX.2 Klein 4B | 50/50 | Common 1024² generation only; reference editing not supported by tested workflow | [Exact 50 cases](consolidated-six-model/GENERATION_COMPARISON.md), [six-way](qwen21-turbo-dual-t4-actual-t13-t50/README.md) | 0 |
| Qwen Image 2.1 Turbo | 50/50 | Common generation panel, experimental T4 FP16 encoder/DiT + native FP32 VAE | [300-inline-original six-way comparison](qwen21-turbo-dual-t4-actual-t13-t50/README.md) | 0 for Turbo; Base separate optional |
| MOSS Color LoRA | 10/10 | Same synthetic control maps; native FP32/INT8 encoder route | [All inputs and results](moss-image/kaggle-actual-control20/README.md) | 0 |
| MOSS Depth LoRA | 10/10 | Ten synthetic depth-map cases | [All inputs and results](moss-image/kaggle-actual-control20/README.md) | 0 |

### Specialist tasks

| Model | Verified outputs | Task | Finding | Original report |
|---|---:|---|---|---|
| ColorMF Tiny | 20/20 | Grayscale colorization | Mean 0.771s CPU | [All 80 matched originals](colormf-20-matched/README.md) |
| ColorMF S | 20/20 | Same 20 inputs | Mean 1.795s CPU | [Report](colormf-20-matched/README.md) |
| ColorMF B | 20/20 | Same 20 inputs | Mean 2.149s CPU | [Report](colormf-20-matched/README.md) |
| ColorMF L | 20/20 | Same 20 inputs | Lowest mean ΔE00 12.608, 10 visual wins; mean 2.921s CPU | [Report](colormf-20-matched/README.md) |
| Moebius | 20/20 | Mask-based removal/inpainting | All 20 improved masked error; blended exterior preserved | [Masks, raw and blended outputs](moebius-20/MOEBIUS_BENCHMARK_REPORT.md) |
| PixText MeanFlow | 20/20 | Bounded text replacement/repair | Strict ROI OCR exact 8/20, matched T4 mean 3.316s | [All 40 paired originals](pixtext-20-matched/README.md) |
| PixText Teacher | 20/20 | Same exact source, region, target | Strict ROI OCR exact 5/20, slower than MeanFlow | [All 40 paired originals](pixtext-20-matched/README.md) |
| FASHN VTON 1.5 | 20/20 | Garment try-on | 7 CPU + 13 T4; no strict combined garment/identity preservation success (0/20); tops more promising | [All person/garment inputs and outputs](fashn-vton-20/README.md) |

### Video, world and 3D

| Model | Verified scenarios | What was actually measured | Original report | Pending in that panel |
|---|---:|---|---|---|
| LingBot-World-V2 1.3B Causal-Fast | 10/10 | 21-frame native short clips; 832×464, 0.258 generated FPS, not a real-time test | [10 original videos and controls](lingbot-world-v2-1.3b/README.md) | 0 |
| WorldCam 1.3B | 10/10 | Four newly generated tail frames per short case, aligned guide separately identified; not full long-horizon rollout | [10 original short scenarios](world-models-preflight/worldcam/T4_SHORT10_SCENE_CONTROL_COMPARISON.md) | 0 |
| GE-Sim 2.0 G01 | 3/3 available | 225 actual frames across 3-view bounded first-25-action previews | [G01 originals](ge-sim-v2/G01_All_Three_Actual_Distinct_Replays.md) | 0 available bounded cases |
| GE-Sim 2.0 G02 | 10/10 | 750 genuine native camera frames, ten 25-frame clips, FP32 dual T4; no complete robotic task claim | [Final G02 report](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md) | 0 |
| Direct3D-V3 1.1 albedo | 10/10 | Native 2048² textures and GLBs, exact supplied geometry preserved; A07 recovered | [Final 10/10](direct3d-v3-1.1-albedo/A07_Fresh_Expandable_Exact_Actual_Recovery_FINAL_10of10.md), [all original inputs/outputs](direct3d-v3-1.1-albedo/README.md) | 0 for albedo; separate geometry below |

## 2. Partially complete — next assistant-managed generation batch

| Model | Verified | Still needed | State / next action |
|---|---:|---:|---|
| SeFi Image 5B RL | **16/50** | **34** | T17–T50 only. Original T01–T16 stored, 15 full prompt matches and 1 partial. [112 inline originals and comparisons](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md), [exact remaining prompts](qwen21-turbo-dual-t4-actual-t13-t50/README.md#t17). |

- All 50 are generation, not editing. Original 1024², seed42, 50 steps, CFG4. T17–T23 still life/artwork/wildlife, T24–T29 compositional counts/colors/order, T30–T36 landscapes/architecture/styles, T37–T44 products/food/interiors/complex scenes, T45–T49 exact typography, T50 hands/origami.
- Option 2 FP16 failed in actual block-5 functional gate multiplication (nonfinite), and no safe mixed-precision output was verified. [Diagnostic](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/OPTION2_ACTUAL_FP16_DIAGNOSTIC.md).
- Option 3 FP32 cooperative stages succeeded; four new cases T13–T16, 50 steps each, first/final branch tensors exact relative to original sequential route. T15/T16 measured 18m20s net per image (excludes extra parity calls); compared with different-prompt T02 baseline 25m36s, not controlled same-prompt speed. Both measured two-lane groups imply ~11h41m for 34 remaining including sampled parity calls, before separate setup/export, not a guarantee. [Actual pipeline proof](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/OPTION3_ACTUAL_FP32_PIPELINE.md).
- Last live Kaggle check: 44:13/45h used (~47m remaining), zero active GPU events; T17 preflight stopped before model load because its configured minimum 72 minutes could not fit. **No new T17 image**. No claim the quota is still the same. A corrected default-off next-pair template is privately retained and validated CPU-only: use fresh quota minus safety margin, minimum 90 usable minutes for T17/T18, 72 for T17 single, verified zero other events. Fresh native A100 BF16 is a possible separately labeled cohort, not proven; the [older A100 T02–T50 notebook](colab-ready/sefi-5b-rl-native-bf16-continuation/README.md) needs an appropriate T17-only-start continuation before use. Never rerun completed prompts just to change hardware.

## 3. User-managed/manual tests — awaiting actual original output archives

The user reserved these six model runs on December 29 and subsequently requested the geometry notebook to test manually on December 31. No new original output ZIPs for these runs were published in GitHub by this checkpoint. Do not duplicate jobs already started by the user. Counts in the "reported" column reflect the last user-provided status, not independent verification.

| Model | Verified overall panel | Cases still needing independently verified outputs | Last user-reported manual progress | Task | Hardware / notebook |
|---|---:|---:|---|---|---|
| MOSS Base UD-Q4_K_XL | 12/35 | 23 | 1/23 reported completed | Remaining 8 T2I + 15 I2I | [Manual Colab](moss-image/colab/) |
| MOSS community merged 4-step Q4_0 | 0/35 freshly verified | 35 | 35/35 reported completed, await ZIP | 20 T2I + 15 I2I | [Manual Colab](moss-image/colab/) |
| SeFi 1B Base | 0/12 | 12 | 0/12 at last report | 1024² native BF16 generation | [Manual notebook](colab-ready/sefi-1b/), L4/A100/H100 guard |
| SeFi 1B Turbo | 1/12 historical CPU | 11 | 0/11 at last report | 1024² native BF16 4-step generation | [Manual notebook](colab-ready/sefi-1b/), L4/A100/H100 guard |
| FlashWorld (~5B backbone) | 0/10 | 10 | 0/10 at last report | Five text + five image 3DGS world scenes | [Preflight](flashworld/README.md), native BF16 ≥24GB GPU, ≥75GiB free RAM and ≥85GiB disk; two hosted FP8 attempts failed |
| Seoul World Model v1 | 0/10 | 10 | 0/10 at last report | Ten official sample trajectories | [Preflight](world-models-preflight/README.md), H100 80GB + authorized gated Cosmos Guardrail1 |
| Direct3D-V3 1.1 geometry | 0/10 | 10 | Notebook delivered; no actual result reported | Standalone 512³ geometry refinement from image + deliberately coarse mesh; not texture or full cascade | [Experimental Kaggle dual T4 V2 notebook](direct3d-v3-1.1-geometry/Direct3D_V3_1_1_Geometry_Kaggle_Dual_T4_10_Cases_V2_Storage_Resume.ipynb), [native Colab alternative](direct3d-v3-1.1-geometry/Direct3D_V3_1_1_Geometry_Colab_10_Cases.ipynb) |

**111 manual cases await verification in total**, of which 36 were previously reported completed by the user but not yet evidenced by original ZIPs (MOSS 35 + Base 1). Hence 75 lack a reported completed result at this checkpoint; these are heterogeneous case counts, not a pooled quality score. The geometry notebook was offline verified (exact fixtures, pinned source, AST, mock split and dry run), real outputs 0/10. V2 corrects scratch to /tmp and strengthens resume checks; no inference rerun. Default G03 chair smoke, then remaining nine only after verifying smoke; user runs it, not assistant. [Geometry instructions and caveats](direct3d-v3-1.1-geometry/README.md).

## 4. Optional or blocked — not part of active no-repeat queue

| Model / task | Current output count | If resumed / reason |
|---|---:|---|
| Qwen Image 2.1 Base | 0/50 proposed | Separate from completed Turbo; staged preflight prepared, no GPU. Optional 50 matched prompts if user renews request. [Preflight](additional-models-preflight/README.md) |
| Krea 2 Turbo / Raw | 0 | Official access/Community License/AUP and first actual smoke required before any 50-case panel. [Krea INT8 T4 preflight](additional-models-preflight/Krea2_Turbo_Comfy_INT8_T4_PREFLIGHT.md) |
| SeFi 1B RL | no verified release | No verified runnable official 1B RL checkpoint; do not silently substitute 5B RL. |
| Ming-Image 0.2 Design / Design-Layer | 0 | Removed from user-approved queue. Previously hardware-blocked; no new tests without re-authorization. [Preflight](additional-models-preflight/README.md) |
| Microsoft Mage / Mage-Flow | 0 | Removed from queue; gated/unverified checkpoint access. No new tests without re-authorization. [Preflight](additional-models-preflight/README.md) |
| World Labs Marble / Atlas | not tested | External comparison reference, not an open-weight benchmark result. |
| Extended LingBot/WorldCam/GE-Sim | optional | Longer-horizon/full task success/interactive FPS not tested in completed bounded suites. Do not count as promised pending cases unless a separate expanded benchmark is requested. |

## 5. Best measured so far — quality and speed are task-specific

| Task | Leading tested option | Evidence / caveat |
|---|---|---|
| Matched 50 generation prompts | FLUX.2 Klein 9B quality; DreamLite Mobile fastest recorded comparable-family inference timer | 9B 10 sole preferences in six-way panel, strict typography 6/6; Mobile 13.241s historical generation mean, 9B 21.456s; different precision/offload. [Six-way results](qwen21-turbo-dual-t4-actual-t13-t50/README.md). SeFi 5B remains incomplete; do not claim final seven-way ranking. |
| MOSS vs FLUX.3 strict matched 50 mixed tasks | FLUX.3 | 36 sole preferences vs MOSS 3; 9 ties; 2 no exact winner. [All pairs](MODEL_COMPARISON.md) |
| General 10 editing tasks | FLUX.2 Klein 9B/4B | 9B 2 sole, 4B 1, both tie 7; both 5/5 large-text targets/control preservation. [Identical inputs, all four outputs](consolidated-six-model/GENERAL_EDIT_COMPARISON.md) |
| Tiny text replacement/removal (20 fictional demo cases) | FLUX.3 for balanced edits; 9B for replacements | Standardized mixed score: FLUX.3 85.5/100; FLUX.2 9B 77.5; 4B 56; MOSS 18. DreamLite historical CPU 0, not main recommendation. 9B visually exact replacements 14/16 vs FLUX.3 12/16; FLUX.3 selective removal 4/4 vs 9B 0/4. [All 120 inline originals, scores and rubric](consolidated-six-model/TINY_TEXT_COMPARISON.md) |
| Local known-box text repair | PixText MeanFlow | 8/20 strict OCR vs Teacher 5/20, matched GPU mean ~3.3s vs ~23.8s. Separate task and rubric. |
| Grayscale colorization | ColorMF L for quality, Tiny for speed | L lowest ΔE00, Tiny ~0.77s CPU. |
| Masked inpainting/removal | Moebius | 20/20 outputs and improved mask error, not every possible real photo. |
| Virtual try-on | FASHN VTON 1.5 only tested | 20/20 generated but 0/20 strict combined visual pass; not production-ready as measured. |
| Short world videos | LingBot general short camera-conditioned clip; WorldCam guide tracking | Incomparable protocols and no verified real-time performance. |
| Bounded robotic simulation | GE-Sim | Distinct successful bounded 3-view replay outputs, not demonstrated full-purpose execution. |
| 3D surface texturing | Direct3D albedo | 10/10 native texture/GLB outputs, supplied geometry preserved; geometry refinement not yet tested. |

For a commercial product prototype, favor a genuinely commercial-compatible checkpoint/license and dependencies; FLUX.2 Klein 4B is the promising tested general model. 9B and DreamLite have noncommercial checkpoint terms; FLUX.3 has separate gated terms. Benchmark quality is not license clearance. Verify exact terms before shipping.

## 6. Recommended next actions

1. **Collect manual outputs first:** obtain untouched result ZIPs from the user's existing MOSS, SeFi 1B, FlashWorld, Seoul and Direct3D geometry runs, independently verify originals, hashes, exact case IDs, settings, and errors; update the matched reports. Do not restart those jobs.
2. **Finish SeFi 5B RL T17–T50:** wait for sufficient fresh GPU compute or explicitly choose a separately labeled native BF16 continuation. Preserve all 16 verified originals and test the next single or pair without repeating earlier cases. GPU monitoring remains paused while no active assistant-run session exists.
3. **Only after these:** consider optional Qwen Base, Krea gated smoke, or expanded long-horizon/quality tests. Keep Ming/Mage excluded unless user renews authorization.
4. **Report every case consistently:** identical prompt/input where matched, original full output displayed inline with reference and competing outputs, visual winner/rubric, precision/model revision, exact hardware, timings, peak memory, failures and SHA. Save the notebook and output archive while the session is live; distinguish fixture-only, partial output, exact success, and quality pass.

### Navigation
- [Complete chronological benchmark master, all models and links](MASTER_BENCHMARK_REPORT.md)
- [Historical status and failure/continuation evidence](BENCHMARK_STATUS.md)
- [Strict 50 MOSS / FLUX3 comparisons](MODEL_COMPARISON.md)
- [50 six-model T2I comparisons](qwen21-turbo-dual-t4-actual-t13-t50/README.md)
- [10 matched general editing cases](consolidated-six-model/GENERAL_EDIT_COMPARISON.md)
- [20 matched tiny text cases](consolidated-six-model/TINY_TEXT_COMPARISON.md)
- [16 completed SeFi 5B actual outputs and seven-model comparisons](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md)
