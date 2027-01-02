# Master image, editing, texture and world-model benchmark

**Live benchmark reports (verified 1 January 2027):** [Strict matched 40-case benchmark](STRICT_MATCHED_40_CASE_BENCHMARK.md) · [Machine-readable ledger](strict-matched-40-cases.json) — 311/350 actual; 39 known-compatible pending generation slots (29 user-managed/artifact-first and 10 Krea gate-dependent), 90 capability-validation slots and 240 N/A. All 180 known-compatible B/C/D editing and reference-generation slots complete. Separately, [SeFi 5B RL native FP32 generation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md) — 32/50 actual, 18 remaining. These figures are evidence counts, not a live GPU or quota reading; the linked reports are authoritative for newer progress.

> Historical 1 January initial consolidation: 236 exact archived outputs, 114 pending; the zero-quota observation applied at that earlier checkpoint only.

**Complete single-file visual galleries (published 1 January 2027):** [All image generation — 431 actual outputs](ALL_IMAGE_GENERATION_COMPARISON.md) · [All image editing — 130 cases, 380 actual outputs](ALL_IMAGE_EDITING_COMPARISON.md). Exact prompts, inputs and outputs inline. Controlled-generation appendix in editing repeats the 20 MOSS control outputs for context, not included in editing count. No new model tests were run.

**Historical status: 31 December 2026, 19:47 IST consolidated evidence checkpoint.** [Open the dated completion/remaining report](CURRENT_BENCHMARK_STATUS_2026-12-31.md). A chronological start-to-end record of the benchmark work, with the exact original results and per-case details linked from this one master file. [Current shorter status index](BENCHMARK_STATUS.md). All images shown here are original model outputs or explicitly labeled conditioning inputs; all linked exhaustive case galleries preserve exact prompts, input bytes, output PNGs/videos/assets and per-case metadata. Historical transcript-only results, prepared notebooks, failed attempts, and recovered actual output bytes are separated. No count based solely on a running log. **Execution coverage is not task-quality accuracy.**

## Executive scorecard: what is best for each task?

| Task | Current best observed | Actual evidence and caveat |
|---|---|---|
| General 1024² text-to-image, matched 50 prompts | FLUX.2 Klein 9B (quality); DreamLite Mobile (shortest recorded inference timer of four comparable-family runs) | Six-way preferences: 9B 10, DWD 4, Qwen 3, DreamLite Base 2, 4B 1, 30 ties; 9B strict typography 6/6. Qwen target-text legibility 5/6 (T45 extra pseudo-copy), DWD strict no-stray-text 4/6, not identical scoring. Mobile13.241s/image vs 9B21.456s (historical comparable-family timers). No universal winner; precision/offload and DWD API timing differ. [Six-way 300-original gallery](qwen21-turbo-dual-t4-actual-t13-t50/README.md); [historical five-way](consolidated-six-model/GENERATION_COMPARISON.md) |
| Strict 512² general generation / reference editing across MOSS and FLUX.3 | FLUX.3 | 36 sole visual preferences vs MOSS3, ties9, no exact winner2 across all50; same exact prompt/input. [All 50 pairs](MODEL_COMPARISON.md) |
| 512² general image and large text edits (four model variants) | FLUX.2 Klein 9B and 4B | 9B2 sole, 4B1, joint7; both 5/5 large text target and controls retained, DreamLite variants0/5. [All 10 pairs and four outputs](consolidated-six-model/GENERAL_EDIT_COMPARISON.md) |
| Tiny scene-text editing in a fixed 20-case synthetic demo-art suite | FLUX.3 for balanced selective replacement/removal; 9B for replacements only | Standardized composite FLUX.3 85.5/100, 9B77.5, 4B56, MOSS18. 9B14/16 visual replacement vs FLUX.3 12/16, but 9B0/4 selective removals vs FLUX.3 4/4. DreamLite historical0 (not part of requested main post-edit recommendation). [All 20 exact cases](consolidated-six-model/TINY_TEXT_COMPARISON.md) |
| Local bounded typography repair with a known box | PixText MeanFlow | Strict ROI OCR exact8/20 Teacher5/20; 14 matched GPU cases7/14 vs3/14, mean3.316s vs23.778s; no claim of cross-suite superiority. [All40 original edits](pixtext-20-matched/README.md) |
| Local grayscale colorization | ColorMF L quality; Tiny speed | All4×20, L lowest mean ΔE00 12.608, 10 visual wins; Tiny0.771s CPU. Color accuracy depends on unknown real colors. [All80 outputs](colormf-20-matched/README.md) |
| Mask-based remove/inpaint | Moebius | 20/20 generated, all improve inside-mask error, all blended composites preserve pixels outside expanded blurred mask. Not a guarantee on general scenes. [All20 sources, masks, raw and blended results](moebius-20/MOEBIUS_BENCHMARK_REPORT.md) |
| Virtual garment try-on | FASHN VTON 1.5 (only specialist tested) | 20/20 produced; 0/20 strict combined garment+identity preservation, tops more promising. [All20 exact pairs](fashn-vton-20/README.md) |
| Short camera-controlled generated video | LingBot for general image-conditioned short clips; WorldCam for bounded guide tracking | Both10/10 distinct, incomparable guide/task protocols, no real-time claim or universal winner. [LingBot](lingbot-world-v2-1.3b/README.md), [WorldCam](world-models-preflight/worldcam/T4_SHORT10_SCENE_CONTROL_COMPARISON.md) |
| Robot replay | GE-Sim G01 and G02 bounded official scenarios | G01 3/3 first25-action segments, 225 actual PNGs; G02 10/10, 750 native camera images and ten combined videos; no full-task success. [G01](ge-sim-v2/G01_All_Three_Actual_Distinct_Replays.md); [Four actual G02 scenarios](ge-sim-v2/g02-dual-t4-fp32-actual/README.md) |
| Albedo on supplied 3D geometry | Direct3D-V3 1.1 (only tested specialist) | 10/10 genuine original GLBs and 2048² textures; all supplied geometry retained. No geometry generation tested. [All inputs, textures, failures](direct3d-v3-1.1-albedo/README.md) |

**Recommendation for a product prototype:** evaluate the Apache-2.0 FLUX.2 Klein 4B pathway first for general generation/editing, specialist fixed-mask and color/text workflows independently, and only use models whose actual checkpoint/dependency terms permit the product. 9B and DreamLite weights have noncommercial terms; FLUX.3 uses its own gated license, not Apache. A benchmark win is not legal clearance. No model is judged universally best across incompatible task/dimension sets.

## 1. Complete benchmark inventory (actual originals vs outstanding)

All counts are per run/suite. Do **not** add rows that overlap (the 50 corrected MOSS/FLUX pairs reuse MOSS SFT cases; first 12 FLUX cases reused; 4B original 20 overlap expanded80; historical DreamLite cards not new GPU runs; 40/120 tiny-card original images already represented in variant rows). Inference boundaries, batch, device, resolution and steps differ; do not compute an unqualified global speed ranking.

| Model / exact variant | Parameter scale / stack | Actual result & settings | Timing or quality | Source/evidence and remaining |
|---|---|---|---|---|
| GenFirst Variant A | 1.336B DiT, 1.54175B total with CLIP/VAE; 573 official EMA tensors | CPU12/12 + T4 GPU12/12, 384² seed42/10 steps/CFG4; CPU BF16 DiT/FP32 others; GPU FP16 DiT/FP32 others | CPU11 newer mean39.114s (S01 earlier188.473s); GPU warm1.627s/cold4.843s. Earlier 22 images transcript-only | [24 exact originals](historical-models/README.md); further 1024 or more steps only if source-supported; 38 additional prompts if comparable 50 desired |
| SeFi 1B Turbo | advertised1B DiT, ~6.78GB complete encoder+VAE+transformer assets | CPU 1/12 exact retained, 1024² 4 steps CFG1 BF16 | 406.401s + load21.804s; recognizable but text/grid artifacts | [Original pilot](historical-models/README.md#sefi-image-1b-turbo-pilot); remaining11 native1024 tests on compatible accelerator |
| SeFi 1B Base | 1B-class DiT, same ~6.78GB downloadable full stack | 0/12 retained; official weights loaded, no completed PNG at 50 steps | Prior partial run not success | [Status](historical-models/README.md); 12 native 1024/50/CFG4 |
| SeFi 1B RL | No verified official 1B RL checkpoint | Not run | Official RL listed 5B, not 1B | [Official model zoo](https://github.com/jmliu206/SeFi-Image); no planned cases until exact release verified |
| SeFi 5B RL | exact 4,972,626,176 DiT + 4,022,468,096 encoder +84,046,115 VAE =9.079B; ~19GB download | **34/50 actual FP32 originals T01–T34**; dual-T4 separate FP32 encoder and DiT/CPU VAE, 1024² 50 steps CFG4 seed42 | T01 1595.864s / T02 1536.010s / T03 1546.146s / T04 1544.218s / T05 1545.231s / T06 1542.619s / T07 1545.257s / T08 1542.429s / T09 1544.730s / T10 1545.768s / T11 1547.336s / T12 1548.555s inference, 100 native DiT calls on each T4, actual peaks11.548/11.326GB allocated for prior sequential route; T13/T14 effective1252.140s/image; T15/T16 effective1100.146s/image; T17/T18 effective1237.312s/image; T19/T20 effective1235.959s/image; T21/T22 effective1240.499s/image; T23/T24 effective1243.280s/image; T25/T26 effective1247.156s/image; T27/T28 effective1247.489s/image; T29/T30 effective1253.316s/image vs different-prompt T02 baseline (first/final parity exact); T31/T32 recovered from step35, effective412.681s/image resumed portion only, full timing incomparable; T33/T34 full effective1281.083s/image; 16 remaining | [Actual seven-model inline continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md); [Actual original lion PNG](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/README.md); [previous FP16 failures](consolidated-six-model/sefi-5b-rl-dualt4-preflight/README.md) and [old FP32 host guard](consolidated-six-model/sefi-5b-rl-fp32-hostguard/) retained. |
| MOSS SFT | DiT5,082,308,608 + text backbone7,936,684,544 + VAE62,373,091; reference path adds vision456,010,480 + optional Edit-HQ247,726,080 (active total varies13.05–13.79B, advertised DiT alone misleading) | 50/50 (20 T2I+15 I2I+15 HQ text), 512² Q4 GGUF, Euler50 CFG3 seed42; extra20 tiny edits | CLI means130.69s T2I,96.60s I2I,306.16s HQ; full SFT173.11s | [Exact original 50+12 MOSS run](moss-image/MOSS_BENCHMARK_REPORT.md), [20 tiny](synthetic-card-tiny-text/README.md) |
| MOSS Base | same backbone size, separate Base checkpoint | 12/35 optional run completed, 512² Q4 Euler50 CFG3 | 130.55s mean, 12 matched T2I | [Original Base images](moss-image/MOSS_BENCHMARK_REPORT.md); remaining23 optional cases |
| MOSS community 4-step SFT | same 5.082B DiT, distilled GGUF Q4_0, separate community release | 0/35 fresh optional run; earlier CPU transcript 41 raw images reported, not recovered | Prior 18 matched average207.58s; scope historical only | [Pinned planned model and history](moss-image/MOSS_BENCHMARK_REPORT.md); remaining35 fresh supported tests |
| MOSS Color / Depth community LoRA | same core plus separate adapter(s); original INT8 storage, native FP32 compute | **20/20 actual images: Color10/10, Depth10/10** | Color39.254s, Depth37.851s mean, 512² seed42 native25 steps; qualitative 3 Color/3 Depth/4 ties | [All exact input maps, prompts, original outputs and visual review](moss-image/kaggle-actual-control20/README.md) |
| FLUX.3 Image Klein | ~5.6B DiT + Qwen3-VL-4B + VAE ~10.2B core; with required 9B prompt upsampler ~19B total estimate | original mixed-mode50/50, strict corrected38 more actual (12 reused), plus20 tiny; INT8 DiT/encoder W4A8 upsampler, T4 512² Euler16 CFG1 seed42 | original graph modality means55–71s, distinct corrected38 graph61.660s / full65.739s; strict generation/edit best vs MOSS | [Original 50](flux3-image-klein/README.md), [strict 50](MODEL_COMPARISON.md), [tiny20](synthetic-card-tiny-text/README.md); test true native1024/4K and multi-ref robustness next |
| FLUX.2 Klein 4B | ~4B DiT + Qwen3 4B + VAE (~8B stack) | 80/80 (50 generation1024², 10 general and20 tiny512²), T4 FP16 CPU offload,4 CFG1 | 25.863s generation, edits23.341/21.495/21.942s; standardized tiny56/100 | [All80](consolidated-six-model/flux2-klein-4b/README.md) |
| FLUX.2 Klein 9B | ~9B DiT + 8B encoder + VAE (~17B stack) | 80/80 same suite; NF4 dual quantized FP16 compute4 CFG1 | 21.456s gen, 11.194s general mean,11.318s tiny native inference; composite77.5 | [All80](consolidated-six-model/flux2-klein-9b/README.md), [generation](consolidated-six-model/GENERATION_COMPARISON.md), [tiny20](consolidated-six-model/flux2-klein-9b/TINY_EDITING.md) |
| Pruna DWD FLUX.2 Klein 4B Comfy | same 4B backbone+4B Qwen encoder, 1.102GB direct head, no VAE; 16.898GB exact file bytes | 50/50, 1024 seed42 4 CFG1, official Comfy FP16 compute BF16 stored weights, finite direct head/no VAE; native Diffusers BF16 not used | 28.236s submission-to-completion, warm27.438s; 4/6 exact typography | [50 originals & source](consolidated-six-model/pruna-dwd-klein-4b-comfy/README.md); 10+20 ref edits N/A |
| DreamLite Mobile | UNet advertised0.39B plus Qwen3-VL encoder; mobile model not full stack0.39B | GPU60/60, 50 T2I1024²+10 edits512², FP32 offload4 steps; earlier CPU20 tiny | 13.241s gen,11.401/10.026s edit; tiny CPU 0/100 | [GPU60](consolidated-six-model/dreamlite-mobile/README.md), historical [CPU20](consolidated-six-model/TINY_TEXT_COMPARISON.md); excluded from requested main post-edit recommendation |
| DreamLite Base | same advertised UNet class, full encoder stack separate | GPU60/60 same size, FP32 offload28 CFG3.5/image1.5; earlier CPU20 tiny | 71.301s gen,33.088/32.731s edit; historical tiny CPU0/100 | [GPU60](consolidated-six-model/dreamlite-base/README.md), [CPU cards](consolidated-six-model/TINY_TEXT_COMPARISON.md); no pending requested GPU tiny rerun |
| ColorMF Tiny / S / B / L | advertised4M /22M /116M /406M active; actual loaded6.101M/33.716M/174.996M/511.431M incl training-only head | 20/20 each, native256 chroma restored size, CPU FP32 seed42 omega2 | CPU means0.771/1.795/2.149/2.921s; L lowest ΔE00 | [80 exact source/output comparisons](colormf-20-matched/README.md); historical lost L single not counted |
| Moebius | 226,041,531 student +83,653,863 VAE =309,695,394 | 20/20, CPU FP32 512² seed42 CFG2 19 effective DDIM steps | fresh162.735s mean; masked MAE59.492→raw9.248 / composite8.908 | [Exact masks + raw and blended outputs](moebius-20/MOEBIUS_BENCHMARK_REPORT.md) |
| PixText MeanFlow | 953,948,480 params pixel-space | 20/20 (6 CPU,14 T4), seed42 CFG3.3 native4 steps | CPU100.197s, GPU3.316s; strict OCR8/20 | [All20 paired cases](pixtext-20-matched/README.md) |
| PixText Teacher | 951,979,840 params pixel-space | 20/20 (5 CPU,15 T4), same source/box/targets,25 steps | CPU696.691s, GPU23.632s; strict OCR5/20 | [All20 paired cases](pixtext-20-matched/README.md) |
| FASHN VTON1.5 | main971,813,808 + parser64,006,866 + pose stack | 20/20, 7 CPU incl historical +13 T4 FP32;576×864 20 Euler CFG1.5 segmentation-free seed42 | six fresh CPU2288.091s, T4 mean187.733s; historical V01 1235.941s separately; strict0/20 | [All20 exact person/garment inputs](fashn-vton-20/README.md) |
| LingBot-World-v2 1.3B Causal-Fast | advertised1.3B, actually1,709,502,016 DiT incl camera modules; shared umT5-XXL/VAE from14B release,18.729GB exact assets | 10/10 real silent MP4s,21 frames832×464 at16fps, seed42 | mean81.496s/clip,0.258 generated fps; playback ≠ throughput | [All10 sources/actions/video](lingbot-world-v2-1.3b/README.md); long horizon not tested |
| WorldCam 1.3B | Wan2.1-1.3B class plus UMT5, VAE, camera stack | 10/10 genuine short scenarios, each 4 new tail frames from 65-frame analytic aligned source guide,832×480, seed42 CFG4 | mean306.136s/scenario, peak4.942GiB; 1 AR only | [All10 original new-tail frames/videos](world-models-preflight/worldcam/T4_SHORT10_SCENE_CONTROL_COMPARISON.md); native50-AR long horizon untested |
| GE-Sim2.0 G01 | 2B class merged OmniPicker + UMT5, VAE | 3/3 available official bounded first25-action replays, 3 camera PNGs each frame;225 total | FP32 T4,4+4 steps,384×512. Two complete API cases avg355.650s; separate recovered third decode70.704s | [Exact source/action segments, original camera frames/videos](ge-sim-v2/G01_All_Three_Actual_Distinct_Replays.md); no full-task success |
| GE-Sim2.0 G02 | Original BF16 storage expanded to FP32 DiT; original FP32 VAE | **10/10** distinct official bounded cases, 750 native camera images and ten combined silent videos | Dual T4 staged FP32, prior four mean1502.037s/case, G02-02 1640.529s / G02-03 1618.965s / G02-05 1625.424s / G02-06 1627.374s / G02-08 1624.543s / G02-10 1620.878s; 25 frames, 3 views, 512×384 each | [Four prior G02 scenarios](ge-sim-v2/g02-dual-t4-fp32-actual/README.md); [Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md); none remaining for bounded G02; no full episode/realtime assertion |
| Seoul World Model v1 | ~2B denoiser + Cosmos Reason1 7B text encoder + VAE and required safety models; total not 2B | 0/10; original GPU path unavailable | native H100/BF16 and gating | [Official pinned preflight](world-models-preflight/README.md); 10 actual scene-trajectory clips remaining |
| FlashWorld | ~5B Wan base class, full checkpoint + required base stack55.138GB exact downloads | 0/10, two official hosted FP8 trials actual backend allocator failure; eight not submitted | no SPZ/PLY/video or generation time | [10 fixtures/preflight and exact failures](flashworld/README.md); ten actual scenes on supported BF16 hardware |
| Direct3D-V3 1.1 albedo | native texture checkpoint + gated official DINOv3 encoder; full model parameters not asserted | 10/10 actual original mesh textures 2048², native1024 voxel grid FP16 SDPA 15 steps CFG2 shift2 seed42; original supplied geometry unchanged | seven single T4 mean995.483s; A01 dual denoise21m11+capture8.449s and separate restore3.276s+bake2.551s; A04 dual capture1970.149s, separate restore3.980s+bake2.765s; A07 fresh expandable dual capture2068.256s, separate restore4.128s+bake2.549s; timings are not full end-to-end bake-only measures | [All ten inputs and ten actual textures](direct3d-v3-1.1-albedo/README.md), [A01 recovery](direct3d-v3-1.1-albedo/A01_Exact_Staged_Bake_Actual_Recovery.md); [A04 recovered and A07 OOM](direct3d-v3-1.1-albedo/A04_Exact_Staged_Bake_Actual_Recovery_A07_OOM.md); [A07 final recovery](direct3d-v3-1.1-albedo/A07_Fresh_Expandable_Exact_Actual_Recovery_FINAL_10of10.md); all completed |
| Direct3D-V3 1.1 geometry | distinct geometry model | **0/10 actual**, separate from albedo | experimental dual-T4 Kaggle notebook prepared and offline validated; user runs manually | [Geometry notebook and fixtures](direct3d-v3-1.1-geometry/README.md) |

## 2. Start-to-end chronology and durable scope

1. **27 Dec — CPU-first.** Local low-memory cloud CPU setup; GenFirst official training-format checkpoint required exact CRC-verified EMA extraction, not an invented 3.50GB model. GenFirst 12 retained images; Turbo one native1024 technical success; Base interrupted. Earlier user-provided historical conversation reported 22 GenFirst CPU, MOSS distilled 24 detailed+12 short prompts and other CPU editing/specialist images; original earlier archive bytes unavailable, so not added to verified current coverage. [Recovered genuine CPU/GPU originals and metadata](historical-models/README.md).
2. **28 Dec — GenFirst GPU and MOSS.** Kaggle T4 GenFirst 12 actual original384² in 10 steps; CPU and GPU records kept separately. MOSS GGUF selected because the full original stack exceeded local memory, official stable-diffusion.cpp pinned release. SFT50 actual; optional Base12 actual, other optional variants paused. Full [MOSS source/outputs/manifest](moss-image/MOSS_BENCHMARK_REPORT.md).
3. **28 Dec — FLUX.3.** Original 50 mixed-mode outputs across Colab/Kaggle; T4 required precision compatibility changes from official source, actual upsampling+generation timings preserved. User required exact same inputs and prompt, so corrected38 additional and retained first12 to create strictly matched50. [Original run](flux3-image-klein/README.md) and [corrected strict comparison](MODEL_COMPARISON.md).
4. **28 Dec — small text.** 20 exact synthetic demo cards, 16 replacements and4 selective removals; no real ID or credential. Original FLUX.3/MOSS report historical rubric79.5/17.5; standardized expanded report85.5/18 is a distinct rubric, not altered measurements. 4B and9B actual and DreamLite CPU history added in clearly labeled sections. DreamLite not considered in main post-editing recommendation per later user instruction. [Two-model original](synthetic-card-tiny-text/README.md) and [standardized full evidence](consolidated-six-model/TINY_TEXT_COMPARISON.md).
5. **28 Dec — full consolidated suite.** 4B80,9B80,Mobile60,Base60, total280 distinct actual GPU outputs, with 50 shared text-only prompts each and identical general edit inputs. DWD50 later recovered independently, bringing this suite to330 GPU originals. Historical DreamLite cards and original MOSS/FLUX3 separate. [Generation50](consolidated-six-model/GENERATION_COMPARISON.md), [General10](consolidated-six-model/GENERAL_EDIT_COMPARISON.md).
6. **28–29 Dec — specialists.** CPU ColorMF4×20 and Moebius20 exact masks; PixText11 CPU preserved then 29 missing durable cases generated on Kaggle (older unretrieved Colab logs not counted), FASHN20 mixed CPU/T4. Each full report contains original inputs and outputs and task-specific criteria, not only successful cases.
7. **28–29 Dec — world/video.** LingBot10 complete, WorldCam10 actual bounded short horizon after initial failed native attempt; GE G01 eventually decoded actual three official cases with full-temporal view-axis slicing, G02 initially preflight only, followed by four actual staged FP32 dual-T4 replays on 30 Dec IST. Seoul World Model and FlashWorld blocked; no fake output. [World-model preflight](world-models-preflight/README.md).
8. **29 Dec — DWD and SeFi.** Official Pruna alternate Comfy workflow successfully ran exact FP16 head on T4, all50 saved and verified after browser reconnect, no restart or duplicate GPU inference. SeFi5B gate and original checkpoint succeeded; both FP16-related T01 attempts failed nonfinite at step12 and the first native FP32 route hit a host guard. Later maintainer-proposed two-process native FP32 exact streaming succeeded on the first original 1024² lion T01, 1595.864s, verified both GPUs and all original outputs.
9. **29 Dec — Direct3D albedo.** Exact official DINOv3 gate resolved, single-T4 completed7/10; OOM A01/A04/A07. Genuine A01 two-card denoise completed but native bake OOM; later exact checkpoint captured full RGB+surface arrays and separate fresh original native bake recovered A01. A04's exact dual-T4 denoise captured 12 arrays and separate original native bake recovered the ninth output. A07 dual-T4 originally failed after 2/15 denoise steps. A materially distinct fresh expandable-allocator route verified live native segments on both T4s, completed 15/15, saved exact generated colors, and separate native bake produced the tenth verified original texture. Ten actual originals, no comparison inflation.

## 3. Representative original case comparisons (full reports show every case)

### GenFirst and SeFi originals — prompt-only input
Exact input: `lion`. GenFirst 384² seed42 10 steps CFG4; SeFi Turbo native1024² seed42 4 steps CFG1, not a normalized cross-model speed/quality test. [All12 CPU and 12 GPU images + SeFi pilot](historical-models/README.md).

| GenFirst CPU | GenFirst T4 | SeFi Turbo CPU |
|---|---|---|
| ![CPU original](historical-models/genfirst/cpu/S01.png) | ![GPU original](historical-models/genfirst/gpu/S01.png) | ![Turbo original, artifacts](historical-models/sefi-turbo/S01.png) |

### Matched MOSS / FLUX.3 prompt-only input
Exact input: `lion`, 512² in GPU report, seed42. [All50 strict comparisons with source/actual outputs](MODEL_COMPARISON.md).

| FLUX.3 | MOSS SFT | MOSS Base (first12 context only) |
|---|---|---|
| ![FLUX.3 original](flux3-image-klein/01/output.png) | ![MOSS SFT original](moss-image/outputs/sft_T01.png) | ![MOSS Base original](moss-image/outputs/base_T01.png) |

### Matched generated T49 typography
Exact prompt: A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE". 1024² seed42; no source image. 9B exact; 4B and DWD "THRE", DreamLite layout/text incorrect. [All50 five-way originals](consolidated-six-model/GENERATION_COMPARISON.md).

| 4B | 9B | DreamLite Mobile | DreamLite Base | DWD |
|---|---|---|---|---|
| ![4B](consolidated-six-model/flux2-klein-4b/outputs/T49.png) | ![9B](consolidated-six-model/flux2-klein-9b/outputs/T49.png) | ![Mobile](consolidated-six-model/dreamlite-mobile/outputs/T49.png) | ![Base](consolidated-six-model/dreamlite-base/outputs/T49.png) | ![DWD](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T49.png) |

### General editing identical input
I01, exact source PNG and exact prompt in [all10 case report](consolidated-six-model/GENERAL_EDIT_COMPARISON.md). No mask/post replacement.

| Exact input | 4B | 9B | DreamLite Mobile | DreamLite Base |
|---|---|---|---|---|
| ![Input](consolidated-six-model/flux2-klein-4b/inputs/mug.png) | ![4B](consolidated-six-model/flux2-klein-4b/outputs/I01.png) | ![9B](consolidated-six-model/flux2-klein-9b/outputs/I01.png) | ![Mobile](consolidated-six-model/dreamlite-mobile/outputs/I01.png) | ![Base](consolidated-six-model/dreamlite-base/outputs/I01.png) |

### Tiny text exact fictional demo-art card input E01
[Every 20-case exact prompt, input, actual output and row score](consolidated-six-model/TINY_TEXT_COMPARISON.md). The input is synthetic non-identification artwork. The requested main head-to-head excludes DreamLite; historical CPU evidence remains linked separately.

| Common input | FLUX.3 | FLUX.2 9B | FLUX.2 4B | MOSS HQ |
|---|---|---|---|---|
| ![Input](synthetic-card-tiny-text/inputs/E01.png) | ![FLUX.3](synthetic-card-tiny-text/flux/E01/output.png) | ![9B](consolidated-six-model/flux2-klein-9b/outputs/C01.png) | ![4B](consolidated-six-model/flux2-klein-4b/outputs/C01.png) | ![MOSS](synthetic-card-tiny-text/moss/E01/output.png) |

### ColorMF: same grayscale input C01
[All20 inputs × four actual outputs; known reference is evaluation-only](colormf-20-matched/README.md).

| Gray input | Tiny | S | B | L |
|---|---|---|---|---|
| ![Input](colormf-20-matched/inputs/C01.png) | ![Tiny](colormf-20-matched/tiny/C01.png) | ![S](colormf-20-matched/s/C01.png) | ![B](colormf-20-matched/b/C01.png) | ![L](colormf-20-matched/l/C01.png) |

### Moebius exact source and binary mask M01
[All20 raw and composite results and exact masks](moebius-20/MOEBIUS_BENCHMARK_REPORT.md).

| Source | Mask | Raw decoded | Composite |
|---|---|---|---|
| ![Source](moebius-20/cases/M01/source.png) | ![Mask](moebius-20/cases/M01/mask.png) | ![Raw](moebius-20/cases/M01/raw.png) | ![Composite](moebius-20/cases/M01/composite.png) |

### PixText: exact box and replacement A7X-25→A7X-29
[All20 cases including exact bbox and original inputs](pixtext-20-matched/README.md).

| Input | MeanFlow | Teacher |
|---|---|---|
| ![Source](pixtext-20-matched/inputs/E01.png) | ![MeanFlow](pixtext-20-matched/meanflow/E01/output.png) | ![Teacher](pixtext-20-matched/teacher/E01/output.png) |

### FASHN virtual try-on exact person and garment
[All20 exact paired inputs, outputs, timing, visual verdict](fashn-vton-20/README.md). The model receives only images/categories, not the assessment descriptions.

| Person source | Garment source | Actual try-on |
|---|---|---|
| ![Person](fashn-vton-20/fixtures/P01.png) | ![Garment](fashn-vton-20/fixtures/P02.png) | ![Actual](fashn-vton-20/results/V01/output.png) |

### LingBot, WorldCam and GE replays
LingBot exact input and generated frames W01 (contact sheet is a preview of decoded original silent MP4; [original video](lingbot-world-v2-1.3b/evidence/W01/original.mp4), [all10](lingbot-world-v2-1.3b/README.md)). WorldCam guide and actual generated tail WC01 (only four newly generated frames count; [all10](world-models-preflight/worldcam/T4_SHORT10_SCENE_CONTROL_COMPARISON.md)). GE G01 actual [three-view videos and recorded actions](ge-sim-v2/G01_All_Three_Actual_Distinct_Replays.md).

| LingBot exact input | Actual decoded preview |
|---|---|
| ![Input](lingbot-world-v2-1.3b/fixtures/W01/input.jpg) | ![Actual preview](lingbot-world-v2-1.3b/evidence/W01/contact_sheet.jpg) |

| WorldCam guide frame33 | Actual generated frame33 |
|---|---|
| ![Guide](world-models-preflight/worldcam/short10/WC01/guide_input_033.png) | ![Generated](world-models-preflight/worldcam/short10/WC01/new_generated_033.png) |

GE G01 official exact conditioning (contact sheet of 3 initial scenes) and actual sampled multiview frames from demo000:

| Original conditioning | Actual decoded output |
|---|---|
| ![Initial](ge-sim-v2/G01_exact_initial_input_contact.jpg) | ![Actual](ge-sim-v2/demo000_actual_3view_contact.jpg) |

### Direct3D albedo recovered A01 ceramic mug
Exact untextured mesh + color reference, original generated front/back and 2048 UV map; [all eight actual textured objects and two failed originals](direct3d-v3-1.1-albedo/README.md). This is texture generation, not generated geometry.

| Exact input reference | Actual front | Actual back |
|---|---|---|
| ![Input](direct3d-v3-1.1-albedo/actual_recovery_A01/A01/input_reference.png) | ![Front](direct3d-v3-1.1-albedo/actual_recovery_A01/A01/model_front_albedo.png) | ![Back](direct3d-v3-1.1-albedo/actual_recovery_A01/A01/model_back_albedo.png) |

[Actual 2048² albedo map](direct3d-v3-1.1-albedo/actual_recovery_A01/A01/model_albedo.png) · [Original textured GLB](direct3d-v3-1.1-albedo/actual_recovery_A01/A01/model_textured.glb) · [Exact input OBJ](direct3d-v3-1.1-albedo/actual_recovery_A01/A01/input_mesh.obj).

## 4. Remaining models and tests — priority queue

| Priority | Model / variant | Current actual | Missing cases / action | Reason and success gate |
|---|---|---|---|---|
| 1 | Direct3D albedo (complete) | 10/10 | 0 | [Final A07 actual recovery](direct3d-v3-1.1-albedo/A07_Fresh_Expandable_Exact_Actual_Recovery_FINAL_10of10.md), prior OOM evidence retained. No reruns needed. |
| 2 | SeFi 5B RL | **34/50** | 16 | [Actual FP32 dual-T4 matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md). T01–T12 preserved; Option2 FP16 overflow diagnostic rejected; Option3 independent FP32 T13–T34 complete with exact sampled first/final branch parity. Fresh quota enabled actual T17–T34; only verified native results counted. |
| 3 | MOSS Base optional / community 4-step / Color / Depth | Base12/35; distilled0/35 verified; **Color10/10, Depth10/10** | 23 +35 manual pending verified originals; controls complete | Maintainer reported Base1/23 and distilled35/35; await original result ZIPs. [Actual 20/20 control report](moss-image/kaggle-actual-control20/README.md). Do not rerun completed controls. |
| 4 | SeFi 1B Base & Turbo | Base0/12; Turbo1/12 | 12 +11 | Native1024 under official BF16-compatible hardware; Base50 steps CFG4, Turbo4 CFG1. Diagnose corruption without reducing to untrained384. 1B RL no verified release; not a runnable queue item. |
| 5 | GE-Sim G02 | **10/10** | 0 | Original FP32 dual-T4 route verified; all ten bounded cases complete; do not rerun. [Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md); no full episode claim. G01 three available already complete. |
| 6 | Seoul World Model | 0/10 | 10 | Exact upstream required models, H100-class hardware, and authorized gated dependency; actual geometry/control videos, no guide input counted as output. |
| 7 | FlashWorld | 0/10 | 10 | Native BF16 and memory-compatible hardware, exact original SPZ/PLY+rendered video. Hosted demo twice failed; no paid/gate bypass or repeated identical attempt. |
| 8 | Direct3D geometry | 0/10 (not albedo) | 10 manual; user requested notebook | [Experimental dual-T4 notebook delivered](direct3d-v3-1.1-geometry/README.md); 0 actual inference, separate 512³ geometry-refinement cohort. |
| 9 | Qwen Image 2.1 Base & Turbo | Turbo **50/50** actual; Base0 | Turbo complete; Base panel pending | [Complete 50-case, six-model inline comparison](qwen21-turbo-dual-t4-actual-t13-t50/README.md); 36 full, 11 partial, 3 misses; 5/6 target-text legibility (T45 has tiny pseudo-copy; unlike DWD's no-stray-text criterion). 38 new mean core48.437s/process203.220s with original experimental FP16 TE/DiT and native FP32 VAE; seed42 1024² 8 steps CFG1. Native BF16 A100 route untested, editing not asserted. |
| 10 | Ming-Image 0.2 Design / Design-Layer | 0 actual outputs | proposed matched set | [Official preflight](additional-models-preflight/README.md): publisher validated minimum one BF16 80GiB GPU; no substitute, L4/A10040 not verified. |
| 11 | Microsoft Mage-Flow variants | 0 actual outputs | pending original checkpoint access, then matched set | [Official source/access preflight](additional-models-preflight/README.md): inaccessible exact original HF pages via current lookup; earlier unauthorized. Comfy supported BF16/FP32 only; no bypass or FP16 substitution. |
| 12 | Krea 2 Turbo / Raw | 0 actual outputs | first T2I smoke then matched 50 if valid | [Official partner INT8 T4 guarded smoke](additional-models-preflight/Krea2_Turbo_Comfy_INT8_T4_PREFLIGHT.md) published. Owner license/AUP acceptance required; native Turing kernels, memory and exact original output still to verify. Raw and Turbo original HF gate separate; no output claim. |
| — | World Labs Marble/Atlas | not tested | not part of tested open-weight suite | Mentioned as comparison reference; don't assume available weights, price, or benchmark equivalence. |

**Further work on completed models** (optional, not outstanding promised coverage): 50 same prompts at common native resolution where supported; a separate 1024×1024 quality panel and 512 edit panel, at least three seeds; cold vs warm wall and denoise-only timers, peak host/GPU memory and exact model component size. For generation count/color/order/layout, anatomy, exact words, print-quality glyphs and realistic products, independent reviewers and predefined rubric. For editing use ≥20 exact repeated reference PNGs with local target/collateral preservation and OCR, multilingual separate fixtures, selective removals separated; score all cases and record failed outputs rather than excluding. For Moebius and ColorMF broaden real licensed photo fixtures and masks while retaining clean reference only for evaluation; VTON include fit, logo, garment detail, identity and occlusions (avoid claiming strict success from an output existing). World video use controlled short and long trajectory tests, frame throughput vs playback, consistency and mesh/occlusion geometry with exact camera arrays. Direct3D assess texture seam/back consistency, UV coverage, preservation and GLB integrity, not just visual front appearance. First supported smoke then batch only; save originals and hashes before any GPU release or restart. Hardware, revision and precision always explicit.


## 4a. Manual Colab work split (2026-12-29)

Twelve distinct restartable or guarded-preflight notebooks were delivered for the maintainer's L4/A100 Colab runtimes; these cases are reserved for that manual work rather than duplicated in Kaggle. Syntax and fixture/preflight checks passed; actual GPU results are not yet verified. Use separate runtimes, check available RAM/VRAM, validate the first actual output before continuing, and preserve downloadable original output ZIPs.

| Notebook | Remaining tests | Source |
|---|---:|---|
| MOSS Base | 23 | [Colab notebooks and instructions](moss-image/colab/) |
| MOSS community 4-step | 35 | [Colab notebooks and instructions](moss-image/colab/) |
| SeFi 1B Base | 12 | [Colab notebooks and instructions](colab-ready/sefi-1b/) |
| SeFi 1B Turbo | 11 | [Colab notebooks and instructions](colab-ready/sefi-1b/) |
| GE-Sim G02 | **10/10 actual FP32 bounded chunks complete; no remaining cases in this cohort** | [Actual final report](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md); historical [native BF16 remaining-six notebook](ge-sim-v2/g02-native-bf16-remaining-six/README.md) is a different precision cohort, not a no-repeat continuation. |
| FlashWorld | 10 | [Native preparation and hosted failures](flashworld/README.md) — currently needs high host RAM |
| Seoul World Model v1 | 10 | [Preflight and notebook](world-models-preflight/README.md) — H100 and gated guardrail required |
| MOSS Color | 0 (complete via Kaggle) | [Original control map and actual outputs](moss-image/kaggle-actual-control20/README.md) — synthetic region-ID maps |
| MOSS Depth | 0 (complete via Kaggle) | [Original control map and actual outputs](moss-image/kaggle-actual-control20/README.md) — synthetic grayscale depth maps |
| Direct3D geometry refinement | 10 | [Native 512 standalone stage and exact fixtures](direct3d-v3-1.1-geometry/) — image plus coarse mesh, not image-only generation |
| Direct3D albedo A07 fruit | 0 (complete on Kaggle) | [Original native A100 alternative](direct3d-v3-1.1-albedo/Direct3D_A07_Only_Official_Native_A100_Colab_Manual_UNEXECUTED.ipynb) is now superseded, not run. |
| SeFi 5B RL | 49 (T01 complete on Kaggle; skip verified T01) | [A100 original BF16 T02–T50 continuation](colab-ready/sefi-5b-rl-native-bf16-continuation/README.md) — requires at least 28 GiB free VRAM; inference unverified |

A100 is preferred for GE-Sim; L4 requires at least 19 GiB free VRAM. The separate manual GE-Sim and SeFi notebooks use native BF16 with host memory checks; actual staged FP32 Kaggle results are independently recorded; MOSS uses its original quantized settings. Normal-RAM Colab is not guaranteed to meet each runtime's measured free-memory guard. GE-Sim's ten bounded tests do not imply ten complete long-horizon episodes. No test is marked complete solely because a notebook was delivered. MOSS Color and Depth community-control adapters (10 each) delivered and now completed on Kaggle. A separate Direct3D native single-stage geometry-refinement benchmark (10) remains untested. These additional manual tasks must preserve exact source/configuration, reference fixtures, output originals and per-case evidence. A separate A07-only manual A100 notebook was delivered after actual dual-T4 OOM; the final exact fresh expandable T4 recovery succeeded, so this manual run is unnecessary. SeFi's distinct Kaggle FP32 host-memory guard stopped safely; subsequent separate FP32 two-process T01 succeeded. [Native BF16 A100 manual T02–T50 continuation](colab-ready/sefi-5b-rl-native-bf16-continuation/README.md) remains untested and explicitly excludes completed FP32 T01. BF16 and FP32 cohorts remain separately labeled.

### Maintainer-reported manual progress (2026-12-29 15:51 IST)

The maintainer explicitly reserved the following six jobs for their own testing. These reported counts are not independently verified original output counts; await the original result ZIPs, and do not duplicate these workloads in Kaggle.

| Model | Manual cases | Maintainer-reported completed |
|---|---:|---:|
| MOSS community merged 4-step Q4_0 | 35 | 35 |
| MOSS Base UD-Q4_K_XL | 23 | 1 |
| SeFi 1B Turbo | 11 | 0 |
| SeFi 1B Base | 12 | 0 |
| FlashWorld | 10 | 0 |
| Seoul World Model v1 | 10 | 0 |

### Revised Kaggle staged-subprocess plan (2026-12-29 22:48 IST)

The maintainer supplied a two-phase loader proposal. Source inspection confirmed the useful separation principle, but not its claimed memory/speed guarantees: Turing T4 has no native BF16, SeFi's previous actual FP16 DiT failed, Qwen Turbo's original encoder is a single 17.5GB file, MOSS excludes FP16 transformer computation, and the original GE-Sim G02 default hardcodes BF16 with optional kernels already disabled. The later FP32 route passed four actual cases after the FP16 attempt failed at step zero. All four routes were prepared as guarded experiments; later actual successful originals are recorded separately. Finish the single running A07 case first, then test in this order on the sole Kaggle slot; no parallel competing GPU sessions. First smoke and actual measured memory/speed determine whether the remaining cases fit available quota. Never rerun completed cases or delete unrelated cache/datasets.

| Priority | Exact source-verified staged approach |
|---|---|
| SeFi 5B RL | [Native FP32 two-process smoke](consolidated-six-model/sefi-5b-rl-fp32-two-process/) — original FP32 text encoder split, exact prompt/blank embeddings saved, process exit, original 19.89GB FP32 split DiT, original FP32 VAE; guarded actual full-shape efficient-only attention. |
| Qwen Image 2.1 Turbo | [Experimental FP16 dual-T4 exact T01](additional-models-preflight/Qwen_Image21_Turbo_DualT4_Staged_PREFLIGHT.md) — lazy/strict direct original tensors split by real blocks, exact prompt masks/embeds, phase2 original eight-step latent inference, separate original FP32 VAE decode; no dense denoiser attention fallback. |
| MOSS Color/Depth | [Staged native INT8 FP32 compute C01/D01](moss-image/kaggle-staged/) — official ConvRot encoder GPU1 with full exact conditioning tuple saved, subprocess exit, native original INT8 DiT and control adapters FP32 computation on GPU0, same maps and settings. |
| GE-Sim G02 | [Experimental FP16 DiT, FP32 VAE dual-T4 smoke](ge-sim-v2/G02_Dual_T4_Source_Verified_Experimental_Plan.md) — exact official FPS tensor, original 25-frame three-view latent API and FP32 camera-view sliced VAE; no text tower required, no claimed native BF16. Actual FP16 failed at step zero; subsequent original-weight FP32 DiT and view-sliced FP32 VAE on separate T4s completed four distinct scenarios. [Four actual G02 scenarios](ge-sim-v2/g02-dual-t4-fp32-actual/README.md). |

All four notebooks compile and source guards were inspected. At this checkpoint SeFi staged generated 1/50 actual images; remaining49 need ~21.72h, beyond quota. Qwen Turbo's source-corrected native repeat_kv experimental FP16 route completed all first10 actual matched images, GPU released; MOSS Color and Depth both completed all20 actual images. GE staged FP32 route later completed four actual distinct bounded cases; Qwen later completed two further actual cases (historical12/50), and then all remaining38 after quota expansion (total50/50). Krea partner INT8 T4 smoke requires maintainer Community License/AUP confirmation; do not bypass gate or consume quota before approval.

### Latest Direct3D albedo output — recovered A04 potted plant

| Same original reference | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Input](direct3d-v3-1.1-albedo/actual_recovery_A04/A04/input_reference.png) | ![Actual front](direct3d-v3-1.1-albedo/actual_recovery_A04/A04/model_front_albedo.png) | ![Actual back](direct3d-v3-1.1-albedo/actual_recovery_A04/A04/model_back_albedo.png) |

[Full original UV texture, GLB, exact timing and remaining A07 OOM](direct3d-v3-1.1-albedo/A04_Exact_Staged_Bake_Actual_Recovery_A07_OOM.md). A04 retained all 5,712 original faces. Actual A07 has no output.

### Final Direct3D actual output — A07 fruit (10/10)

| Exact original reference | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Input](direct3d-v3-1.1-albedo/actual_recovery_A07/A07/input_reference.png) | ![Actual front](direct3d-v3-1.1-albedo/actual_recovery_A07/A07/model_front_albedo.png) | ![Actual back](direct3d-v3-1.1-albedo/actual_recovery_A07/A07/model_back_albedo.png) |

[Full original A07 UV, GLB, measurements and actual allocator telemetry](direct3d-v3-1.1-albedo/A07_Fresh_Expandable_Exact_Actual_Recovery_FINAL_10of10.md). Exact 2,268 source faces preserved. The fresh-process plus expandable allocator experiment succeeded; individual causality was not isolated. All ten original textures are now complete. The A100 manual alternative need not be run.

### SeFi 5B RL genuine native FP32 T01 original image

| Exact shared text prompt | Original 1024² output |
|---|---|
| lion | ![Actual SeFi native FP32 lion](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/outputs/T01.png) |

[Full source, exact actual evidence and timings](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/README.md). Seed42, 50 steps, CFG4, measured 26m35.864s; actual original image, not the full 50-case panel. The two-subprocess separation solved the prior host-memory block without native BF16 or FP16 substitution. At measured throughput the remaining49 would take about21.72h, so not rerun on current quota.

### Qwen Image 2.1 Turbo — complete 10-case matched panel

![Qwen 10 original-image derived contact sheet](qwen21-turbo-dual-t4-10/contact_sheet.jpg)

[All 10 original PNGs, exact input prompts, per-image timings and inline comparison against five earlier models](qwen21-turbo-dual-t4-10/README.md). Exact public official BF16-storage weights (~32.45GB stack), experimental T4 FP16 TE/DiT and original FP32 VAE; phase1 source-native repeat_kv correction resolved actual grouped-query efficient attention failure. Native 8-step schedule, CFG1 seed42, 1024². Actual mean core42.848s, mean full isolated process166.778s. Strict visual prompt fidelity 6 full/1 partial/3 fail; no all-task winner or completed50-panel claim. Base native BF16 untested and remaining Turbo40 not run. The six-model view compares only exact same first ten prompts at same size/seed; timing boundary and native steps differ.

### MOSS Color/Depth community control — 20 actual paired original outputs

![Pairs 1–5: exact Color and Depth maps and actual results](moss-image/kaggle-actual-control20/paired_cases_01_05.png)

![Pairs 6–10: exact Color and Depth maps and actual results](moss-image/kaggle-actual-control20/paired_cases_06_10.png)

[Complete exact input maps, text prompts, original outputs, times and per-case preference](moss-image/kaggle-actual-control20/README.md). Same ten scene prompts/seed42, 25 steps CFG3, ER-SDE/simple, 512²; Color and Depth each 10/10 genuine outputs. Official INT8-storage control route with native FP32 compute on T4, isolated text-encoder GPU1 and denoiser/FP32 VAE GPU0. Color mean39.254s; Depth37.851s; paired preference 3 Color, 3 Depth, 4 ties. Region IDs not literal pigments, synthetic depth controls not measured ground-truth depth. No measured peak memory claim. This is qualitative matched-control fidelity, not a universal quality score.

## 5. Reproducibility and limitations

Each linked per-model report records exact official pinned model/source, original inputs and outputs, SHA256 and timing/diagnostic records, and reproducible notebook/source where available. Representative screenshots or contact sheets are labeled previews and not used in place of original images/videos. Historical archive coverage is incomplete for some pre-chat results; the recovered original GenFirst/SeFi gallery publishes verified bytes, while missing earlier archives remain transcript-only. No private credentials, original model weights or private storage references are included here. Official model/weight terms differ by component and adapter, including noncommercial terms; check exact upstream terms rather than equating open source code license with unrestricted model deployment. No paid compute or substituted model. T4×2 allocation does not automatically pool VRAM; dual execution specifically verified only on applicable exact component or block split experiments. One-seed subjective comparisons and approximate OCR/MAE are benchmark-specific, not universal model ratings.

For complete navigation: [historical original gallery](historical-models/README.md), [MOSS/FLUX.3 all50](MODEL_COMPARISON.md), [complete six-way generation50](qwen21-turbo-dual-t4-actual-t13-t50/README.md), [historical five-way](consolidated-six-model/GENERATION_COMPARISON.md), [general edits10](consolidated-six-model/GENERAL_EDIT_COMPARISON.md), [tiny edits20](consolidated-six-model/TINY_TEXT_COMPARISON.md), [specialists and world status index](BENCHMARK_STATUS.md).

### GE-Sim G02 verified actual recovery (30 Dec 2026 IST)

Four original official short scenarios (01/04/07/09) cover all four task categories. Each has 25 generated frames across three views at 512×384 per view, yielding 300 actual native camera images, four native combined 1536×384 silent videos (25 frames, 30 fps), and 80 finite scheduler callbacks. Mean wall 1502.037s, encode+denoise 1379.696s, decode 63.291s. The report embeds nonidentifying task-region crops and records exact source/output hashes; the unchanged originals are retained privately by the owner. Six remaining scenarios require roughly 2.5 hours at measured processing speed plus setup. No complete task episode or realtime performance is claimed. [Full actual report and evidence](ge-sim-v2/g02-dual-t4-fp32-actual/README.md).

### Qwen Image 2.1 Turbo — final quota continuation T11 and T12 (30 Dec 2026 IST)

[Two additional verified originals and matched comparison](qwen21-turbo-dual-t4-continuation-t11-t12/README.md): exact common prompts `two elephants` and `dragon`, both full literal matches, two genuine original 1024×1024 RGBA outputs. Same original weights/settings, experimental FP16 text encoder/DiT across the two T4s and original FP32 VAE; each shows 36 native encoder layers, 256 DiT block calls and 8 finite scheduler steps. T11 core45.492s and cold separate process252.516s; T12 core46.810s and process197.888s. Cumulative 12/50, 8 full/1 partial/3 fails. T13 stopped by explicit time guard before inference; T14 not attempted. 38 pending. [Future-only T13–T50 staged continuation](qwen21-turbo-dual-t4-future-t13-t50/README.md) defaults unarmed and excludes all twelve prior actual cases. GPU session explicitly stopped after 20 minutes, conservative ~7 minutes of the 30-hour allocation remaining, insufficient for further fresh setup. Do not repeat completed tests or claim 50/50.

### Safe no-repeat continuation notebooks (prepared and statically validated; no new inference)

| Model | Verified existing | Exact eligible new cases | Safe next notebook |
| --- | --- | --- | --- |
| Qwen Image 2.1 Turbo | T01–T50 actual original images; all locked | None remaining for Turbo | [Complete 50-case, six-model inline comparison](qwen21-turbo-dual-t4-actual-t13-t50/README.md) (historical continuation is now complete; do not rerun) |
| GE-Sim G02 | 01/04/07/09 actual FP32 short rollouts | 02/03 (hangtowel ep000019/20), 05/06 (pickfruit ep000028/40), 08 (pourwater ep000020), 10 (pulldrawer ep000032) | [Six remaining, native BF16 A100/L4 guarded route](ge-sim-v2/g02-native-bf16-remaining-six/README.md), first G02-02 smoke |
| SeFi 5B RL | FP32 T01 actual | T02–T50, 49, T02 tiger first | [A100 native BF16 separate precision cohort](colab-ready/sefi-5b-rl-native-bf16-continuation/README.md); [same-precision staged FP32 alternative](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/resume_T02_T50.ipynb) |

Do not run the old full-suite or T11–14 notebooks for continuation: they are historical and would select completed IDs. Each new notebook explicitly excludes prior case IDs and verifies any accepted resume archive; never accept an output from another precision cohort as a cache hit. Qwen native worker path tested using prior actual archives and static compilation of all 114 substituted scripts, plus 300-second post-setup admission and separate 300-second export reserve. GE and SeFi static compile/selection/invalid-resume tests passed, but native BF16 inference has not been verified. All three notebooks are prepared, not new generation results, and no GPU has been launched. Check actual quota, hardware and current workload before launch.

### 30 Dec 2026 — increased Kaggle quota and same-precision protected continuation
The live account displayed a successful existing Colab entitlement link and increased weekly GPU limit to 45h, with 15h07 available at the check. No active GPU events were present before the next Qwen launch. Qwen T13–T50 future-only continuation subsequently completed all 38, bringing total actual50/50; GPU stopped and remaining quota verified12h43. These additional prepared routes require fresh quota/hardware and do not launch independently:
- [GE-Sim G02 exact FP32 dual-T4 six remaining](ge-sim-v2/g02-fp32-dual-t4-remaining-six/README.md): original successful phase scripts byte-identical; exclude 01/04/07/09, eligible 02/03/05/06/08/10 only; 35-minute admission guard, verified-ID per-case archive. Source/static tests passed, no new inference.
- [SeFi 5B RL FP32 dual-T4 quota-bounded T02–T50](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/README.md): same exact original FP32 route, skip T01, guard ≥35 minutes/case plus 20-minute setup and separate 20-minute export buffers. User-controlled remaining-time budget and maximum new cases, per-case original archives. Static tests passed; no new inference. Use only after Qwen and GE sessions explicitly stopped and fresh quota is verified.

### Qwen Turbo complete — 50/50 original results (30 Dec 2026 IST)

[Complete 50-case, six-model inline comparison](qwen21-turbo-dual-t4-actual-t13-t50/README.md) contains all 300 actual inline matched originals across six models (50 Qwen and 250 existing references) and 38 new phase audit records. All85 new paths were independently fetched and verified against exact local blob hashes. Actual T13–50 used original weights, seed42 1024² eight official sampler sigmas CFG1, experimental FP16 TE/DiT across actual dual T4 with original FP32 VAE. 38 new images all decoded without model error; technical generation completion is distinct from visual fidelity (36 full / 11 partial / 3 fail over50). Qwen met five of six target-text legibility requests (T45 extra tiny pseudo-copy; T19 occluded title); this is not directly comparable to DWD 4/6 under the no-stray-text criterion; sole six-way preferences were 9B10, DWD4, Qwen3, DreamLite Base2, 4B1; 30 tied. Qwen uniquely met exact block-order T26. New38 mean core48.437s (47.648–48.812), isolated process203.220s (191.602–276.824), actual session8503.607s. All original PNG/embedding/latent/hash/finite-step and model-parallel calls verified; GPU stopped and fresh quota12h43 (32:17/45h used). No claim that all prompts passed, no editing claim, no native BF16 inference. Next: GE G02 six cases remaining, then SeFi quota-bounded continuation.

### GE-Sim G02 first continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-02 hangtowel ep000019 adds 75 genuine 512×384 camera images and a native 25-frame silent 1536×384 combined video to four prior scenarios, total 5/10. Actual phase1 1559.985s, phase2 80.544s (1640.529s total); encode+denoise1498.005s, native view-sliced FP32 VAE decode63.543s. Original artifact manifest, raw/latent and exact action/state hashes, 20 finite callbacks and native dimensions verified. Report shows manually inspected task-only nonidentifying crops; unchanged originals remain private. No completed task/realtime claim. G02-03 active, five remaining; do not launch a competing session or repeat G02-02. Resume using the verified current continuation archive, not a fresh eligible-six run.

### GE-Sim G02 second continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-03 hangtowel ep000020 adds 75 genuine native 512×384 camera images and a 25-frame silent combined video, total **6/10** bounded scenarios (450 actual camera images/six silent clips). Phase1 1538.544s, phase2 80.421s, total1618.965s; encode+denoise1492.604s, FP32 native VAE decode63.578s. Exact original action/state first25 source rows, raw/source hashes and20 finite callbacks verified; prior G02-02 archive unchanged. Target motion approaches yellow towel, no completed grasp/hang. Public task-only nonidentifying preview; private unchanged original preserved. G02-05 active; remaining four 05/06/08/10. No rerun of 02/03 or prior four; no physical task, full-episode or realtime assertion.


### GE-Sim G02 third continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-05 pickfruit ep000028 adds 75 actual native 512×384 camera JPEGs and the 25-frame silent multiview clip, **7/10** overall (525 actual images, seven clips). Phase1 1543.844s, phase2 81.581s, total1625.424s; encode+denoise1497.381s, view-sliced native FP32 VAE decode63.651s. Exact recorded first25 actions and states, original hashes, 20 finite callbacks and prior case immutability verified. Basket/fruits/table layout remains recognizable; right gripper advances toward pink fruit, wrist views change; no demonstrated grasp or placement. Public task-only nonidentifying crop, unchanged originals privately preserved. G02-06 active; remaining 06/08/10. No repeat, full-episode/task completion or realtime claim.


### GE-Sim G02 fourth continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-06 pickfruit ep000040 adds 75 actual native 512×384 camera JPEGs and a 25-frame silent multiview clip, **8/10** overall (600 actual images, eight clips). Phase1 1546.993s, phase2 80.381s, total1627.374s; encode+denoise1498.370s, view-sliced native FP32 VAE decode63.470s. Exact recorded first25 actions and states, original hashes, 20 finite callbacks and prior case immutability verified. Basket, dish, bowl and fruits remain visually stable; right gripper approaches yellow fruit, wrist views pan; no clear grasp, lift or placement. Public task-only nonidentifying crop, unchanged originals privately preserved. G02-08 active; remaining 08/10. No repeat, full-episode/task completion or realtime claim.


### GE-Sim G02 fifth continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-08 pourwater ep000020 adds 75 actual native 512×384 camera JPEGs and a 25-frame silent multiview clip, **9/10** overall (675 actual images, nine clips). Phase1 1543.627s, phase2 80.916s, total1624.543s; encode+denoise1496.902s, view-sliced native FP32 VAE decode63.902s. Exact recorded first25 actions and states, original hashes, 20 finite callbacks and prior case immutability verified. Two cups and table remain coherent, right gripper approaches the dark-liquid cup; no lift or actual pour in this clip. Public task-only nonidentifying crop, unchanged originals privately preserved; action/state binary arrays retained privately, with exact hashes/shapes and verification in public report. G02-10 active, final case. No repeat, full-episode/task completion or realtime claim.


### GE-Sim G02 final verified completion (30 Dec 2026 IST)

[Final actual FP32 continuation report](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): **10/10 canonical bounded first-chunk scenarios complete**. G02-10 pulldrawer ep000032 adds 75 actual native 512×384 camera JPEGs and the final 25-frame silent multiview clip. Total 750 camera frames, ten clips, 200 finite callbacks, all source action/state rows verified; previous four unrepeated and six continuation ZIPs exact. Final phase1 1540.870s, phase2 80.008s, total1620.878s; encode+denoise1494.088s, VAE63.513s. Six new case mean1626.286s (~27.105 min/case), prior four mean1502.037s; overall approximate1576.586s. Initial lower drawer already open; left gripper approaches knobs/lip but no completed pull. The ten short recorded-motion chunks are NOT full task success, full episodes, or real-time. Public reviewed task-only crop, exact original assets retained privately (including opaque action/state arrays for last two). GPU OFF verified after archive, global active events zero, 35:14/45h used and 9h46m remaining. SeFi 5B RL continuation authorized as sole next run, 576-minute conservative budget, 15 new cases maximum, actual T01 immutable and excluded; no new SeFi result claimed yet.


### SeFi 5B RL exact FP32 continuation T02 (30 Dec 2026 IST)

[Actual seven-model matched continuation report](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **2/50 verified** original SeFi images, T01 lion unchanged and T02 tiger newly completed. Native 1024², seed42, 50 steps CFG4, exact original FP32 separate encoder/DiT dual T4 and CPU FP32 VAE, no BF16 capability claim. T02 inference1536.010s (25m36s), 100/100 actual calls on both cards (534.408/931.592s), transfer0.740s, allocation peaks11.548/11.326 decimal GB. Original SHA256 256e25fc3580938632e988dda0ae79b6ca8cdce33e145898efb73a776228fd3a. Full original archive independently verified, 16 finite embeddings and immutable T01; latent guards recorded, raw latents not persisted. T02 tiger coherent realistic portrait, no sole preference on matched prompt across strong comparators. 14 actual inline originals across two prompts; two SeFi prompts fully matched, no claim for remaining48. T03 currently active, no competing GPU. Prior T01 preserved.


### SeFi 5B RL exact FP32 continuation T03 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **3/50** actual original images, T01/T02 preserved, T03 “lion and tiger” native RGB1024², seed42,50 steps CFG4. Exact FP32 staged dual T4 and CPU FP32 VAE. Actual1546.146s,100/100 calls, GPU0/1 539.077/937.125s, transfer0.738s, peak allocated11.548/11.326GB. Original SHA256 eb2a7b4bd9fefc060809364309139b30055990eaeb197a406dbabf2e2f1d6816. Full validator PASS prior originals immutable,16 finite embeddings private, no failures. New two mean1541.078s. Both animals distinct and photorealistic; tie SeFi/FLUX2-4B/DWD; Qwen misses lion, 9B lion tiger-like, DreamLite stylistic artifacts. 21 inline actual originals across three prompts, SeFi full3/3. User chose remain exact Kaggle FP32, no settings change. T04 active,47 remaining, no competing session.


### SeFi 5B RL exact FP32 continuation T04 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **4/50** original images, T01–T03 preserved, T04 “lion fighting tiger” RGB1024², seed42,50 steps CFG4, original FP32 two T4s/CPU FP32 VAE. Actual1544.218s, GPU0/1 540.321/934.290s,100/100 calls, transfer0.738s, peak allocated11.548/11.326GB; three new mean1542.124s. Native SHA256 57190a304ae2020c6932e1ed4fb3d27525c7c7bfe54b52be0ce09e882ed2b2dd. Exact full validator PASS previous originals,16 finite embeddings private; no errors. SeFi sole preference T04: distinct non-striped maned lion/tiger snarling touching paws and kicked dust; Qwen two tigers, FLUX4/9 and DWD lion has tiger stripes, DreamLite less clear physical contact. Four SeFi full matches, one sole preference and three ties; 28 inline originals. T05 active,46 remaining.

### SeFi 5B RL exact FP32 continuation T05 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **5/50** original images; prior T01–T04 unchanged. T05 “lion at train station” native RGB1024², seed42,50 steps CFG4, original FP32 staged dual T4 and CPU FP32 VAE. Actual1545.231s, GPU0/1 540.243/935.073s,100/100 calls, transfer0.738s, allocated peaks11.548/11.326GB. New four mean1542.901s. Original SHA256 3aa5b8cafe5e3d53db3a66bc2e547efe747f618bf2d214ce20a7a4f751f9eb1b. Full validator independently passed, prior originals immutable and 16 finite embeddings privately preserved; zero failed. Natural standing lion clearly on a train platform with tracks, train, roof and distant commuters. Tie SeFi/DWD; FLUX2 4B/9B also faithful, Qwen omitted station, DreamLite stylized. SeFi five full matches, one sole preference/four ties. 35 inline actual originals. T06 active;45 remaining. Report commit 8bf0443e4948165114d503818f3ce76ae5c152e6.

### SeFi 5B RL exact FP32 continuation T06 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **6/50** exact originals, T01–T05 unchanged. T06 “mountain,” native RGB1024², seed42,50 steps CFG4, exact original staged FP32 dual T4 / CPU FP32 VAE. Actual1542.619s, GPU0/1 538.770/933.664s,100/100 calls, transfer0.738s, peak allocated11.548/11.326GB. Five new mean1542.845s. Native SHA256 16d73d000163ebd9e17bfd698524697becb413b64c9375b5f6c63af0b260a2a7. Independent validator PASS prior exact originals and 16 privately held finite embeddings, zero failures. Mountain is full prompt match: dominant jagged gray peak, forest and grass, natural rock detail. All seven models meet the simple prompt, no sole winner. SeFi 6/6 full, one sole preference and five ties. 42 inline originals; report commit 2ac0ba85062f2a9b9024b0b1473d2f4719f445cc. T07 active,44 remaining.

### SeFi 5B RL exact FP32 continuation T07 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **7/50** exact originals, T01–T06 unchanged. T07 “coffee shop,” native RGB1024², seed42,50 steps CFG4, exact FP32 staged dual T4 / CPU FP32 VAE. Actual1545.257s, GPU0/1 539.292/935.494s,100/100 calls, transfer0.738s, allocation peaks11.548/11.326GB. Six new mean1543.247s. Original SHA256 68bfc322e8d2e960bd2ae57a2c841af24b096ad2f6d570710395c0a30115fcde. Independent validator PASS prior originals,16 privately held finite embeddings; zero failures. Coffee shop clearly recognizable; malformed prominent COFEROFE sign a notable quality artifact, though no exact text was requested. FLUX2 4B/9B/DWD tie for preference, SeFi not preferred in T07. Qwen cup-only partial, DreamLite malformed signs. SeFi full7/7 literal, one sole preference and five competitive ties involving SeFi, one tie among other models. 49 inline actual originals; report commit 20a88e2eedd824ad91bc971cbcbd68e4faa207c1. T08 active,43 remaining.

### SeFi 5B RL exact FP32 continuation T08 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **8/50** exact originals, T01–T07 unchanged. T08 “city street,” native RGB1024², seed42,50 steps CFG4, unchanged staged FP32 dual T4 / CPU FP32 VAE. Actual1542.429s, GPU0/1 539.834/933.078s,100/100 calls, transfer0.738s, peak allocated11.548/11.326GB. Seven new mean1543.130s. Native SHA256 174128f81ac3d4ad137d3f81b773dabac587a5f794a582e33acc7615e71fefd4. Independent validator PASS prior exact originals,16 private finite embeddings, zero failures. Coherent downtown street, brick/stone façades, sidewalks with pedestrians and cars. All seven depict valid city streets; tie among strongest SeFi, FLUX2 4B/9B, DWD and Qwen; DreamLite more stylized. SeFi literal8/8, one sole preference and six competitive ties including SeFi, one tie among other models. 56 inline originals; report commit 49d7ee4d6506ca5783da2082dbad2713f7d65c5d. T09 active,42 remaining.

### SeFi 5B RL exact FP32 continuation T09 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **9/50** originals, T01–T08 unchanged. T09 “robot,” native RGB1024² seed42,50 steps CFG4, exact FP32 dual T4 / CPU FP32 VAE. Actual1544.730s GPU0/1 540.084/934.670s 100/100 calls transfer0.739s, peak allocated11.548/11.326GB. Eight new mean1543.330s; 41 remaining ~17.6h inference alone. Native SHA256 c5daf2969abcccaca022bd041aaf2cd1416c95073a5177af30665c737b6ecfc4. Independent validator PASS exact prior originals and16 privately held finite embeddings; zero failures. SeFi detailed metallic android, Qwen front exposed mechanics, FLUX2 4B/9B/DWD full-body and DreamLite stylized; all seven valid, tie without requested style/framing. SeFi literal9/9, one sole preference, seven competitive ties, one other-model tie. 63 inline originals; report commit 538d063ae06e55ac75c87d2f49bc6cf15ea48932. T10 active,41 remaining.

### SeFi 5B RL exact FP32 continuation T10 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **10/50** originals, T01–T09 unchanged. T10 “red sports car,” native RGB1024² seed42,50 steps CFG4, exact staged FP32 dual T4 / CPU FP32 VAE. Actual1545.768s GPU0/1 539.021/937.051s 100/100 calls transfer0.738s, allocation peaks11.548/11.326GB. Nine new mean1543.601s, remaining40 require~17.2h inference alone. Native SHA256 44ade7c0b4acb28360f4b308748e8414acd82b0723f6e2b3ab7dc9fe304fb91c. Independent validator PASS prior exact originals and16 finite private embeddings; zero failures. All seven depict red sports cars; SeFi, Qwen, FLUX2 4B/9B and DWD convincing images, SeFi clean framing/reflections, 9B malformed background sign, DreamLite less detailed/cropped. Tie among strongest. SeFi literal10/10, one sole preference, eight competitive ties and one other-model tie. 70 inline originals, report commit 31935c205514fe44c6d6eacf720c7ce7e31053c5. T11 active,40 remaining.

### SeFi 5B RL exact FP32 continuation T11 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **11/50** original outputs, T01–T10 unchanged. T11 “two elephants,” RGB1024² seed42,50 steps CFG4, unchanged staged FP32 dual T4 / CPU FP32 VAE. Actual1547.336s, GPU0/1 540.284/937.101s,100/100 calls transfer0.738s, allocation peaks11.548/11.326GB. Ten new mean1543.974s; remaining39 ~16.7h inference alone. Original SHA256 143d741c8d25d8f802441c14c3571bf9b2dee62a217487cbd33b4a82e9883cce. Independent validator PASS prior exact originals,16 private finite embeddings; zero failures. SeFi close pair distinct trunks/tusks and detailed skin; Qwen larger/smaller pair; FLUX/DWD wider convincing pairs. All seven exact count, DreamLite Mobile exaggerated segmented trunk, Base apparent extra tusk. Tie strongest including SeFi. SeFi 11/11 literal, one sole preference, nine competitive ties, one other-model tie. 77 inline originals, report commit 4c94b8d70f07ae6e51272ba948891128ada0e203. T12 active,39 remaining.

### SeFi 5B RL exact FP32 continuation T12 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **12/50** exact originals, T01–T11 unchanged. T12 “dragon,” RGB1024² seed42,50 steps CFG4, original staged FP32 dual T4 / CPU FP32 VAE. Actual1548.555s GPU0/1 540.559/937.670s,100/100 calls transfer0.738s; peak allocated11.548/11.326GB. Eleven new mean1544.391s, remaining38~16.3h inference. Original SHA256 56790df3459c979e74edf5c0b201c2238fdf6d3594b0dd7bf5b522b84eaf2afc. Independent validator PASS prior originals,16 finite private embeddings, zero generation failures. SeFi cinematic dark winged dragon, scales/horns/sunset; other models fantasy or stylized dragon, all match generic input. Tie. SeFi full12/12,1 sole preference,10 competitive ties including SeFi,1 other-model tie. 84 inline originals; report commit20c4d63fce76a1e6cea674998f0f436ac3d61b0c. **User directed pause at 23:52 IST** for targeted FP16 overflow investigation first, FP32 pipeline fallback; T13 not completed, no new diagnostic result yet. Do not repeat verified cases or overwrite this FP32 cohort.


### 31 Dec 2026 IST — SeFi 5B RL exact FP16 diagnostic (Option 2)

[Actual targeted overflow report](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/OPTION2_ACTUAL_FP16_DIAGNOSTIC.md). Same original T02 FP32 conditioning/noise/solver/VAE, experimental FP16 DiT on T4 GPU 0; two GPUs detected. Corrected checkpoint family issue and actual first conditional forward revealed 622 saturated block-5 text values; targeted functional trace identified `backbone.transformer_blocks.5::aten.mul.Tensor` (context FF gate multiplication), 601 nonfinite values, before official FP16 clipping. No safe leaf-only correction established; no mixed output. Original FP32 status stays **12/50, 38 remaining**. GPU stopped/accelerator None/global zero, 40:31/45h last quota. Next: Option 3 exact FP32 stage overlap with a separate T02 calibration, no sequential rerun and no new result until parity/overlap verified.


### 31 Dec 2026 IST — SeFi 5B RL Option 3 exact FP32 pipeline accepted

[Actual FP32 pipeline and exact PNG parity](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/OPTION3_ACTUAL_FP32_PIPELINE.md). T02 isolated calibration generated all 50 pairs/100 forwards; both first-step branch tensors byte-identical. Actual 1149.700s paired denoise wall, 246.609s strict event-measured overlap, all50 pairs simultaneous dual-GPU utilization. Math-only CPU VAE scoped retry total net1228.783s (1.25× vs baseline1536.010s) yielded 17 RGB channel differences of magnitude 1; exact saved-latent CPU replay restored original default flags and produced the identical original SHA256 `256e25fc3580938632e988dda0ae79b6ca8cdce33e145898efb73a776228fd3a`, zero RGB differences. Replay load+decode73.951s separate, so exact default-decoder one-pass wall not claimed. Original status **12/50, 38 remaining**; T13/T14 first independent two-lane FP32 continuation launched separately with final latent checkpoints and exact original default CPU decoder flags. No result claimed until native outputs verified.


### 31 December 2026, 06:11 IST — SeFi 5B RL two-lane FP32 actual T13/T14 (14/50)

[Updated actual seven-model matched report](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md) includes 98 original inline images and exact matched prompts. T13 full portrait fidelity, strongest tie SeFi/Qwen/FLUX.2 4B/9B/DWD; T14 partial strict spatial relation (main compass rests on rather than beside map), FLUX.2 9B closest but no strict exact winner. SeFi 13 full/1 partial, 14/50 actual images, 36 remain. One sole preference, 11 competitive ties involving SeFi, one other-model tie, one closest FLUX.2 9B/no strict winner. Original previous 12 remain unchanged. Two independent batch-one FP32 lanes completed 50 steps CFG4 seed42 and both branches per lane matched sequential exactly at steps1 and50. Actual group wall2632.504499s including128.224790s exact reference comparisons; net2504.279709s, effective1252.139855s/image (20m52s), ratio1.226708× versus different-prompt T02 baseline1536.009852s—not a same-prompt latency comparison. Strict measured overlap904.156583s, 1202 dual utilization samples, 200 actual stage calls on each GPU. Native1024² outputs and safe metadata validated; no raw state or embeddings published. Report commit `dc939a6bab09592eea9a5a388281307c1a4556a8`. T15/T16 next with exact prior archive verification and persistent five-step checkpoints; no count until native outputs verified.

### 31 December 2026, 07:08 IST — SeFi 5B RL 16/50 verified; quota-limited next-case preflight stopped

[Seven-model matched comparison, 112 inline original images](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md), commit `8dc1e6086bfd5a1a7ef8c21a0272dfbe3effa329`. T15 modern library and T16 two astronauts are both full matches; T15 strongest tie SeFi/FLUX.2 4B/9B/DWD, T16 strongest tie with those and Qwen. Cumulative 15 full/1 partial; 1 sole preference, 13 competitive ties, 1 other-model tie, 1 closest FLUX.2 9B/no strict winner. Exact native 1024² RGB output hashes T15 `04497a1cb1cf139c1c24f8f02b5a59cf40554619e5c06946be625707b44836d3`, T16 `90d3513957aedee1bee7cce0b72c3672888ba7cb48895366e03b8a8a87190580`. Both lanes completed 50 steps, CFG4, seed42, first/final branches sequential-bit-identical. Group wall 2312.521199s including 112.228491s extra reference calls; net 2200.292708s / 2 = 1100.146354s/image (18m20s); 1.39619× versus historical different-prompt T02, not same-prompt timing. 737.404626s strict measured overlap, 984 simultaneous-utilization samples, 200 actual stage calls per GPU. T01–T14 unchanged. T17 preflight recovered exact cumulative archive before model load, then setup asserted the conservative minimum 32 min single-lane + 20 min setup + 20 min export; remaining quota ~47 min (44:13/45h) cannot meet it. No weight load or new inference, no T17 output; accelerator None and zero Active Events confirmed. **34 remaining, resume T17 when sufficient compute is available.** No public private state or embeddings.


### 1 January 2027 — SeFi 5B RL 18/50 actual verified

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 126 inline actual images spanning 18 exact prompts. T17 white porcelain teapot and two cups on blue cloth full literal; tie SeFi/Qwen/FLUX.2 9B/DWD (4B only one cup). T18 rainy old alley watercolor and umbrellas full literal; Qwen and FLUX.2 9B preferred for coherent umbrella carriers. 17 full/1 partial SeFi, 32 remaining. Source/weight fingerprints unchanged; native original FP32, 50 steps CFG4, seed42, 200 actual stage calls each GPU, 8 exact sampled branch comparisons step1/50, strict measured overlap879.505s, 1177 dual nonzero utilization samples. Group wall2599.810s incl125.186s sampled reference; net2474.624s effective1237.312s/image (20m37s), 1.241409× vs historical different-prompt T02. Exact PNG SHA256 T17 `6277201a7940af5ccf38fd2f226174f0ed9702ef73010d1fbb8ec5b69bbf74b9`, T18 `c3c19f477f02902faacabd01e97f0904217870e76cfa8605be6cc11603344a49`. Prior T01–T16 preserved. T19/T20 in progress; not counted. Strict 311/350 universal benchmark unchanged because first ten SeFi prompts were already complete. No raw private tensors published.


### 1 January 2027 — SeFi 5B RL 20/50 actual verified

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 140 inline actual images spanning 20 exact prompts. T19 exact NIGHT GARDEN / OPEN SATURDAY typography, tie SeFi/FLUX.2 9B, clean original lettering; T20 tropical fruit market full literal, tie SeFi/FLUX.2 4B/9B/DWD. Cumulative 19 full/1 partial, 30 remaining. Same official source/weights, original FP32 50 steps CFG4 seed42, actual200 stage calls each GPU, 8 exact sampled branch comparisons step1/50, strict measured overlap888.065s,1183 dual nonzero samples. Group wall2597.338s incl125.421s reference; net2471.917s effective1235.959s/image (~20m36s), 1.242768× vs historical different-prompt T02. Original PNG SHA256 T19 `ffee71558722131cb91f34048851d795e14519f9e71e213931426805d48b8462`, T20 `e7e04072dcf60fce88ab1b46d9edafaa6f33ae4171c5ec23c9d9391d34f8c3a0`. All previous originals preserved, no raw private tensors published. Strict311/350 unchanged.


### 1 January 2027 — SeFi 5B RL 22/50 actual verified

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 154 inline actual images spanning 22 exact prompts. T21 kingfisher on mossy branch, full literal, strong tie SeFi/Qwen/FLUX.2 4B/9B/DWD; T22 dew-beaded spiderweb between lavender stems and dawn light full literal, strong tie SeFi/FLUX.2 4B/9B/DWD. Cumulative 21 full/1 partial, 28 remaining. Same official source/weights, original FP32 50 steps CFG4 seed42, actual200 stage calls each GPU, 8 exact sampled branch comparisons step1/50, strict measured overlap883.666s,1174 dual nonzero samples. Group wall2606.645s incl125.647s reference; net2480.997s effective1240.499s/image (~20m40s), 1.238220× vs historical different-prompt T02. Original PNG SHA256 T21 `6143d5d80db39ada9391bb9df7e7a5e27d85a803568395cd37f998cbf6406101`, T22 `464d8362cfb69299f8cb4a315f0e9daec4b0cfecdd7ed9a04187b021f3b83ed1`. All previous originals preserved, no raw private tensors published. Strict311/350 unchanged.


### 1 January 2027 — SeFi 5B RL 24/50 actual verified

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 168 inline actual images spanning 24 exact prompts. T23 snow leopard on rocky mountain ridge during snowfall, full literal, strong tie SeFi/Qwen/FLUX.2 9B/DWD; T24 exactly three yellow rubber ducks floating in clear pond, full literal for all seven, FLUX.2 4B/9B/DWD preferred for clearer pond/clean toy contours; SeFi features minor decorative white loops atop ducks. Cumulative 23 full/1 partial, 26 remaining. Same official source/weights, original FP32 50 steps CFG4 seed42, actual200 stage calls each GPU, 8 exact sampled branch comparisons step1/50, strict measured overlap879.895s,1176 dual nonzero samples. Group wall2612.197s incl125.637s reference; net2486.560s effective1243.280s/image (~20m43s), 1.235450× vs historical different-prompt T02. Original PNG SHA256 T23 `896ebe21d3d09c402fc37593c6b79f2717770063952c13ca9bb7f008c198ac36`, T24 `e8dcd72f3705d66aaf2899359749a9231d1659fb8541acf40cf39385cc4ce9b7`. All previous originals preserved, no raw private tensors published. Strict311/350 unchanged.


### 1 January 2027 — SeFi 5B RL 26/50 actual verified

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 182 inline actual images spanning 26 exact prompts. T25 red apple left of green pear, white table/blue wall exact for all seven; tie. T26 literal exact-count failure: SeFi renders six blocks, bottom-to-top red, blue, yellow, green, orange, orange. Qwen Turbo alone renders exactly five in required order; other variants fail count/order. Cumulative 24 full/1 partial/1 failed literal, technical26/50, 24 remaining. Same official source/weights, original FP32 50 steps CFG4 seed42, actual200 stage calls each GPU, 8 exact sampled branch comparisons step1/50, strict measured overlap883.738s,1179 dual nonzero samples. Group wall2619.662s incl125.351s reference; net2494.311s effective1247.156s/image (~20m47s), 1.231611× vs historical different-prompt T02. Original PNG SHA256 T25 `7454ecf1221bcb9cb36c99056902c65aeb6847731e0c579becb1ebc51a1fef4e`, T26 `9ae784c176a9500cea680ba044e47424a886faed176e8d3a7e83e5a73f4b921d`. All previous originals preserved, no raw private tensors published. Strict311/350 unchanged.

### 1 January 2027 — SeFi 5B RL 28/50 actual verified

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 196 inline actual images spanning 28 exact prompts. T27 small blue bicycle/brick wall/one handlebar basket of yellow flowers, strongest SeFi and DWD (DWD's container is itself yellow). T28 glass, orange and slate valid but SeFi and the six comparators appear above half-full; closest FLUX.2 4B/9B and DWD, no strict exact winner. Cumulative 25 full/2 partial/1 failed literal, technical28/50, 22 remaining. Same official weights/source, original FP32 50 steps CFG4 seed42, actual200 stage calls each GPU, 8 exact sampled branch comparisons step1/50, strict overlap885.742s,1174 dual nonzero samples. Group wall2620.289s incl125.310s reference; net2494.979s effective1247.489s/image (~20m47s), 1.231281× vs historical different-prompt T02. Original PNG SHA256 T27 `a338465f7143320124a414056c427f465fdc55adf9113da57e138b12226fd2e8`, T28 `00477d51d5c43662ede77933c3e60e1b8f3024c95645cde5959a0df130734e96`. All previous originals preserved, no raw private tensors published. Strict311/350 unchanged.

### 1 January 2027 — SeFi 5B RL 30/50 actual verified

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 210 inline actual images spanning 30 exact prompts. T29 loaf, ceramic bowl of strawberries, folded linen napkin; strongest SeFi/Qwen/FLUX.2 9B/DWD. T30 watercolor Japanese garden with red bridge, koi and cherry blossoms; strongest SeFi/Qwen/FLUX.2 4B/9B/DWD. Cumulative 27 full/2 partial/1 failed literal, technical30/50, 20 remaining. Same official source/weights and original FP32 50 steps CFG4 seed42, actual200 stage calls each GPU, 8 exact sampled branch comparisons step1/50, strict overlap880.825s,1174 dual nonzero samples. Group wall2632.064s incl125.431s reference; net2506.633s effective1253.316s/image (~20m53s), 1.225556× vs historical different-prompt T02. Original PNG SHA256 T29 `89d1465612b8783857bc7b31aa9a28df83e74c59a67b12365148fe997d132955`, T30 `08ef4772901ffb5ed771f36894196334a3c9f90c6105decfafae9370e450104a`. All previous originals preserved, no raw private tensors published. Strict311/350 unchanged.

### 2 January 2027 — SeFi 5B RL 32/50 actual verified after exact recovery

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 224 inline actual images spanning 32 exact prompts. T31 futuristic glass greenhouse amid desert dunes, strongest SeFi/Qwen/FLUX.2 9B/DWD; Qwen's dome particularly futuristic. T32 isometric pixel-art train station, blue locomotive, small benches and clock tower; all present in SeFi, strongest Qwen/FLUX.2 4B/9B for complete framing. Cumulative 29 full/2 partial/1 failed literal, technical32/50, 18 remaining. Exact saved step35 → step36 recovery, same official source/weights FP32 50 steps CFG4 seed42; actual200 stage calls each GPU, all12 sampled branch comparisons exact at 1/36/50, strict overlap856.577s,1137 dual nonzero samples. Resumed wall948.119s incl122.756s reference; net825.363s effective412.681s/image resumed portion only (not full benchmark); full denoise trace2289.305s, prior trace1616.742s. Original PNG SHA256 T31 `289b5c21784b15ab1c7836a73b361a40a02815db9d4196da1616c315fa72aaf8`, T32 `e70ac7e92c20ee76b575b0068f14f57aa3437d467117b368b6dd8e0aabba3e24`. All prior T13–30 PNG/result files verified byte-identical to previous archive and earlier outputs preserved, no raw private tensors published. Strict311/350 unchanged.

### 2 January 2027 — SeFi 5B RL 34/50 actual verified

[Seven-model matched original continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): 238 inline actual images spanning 34 exact prompts. T33 claymation miniature cafe kitchen, steaming kettle, mugs and shelves; strongest SeFi/FLUX.2 4B/9B/DWD. T34 monochrome pencil sketch of Victorian streetlamp beside park bench; strongest SeFi/Qwen/FLUX.2 4B/9B/DWD. Cumulative 31 full/2 partial/1 failed literal, technical34/50, 16 remaining. Full independent pair, same official source/weights FP32 50 steps CFG4 seed42; actual200 stage calls each GPU, 8 sampled exact branch comparisons at 1/50, strict overlap825.618s,1100 dual nonzero samples. Full wall2680.188s incl118.022s reference, net2562.165s effective1281.083s/image, 1.198994× vs different-prompt T02 reference. Native original SHA256 T33 `0e37961774b503dc381c20aeeb99b0f26b0561a7fd54222c340cd94ebf845a55`, T34 `fc138eb4159d8efcf3db8c7ba6268f3b2eb7af61cd9a596f2df968c88f26f01a`. Prior T13–32 PNGs byte-identical to previous archive; all older published outputs/results preserved, no raw private tensors published. Strict311/350 unchanged.
