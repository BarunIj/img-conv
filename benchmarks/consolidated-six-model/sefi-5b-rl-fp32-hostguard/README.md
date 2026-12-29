# SeFi 5B RL original-FP32 disjoint dual-T4 guard run — blocked, 0/50

A distinct source-anchored FP32 model-parallel experiment was authorized for one native T01 smoke only, after the prior FP16 trials failed. It **passed an actual full-shape efficient-only FP32 SDPA guard on both Tesla T4 cards**, including genuine full-key small-query numerical reference and device transfer parity. The exact original gated 5B RL snapshot (35/35 downloaded, approximately 19.0 GB; 28 verified author/hash metadata records) was verified. However, the post-download container-aware RAM guard refused before CPU FP32 text-encoder loading. No DiT or VAE inference, no image, 0/50. The GPU session was stopped and released; no retry or unsafe fallback.

| Device | Shape | Efficient-only SDPA seconds | Max abs reference error | Peak allocated/reserved bytes |
|---|---|---:|---:|---|
| Tesla T4 cuda:0 | 1×26×5120×128 FP32 | 0.937014 | 1.825392246e-7 | 397,148,160 / 404,750,336 |
| Tesla T4 cuda:1 | 1×26×5120×128 FP32 | 0.193110 | 1.825392246e-7 | 397,148,160 / 404,750,336 |

Post-download actual available RAM: **3,900,178,432 bytes (3.632324 GiB)** versus the prespecified conservative 26 GiB requirement. The initial guard had passed before downloads. This result is not a proof all memory-conscious routes are impossible: conservative cgroup accounting can include reclaimable page cache, but that distinction was not measured or used to bypass the guard. Exact refusal: `Host RAM guard failed before exact FP32 text tower.` Both cards had 15,479,930,880 free bytes at refusal; no model weights were GPU-loaded in this test. Previous FP16 numerical failures are separate [here](../sefi-5b-rl-dualt4-preflight/README.md).

- [Actual efficient-only preflight](fp32_efficient_sdpa_gate.json), [host refusal and GPU inventory](post_download_ram_guard.json), [verified original checkpoint per-file SHA/size](verified_weight_snapshot.json), [failure](setup_error.json), [completion 0/50](completion.json).
- [Executed notebook](SeFi_5B_RL_FP32_BlockSplit_ExecutedHostGuard.ipynb), [source patch](source_patch.diff), [source hashes](source_patches.json), [exact canonical 50 prompts](canonical_cases.json), [model plan](model_plan.json).
- Official checkpoint revision `4e1fbe9162c68f434aa505fcd1395902c798be72`, code `f5d85ef656b974a25f2e45fce4a17a3eeeea7eef`. No credentials saved. Prepared split math never ran because the prespecified guard correctly stopped the trial.
