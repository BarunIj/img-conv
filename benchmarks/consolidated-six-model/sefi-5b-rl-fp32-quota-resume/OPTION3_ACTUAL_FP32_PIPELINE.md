# SeFi-Image 5B RL — Option 3 exact FP32 CFG pipeline

**Successful physical dual-T4 calibration:** the final tiger PNG, decoded from the pipelined FP32 latent using the original default CPU attention flags, is **byte-for-byte identical** to the original sequential FP32 T02 reference. Zero differing RGB values. T02 remains one existing benchmark case, not a new test count. Original benchmark status before continuation: **12/50**, 38 remaining.

## Exact setup
- SeFi-Image/SeFi-Image-5B-RL; weights revision `4e1fbe9162c68f434aa505fcd1395902c798be72`; official author source revision `f5d85ef656b974a25f2e45fce4a17a3eeeea7eef`.
- Exact T02 input `tiger`, 1024×1024, 50 steps, CFG 4, seed 42; original FP32 conditioning, noise, author solver, DiT and CPU VAE. No reduced precision, changed prompts, re-seeding or replicated DiT.
- Two Tesla T4 cards, one memory-balanced split (6 double + 4 single blocks GPU0; 17 single + output GPU1); real conditional/unconditional stage pipelining. GPU1 conditional and GPU0 unconditional overlap, with explicit CUDA events and synchronized handoff. This is one prompt, not four prompts or a claim of a 50/50 timing split.
- Original reference [T02 and seven-model comparison](actual/README.md). [Option 2's actual overflow evidence](OPTION2_ACTUAL_FP16_DIAGNOSTIC.md).

## Timing and GPU evidence
| Metric | Measured |
|---|---:|
| Prior sequential FP32 original T02 total inference | 1536.009851936 s (25m 36s) |
| Pipeline scoped-CPU-decode experiment incl. first-step sequential check | 1256.147843429 s |
| First-step extra sequential check | 27.365076317 s |
| Pipeline inference net of extra parity check (math-only CPU decoder in this run) | 1228.782767112 s (20m 29s) |
| Ratio versus prior measured T02 (math-only decode timing, not an exact default-decoder end-to-end measurement) | 1.250025548× |
| Sum of actual paired GPU work walls across 50 steps | 1149.699825230 s |
| Strict measured CUDA-event overlap lower bound | 246.609136196 s |
| Pairs with positive measured overlap / simultaneous nonzero GPU utilization | 50/50 / 50/50 |
| Cumulative GPU0 / GPU1 CUDA event durations | 497.196764 / 899.112197 s |
| GPU0 / GPU1 peak allocated | 11,571,080,704 / 11,430,466,560 bytes |
| GPU0 / GPU1 peak reserved | 12,836,667,392 / 12,144,607,232 bytes |
| Exact default CPU decoder replay, including VAE load, no denoising | 73.951421298 s |

First-step reference versus pipeline branch tensors: conditional SHA `57010cdc1ee41dd0d81e70051f7db4f72bcb89c6821e9f46b3c23dd35456bdc7`, unconditional SHA `7fc71578633a47baf260d438205330df3b5f41fb24823be3076817aabaedf18b`; both equal byte-for-byte, shape [1,144,64,64], max absolute difference 0. The pipeline net time above is not silently combined with the separate recovery replay; exact default-decoder end-to-end speed will be measured on the new pair.

## Decoder correction and bit-identical proof

1. First run completed all 50 pairs in 1153.541630240 s measured pair wall with 246.509967416 s event-overlap lower bound. It then failed in the CPU VAE because GPU efficient-only SDPA settings were global, disabling the CPU math backend. No image was claimed; the process had no final latent checkpoint.
2. One cached-weight retry kept denoising unchanged, saved the final CPU FP32 texture latent **before** decode, and scoped CPU math SDPA to the VAE. It generated a native 1024² image with SSIM 1.0 and PSNR 100.803526 dB. Independent byte comparison found exactly 17 of 3,145,728 RGB channel values differing by 1; no larger errors. This math-only variant was not bit-identical.
3. Original baseline source restricted efficient SDPA only inside the DiT forward. The original CPU VAE used default attention flags. A fresh **CPU-only** subprocess with original default flash, math and efficient flags all enabled decoded the saved, hash-verified native latent; no denoising or text encoding was repeated.

| Integrity metric | Exact CPU replay |
|---|---|
| Final 50-step FP32 texture checkpoint | [1,128,64,64], SHA-256 `168f1c4b8bb9f323e2257f2edca675f77304b4c33be9f64e7bd72ad073891782` |
| Original reference PNG SHA-256 | `256e25fc3580938632e988dda0ae79b6ca8cdce33e145898efb73a776228fd3a` |
| Replayed PNG SHA-256 | `256e25fc3580938632e988dda0ae79b6ca8cdce33e145898efb73a776228fd3a` |
| Independent complete PNG byte comparison | **Equal** |
| Differing RGB channels / maximum difference | **0 / 0** |

The exact same original PNG is already displayed in the [actual T02 gallery](actual/README.md); no duplicate image is counted or published. Native latent and original archives retained in private workspace. No private conditioning or credentials published.

## Durable archive integrity
- Initial failed CPU decode ZIP `4fefe16cd876cafbbf1571bd428b273e3061ff66a0ba061a2f33d0f15f3f531d`.
- Successful math-only/latent checkpoint ZIP `5110a1dd2495739165752c2b651721e434b6430d5f0629af715c124f538575bf`.
- Exact default CPU replay proof ZIP `49c16fd855b96eca10764cc9724ecca3e90663671ceecf35aa344c8fffbc6813`.
- Executed final notebook `ae3951f6d1efc5e27525253cb8e942fdd239c1331e801cf80db61cdc6001ab86`.
- All ZIP CRC checks passed. Completed calibration GPU stopped and accelerator disabled, global zero before next launch, latest conservative reading 41:31/45h.

## Continuation
Two independent prompt lanes prepared, exact original Phase1 FP32 encoder regeneration and independent seed/noise, four branch-stage microbatches per group step, first and final per-lane sequential branch parity, final latent checkpoints before either decode, and the original default CPU attention flags restored only for CPU VAE.
First pair T13 and T14 launched on a single fresh T4×2 session after exact T02 proof. No further originals claimed until validation and archive. Default OFF continuation source SHA `c2b7bcbb856a415abfa972072e0ee30f46a5957e5f3aefd103766183abec45cf`.
