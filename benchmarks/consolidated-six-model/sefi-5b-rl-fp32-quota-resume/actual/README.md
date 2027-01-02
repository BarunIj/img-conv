# SeFi-Image 5B RL — matched FP32 dual-T4 continuation (actual progress)

**34/50 actual original images verified (T01–T12 immutable, T13–T34 cooperative FP32 lanes); 16 not yet generated.** No unfinished case is counted. No synthetic replacement, reduction in steps, or duplicate T01 generation. The previous [T01 actual report](../../sefi-5b-rl-fp32-two-process-actual/README.md) and [prepared quota-guarded notebook](../README.md) retain their historical scope. This page records verified incremental results only.

## Exact configuration and scope

- [Official gated checkpoint](https://huggingface.co/SeFi-Image/SeFi-Image-5B-RL), immutable revision `4e1fbe9162c68f434aa505fcd1395902c798be72`; [author source revision](https://github.com/jmliu206/SeFi-Image/tree/f5d85ef656b974a25f2e45fce4a17a3eeeea7eef). Original BF16-stored model expanded to FP32: separate FP32 Qwen text phase distributed across two Tesla T4s, then split FP32 DiT with efficient-only SDPA, CPU FP32 VAE. No native BF16 claim. T4 (SM7.5) lacks native BF16 support. The two GPUs have separate 15,360 MiB each; they are not treated as one pooled GPU. Exact split cut 4, original weight ledger and source patch hashes verified.
- T2I, exact original canonical prompts, **seed 42, 1024×1024 RGB, 50 original scheduler steps, CFG4.0, timestep shift alpha0.3 and delta-t0.1**. Torch 2.11.0+cu130, Diffusers 0.43.0, Transformers 5.27.1. No reference image required.
- Historical sequential continuation launch: 9h46m actual quota remaining; guarded budget 576 minutes, 35 minutes per admitted case, 20 + 20 minute reserves, up to 15 new cases, T02–T16. This is an admission cap, not a guarantee of successful output. The 16 original text embeddings (15 planned positives + blank) are precomputed, not 16 output images. No concurrent GPU workload; original T01 was restored and skipped.
- Historical T01–T12 verified aggregate SHA-256 `7c55037e55e2d99d884cd80b7f5b66d01bd0160cbc86adbf0b3682a954e0031d` (488,859,057 bytes, 70 members). CRC verified; T01–T11 original PNG/result pairs are byte-identical to previous cumulative SHA `3b7c928962628764ac9d4f72662bb6cdec87a963a5d88dc85f25201d8f81883c`. Both prior T01 original PNG and exact result bytes match the original 60,492,260-byte archive SHA `5beabf30ac9b409dcd01ba8a12272b2e1e2d4f567a2d3aa03d73aa86606614bc`. Full aggregate and embeddings are preserved privately; no model weights, raw conditioning tensors or credentials redistributed. The intermediate archive does not contain final phase scripts; original recorded source hashes and prior immutable source were checked.

## Actual measurements

| ID | Exact prompt | Result | Inference seconds (50 steps and CPU VAE, precomputed text) | DiT calls CUDA0 / CUDA1 | Visual fidelity | Comparative preference |
|---|---|---|---:|---:|---|---|
| T01 (previous session, unchanged) | lion | 1024² RGB | 1595.864 | 100 / 100 | Full | Tie |
| T02 (new) | tiger | 1024² RGB | 1536.010 | 100 / 100 | Full | Tie |
| T03 (new) | lion and tiger | 1024² RGB | 1546.146 | 100 / 100 | Full | Tie |
| T04 (new) | lion fighting tiger | 1024² RGB | 1544.218 | 100 / 100 | Full | SeFi |
| T05 (new) | lion at train station | 1024² RGB | 1545.231 | 100 / 100 | Full | Tie |
| T06 (new) | mountain | 1024² RGB | 1542.619 | 100 / 100 | Full | Tie |
| T07 (new) | coffee shop | 1024² RGB | 1545.257 | 100 / 100 | Full (sign artifact) | Tie: FLUX.2 4B/9B, DWD |
| T08 (new) | city street | 1024² RGB | 1542.429 | 100 / 100 | Full | Tie |
| T09 (new) | robot | 1024² RGB | 1544.730 | 100 / 100 | Full | Tie |
| T10 (new) | red sports car | 1024² RGB | 1545.768 | 100 / 100 | Full | Tie |
| T11 (new) | two elephants | 1024² RGB | 1547.336 | 100 / 100 | Full | Tie |
| T12 (new) | dragon | 1024² RGB | 1548.555 | 100 / 100 | Full | Tie |
| T13 (cooperative FP32) | Portrait photograph of a woman with curly hair wearing a green jacket in soft window light | 1024² RGB | **1252.140 effective pair average** | 100 / 100 | Full | Tie |
| T14 (cooperative FP32) | A brass compass beside an antique map on a walnut desk | 1024² RGB | **1252.140 effective pair average** | 100 / 100 | Partial (foreground compass on map) | FLUX.2 9B closest; no strict exact winner |
| T15 (cooperative FP32) | An empty modern library with sweeping wooden staircases and natural light | 1024² RGB | **1100.146 effective pair average** | 100 / 100 | Full | Tie |
| T16 (cooperative FP32) | A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet | 1024² RGB | **1100.146 effective pair average** | 100 / 100 | Full | Tie |
| T17 (cooperative FP32) | A white porcelain teapot and two cups on a blue linen cloth | 1024² RGB | **1237.312 effective pair average** | 100 / 100 | Full | Tie: SeFi/Qwen/FLUX.2 9B/DWD |
| T18 (cooperative FP32) | A watercolor painting of a rainy old city alley with umbrellas | 1024² RGB | **1237.312 effective pair average** | 100 / 100 | Full | Tie: Qwen/FLUX.2 9B |
| T19 (cooperative FP32) | A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY" | 1024² RGB | **1235.959 effective pair average** | 100 / 100 | Full | Tie: SeFi/FLUX.2 9B |
| T20 (cooperative FP32) | A colorful tropical fruit market with pineapples, mangoes and baskets of oranges | 1024² RGB | **1235.959 effective pair average** | 100 / 100 | Full | Tie: SeFi/FLUX.2 4B/9B/DWD |
| T21 (cooperative FP32) | A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage | 1024² RGB | **1240.499 effective pair average** | 100 / 100 | Full | Tie: SeFi/Qwen/FLUX.2 4B/9B/DWD |
| T22 (cooperative FP32) | A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light | 1024² RGB | **1240.499 effective pair average** | 100 / 100 | Full | Tie: SeFi/FLUX.2 4B/9B/DWD |
| T23 (cooperative FP32) | A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible | 1024² RGB | **1243.280 effective pair average** | 100 / 100 | Full | Tie: SeFi/Qwen/FLUX.2 9B/DWD |
| T24 (cooperative FP32) | Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks | 1024² RGB | **1243.280 effective pair average** | 100 / 100 | Full | Tie: FLUX.2 4B/9B/DWD |
| T25 (cooperative FP32) | A red apple on the left of a green pear, both on a plain white table against a blue wall | 1024² RGB | **1247.156 effective pair average** | 100 / 100 | Full | Tie: all seven |
| T26 (cooperative FP32) | Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange | 1024² RGB | **1247.156 effective pair average** | 100 / 100 | Failed (six blocks; duplicate orange) | Qwen Turbo |
| T27 (cooperative FP32) | A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars | 1024² RGB | **1247.489 effective pair average** | 100 / 100 | Full (yellow flowers in handlebar basket) | Tie: SeFi/DWD |
| T28 (cooperative FP32) | A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface | 1024² RGB | **1247.489 effective pair average** | 100 / 100 | Partial (water above halfway) | Closest tie: FLUX.2 4B/9B, DWD; no strict exact winner |
| T29 (cooperative FP32) | A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin | 1024² RGB | **1253.316 effective pair average** | 100 / 100 | Full | Tie: SeFi/Qwen/FLUX.2 9B/DWD |
| T30 (cooperative FP32) | A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms | 1024² RGB | **1253.316 effective pair average** | 100 / 100 | Full | Tie: SeFi/Qwen/FLUX.2 4B/9B/DWD |
| T31 (recovered cooperative FP32) | A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes | 1024² RGB | **412.681 resumed portion only** (not full inference) | 100 / 100 | Full | Tie: SeFi/Qwen/FLUX.2 9B/DWD |
| T32 (recovered cooperative FP32) | An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower | 1024² RGB | **412.681 resumed portion only** (not full inference) | 100 / 100 | Full | Tie: Qwen/FLUX.2 4B/9B |
| T33 (cooperative FP32) | A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves | 1024² RGB | **1281.083 effective pair average** | 100 / 100 | Full | Tie: SeFi/FLUX.2 4B/9B/DWD |
| T34 (cooperative FP32) | A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench | 1024² RGB | **1281.083 effective pair average** | 100 / 100 | Full | Tie: SeFi/Qwen/FLUX.2 4B/9B/DWD |

T02 actual DiT GPU0 time 534.408s, GPU1 time 931.592s, transfer 0.740s, peak allocated 11,548,224,000 / 11,326,477,312 bytes, peak reserved 12,087,984,128 / 11,746,148,352 bytes. Actual text phase executes 17 / 19 decoder layers on respective T4s; positive Tiger encoding 6.527s, blank 2.340s. Both GPUs in both phases passed full-shape FP32 efficient SDPA parity ([1,26,5120,128], max abs difference 1.825392246e−7). Validation checks 16 prompt/blank safetensors exact hash, shape [1,1024,7680], finite FP32; original latent finite guards run in the model but latent tensors are not persisted, so no fabricated offline latent test. The actual call telemetry confirms model parallelism, not two copies or 2× speed.

T03 actual DiT GPU0 time 539.077s, GPU1 937.125s, transfer 0.738s; allocated and reserved peaks unchanged. Positive T03 text encoding 2.227s. T04 actual DiT GPU0 540.321s, GPU1 934.290s, transfer 0.738s; allocated and reserved peaks unchanged, text encoding 2.225s. T05 actual DiT GPU0 540.243s, GPU1 935.073s, transfer 0.738s; allocated and reserved peaks unchanged, text encoding 2.242s. T06 actual DiT GPU0 538.770s, GPU1 933.664s, transfer 0.738s; allocated and reserved peaks unchanged, text encoding 2.257s. T07 actual DiT GPU0 539.292s, GPU1 935.494s, transfer 0.738s; allocated and reserved peaks unchanged, text encoding 2.269s. T08 actual DiT GPU0 539.834s, GPU1 933.078s, transfer 0.738s; allocated and reserved peaks unchanged, text encoding 2.274s. T09 actual DiT GPU0 540.084s, GPU1 934.670s, transfer 0.739s; allocated and reserved peaks unchanged, text encoding 2.277s. T10 actual DiT GPU0 539.021s, GPU1 937.051s, transfer 0.738s; allocated and reserved peaks unchanged, text encoding 2.302s. T11 actual DiT GPU0 540.284s, GPU1 937.101s, transfer 0.738s; allocated and reserved peaks unchanged, text encoding 2.284s. T12 actual DiT GPU0 540.559s, GPU1 937.670s, transfer 0.738s; allocated and reserved peaks unchanged, text encoding 2.293s. Historical sequential continuation mean **1544.391s (~25m44s)** on eleven samples; T01 was ~26m36s in a separate session. These inference timings exclude dependency and weight loading, precomputed text or export. Do not equate different model timing boundaries, steps, precision and hardware. The sequential T01–T12 timing cohort is kept separate from both actual cooperative pair groups below. At that historical T16 checkpoint, T17–T50 remained unverified. The then 34 remaining cases would be ~14.6h at the historical sequential rate; extrapolation from the two validated cooperative groups (mean effective 1176.143 s/image) is about 11.1h, excluding setup and reference checks; neither estimate is a guarantee.

## Cooperative original FP32 paired continuation (T13/T14, V4 actual)

The original source 50-step CFG4, FP32 solver, FP32 Qwen conditioning and CPU FP32 VAE are preserved; no native BF16 or mixed FP16 claim. Both independent prompt lanes use the same split cut4 and original source weights across two Tesla T4s. There is no second model copy or batched image-model call. Stages overlap across distinct lane/branch microbatches, then the unchanged per-image solver updates. At steps 1 and 50, conditional and unconditional branches for both lanes matched the retained sequential reference **exactly** (8 comparisons, max abs 0). This is sampled first/final parity, not proof of every intermediate sequential step. The complete 50-step trace has 200 stage A calls and 200 stage B calls, 100 per GPU per image, plus 8 separate sequential reference forwards. The original default CPU attention decode flags were restored before the final native PNGs, with recorded prior T02 byte-parity gate.

| Group-only metric | Measured |
|---|---:|
| Two-case full group wall including reference | 2632.504 s |
| Extra reference checks | 128.225 s |
| Wall excluding extra reference checks | 2504.280 s |
| Effective wall / image (not single-case latency) | **1252.140 s** |
| Core paired pipeline wall | 2346.709 s |
| CUDA0 / CUDA1 actual stage event sums | 1198.537 / 2052.329 s |
| Positive summed event minus wall overlap lower bound | 904.157 s |
| Both-device nonzero utilization samples | 1202 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Versus the historical T02 1536.010 s sequential reference, the effective paired throughput is **1.2267× (~18.48% lower seconds per image)**; this is a cross-prompt, different timing-cohort comparison, not a same-prompt benchmark or a claimed 1.23× single-image latency improvement. The two actual outputs are from a separate private archive SHA-256 `7939b6cbea1387409fcaf3304da78f702015f2b226b01855d41af69eff1b6aaa` (10,893,946 bytes, 28 members; CRC verified). The existing T01–T12 images/results are untouched. No private latent or embeddings are published. [Independent safe validation summary](evidence/T13_T14_V4_independent_validation.json).

## Cooperative original FP32 paired continuation (T15/T16, V4 actual)

A second actual group used the same original FP32 checkpoint, independent lanes, split cut4 on Tesla T4×2, FP32 conditioning/solver and default CPU FP32 decoder. It completed 50 consecutive solver steps, 200 branch forwards, 200 stage calls per GPU and 8 extra independent sequential reference forwards. Both CFG branches for both lanes at steps 1 and 50 matched exactly (8 comparisons, max abs 0). The sampled parity does not establish full intermediate sequential parity. Prior T13/T14 original output/result and final checkpoint files were independently compared byte-for-byte (eight files unchanged); the private final states are not published.

| Group-only metric | Measured |
|---|---:|
| Two-case full group wall including reference | 2312.521 s |
| Extra reference checks | 112.228 s |
| Wall excluding extra reference checks | 2200.293 s |
| Effective wall / image (not single-case latency) | **1100.146 s (~18m20s)** |
| Core paired pipeline wall | 2048.664 s |
| CUDA0 / CUDA1 actual stage event sums | 985.545 / 1800.524 s |
| Positive summed event minus wall overlap lower bound | 737.405 s |
| Both-device nonzero utilization samples | 984 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential reference 1536.010s/image gives an observed effective pair throughput ratio **1.39619× (~28.38% fewer seconds/image)**, cross-prompt timing cohort, not same-prompt latency. Two completed cooperative groups mean 1176.143s/image (~19m36s), with reference-check time removed; no claim that every subsequent pair will be as fast. The final private archive SHA-256 `c90660c7b527fd85f31d442713dade05d37f92d8c380d68c8c943a3d69483a5e` (17,448,969 bytes, 39 members; CRC checked) contains four completed V4 cases; prior T01–T12 are untouched. [Independent safe validation summary](evidence/T15_T16_V4_independent_validation.json).

## Cooperative original FP32 paired continuation (T17/T18 actual)

The third completed paired group used the same original FP32 model and official source/weight fingerprint, split cut4 across two Tesla T4s, exact original 50-step CFG4 solver and CPU FP32 VAE. Independent private archive validation compared all 16 prior T13–T16 original PNG/result/final checkpoint files byte-for-byte; T01–T12 remain immutable. All 50 trace steps and 400 stage rows were present, 200 stage calls on each GPU, 8 exact sampled reference branches at steps 1 and 50 (max abs 0), original CPU decoder defaults restored. No full-step sequential parity claim.

| Group-only metric | Measured |
|---|---:|
| Full group wall including reference | 2599.810 s |
| Extra reference checks | 125.186 s |
| Wall excluding extra reference checks | 2474.624 s |
| Effective wall / image (not single-case latency) | **1237.312 s (~20m37s)** |
| Core paired pipeline wall | 2312.292 s |
| CUDA0 / CUDA1 actual stage event sums | 1169.922 / 2021.875 s |
| Strict positive event interval overlap lower bound | 879.505 s |
| Both-device nonzero utilization samples | 1177 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential baseline 1536.010s/image gives **1.241409×** observed effective pair throughput ratio; different prompts, not controlled same-prompt latency. Three completed groups average 1196.533s/image excluding sampled parity checks (~19m57s); actual timing varies. Private cumulative archive SHA256 `a9b306df560e3765299a9005b7bfabac92e0b12b0c407fd667c29a2ce3a64043`, 28,899,403 bytes, 53 members CRC verified; only two completed new native originals are published, not any unfinished T19/T20, raw latent/embedding or private archive. [Independent safe validation summary](evidence/T17_T18_independent_validation.json).

## Cooperative original FP32 paired continuation (T19/T20 actual)

The fourth completed pair used the same original FP32 model, official source/weight fingerprint, split cut4 on two Tesla T4s, 50-step CFG4 solver and CPU FP32 VAE. Independent validation compared all 24 prior T13–T18 original PNG/result/final checkpoint files byte-for-byte; T01–T12 remain immutable. All 50 trace steps, 400 stage rows, 200 stage calls per GPU and 8 sampled exact branch comparisons at steps1/50 (max abs 0) confirmed. No full sequential intermediate parity claim.

| Group-only metric | Measured |
|---|---:|
| Full group wall including reference | 2597.338 s |
| Extra reference checks | 125.421 s |
| Wall excluding extra reference checks | 2471.917 s |
| Effective wall / image (not single-case latency) | **1235.959 s (~20m36s)** |
| Core paired pipeline wall | 2312.029 s |
| CUDA0 / CUDA1 actual stage event sums | 1179.808 / 2020.286 s |
| Strict positive event interval overlap lower bound | 888.065 s |
| Both-device nonzero utilization samples | 1183 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential baseline 1536.010s/image gives **1.242768×** observed effective pair throughput ratio; different prompts, not controlled same-prompt latency. Four completed groups average 1206.389s/image excluding sampled reference checks (~20m06s); actual timings vary. Private cumulative archive SHA256 `2fcef696181671032810ba7d9d937a6991426c76ef61493f9e1bebc2e90341be`, 40,096,845 bytes, 66 CRC-verified members; only two new native originals and safe metadata published, no raw conditioning tensors or checkpoint binaries. [Independent safe validation summary](evidence/T19_T20_independent_validation.json).

## Cooperative original FP32 paired continuation (T21/T22 actual)

The fifth completed pair used the same exact original FP32 and official source/weight fingerprint, split cut4 on two Tesla T4s, 50-step CFG4 solver and CPU FP32 VAE. Independent validation compared all 32 prior T13–T20 original PNG/result/final checkpoint files byte-for-byte; T01–T12 remain immutable. All 50 trace steps and 400 stage rows, 200 stage calls per GPU and 8 sampled exact branch comparisons at steps1/50 (max abs 0) confirmed. No full sequential intermediate parity claim.

| Group-only metric | Measured |
|---|---:|
| Full group wall including reference | 2606.645 s |
| Extra reference checks | 125.647 s |
| Wall excluding extra reference checks | 2480.997 s |
| Effective wall / image (not single-case latency) | **1240.499 s (~20m40s)** |
| Core paired pipeline wall | 2312.165 s |
| CUDA0 / CUDA1 actual stage event sums | 1174.217 / 2021.614 s |
| Strict positive event interval overlap lower bound | 883.666 s |
| Both-device nonzero utilization samples | 1174 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential baseline 1536.010s/image gives **1.238220×** observed effective pair throughput ratio; different prompts, not controlled same-prompt latency. Five completed groups average 1213.211s/image excluding sampled reference checks (~20m13s); actual timings vary. Private cumulative archive SHA256 `24361443b826800c4009ab00c67ae160a11b49afd79fd900b9222a15c736bc97`, 46,754,907 bytes, 74 CRC-verified members; only two new native originals and safe metadata published, no raw conditioning tensors or checkpoint binaries. [Independent safe validation summary](evidence/T21_T22_independent_validation.json).

## Cooperative original FP32 paired continuation (T23/T24 actual)

The sixth completed pair used the same exact original FP32 and official source/weight fingerprint, split cut4 on two Tesla T4s, 50-step CFG4 solver and CPU FP32 VAE. Independent validation compared all 40 prior T13–T22 original PNG/result/final checkpoint files byte-for-byte; T01–T12 remain immutable. All 50 trace steps and 400 stage rows, 200 stage calls per GPU and 8 sampled exact branch comparisons at steps1/50 (max abs 0) confirmed. No full sequential intermediate parity claim.

| Group-only metric | Measured |
|---|---:|
| Full group wall including reference | 2612.197 s |
| Extra reference checks | 125.637 s |
| Wall excluding extra reference checks | 2486.560 s |
| Effective wall / image (not single-case latency) | **1243.280 s (~20m43s)** |
| Core paired pipeline wall | 2310.216 s |
| CUDA0 / CUDA1 actual stage event sums | 1170.138 / 2019.973 s |
| Strict positive event interval overlap lower bound | 879.895 s |
| Both-device nonzero utilization samples | 1176 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential baseline 1536.010s/image gives **1.235450×** observed effective pair throughput ratio; different prompts, not controlled same-prompt latency. Six completed groups average 1218.223s/image excluding sampled reference checks (~20m18s); actual timings vary. Private cumulative archive SHA256 `9fe3e7add09a3183bf5fb5b6751c4245cea6d8b9d25576641f2289d34ab811de`, 62,317,173 bytes, 92 CRC-verified members; only two new native originals and safe metadata published, no raw conditioning tensors or checkpoint binaries. [Independent safe validation summary](evidence/T23_T24_independent_validation.json).

## Cooperative original FP32 paired continuation (T25/T26 actual)

The seventh completed pair used the same exact original FP32 and official source/weight fingerprint, split cut4 on two Tesla T4s, 50-step CFG4 solver and CPU FP32 VAE. Independent validation compared all 48 prior T13–T24 original PNG/result/final checkpoint files byte-for-byte; T01–T12 remain immutable. All 50 trace steps and 400 stage rows, 200 stage calls per GPU and 8 sampled exact branch comparisons at steps1/50 (max abs 0) confirmed. No full sequential intermediate parity claim. T26 technical generation completed but exact count failed.

| Group-only metric | Measured |
|---|---:|
| Full group wall including reference | 2619.662 s |
| Extra reference checks | 125.351 s |
| Wall excluding extra reference checks | 2494.311 s |
| Effective wall / image (not single-case latency) | **1247.156 s (~20m47s)** |
| Core paired pipeline wall | 2312.182 s |
| CUDA0 / CUDA1 actual stage event sums | 1173.945 / 2021.975 s |
| Strict positive event interval overlap lower bound | 883.738 s |
| Both-device nonzero utilization samples | 1179 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential baseline 1536.010s/image gives **1.231611×** observed effective pair throughput ratio; different prompts, not controlled same-prompt latency. Seven completed groups average 1222.356s/image excluding sampled reference checks (~20m22s); actual timings vary. Private cumulative archive SHA256 `7749f1dd6467d28091bb6c70ba044aeb896f1d533d2432386817c2bad4639d1c`, 67,751,488 bytes, 100 CRC-verified members; only two new native originals and safe metadata published, no raw conditioning tensors or checkpoint binaries. [Independent safe validation summary](evidence/T25_T26_independent_validation.json).

## Cooperative original FP32 paired continuation (T27/T28 actual)

The eighth completed pair used the same original FP32 checkpoint and source/weight fingerprint, split cut4 on two Tesla T4s, 50-step CFG4 solver and CPU FP32 VAE. Independent verification compared all 56 prior T13–T26 original PNG/result/final checkpoint files byte-for-byte; T01–T12 remain immutable. All 50 trace steps, 400 stage rows, 200 stage calls per GPU and 8 sampled exact branch comparisons at steps1/50 (max abs 0) confirmed. No full sequential intermediate parity claim. T28 technical generation completed but halfway-water fidelity is partial.

| Group-only metric | Measured |
|---|---:|
| Full group wall including reference | 2620.289 s |
| Extra reference checks | 125.310 s |
| Wall excluding extra reference checks | 2494.979 s |
| Effective wall / image (not single-case latency) | **1247.489 s (~20m47s)** |
| Core paired pipeline wall | 2311.264 s |
| CUDA0 / CUDA1 actual stage event sums | 1176.300 / 2020.706 s |
| Strict positive event interval overlap lower bound | 885.742 s |
| Both-device nonzero utilization samples | 1174 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential baseline 1536.010s/image gives **1.231281×** observed effective pair throughput ratio; different prompts, not controlled same-prompt latency. Eight completed groups average 1225.498s/image excluding sampled reference checks (~20m25s); actual timings vary. Private cumulative archive SHA256 `9715c31885d11b6521bd87f4f69e9b441f3813a80ab25cb1835021a262d417d2`, 79,011,909 bytes, 113 CRC-verified members; only two new native originals and safe metadata published, no raw conditioning tensors or checkpoint binaries. [Independent safe validation summary](evidence/T27_T28_independent_validation.json).

## Cooperative original FP32 paired continuation (T29/T30 actual)

The ninth completed pair used the unchanged original FP32 checkpoint and source/weight fingerprint, split cut4 on two Tesla T4s, 50-step CFG4 solver and CPU FP32 VAE. Independent verification compared all 64 prior T13–T28 original PNG/result/final checkpoint files byte-for-byte; T01–T12 remain immutable. All 50 trace steps, 400 stage rows, 200 stage calls per GPU and 8 sampled exact branch comparisons at steps1/50 (max abs 0) confirmed. No full sequential intermediate parity claim. Both new images satisfy the literal prompts.

| Group-only metric | Measured |
|---|---:|
| Full group wall including reference | 2632.064 s |
| Extra reference checks | 125.431 s |
| Wall excluding extra reference checks | 2506.633 s |
| Effective wall / image (not single-case latency) | **1253.316 s (~20m53s)** |
| Core paired pipeline wall | 2312.038 s |
| CUDA0 / CUDA1 actual stage event sums | 1170.768 / 2022.094 s |
| Strict positive event interval overlap lower bound | 880.825 s |
| Both-device nonzero utilization samples | 1174 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential baseline 1536.010s/image gives **1.225556×** observed effective pair throughput ratio; different prompts, not controlled same-prompt latency. Nine completed groups average 1228.589s/image excluding sampled reference checks (~20m29s); actual timings vary. Private cumulative archive SHA256 `ba01e7cde54ac7b8e3bb66e0743df8843f9e13dc7b3d8acbb05cc3caa69b76c7`, 94,928,542 bytes, 131 CRC-verified members; only two new native originals and safe metadata published, no raw conditioning tensors or checkpoint binaries. [Independent safe validation summary](evidence/T29_T30_independent_validation.json).

## Cooperative original FP32 paired continuation (T31/T32 recovered actual)

This tenth completed pair survived interruption by resuming the exact original solver state after step35, with steps36–50 completed in the new session; no prior finished case repeated. Same original FP32 checkpoint, source/weight fingerprint, split cut4 on two Tesla T4s, seed42, 50-step CFG4 solver and CPU FP32 VAE. All 36 prior T13–T30 original PNG/result files were compared byte-for-byte to the previous full private archive, also all 18 prior PNG SHA256s matched the published report; T01–T12 remain immutable. The joined 50-step trace contains 400 stage rows, 200 stage calls each GPU, exact sample parity at steps1,36,50 for both lanes and branches (12 comparisons, max abs0). This validates the recovery boundary, not unsampled full sequential parity. There are 60 actual resumed branch forwards (15 steps ×4 branches) and 8 resumed reference forwards. Both new 1024² RGB native PNGs and generated result records independently verified; the archived progress list still ends T30 because it was exported immediately after final decode before the completion-list update.

| Group metric | Measured and scope |
|---|---:|
| Resumed group wall incl reference | 948.119 s |
| Resumed reference checks | 122.756 s |
| Resumed wall excluding extra reference checks | 825.363 s |
| Effective resumed wall / image (not full-image latency) | **412.681 s (~6m53s)** |
| Full joined paired denoise trace | 2289.305 s |
| Prior steps1–35 paired trace | 1616.742 s |
| CUDA0 / CUDA1 full joined stage event sums | 1139.567 / 2006.315 s |
| Strict positive full-trace event overlap lower bound | 856.577 s |
| Both-device nonzero utilization samples | 1137 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,957,952 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

**Do not compare the 412.681 s resumed portion per image with historical full-image timings or fold it into their throughput mean.** The prior nine uninterrupted group average remains 1228.589 s/image excluding sampled reference checks; actual timings vary. Private cumulative archive SHA256 `645801cd07e88014420cb66d8198c1b275abf42ea6c0bf812b2e34bea2c919f4`, 71,252,172 bytes, 113 CRC-verified members; only two new native originals and safe metadata published, no raw conditioning tensors or checkpoint binaries. [Independent safe validation summary](evidence/T31_T32_independent_validation.json).

## Cooperative original FP32 paired continuation (T33/T34 full actual)

After the recovered T31/T32 pair, both new cases started at step1 and completed all 50 steps in the repaired dual-T4 session without repeating any previous image. Same original FP32 checkpoint, source/weight fingerprint, split cut4, seed42, 50-step CFG4 solver and CPU FP32 VAE. All 20 prior T13–T32 PNGs were independently compared byte-for-byte to the previous private archive, and all 20 PNG SHA256s match the published report; prior canonical PNG/result records are not overwritten by archive copies. Joined native trace has 400 stage rows, 200 stage calls per GPU, exact sampled parity at steps1 and50 for both lanes and branches (8 comparisons, max abs0). T35/T36 had started but are not counted here.

| Group metric | Measured |
|---|---:|
| Full group wall incl reference | 2680.188 s |
| Extra reference checks | 118.022 s |
| Full wall excluding reference checks | 2562.165 s |
| Effective full wall / image, paired throughput (not single-case latency) | **1281.083 s (~21m21s)** |
| Core paired denoise trace | 2177.575 s |
| CUDA0 / CUDA1 stage event sums | 1097.289 / 1905.904 s |
| Strict positive event interval overlap lower bound | 825.618 s |
| Both-device nonzero utilization samples | 1100 |
| Peak allocated bytes CUDA0 / CUDA1 | 11,656,433,664 / 11,435,447,296 |
| Peak reserved bytes CUDA0 / CUDA1 | 12,899,581,952 / 12,144,607,232 |

Historical T02 sequential baseline1536.010s/image yields **1.198994×** observed effective pair throughput ratio; different prompts, not a controlled same-prompt timing. Ten uninterrupted groups average 1233.838s/image excluding sampled reference checks (~20m34s), excluding T31/T32 resumed portion; timings vary. Private cumulative archive SHA256 `01ff19c521e29a33b1e9c57f83c1b0f211120cf9fd93be506d3e5733bcf1f17d`, 43,541,042 bytes, 76 CRC-verified members. Only new original PNGs and safe metadata are published, no raw conditioning tensors or checkpoint binaries. [Independent validation](evidence/T33_T34_independent_validation.json) · [Sanitized 50-step measured trace](evidence/T33_T34_sanitized_trace.json).

## Exact matched original images and per-case judgments

All six existing comparator original PNGs per case were freshly fetched from GitHub, inspected and SHA-256 recomputed against their actual records; exact prompt, seed and 1024² dimensions matched. The SeFi T01–T26 outputs are original bytes. The output comparison is a non-blind subjective review, literal prompt fidelity first, then coherent anatomy and composition. Results below are not a leaderboard over unfinished tests. Model-specific settings remain linked; DreamLite generation history is included here only, not an editing score.

### T01 — lion (locked prior output)

**SeFi fidelity full. Preference: tie.** SeFi has a realistic close-up, warm natural mane and clear eyes; Qwen also gives a convincing close portrait; FLUX.2 4B/9B and DWD provide different believable natural field portraits. Both DreamLite images are recognizable lions but have more stylized fur/eye/muzzle edges. The prompt does not specify framing; no sole winner among the strong faithful outputs.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T01](../../sefi-5b-rl-fp32-two-process-actual/outputs/T01.png) | ![Qwen Turbo T01](../../../qwen21-turbo-dual-t4-10/outputs/T01.png) | ![FLUX.2 Klein 4B T01](../../flux2-klein-4b/outputs/T01.png) | ![FLUX.2 Klein 9B T01](../../flux2-klein-9b/outputs/T01.png) |
| [Actual record](../../sefi-5b-rl-fp32-two-process-actual/results/T01.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T01.json) | [Actual record](../../flux2-klein-4b/results/T01.json) | [Actual record](../../flux2-klein-9b/results/T01.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T01](../../dreamlite-mobile/outputs/T01.png) | ![DreamLite Base T01](../../dreamlite-base/outputs/T01.png) | ![Pruna DWD T01](../../pruna-dwd-klein-4b-comfy/outputs/T01.png) |
| [Actual record](../../dreamlite-mobile/results/T01.json) | [Actual record](../../dreamlite-base/results/T01.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T01.json) |


SeFi original SHA-256 `d57909ef4e1f2e73b3426ef83a1c48966e83f49f8169a6b3013a89ef02fd1ccd`. Prior T01 unchanged.

### T02 — tiger (new)

**SeFi fidelity full. Preference: tie.** SeFi shows a highly coherent tiger portrait with clear eyes, natural muzzle, individual whiskers, textured orange/white fur and black stripes against a defocused forest background. Qwen and FLUX.2 9B similarly make clear detailed portraits; FLUX.2 4B and DWD give convincing wider walking compositions. Both DreamLite tigers satisfy the species request but have more visible patchy edges/fur and mouth artifacts. Because framing is unspecified, no sole winner among SeFi/Qwen/FLUX/DWD; SeFi is competitive on this simple prompt, not shown superior generally.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T02](./outputs/T02.png) | ![Qwen Turbo T02](../../../qwen21-turbo-dual-t4-10/outputs/T02.png) | ![FLUX.2 Klein 4B T02](../../flux2-klein-4b/outputs/T02.png) | ![FLUX.2 Klein 9B T02](../../flux2-klein-9b/outputs/T02.png) |
| [Actual record](./results/T02.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T02.json) | [Actual record](../../flux2-klein-4b/results/T02.json) | [Actual record](../../flux2-klein-9b/results/T02.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T02](../../dreamlite-mobile/outputs/T02.png) | ![DreamLite Base T02](../../dreamlite-base/outputs/T02.png) | ![Pruna DWD T02](../../pruna-dwd-klein-4b-comfy/outputs/T02.png) |
| [Actual record](../../dreamlite-mobile/results/T02.json) | [Actual record](../../dreamlite-base/results/T02.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T02.json) |


SeFi original SHA-256 `256e25fc3580938632e988dda0ae79b6ca8cdce33e145898efb73a776228fd3a` (1,869,686 bytes, RGB 1024×1024). Original image and [exact T02 result record](results/T02.json), plus [independent evidence and matched original hashes](evidence/T02_independent_validation.json). Both literal one-word tests pass, no whole-model score. Existing [full six-model 50-prompt review](../../../qwen21-turbo-dual-t4-actual-t13-t50/README.md) is not overwritten.

### T03 — lion and tiger (new)

**SeFi fidelity full. Preference: tie among SeFi, FLUX.2 Klein 4B and Pruna DWD.** SeFi depicts exactly two distinct animals in a photorealistic portrait: maned lion on the left and striped tiger on the right, with coherent faces and natural-looking textured fur. FLUX.2 4B and DWD also show clearly differentiated species and believable broader compositions. FLUX.2 9B shows both but the lion has tiger-like facial markings; Qwen shows only a tiger (fails the two-species request). DreamLite versions show both, but have more stylized fur and irregular facial edges. No composition was specified; the three strong literal outputs tie.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T03](./outputs/T03.png) | ![Qwen Turbo T03](../../../qwen21-turbo-dual-t4-10/outputs/T03.png) | ![FLUX.2 Klein 4B T03](../../flux2-klein-4b/outputs/T03.png) | ![FLUX.2 Klein 9B T03](../../flux2-klein-9b/outputs/T03.png) |
| [Actual record](./results/T03.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T03.json) | [Actual record](../../flux2-klein-4b/results/T03.json) | [Actual record](../../flux2-klein-9b/results/T03.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T03](../../dreamlite-mobile/outputs/T03.png) | ![DreamLite Base T03](../../dreamlite-base/outputs/T03.png) | ![Pruna DWD T03](../../pruna-dwd-klein-4b-comfy/outputs/T03.png) |
| [Actual record](../../dreamlite-mobile/results/T03.json) | [Actual record](../../dreamlite-base/results/T03.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T03.json) |


SeFi original SHA-256 `eb2a7b4bd9fefc060809364309139b30055990eaeb197a406dbabf2e2f1d6816` (2,030,020 bytes, RGB 1024×1024). [Exact T03 result](results/T03.json), [independent verification and six matched original hashes](evidence/T03_independent_validation.json). At T03 checkpoint SeFi literal fidelity was 3/3 reviewed, no model-wide conclusion.

### T04 — lion fighting tiger (new)

**SeFi fidelity full. Preference: SeFi 5B RL.** SeFi shows a distinct non-striped maned lion and striped tiger facing each other with bared teeth, extended paws making physical contact, and kicked-up dust. It best preserves the two species and visibly conveys the fight. Qwen has two tigers, missing the lion. Both FLUX.2 outputs and DWD capture interaction but the maned animal has pronounced tiger stripes, blending species (9B has especially dynamic staging). DreamLite Mobile and Base show recognizable opposing species with snarls but less clear physical contact; Base is illustrated, which the prompt permits, while Mobile has irregular mouth/paw textures. Subjective sole preference SeFi based on literal species and action first, not speed or universal style preference.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T04](./outputs/T04.png) | ![Qwen Turbo T04](../../../qwen21-turbo-dual-t4-10/outputs/T04.png) | ![FLUX.2 Klein 4B T04](../../flux2-klein-4b/outputs/T04.png) | ![FLUX.2 Klein 9B T04](../../flux2-klein-9b/outputs/T04.png) |
| [Actual record](./results/T04.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T04.json) | [Actual record](../../flux2-klein-4b/results/T04.json) | [Actual record](../../flux2-klein-9b/results/T04.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T04](../../dreamlite-mobile/outputs/T04.png) | ![DreamLite Base T04](../../dreamlite-base/outputs/T04.png) | ![Pruna DWD T04](../../pruna-dwd-klein-4b-comfy/outputs/T04.png) |
| [Actual record](../../dreamlite-mobile/results/T04.json) | [Actual record](../../dreamlite-base/results/T04.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T04.json) |


SeFi original SHA-256 `57190a304ae2020c6932e1ed4fb3d27525c7c7bfe54b52be0ce09e882ed2b2dd` (1,800,301 bytes, RGB 1024×1024). [Exact T04 result](results/T04.json), [independent verification and six matched original hashes](evidence/T04_independent_validation.json). At the T04 checkpoint SeFi literal fidelity was 4/4 reviewed; one sole preference, three ties, no whole-model conclusion.

### T05 — lion at train station (new)

**SeFi fidelity full. Preference: tie, SeFi and Pruna DWD.** SeFi shows a coherent natural-looking full-body standing lion on a roofed train-station platform, with tracks, passenger train and distant travelers. DWD has a similarly convincing lion seated between two trains and a strong symmetrical station perspective. FLUX.2 4B/9B also obey the prompt, with trains, passengers and signs (some distorted sign text, not required by this prompt). The DreamLite variants capture the station context but are more painterly/stylized in the lion. Qwen creates a lion portrait in a natural setting, omitting the required train station. SeFi and DWD are preferred on this composition; no text accuracy score is applied to unspecified station signage.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T05](./outputs/T05.png) | ![Qwen Turbo T05](../../../qwen21-turbo-dual-t4-10/outputs/T05.png) | ![FLUX.2 Klein 4B T05](../../flux2-klein-4b/outputs/T05.png) | ![FLUX.2 Klein 9B T05](../../flux2-klein-9b/outputs/T05.png) |
| [Actual record](./results/T05.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T05.json) | [Actual record](../../flux2-klein-4b/results/T05.json) | [Actual record](../../flux2-klein-9b/results/T05.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T05](../../dreamlite-mobile/outputs/T05.png) | ![DreamLite Base T05](../../dreamlite-base/outputs/T05.png) | ![Pruna DWD T05](../../pruna-dwd-klein-4b-comfy/outputs/T05.png) |
| [Actual record](../../dreamlite-mobile/results/T05.json) | [Actual record](../../dreamlite-base/results/T05.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T05.json) |


SeFi original SHA-256 `3aa5b8cafe5e3d53db3a66bc2e547efe747f618bf2d214ce20a7a4f751f9eb1b` (1,343,144 bytes, RGB 1024×1024). [Exact T05 result](results/T05.json), [independent verification and six matched original hashes](evidence/T05_independent_validation.json). At the T05 checkpoint SeFi literal fidelity was 5/5 reviewed, one sole preference and four ties, no whole-model conclusion.

### T06 — mountain (new)

**SeFi fidelity full. Preference: tie.** SeFi gives a dominant jagged gray mountain peak under a clear blue sky, with convincing rock texture, forested slopes and grassy foreground. Qwen offers a wider rocky ridge in late light; FLUX.2 4B and 9B show attractive alpine valleys and jagged summits; DWD has a snow-covered summit and scenic valley; DreamLite Mobile and Base show recognizable, more stylized mountain landscapes with different light and textures. All seven meet the one-word prompt. Framing, snow, time of day and style are unspecified; no defensible unique winner.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T06](./outputs/T06.png) | ![Qwen Turbo T06](../../../qwen21-turbo-dual-t4-10/outputs/T06.png) | ![FLUX.2 Klein 4B T06](../../flux2-klein-4b/outputs/T06.png) | ![FLUX.2 Klein 9B T06](../../flux2-klein-9b/outputs/T06.png) |
| [Actual record](./results/T06.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T06.json) | [Actual record](../../flux2-klein-4b/results/T06.json) | [Actual record](../../flux2-klein-9b/results/T06.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T06](../../dreamlite-mobile/outputs/T06.png) | ![DreamLite Base T06](../../dreamlite-base/outputs/T06.png) | ![Pruna DWD T06](../../pruna-dwd-klein-4b-comfy/outputs/T06.png) |
| [Actual record](../../dreamlite-mobile/results/T06.json) | [Actual record](../../dreamlite-base/results/T06.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T06.json) |


SeFi original SHA-256 `16d73d000163ebd9e17bfd698524697becb413b64c9375b5f6c63af0b260a2a7` (1,842,769 bytes, RGB 1024×1024). [Exact T06 result](results/T06.json), [independent verification and six matched original hashes](evidence/T06_independent_validation.json). At the T06 checkpoint SeFi literal fidelity was 6/6 reviewed, one sole preference and five ties, no whole-model conclusion.

### T07 — coffee shop (new)

**SeFi fidelity full. Comparative preference: tie among FLUX.2 Klein 4B, FLUX.2 Klein 9B and Pruna DWD.** SeFi depicts a convincing minimalist coffee shop with wooden counter, espresso machine, grinders, cup shelves and tables. Its unusually prominent wall sign reads “COFEROFE”, not meaningful coffee-shop wording, and is a visible image-quality defect. No exact lettering was requested, so this is not a failed literal subject prompt. FLUX.2 4B/9B and DWD offer broader convincing populated café scenes with clearer room layout; their distant menu lettering is imperfect too, but less salient. DreamLite Mobile and Base capture café context but prominent sign text is malformed; Qwen gives a coffee-cup close-up without a clear shop environment (partial). No people or particular style were specified. SeFi's literal prompt passes, but does not share the leading quality preference for this case.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T07](./outputs/T07.png) | ![Qwen Turbo T07](../../../qwen21-turbo-dual-t4-10/outputs/T07.png) | ![FLUX.2 Klein 4B T07](../../flux2-klein-4b/outputs/T07.png) | ![FLUX.2 Klein 9B T07](../../flux2-klein-9b/outputs/T07.png) |
| [Actual record](./results/T07.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T07.json) | [Actual record](../../flux2-klein-4b/results/T07.json) | [Actual record](../../flux2-klein-9b/results/T07.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T07](../../dreamlite-mobile/outputs/T07.png) | ![DreamLite Base T07](../../dreamlite-base/outputs/T07.png) | ![Pruna DWD T07](../../pruna-dwd-klein-4b-comfy/outputs/T07.png) |
| [Actual record](../../dreamlite-mobile/results/T07.json) | [Actual record](../../dreamlite-base/results/T07.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T07.json) |


SeFi original SHA-256 `68bfc322e8d2e960bd2ae57a2c841af24b096ad2f6d570710395c0a30115fcde` (1,388,884 bytes, RGB 1024×1024). [Exact T07 result](results/T07.json), [independent verification and six matched original hashes](evidence/T07_independent_validation.json). At the T07 checkpoint SeFi literal fidelity was 7/7 reviewed, one sole preference, five competitive ties including SeFi, one tie preferred among other models. No whole-model conclusion.

### T08 — city street (new)

**SeFi fidelity full. Preference: tie.** SeFi gives a convincing downtown street with receding road perspective, brick and stone façades, glass tower, distant cars and pedestrians walking on sidewalks. FLUX.2 4B/9B and DWD similarly show plausible city canyons with more traffic and richer street-level activity; Qwen depicts a wide tree-lined urban road with apartment towers. DreamLite outputs capture distinct urban scenes but have more painterly or simplified architectural and vehicle edges. All seven show city streets. The prompt does not specify crowd density, location or style; no sole winner among the strongest faithful compositions.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T08](./outputs/T08.png) | ![Qwen Turbo T08](../../../qwen21-turbo-dual-t4-10/outputs/T08.png) | ![FLUX.2 Klein 4B T08](../../flux2-klein-4b/outputs/T08.png) | ![FLUX.2 Klein 9B T08](../../flux2-klein-9b/outputs/T08.png) |
| [Actual record](./results/T08.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T08.json) | [Actual record](../../flux2-klein-4b/results/T08.json) | [Actual record](../../flux2-klein-9b/results/T08.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T08](../../dreamlite-mobile/outputs/T08.png) | ![DreamLite Base T08](../../dreamlite-base/outputs/T08.png) | ![Pruna DWD T08](../../pruna-dwd-klein-4b-comfy/outputs/T08.png) |
| [Actual record](../../dreamlite-mobile/results/T08.json) | [Actual record](../../dreamlite-base/results/T08.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T08.json) |


SeFi original SHA-256 `174128f81ac3d4ad137d3f81b773dabac587a5f794a582e33acc7615e71fefd4` (1,687,962 bytes, RGB 1024×1024). [Exact T08 result](results/T08.json), [independent verification and six matched original hashes](evidence/T08_independent_validation.json). At the T08 checkpoint SeFi literal fidelity was 8/8 reviewed, one sole preference, six competitive ties including SeFi, one tie preferred among other models. No whole-model conclusion.

### T09 — robot (new)

**SeFi fidelity full. Preference: tie.** SeFi depicts a polished, dark cinematic metallic android portrait, with coherent panel seams, illuminated eyes and exposed neck mechanisms. Qwen gives a brighter frontal android portrait with intricate mechanical parts. FLUX.2 4B/9B and DWD produce convincing full-body robots, with 9B's industrial setting giving particularly rich staging. DreamLite Mobile and Base show clear, stylized compact robot portraits; Base has clean glossy surfaces. All seven satisfy the generic robot prompt. The requested input does not specify style, pose or framing, so no sole quality winner is justified.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T09](./outputs/T09.png) | ![Qwen Turbo T09](../../../qwen21-turbo-dual-t4-10/outputs/T09.png) | ![FLUX.2 Klein 4B T09](../../flux2-klein-4b/outputs/T09.png) | ![FLUX.2 Klein 9B T09](../../flux2-klein-9b/outputs/T09.png) |
| [Actual record](./results/T09.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T09.json) | [Actual record](../../flux2-klein-4b/results/T09.json) | [Actual record](../../flux2-klein-9b/results/T09.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T09](../../dreamlite-mobile/outputs/T09.png) | ![DreamLite Base T09](../../dreamlite-base/outputs/T09.png) | ![Pruna DWD T09](../../pruna-dwd-klein-4b-comfy/outputs/T09.png) |
| [Actual record](../../dreamlite-mobile/results/T09.json) | [Actual record](../../dreamlite-base/results/T09.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T09.json) |


SeFi original SHA-256 `c5daf2969abcccaca022bd041aaf2cd1416c95073a5177af30665c737b6ecfc4` (1,382,425 bytes, RGB 1024×1024). [Exact T09 result](results/T09.json), [independent verification and six matched original hashes](evidence/T09_independent_validation.json). At the T09 checkpoint SeFi literal fidelity was 9/9 reviewed, one sole preference, seven competitive ties including SeFi, one tie preferred among other models. No whole-model conclusion.

### T10 — red sports car (new)

**SeFi fidelity full. Preference: tie.** SeFi shows a credible red sports coupe with coherent body panels, wheels, sunlit reflections and shadows, in a clean outdoor composition. Qwen, FLUX.2 4B/9B and DWD also provide believable red sports-car photographs; FLUX.2 4B and DWD have attractive roadside framing, while the 9B image includes a conspicuous malformed background shop sign. DreamLite Mobile and Base depict recognizable red coupes, but crop more of the vehicle and have less precise surface/wheel details. All seven satisfy the literal subject and color. The prompt does not specify a brand, environment or framing; no sole winner among the strongest images. No model's logo accuracy is scored here.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T10](./outputs/T10.png) | ![Qwen Turbo T10](../../../qwen21-turbo-dual-t4-10/outputs/T10.png) | ![FLUX.2 Klein 4B T10](../../flux2-klein-4b/outputs/T10.png) | ![FLUX.2 Klein 9B T10](../../flux2-klein-9b/outputs/T10.png) |
| [Actual record](./results/T10.json) | [Actual record](../../../qwen21-turbo-dual-t4-10/results/T10.json) | [Actual record](../../flux2-klein-4b/results/T10.json) | [Actual record](../../flux2-klein-9b/results/T10.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T10](../../dreamlite-mobile/outputs/T10.png) | ![DreamLite Base T10](../../dreamlite-base/outputs/T10.png) | ![Pruna DWD T10](../../pruna-dwd-klein-4b-comfy/outputs/T10.png) |
| [Actual record](../../dreamlite-mobile/results/T10.json) | [Actual record](../../dreamlite-base/results/T10.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T10.json) |


SeFi original SHA-256 `44ade7c0b4acb28360f4b308748e8414acd82b0723f6e2b3ab7dc9fe304fb91c` (1,291,403 bytes, RGB 1024×1024). [Exact T10 result](results/T10.json), [independent verification and six matched original hashes](evidence/T10_independent_validation.json). At the T10 checkpoint SeFi literal fidelity was 10/10 reviewed, one sole preference, eight competitive ties including SeFi, one tie preferred among other models. No whole-model conclusion.

### T11 — two elephants (new)

**SeFi fidelity full. Preference: tie.** SeFi shows exactly two distinct elephants, with convincing skin folds, separate trunks and tusks and close, natural-looking frontal framing. Qwen gives a convincing larger and smaller elephant pair; FLUX.2 4B/9B and DWD give coherent full-body pairs with attractive natural environments. Both DreamLite outputs meet the requested count but have stronger artifacts (Mobile's exaggerated segmented trunk folds, Base's apparent extra tusk-shaped protrusion on the right animal). The prompt does not constrain age, species, framing or location. No sole winner among the strongest faithful compositions.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T11](./outputs/T11.png) | ![Qwen Turbo T11](../../../qwen21-turbo-dual-t4-continuation-t11-t12/outputs/T11.png) | ![FLUX.2 Klein 4B T11](../../flux2-klein-4b/outputs/T11.png) | ![FLUX.2 Klein 9B T11](../../flux2-klein-9b/outputs/T11.png) |
| [Actual record](./results/T11.json) | [Actual record](../../../qwen21-turbo-dual-t4-continuation-t11-t12/results/T11.json) | [Actual record](../../flux2-klein-4b/results/T11.json) | [Actual record](../../flux2-klein-9b/results/T11.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T11](../../dreamlite-mobile/outputs/T11.png) | ![DreamLite Base T11](../../dreamlite-base/outputs/T11.png) | ![Pruna DWD T11](../../pruna-dwd-klein-4b-comfy/outputs/T11.png) |
| [Actual record](../../dreamlite-mobile/results/T11.json) | [Actual record](../../dreamlite-base/results/T11.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T11.json) |


SeFi original SHA-256 `143d741c8d25d8f802441c14c3571bf9b2dee62a217487cbd33b4a82e9883cce` (1,688,531 bytes, RGB 1024×1024). [Exact T11 result](results/T11.json), [independent verification and six matched original hashes](evidence/T11_independent_validation.json). At the T11 checkpoint SeFi literal fidelity was 11/11 reviewed, one sole preference, nine competitive ties including SeFi, one tie preferred among other models. No whole-model conclusion.

### T12 — dragon (new)

**SeFi fidelity full. Preference: tie.** SeFi produces a convincing dark cinematic winged dragon with detailed scales, horns, teeth and sunset backlighting. FLUX.2 4B/9B and DWD provide broader polished fantasy illustrations; FLUX.2 9B has particularly vivid environmental lighting. Qwen gives a detailed reptilian horned dragon head; DreamLite Mobile gives a green winged dragon portrait, while DreamLite Base depicts a stylized colorful Eastern-inspired dragon. All seven satisfy the literal prompt; wings, framing, morphology and art style are not specified. No sole preference is justified by the prompt, despite different artistic strengths.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T12](./outputs/T12.png) | ![Qwen Turbo T12](../../../qwen21-turbo-dual-t4-continuation-t11-t12/outputs/T12.png) | ![FLUX.2 Klein 4B T12](../../flux2-klein-4b/outputs/T12.png) | ![FLUX.2 Klein 9B T12](../../flux2-klein-9b/outputs/T12.png) |
| [Actual record](./results/T12.json) | [Actual record](../../../qwen21-turbo-dual-t4-continuation-t11-t12/results/T12.json) | [Actual record](../../flux2-klein-4b/results/T12.json) | [Actual record](../../flux2-klein-9b/results/T12.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T12](../../dreamlite-mobile/outputs/T12.png) | ![DreamLite Base T12](../../dreamlite-base/outputs/T12.png) | ![Pruna DWD T12](../../pruna-dwd-klein-4b-comfy/outputs/T12.png) |
| [Actual record](../../dreamlite-mobile/results/T12.json) | [Actual record](../../dreamlite-base/results/T12.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T12.json) |


SeFi original SHA-256 `56790df3459c979e74edf5c0b201c2238fdf6d3594b0dd7bf5b522b84eaf2afc` (1,435,072 bytes, RGB 1024×1024). [Exact T12 result](results/T12.json), [independent verification and six matched original hashes](evidence/T12_independent_validation.json). At T12 checkpoint SeFi literal fidelity was 12/12 reviewed, one sole preference, ten competitive ties including SeFi, one tie preferred among other models. No whole-model conclusion.

### T13 — Portrait photograph of a woman with curly hair wearing a green jacket in soft window light (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among SeFi, Qwen Turbo, FLUX.2 Klein 4B/9B and Pruna DWD.** SeFi presents a natural-looking three-quarter portrait, clearly curly dark hair, green zip jacket and soft window light, with carefully rendered hair, fabric and facial detail. Qwen, FLUX.2 4B/9B and DWD show equally faithful portrait photography, with different pose and light direction. DreamLite outputs meet the requested subject, hair, jacket and window but have softer or less coherent fine eye/hair detail. No required identity or pose; no sole preference among the strong faithful results.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T13](./outputs/T13.png) | ![Qwen Turbo T13](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T13.png) | ![FLUX.2 Klein 4B T13](../../flux2-klein-4b/outputs/T13.png) | ![FLUX.2 Klein 9B T13](../../flux2-klein-9b/outputs/T13.png) |
| [Actual record](./results/T13.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T13.json) | [Actual record](../../flux2-klein-4b/results/T13.json) | [Actual record](../../flux2-klein-9b/results/T13.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T13](../../dreamlite-mobile/outputs/T13.png) | ![DreamLite Base T13](../../dreamlite-base/outputs/T13.png) | ![Pruna DWD T13](../../pruna-dwd-klein-4b-comfy/outputs/T13.png) |
| [Actual record](../../dreamlite-mobile/results/T13.json) | [Actual record](../../dreamlite-base/results/T13.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T13.json) |


SeFi exact original SHA-256 `5549ee4c3bb9c3aca73647e1277929e0daf599dcb736e8b75484edbcd82ed29a` (1,199,817 bytes, RGB 1024×1024). [Sanitized actual result](results/T13.json), [independent evidence and six matched original hashes](evidence/T13_T14_V4_independent_validation.json).

### T14 — A brass compass beside an antique map on a walnut desk (cooperative FP32 new)

**SeFi fidelity partial (strict spatial relation). Closest preference: FLUX.2 Klein 9B; no exact winner.** SeFi convincingly renders a brass pocket compass with open cover, an antique map and wood desk, but the foreground compass sits on the map rather than beside it; a second, cropped compass is behind the map on the wood. Qwen and both DreamLite outputs likewise put the main compass on the map. FLUX.2 9B has a recognizably round brass navigation compass resting mainly on the wood at the map edge, although it still overlaps the map; best approximate relation, not an exact pass. FLUX.2 4B depicts divider-like measuring tools and a cropped dial, while DWD places an unusual hybrid measuring instrument beside the map. No image establishes the wood species independently; visual wood appearance is consistent with the requested desk. The foreground relationship is judged strictly, and no precise compass or map typography was requested.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T14](./outputs/T14.png) | ![Qwen Turbo T14](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T14.png) | ![FLUX.2 Klein 4B T14](../../flux2-klein-4b/outputs/T14.png) | ![FLUX.2 Klein 9B T14](../../flux2-klein-9b/outputs/T14.png) |
| [Actual record](./results/T14.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T14.json) | [Actual record](../../flux2-klein-4b/results/T14.json) | [Actual record](../../flux2-klein-9b/results/T14.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T14](../../dreamlite-mobile/outputs/T14.png) | ![DreamLite Base T14](../../dreamlite-base/outputs/T14.png) | ![Pruna DWD T14](../../pruna-dwd-klein-4b-comfy/outputs/T14.png) |
| [Actual record](../../dreamlite-mobile/results/T14.json) | [Actual record](../../dreamlite-base/results/T14.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T14.json) |


SeFi exact original SHA-256 `8f03290d3f93887dfcc946647df60cb9dfa0db5093c5de30bdafe5ab0d2d3171` (1,460,302 bytes, RGB 1024×1024). [Sanitized actual result](results/T14.json), [independent evidence and six matched original hashes](evidence/T13_T14_V4_independent_validation.json).

At T14 checkpoint SeFi literal fidelity was 13 full / 14 reviewed, 1 partial, one sole preference, eleven competitive ties including SeFi, one tie preferred among other models, and one closest preference for FLUX.2 9B with no strict exact winner. No whole-model conclusion.

### T15 — An empty modern library with sweeping wooden staircases and natural light (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among SeFi, FLUX.2 Klein 4B/9B and Pruna DWD.** SeFi's empty modern library has broad, sweeping curved wooden stair flights, visible book-filled shelves, convincing window light and warm material/step detail. FLUX.2 4B and 9B and DWD show similarly strong, more symmetrical multi-flight staircases, extensive shelving and natural daylight. Qwen depicts a coherent library with one long straight staircase, less faithful to the sweeping plural brief. DreamLite Base has a curving staircase and sunlight but less library detail, while Mobile gives a more painterly scene with less convincing stair geometry/connections. No exact layout was requested, so the strongest faithful scenes tie.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T15](./outputs/T15.png) | ![Qwen Turbo T15](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T15.png) | ![FLUX.2 Klein 4B T15](../../flux2-klein-4b/outputs/T15.png) | ![FLUX.2 Klein 9B T15](../../flux2-klein-9b/outputs/T15.png) |
| [Actual record](./results/T15.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T15.json) | [Actual record](../../flux2-klein-4b/results/T15.json) | [Actual record](../../flux2-klein-9b/results/T15.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T15](../../dreamlite-mobile/outputs/T15.png) | ![DreamLite Base T15](../../dreamlite-base/outputs/T15.png) | ![Pruna DWD T15](../../pruna-dwd-klein-4b-comfy/outputs/T15.png) |
| [Actual record](../../dreamlite-mobile/results/T15.json) | [Actual record](../../dreamlite-base/results/T15.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T15.json) |


SeFi exact original SHA-256 `04497a1cb1cf139c1c24f8f02b5a59cf40554619e5c06946be625707b44836d3` (1,272,326 bytes, RGB 1024×1024). [Sanitized actual result](results/T15.json), [independent evidence and six matched original hashes](evidence/T15_T16_V4_independent_validation.json).

### T16 — A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among SeFi, Qwen, FLUX.2 Klein 4B/9B and Pruna DWD.** SeFi portrays exactly two suited astronauts with visible walking movement on rocky lunar terrain, a large pale planetary disk behind them, dramatic directional light and long shadows. Qwen similarly shows forward-walking astronauts, while FLUX.2 4B/9B and DWD provide strong contrast, pale planetary disk and detailed terrain in other compositions. DreamLite Mobile/Base both show the specified two walkers, rocky terrain and pale orb, though fine surfaces are softer. All seven preserve the core content; direction of walking, planet size and exact camera framing are unspecified. No sole winner among the polished faithful images.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T16](./outputs/T16.png) | ![Qwen Turbo T16](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T16.png) | ![FLUX.2 Klein 4B T16](../../flux2-klein-4b/outputs/T16.png) | ![FLUX.2 Klein 9B T16](../../flux2-klein-9b/outputs/T16.png) |
| [Actual record](./results/T16.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T16.json) | [Actual record](../../flux2-klein-4b/results/T16.json) | [Actual record](../../flux2-klein-9b/results/T16.json) |


| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T16](../../dreamlite-mobile/outputs/T16.png) | ![DreamLite Base T16](../../dreamlite-base/outputs/T16.png) | ![Pruna DWD T16](../../pruna-dwd-klein-4b-comfy/outputs/T16.png) |
| [Actual record](../../dreamlite-mobile/results/T16.json) | [Actual record](../../dreamlite-base/results/T16.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T16.json) |


SeFi exact original SHA-256 `90d3513957aedee1bee7cce0b72c3672888ba7cb48895366e03b8a8a87190580` (1,417,104 bytes, RGB 1024×1024). [Sanitized actual result](results/T16.json), [independent evidence and six matched original hashes](evidence/T15_T16_V4_independent_validation.json).

### T17 — A white porcelain teapot and two cups on a blue linen cloth (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among SeFi, Qwen Turbo, FLUX.2 Klein 9B and Pruna DWD.** SeFi depicts a coherent white porcelain pot with its spout, handle and lid, exactly two white handleless cups, and a deep blue linen-like cloth with natural folds and light. Qwen, 9B and DWD also show exactly two cups and a white teapot on blue cloth, with polished porcelain and visible fabric texture. FLUX.2 4B shows only one cup, despite strong materials. Both DreamLite versions include two cups and pot, with uneven handle/decorative details and softer edges. Cup handles and framing are not specified, so strongest faithful images tie.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T17](./outputs/T17.png) | ![Qwen Turbo T17](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T17.png) | ![FLUX.2 Klein 4B T17](../../flux2-klein-4b/outputs/T17.png) | ![FLUX.2 Klein 9B T17](../../flux2-klein-9b/outputs/T17.png) |
| [Actual record](./results/T17.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T17.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T17](../../dreamlite-mobile/outputs/T17.png) | ![DreamLite Base T17](../../dreamlite-base/outputs/T17.png) | ![Pruna DWD T17](../../pruna-dwd-klein-4b-comfy/outputs/T17.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T17.json) |

SeFi exact original SHA-256 `6277201a7940af5ccf38fd2f226174f0ed9702ef73010d1fbb8ec5b69bbf74b9` (1,317,343 bytes, RGB 1024×1024). [Sanitized actual result](results/T17.json), [independent evidence and six matched original hashes](evidence/T17_T18_independent_validation.json).

### T18 — A watercolor painting of a rainy old city alley with umbrellas (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among Qwen Turbo and FLUX.2 Klein 9B.** SeFi creates a convincingly rainy narrow old-city alley, wash-like watercolor texture, grey reflections and multiple umbrellas, with appealing weathered walls and wet cobbles. Umbrella holders are not clearly visible, making some umbrellas appear suspended. Qwen and FLUX.2 9B add coherent pedestrians carrying umbrellas, rainy reflections, textured paper and aged buildings, making the scene physically more convincing. FLUX.2 4B and DWD show colorful umbrella-lined streets with convincing watercolor, while DreamLite Base/Mobile have more loosely rendered architectural or suspended-umbrella details. People were not requested, so SeFi's core literal prompt passes; preference concerns visual coherence, not a stricter unrequested subject constraint.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T18](./outputs/T18.png) | ![Qwen Turbo T18](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T18.png) | ![FLUX.2 Klein 4B T18](../../flux2-klein-4b/outputs/T18.png) | ![FLUX.2 Klein 9B T18](../../flux2-klein-9b/outputs/T18.png) |
| [Actual record](./results/T18.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T18.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T18](../../dreamlite-mobile/outputs/T18.png) | ![DreamLite Base T18](../../dreamlite-base/outputs/T18.png) | ![Pruna DWD T18](../../pruna-dwd-klein-4b-comfy/outputs/T18.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T18.json) |

SeFi exact original SHA-256 `c3c19f477f02902faacabd01e97f0904217870e76cfa8605be6cc11603344a49` (1,883,779 bytes, RGB 1024×1024). [Sanitized actual result](results/T18.json), [independent evidence and six matched original hashes](evidence/T17_T18_independent_validation.json).

### T19 — A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY" (cooperative FP32 new)

**SeFi fidelity full (exact visible title and subtitle). Preference: tie between SeFi and FLUX.2 Klein 9B.** SeFi renders the exact title NIGHT GARDEN and subtitle OPEN SATURDAY in crisp, white, unobstructed typography against dark garden foliage. FLUX.2 9B also spells both lines exactly in a visually coherent distressed botanical poster. SeFi's clean typography is especially readable, while 9B's distressed lettering is stylistically deliberate. FLUX.2 4B reads OPEN SATURDNAY, an extra N; Qwen obscures part of the top word behind a portrait; DWD renders both requested lines but adds conspicuous extraneous garbled letters, and both DreamLite variants have visibly corrupted subtitle/extra text. Exact legibility prioritized; no claim for other typography prompts.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T19](./outputs/T19.png) | ![Qwen Turbo T19](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T19.png) | ![FLUX.2 Klein 4B T19](../../flux2-klein-4b/outputs/T19.png) | ![FLUX.2 Klein 9B T19](../../flux2-klein-9b/outputs/T19.png) |
| [Actual record](./results/T19.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T19.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T19](../../dreamlite-mobile/outputs/T19.png) | ![DreamLite Base T19](../../dreamlite-base/outputs/T19.png) | ![Pruna DWD T19](../../pruna-dwd-klein-4b-comfy/outputs/T19.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T19.json) |

SeFi exact original SHA-256 `ffee71558722131cb91f34048851d795e14519f9e71e213931426805d48b8462` (1,163,596 bytes, RGB 1024×1024). [Sanitized actual result](results/T19.json), [independent evidence and six matched original hashes](evidence/T19_T20_independent_validation.json).

### T20 — A colorful tropical fruit market with pineapples, mangoes and baskets of oranges (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among SeFi, FLUX.2 Klein 4B/9B and Pruna DWD.** SeFi shows recognizable pineapples, green-yellow mangoes and a woven basket of oranges in the foreground, with market canopies and people visible behind; strong fruit texture, color and scene coherence. FLUX.2 4B/9B and DWD give equally convincing fruit assortment, baskets and broader market context. Qwen gives a tight fruit close-up with mango identity less clear and weaker market context. DreamLite Mobile/Base show bright tropical stalls but some fruit forms or pineapple textures are distorted and mangoes less distinct. The prompt does not require a particular market crowd, angle or number of baskets beyond the visible assortment, so the strongest faithful compositions tie.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T20](./outputs/T20.png) | ![Qwen Turbo T20](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T20.png) | ![FLUX.2 Klein 4B T20](../../flux2-klein-4b/outputs/T20.png) | ![FLUX.2 Klein 9B T20](../../flux2-klein-9b/outputs/T20.png) |
| [Actual record](./results/T20.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T20.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T20](../../dreamlite-mobile/outputs/T20.png) | ![DreamLite Base T20](../../dreamlite-base/outputs/T20.png) | ![Pruna DWD T20](../../pruna-dwd-klein-4b-comfy/outputs/T20.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T20.json) |

SeFi exact original SHA-256 `e7e04072dcf60fce88ab1b46d9edafaa6f33ae4171c5ec23c9d9391d34f8c3a0` (1,808,475 bytes, RGB 1024×1024). [Sanitized actual result](results/T20.json), [independent evidence and six matched original hashes](evidence/T19_T20_independent_validation.json).

### T21 — A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among SeFi, Qwen Turbo, FLUX.2 Klein 4B/9B and Pruna DWD.** SeFi shows a crisp blue-and-orange kingfisher with coherent beak and feet, moss-covered branch, still water and vivid reflected plumage. Qwen also gives a strong side portrait over reflective water; both FLUX variants and DWD give detailed feathers, moss/lichen and convincing water, with some ripples. DreamLite Mobile/Base fulfill the content but have softer or stylized feather/anatomical edges; Base has a somewhat exaggerated reflection. No exact pose, crop or background specified, so strongest natural photographs tie.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T21](./outputs/T21.png) | ![Qwen Turbo T21](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T21.png) | ![FLUX.2 Klein 4B T21](../../flux2-klein-4b/outputs/T21.png) | ![FLUX.2 Klein 9B T21](../../flux2-klein-9b/outputs/T21.png) |
| [Actual record](./results/T21.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T21.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T21](../../dreamlite-mobile/outputs/T21.png) | ![DreamLite Base T21](../../dreamlite-base/outputs/T21.png) | ![Pruna DWD T21](../../pruna-dwd-klein-4b-comfy/outputs/T21.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T21.json) |

SeFi exact original SHA-256 `6143d5d80db39ada9391bb9df7e7a5e27d85a803568395cd37f998cbf6406101` (1,352,453 bytes, RGB 1024×1024). [Sanitized actual result](results/T21.json), [independent evidence and six matched original hashes](evidence/T21_T22_independent_validation.json).

### T22 — A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among SeFi, FLUX.2 Klein 4B/9B and Pruna DWD.** SeFi makes a finely detailed dew-beaded web stretched between recognizable purple lavender stems, with soft pink dawn bokeh and strong macro web detail. Both FLUX variants and DWD show detailed droplets, lavender and warm sunrise illumination; Qwen gives a particularly intricate web but neutral green backdrop with less explicit dawn warmth. DreamLite Mobile/Base have recognizable webs and soft light but add a prominent spider with less convincing limb anatomy and some weak/irregular dew details. Spider presence not forbidden, but SeFi and the strong FLUX/DWD outputs are more coherent. No unique winner.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T22](./outputs/T22.png) | ![Qwen Turbo T22](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T22.png) | ![FLUX.2 Klein 4B T22](../../flux2-klein-4b/outputs/T22.png) | ![FLUX.2 Klein 9B T22](../../flux2-klein-9b/outputs/T22.png) |
| [Actual record](./results/T22.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T22.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T22](../../dreamlite-mobile/outputs/T22.png) | ![DreamLite Base T22](../../dreamlite-base/outputs/T22.png) | ![Pruna DWD T22](../../pruna-dwd-klein-4b-comfy/outputs/T22.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T22.json) |

SeFi exact original SHA-256 `464d8362cfb69299f8cb4a315f0e9daec4b0cfecdd7ed9a04187b021f3b83ed1` (1,462,504 bytes, RGB 1024×1024). [Sanitized actual result](results/T22.json), [independent evidence and six matched original hashes](evidence/T21_T22_independent_validation.json).

### T23 — A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible (cooperative FP32 new)

**SeFi fidelity full. Preference: tie among SeFi, Qwen Turbo, FLUX.2 Klein 9B and Pruna DWD.** SeFi shows a recognizably pale spotted snow leopard crossing an exposed jagged rocky slopes, all body including long curved tail visible, snowfall and snow on rock; realistic gait and fur. Qwen and FLUX.2 9B similarly preserve body and tail with light snowfall, and DWD has convincing climbing motion and mountain context. FLUX.2 4B shows a strong leopard scene but the tail curls behind the body, less distinct. DreamLite Mobile has cropped tail and distorted facial/limb regions, and Base has a more unnatural stretched body/head. No exact crossing direction or composition requested; strongest faithful wildlife renders tie.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T23](./outputs/T23.png) | ![Qwen Turbo T23](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T23.png) | ![FLUX.2 Klein 4B T23](../../flux2-klein-4b/outputs/T23.png) | ![FLUX.2 Klein 9B T23](../../flux2-klein-9b/outputs/T23.png) |
| [Actual record](./results/T23.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T23.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T23](../../dreamlite-mobile/outputs/T23.png) | ![DreamLite Base T23](../../dreamlite-base/outputs/T23.png) | ![Pruna DWD T23](../../pruna-dwd-klein-4b-comfy/outputs/T23.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T23.json) |

SeFi exact original SHA-256 `896ebe21d3d09c402fc37593c6b79f2717770063952c13ca9bb7f008c198ac36` (1,918,751 bytes, RGB 1024×1024). [Sanitized actual result](results/T23.json), [independent evidence and six matched original hashes](evidence/T23_T24_independent_validation.json).

### T24 — Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks (cooperative FP32 new)

**SeFi fidelity full (exactly three). Preference: tie among FLUX.2 Klein 4B/9B and Pruna DWD.** SeFi shows exactly three separate yellow rubber duck toys in a horizontal row, clear pond surface with submerged plants and realistic ripples/reflections; the three small white loops above their heads are minor unwanted toy details. Both FLUX variants and DWD show three crisp toy ducks with clearer sunlit pond stones/caustics and clean duck contours. Qwen correctly renders three ducks in a row but the dark green water is less clearly transparent; both DreamLite variants get the count right with some uneven toy features or simplified reflection. All seven satisfy exact count, so preference is for clear-water and clean toy rendering, not a failed SeFi count.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T24](./outputs/T24.png) | ![Qwen Turbo T24](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T24.png) | ![FLUX.2 Klein 4B T24](../../flux2-klein-4b/outputs/T24.png) | ![FLUX.2 Klein 9B T24](../../flux2-klein-9b/outputs/T24.png) |
| [Actual record](./results/T24.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T24.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T24](../../dreamlite-mobile/outputs/T24.png) | ![DreamLite Base T24](../../dreamlite-base/outputs/T24.png) | ![Pruna DWD T24](../../pruna-dwd-klein-4b-comfy/outputs/T24.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T24.json) |

SeFi exact original SHA-256 `e8dcd72f3705d66aaf2899359749a9231d1659fb8541acf40cf39385cc4ce9b7` (1,057,994 bytes, RGB 1024×1024). [Sanitized actual result](results/T24.json), [independent evidence and six matched original hashes](evidence/T23_T24_independent_validation.json).

### T25 — A red apple on the left of a green pear, both on a plain white table against a blue wall (cooperative FP32 new)

**SeFi fidelity full (exact left/right placement). Preference: tie across all seven.** SeFi shows a red apple clearly to the left of a green pear, together on a plain white table with blue wall, natural surface/fruit texture. The six matched comparison outputs all preserve the same left-right ordering and requested colors/baseline environment. Qwen and FLUX versions have particularly crisp fruit texture, while DreamLite Mobile visibly includes the table edge and Base its angled edge. No separation distance or composition specified; all seven fulfill the literal task; no sole winner.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T25](./outputs/T25.png) | ![Qwen Turbo T25](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T25.png) | ![FLUX.2 Klein 4B T25](../../flux2-klein-4b/outputs/T25.png) | ![FLUX.2 Klein 9B T25](../../flux2-klein-9b/outputs/T25.png) |
| [Actual record](./results/T25.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T25.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T25](../../dreamlite-mobile/outputs/T25.png) | ![DreamLite Base T25](../../dreamlite-base/outputs/T25.png) | ![Pruna DWD T25](../../pruna-dwd-klein-4b-comfy/outputs/T25.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T25.json) |

SeFi exact original SHA-256 `7454ecf1221bcb9cb36c99056902c65aeb6847731e0c579becb1ebc51a1fef4e` (1,059,825 bytes, RGB 1024×1024). [Sanitized actual result](results/T25.json), [independent evidence and six matched original hashes](evidence/T25_T26_independent_validation.json).

### T26 — Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange (cooperative FP32 new)

**SeFi fidelity failed on exact count (six blocks, not five). Preference: Qwen Turbo alone.** SeFi shows a single vertical stack of six distinct wooden blocks bottom-to-top red, blue, yellow, green, orange, orange: the first five colors are in requested order, but there is an extra orange block at top. The exact five-block count is not satisfied. Qwen Turbo alone shows exactly five wooden blocks bottom-to-top red, blue, yellow, green, orange, in one column. FLUX.2 4B has five blocks but wrong order (orange, green, yellow, yellow, red); 9B has four visible blocks with mixed colors, DWD five but reverse/mixed order. DreamLite Mobile has seven visibly arranged multiple columns, Base four discernible levels with mixed colors. SeFi rendered technically valid PNG but failed strict composition; do not score as a full pass.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T26](./outputs/T26.png) | ![Qwen Turbo T26](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T26.png) | ![FLUX.2 Klein 4B T26](../../flux2-klein-4b/outputs/T26.png) | ![FLUX.2 Klein 9B T26](../../flux2-klein-9b/outputs/T26.png) |
| [Actual record](./results/T26.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T26.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T26](../../dreamlite-mobile/outputs/T26.png) | ![DreamLite Base T26](../../dreamlite-base/outputs/T26.png) | ![Pruna DWD T26](../../pruna-dwd-klein-4b-comfy/outputs/T26.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T26.json) |

SeFi exact original SHA-256 `9ae784c176a9500cea680ba044e47424a886faed176e8d3a7e83e5a73f4b921d` (587,392 bytes, RGB 1024×1024). [Sanitized actual result](results/T26.json), [independent evidence and six matched original hashes](evidence/T25_T26_independent_validation.json).

### T27 — A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars (cooperative FP32 new)

**SeFi fidelity full under the natural yellow-flower-basket interpretation; preference: tie SeFi/DWD.** SeFi has a small blue bicycle against a brick wall and one wicker handlebar basket filled with yellow flowers, convincing proportions. DWD has an actual bright-yellow perforated handlebar basket with yellow flowers, especially strong if yellow modifies the container. Qwen has a yellow flowerpot-like container, less clearly a basket. FLUX.2 4B and 9B both add a second flower basket at the rear/front; 9B's handlebar side has sparse flowers. DreamLite Mobile places the big yellow flowerpot over the rear rather than on the handlebars; Base renders a front yellow basket, but wheels/frame and handlebars are visibly synthetic. Exact angle of leaning cannot be measured from the single view; all are positioned directly against or near brick.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T27](./outputs/T27.png) | ![Qwen Turbo T27](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T27.png) | ![FLUX.2 Klein 4B T27](../../flux2-klein-4b/outputs/T27.png) | ![FLUX.2 Klein 9B T27](../../flux2-klein-9b/outputs/T27.png) |
| [Actual record](./results/T27.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T27.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T27](../../dreamlite-mobile/outputs/T27.png) | ![DreamLite Base T27](../../dreamlite-base/outputs/T27.png) | ![Pruna DWD T27](../../pruna-dwd-klein-4b-comfy/outputs/T27.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T27.json) |

SeFi exact original SHA-256 `a338465f7143320124a414056c427f465fdc55adf9113da57e138b12226fd2e8` (1,811,892 bytes, RGB 1024×1024). [Sanitized actual result](results/T27.json), [independent evidence and six matched original hashes](evidence/T27_T28_independent_validation.json).

### T28 — A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface (cooperative FP32 new)

**SeFi fidelity partial: glass, water, orange and slate are clear, but water appears substantially above the halfway level and the citrus is a cut half rather than a thin slice.** Preference: closest tie FLUX.2 4B/9B and DWD; no strict exact winner. FLUX.2 4B depicts a clear orange wedge beside a transparent glass on a textured slate slab, 9B and DWD render bright orange halves with convincing dark slate and relatively lower visible waterlines. All three still appear more than half full. Qwen has a taller nearly-full glass on a dark surface and a cut half; DreamLite Mobile shows one wedge and slab but high waterline and softened glass detail; Base has two citrus pieces rather than one, also high waterline. All are genuine output images; exact liquid volume cannot be established from perspective, but none convincingly shows the requested half-full level.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T28](./outputs/T28.png) | ![Qwen Turbo T28](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T28.png) | ![FLUX.2 Klein 4B T28](../../flux2-klein-4b/outputs/T28.png) | ![FLUX.2 Klein 9B T28](../../flux2-klein-9b/outputs/T28.png) |
| [Actual record](./results/T28.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T28.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T28](../../dreamlite-mobile/outputs/T28.png) | ![DreamLite Base T28](../../dreamlite-base/outputs/T28.png) | ![Pruna DWD T28](../../pruna-dwd-klein-4b-comfy/outputs/T28.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T28.json) |

SeFi exact original SHA-256 `00477d51d5c43662ede77933c3e60e1b8f3024c95645cde5959a0df130734e96` (1,222,492 bytes, RGB 1024×1024). [Sanitized actual result](results/T28.json), [independent evidence and six matched original hashes](evidence/T27_T28_independent_validation.json).

### T29 — A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin (cooperative FP32 new)

**SeFi fidelity full; preference tie SeFi, Qwen Turbo, FLUX.2 9B and DWD.** SeFi separates the loaf, one ceramic strawberry bowl and folded linen on a clean neutral surface, with convincing bread crust and woven fabric. Qwen makes all three easily recognizable with warm photographic lighting, 9B emphasizes crust, strawberry seeds and folded fabric, DWD gives strong natural light and loaf texture. FLUX.2 4B duplicates the strawberry bowl; DreamLite Mobile adds another bread piece and doubled-looking folds; Base has all three with good lighting but softer porous crumb and slightly cramped framing. These are competing valid still-life compositions rather than a controlled aesthetic score.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T29](./outputs/T29.png) | ![Qwen Turbo T29](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T29.png) | ![FLUX.2 Klein 4B T29](../../flux2-klein-4b/outputs/T29.png) | ![FLUX.2 Klein 9B T29](../../flux2-klein-9b/outputs/T29.png) |
| [Actual record](./results/T29.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T29.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T29](../../dreamlite-mobile/outputs/T29.png) | ![DreamLite Base T29](../../dreamlite-base/outputs/T29.png) | ![Pruna DWD T29](../../pruna-dwd-klein-4b-comfy/outputs/T29.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T29.json) |

SeFi exact original SHA-256 `89d1465612b8783857bc7b31aa9a28df83e74c59a67b12365148fe997d132955` (1,411,783 bytes, RGB 1024×1024). [Sanitized actual result](results/T29.json), [independent evidence and six matched original hashes](evidence/T29_T30_independent_validation.json).

### T30 — A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms (cooperative FP32 new)

**SeFi fidelity full; preference tie SeFi, Qwen Turbo, FLUX.2 4B/9B and DWD.** SeFi shows an intricately painted peaceful Japanese garden, red arched bridge, distinct orange-and-white koi in foreground water and pink cherry blossoms, with additional Japanese pavilion. Qwen has soft watercolor washes and clear fish; FLUX.2 4B/9B and DWD show rich watercolor-paper texture, clearly identifiable koi, red bridges and blossoms. DreamLite Mobile conveys the garden and bridge but fish are simplified into oddly colored floating forms; DreamLite Base depicts a red bridge and cherry blossoms with reflective pond, yet no clearly recognizable koi. No prescribed fish count or precise composition; five strongest meet the complete prompt in different visual treatments.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T30](./outputs/T30.png) | ![Qwen Turbo T30](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T30.png) | ![FLUX.2 Klein 4B T30](../../flux2-klein-4b/outputs/T30.png) | ![FLUX.2 Klein 9B T30](../../flux2-klein-9b/outputs/T30.png) |
| [Actual record](./results/T30.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T30.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T30](../../dreamlite-mobile/outputs/T30.png) | ![DreamLite Base T30](../../dreamlite-base/outputs/T30.png) | ![Pruna DWD T30](../../pruna-dwd-klein-4b-comfy/outputs/T30.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T30.json) |

SeFi exact original SHA-256 `08ef4772901ffb5ed771f36894196334a3c9f90c6105decfafae9370e450104a` (1,893,334 bytes, RGB 1024×1024). [Sanitized actual result](results/T30.json), [independent evidence and six matched original hashes](evidence/T29_T30_independent_validation.json).

### T31 — A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes (recovered cooperative FP32 actual)

**SeFi fidelity full; preference tie SeFi, Qwen Turbo, FLUX.2 9B and DWD.** SeFi presents interconnected glass greenhouse volumes with visible plants and expansive dune field at an elevated wide angle; its pitched roof forms read contemporary rather than strongly futuristic. Qwen's immense low geodesic glass dome is the most explicitly futuristic design, although cultivation is less visible. FLUX.2 9B has repeated angular glass roof trusses, 4B one conventional pitched greenhouse, DWD a sharply detailed glass span and strong architectural lighting. DreamLite Mobile and Base depict greenhouse and dunes but panel geometry is softer/warped; Base visibly includes plants. The prompt leaves architectural style subjective; no sole overall winner.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T31](./outputs/T31.png) | ![Qwen Turbo T31](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T31.png) | ![FLUX.2 Klein 4B T31](../../flux2-klein-4b/outputs/T31.png) | ![FLUX.2 Klein 9B T31](../../flux2-klein-9b/outputs/T31.png) |
| [Actual record](./results/T31.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T31.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T31](../../dreamlite-mobile/outputs/T31.png) | ![DreamLite Base T31](../../dreamlite-base/outputs/T31.png) | ![Pruna DWD T31](../../pruna-dwd-klein-4b-comfy/outputs/T31.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T31.json) |

SeFi exact original SHA-256 `289b5c21784b15ab1c7836a73b361a40a02815db9d4196da1616c315fa72aaf8` (1,526,247 bytes, RGB 1024×1024). [Sanitized actual result](results/T31.json), [independent evidence and six matched original hashes](evidence/T31_T32_independent_validation.json).

### T32 — An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower (recovered cooperative FP32 actual)

**SeFi fidelity full (all four requested motifs visible); preference tie Qwen Turbo and FLUX.2 4B/9B.** SeFi has pronounced pixel-art grid, isometric tracks, blue locomotive, three small benches and a clock face on the tower, but the train and tower are cropped at opposite edges. Qwen gives a complete isolated station diorama with whole tower, benches and wheel/locomotive detail; 4B presents a large clock tower and sheltered platform with all elements, 9B has clear stylized pixel-art assets with fully visible clock tower and steam engine. DWD cleanly frames an isometric platform but locomotive looks more like a blue passenger carriage; DreamLite Mobile blocky and malformed details, Base simplified train and single discernible bench. No count specified beyond plural benches; stronger full-scene compositions were preferred.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T32](./outputs/T32.png) | ![Qwen Turbo T32](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T32.png) | ![FLUX.2 Klein 4B T32](../../flux2-klein-4b/outputs/T32.png) | ![FLUX.2 Klein 9B T32](../../flux2-klein-9b/outputs/T32.png) |
| [Actual record](./results/T32.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T32.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T32](../../dreamlite-mobile/outputs/T32.png) | ![DreamLite Base T32](../../dreamlite-base/outputs/T32.png) | ![Pruna DWD T32](../../pruna-dwd-klein-4b-comfy/outputs/T32.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T32.json) |

SeFi exact original SHA-256 `e70ac7e92c20ee76b575b0068f14f57aa3437d467117b368b6dd8e0aabba3e24` (1,400,473 bytes, RGB 1024×1024). [Sanitized actual result](results/T32.json), [independent evidence and six matched original hashes](evidence/T31_T32_independent_validation.json).

### T33 — A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves (cooperative FP32 new)

**SeFi fidelity full; preference tie SeFi, FLUX.2 4B/9B and DWD.** SeFi depicts a complete miniature corner-kitchen diorama with clay-like muted colors, a central kettle with a sculpted steam curl, stacked cup shelves, tiny stools and kitchen fixtures. 4B and DWD also clearly depict tactile hand-shaped clay miniature sets, with visible steaming kettles and cups; 9B has excellent modeling and textured clay surfaces in a closer interior composition. Qwen has realistic vapor and ceramic cups but reads more like a real kitchen still life than a miniature claymation set. DreamLite Mobile includes clay kettle, steam and shelving but has a close-up crop; Base shows two kettles, clean toy-like surfaces and no obvious rising steam. All four strongest retain the requested claymation character and objects.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T33](./outputs/T33.png) | ![Qwen Turbo T33](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T33.png) | ![FLUX.2 Klein 4B T33](../../flux2-klein-4b/outputs/T33.png) | ![FLUX.2 Klein 9B T33](../../flux2-klein-9b/outputs/T33.png) |
| [Actual record](./results/T33.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T33.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T33](../../dreamlite-mobile/outputs/T33.png) | ![DreamLite Base T33](../../dreamlite-base/outputs/T33.png) | ![Pruna DWD T33](../../pruna-dwd-klein-4b-comfy/outputs/T33.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T33.json) |

SeFi exact original SHA-256 `0e37961774b503dc381c20aeeb99b0f26b0561a7fd54222c340cd94ebf845a55` (1,121,371 bytes, RGB 1024×1024). [Sanitized actual result](results/T33.json), [independent evidence and six matched original hashes](evidence/T33_T34_independent_validation.json).

### T34 — A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench (cooperative FP32 new)

**SeFi fidelity full; preference tie SeFi, Qwen Turbo, FLUX.2 4B/9B and DWD.** SeFi shows a tall ornate Victorian lantern directly beside a wooden park bench in a pale paper-style graphite landscape, with nuanced shaded lawn and bare trees. Qwen's graphite linework and crosshatching, 4B's paper texture and hand-drawn trees, 9B's simple pencil outline and hatching, and DWD's detailed bench and soft shading all satisfy the request. DreamLite Mobile includes both subjects but the high-contrast rendering reads more like ink and crops the bench; Base has an ink-like treatment and faint green lawn accents, weaker monochrome fidelity. No exact composition specified, and all five strongest are credible hand-drawn monochrome sketches.

| SeFi 5B RL | Qwen Turbo | FLUX.2 Klein 4B | FLUX.2 Klein 9B |
| :---: | :---: | :---: | :---: |
| ![SeFi 5B RL T34](./outputs/T34.png) | ![Qwen Turbo T34](../../../qwen21-turbo-dual-t4-actual-t13-t50/outputs/T34.png) | ![FLUX.2 Klein 4B T34](../../flux2-klein-4b/outputs/T34.png) | ![FLUX.2 Klein 9B T34](../../flux2-klein-9b/outputs/T34.png) |
| [Actual record](./results/T34.json) | [Actual record](../../../qwen21-turbo-dual-t4-actual-t13-t50/results/T34.json) | [Actual record](../../flux2-klein-4b/results.json) | [Actual record](../../flux2-klein-9b/results.json) |

| DreamLite Mobile | DreamLite Base | Pruna DWD |
| :---: | :---: | :---: |
| ![DreamLite Mobile T34](../../dreamlite-mobile/outputs/T34.png) | ![DreamLite Base T34](../../dreamlite-base/outputs/T34.png) | ![Pruna DWD T34](../../pruna-dwd-klein-4b-comfy/outputs/T34.png) |
| [Actual record](../../dreamlite-mobile/results.json) | [Actual record](../../dreamlite-base/results.json) | [Actual record](../../pruna-dwd-klein-4b-comfy/results/T34.json) |

SeFi exact original SHA-256 `fc138eb4159d8efcf3db8c7ba6268f3b2eb7af61cd9a596f2df968c88f26f01a` (1,548,514 bytes, RGB 1024×1024). [Sanitized actual result](results/T34.json), [independent evidence and six matched original hashes](evidence/T33_T34_independent_validation.json).

Current SeFi literal fidelity **31 full / 34 reviewed, 2 partial, 1 strict count failure**, one sole preference for SeFi, twenty-six competitive ties including SeFi, four ties preferred among other models, one sole Qwen Turbo preference and two closest preferences without strict exact winners (T14 FLUX.2 9B; T28 FLUX.2 4B/9B and DWD). No whole-model conclusion.

## Resume discipline

Preserve every completed image and result byte-for-byte, verify the prior pair before resumption, admit only missing cases with budget guard, and archive each exact original. Complete source/evidence and an executed notebook are maintained privately during the ongoing session. This report is updated only after an actual output passes independent validation and visual review.


## Why the exact FP32 T4 route is slow (T02 measured)

1536.010 seconds total: CUDA0 block execution 534.408s, CUDA1 931.592s, cross-card transfer 0.740s, and remaining solver/CPU VAE/synchronization/other 69.270s combined (not separately measured). DiT compute accounts for 95.44%, transfer only 0.048%. The original 50 serial scheduler steps each execute separate positive and negative CFG forwards (100 actual calls per GPU). The split cut4 balances resident weights (~10.009/9.881GB), not time; rebalancing a synchronous model-parallel chain cannot remove the summed compute work, and risks exceeding available activation memory. Turing T4 has no native BF16 or TF32; prior FP16 attempt failed nonfinite at step12. Keep this successful exact FP32 cohort unchanged. Native BF16 on A100 with at least 28GiB free GPU memory is the preferred separate future precision cohort (existing guarded [notebook](../../../colab-ready/sefi-5b-rl-native-bf16-continuation/README.md)); the L4 cannot satisfy that notebook's current 28GiB guard. A100 timing remains unmeasured, no speedup promised. At the historical T02 checkpoint, guidance batching/overlap were untested candidates requiring independent full-shape parity and memory validation. The later actual cooperative independent-lane T13/T14, T15/T16, T17/T18, T19/T20, T21/T22, T23/T24, T25/T26, T27/T28, T29/T30, recovered T31/T32 and T33/T34 runs above establish measured overlap and sampled exact first/final parity, not a universal throughput guarantee. Do not repeat completed cases. 
