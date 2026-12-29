# SeFi-Image 5B RL — native FP32 dual-T4 two-subprocess result (T01)

**1/50 genuine original images; T01 success.** This distinct route succeeded after the previous two FP16 failures at step 12 and separate conservative FP32 host guard refusal. It does not establish native BF16 support on T4 or prove the remaining 49 prompts. No substitutions, lower step counts, quantized approximations, or math SDPA fallback.

## T01 exact prompt, settings and original output

| Input | Output |
|---|---|
| Text-only: **lion** | ![T01 original native 1024×1024 lion](outputs/T01.png) |

Visually inspected actual PNG: coherent photorealistic portrait, natural-looking golden mane, distinct eyes, muzzle and whiskers, defocused muted environment. No obvious grid or pseudo-text corruption. This is a subjective visual prompt-adherence review of a single image, not a model-wide score.

- Canonical ID T01; seed 42; 1024×1024 RGB; 50 original scheduler steps, CFG4.0; timestep-shift alpha0.3 and delta-t0.1; official blank conditioned comparison.
- Original PNG SHA-256 `d57909ef4e1f2e73b3426ef83a1c48966e83f49f8169a6b3013a89ef02fd1ccd`; RGB standard deviation50.34435; 1,790,307 bytes. Original archive CRC and all embedding/result hashes checked.
- Exact original author [model repository](https://huggingface.co/SeFi-Image/SeFi-Image-5B-RL), pinned checkpoint revision `4e1fbe9162c68f434aa505fcd1395902c798be72`, [source revision](https://github.com/jmliu206/SeFi-Image/tree/f5d85ef656b974a25f2e45fce4a17a3eeeea7eef). Author's license CC BY-NC 4.0, gated weights not redistributed. 35/35 repository snapshot files fetched; 28 recorded file hashes totaling 19,013,902,729 bytes, including 12 SHA-verified author LFS blobs. Original model weights unchanged; BF16 storage expanded to FP32 computation.

## Measured execution and resources

| Measurement | Actual value |
|---|---:|
| Official snapshot download + verify | 173.569s |
| Stage1 Qwen load + both prompts | 41.829s |
| Prompt encode lion / blank | 6.873s / 2.570s |
| Stage2 exact model load (including assignment) | 131.597s |
| Strict original DiT tensor assignment | 66.800s |
| Native T01 inference with precomputed prompt, 50 steps + CPU VAE | **1595.864s (26m35.9s)** |
| Equivalent inference/50 steps, includes VAE overhead | 31.917s |
| DiT phase CUDA0 calls/time | 100 / 499.036s |
| DiT phase CUDA1 calls/time | 100 / 1026.644s |
| Cross-device transfers | 0.804s |
| Peak CUDA0 allocated / reserved | 11,548,224,000 / 12,087,984,128 bytes |
| Peak CUDA1 allocated / reserved | 11,326,477,312 / 11,746,148,352 bytes |
| Stage1 host peak RSS | 10,602,786,816 bytes |
| Stage2 host peak RSS | 6,081,921,024 bytes |
| Minimum stage1 raw / estimated host headroom | 2,525,655,040 / 24,485,621,760 bytes |
| Minimum stage2 raw / estimated host headroom | 4,917,579,776 / 6,198,255,616 bytes |

Both cards enumerated actual Tesla T4 compute capability7.5, 15,636,037,632 bytes each (not pooled). Native BF16 absent. Phase1 and phase2 independently passed full-shape FP32 efficient-only SDPA ([1,26,5120,128]) and sampled full-key reference parity: max abs error1.825392246e−7 on both GPUs. Phase1 genuinely distributed Qwen over both T4s: each prompt executed 17 decoder layers on CUDA0 and19 on CUDA1; FP32 parameters 8,419,120,128 and7,670,752,256 bytes respectively. Stage1 produced verified prompt and blank safetensors, each with FP32 [1,1024,7680] and int64 [1,1024,4] tensors. Both hashes recomputed after download. Controller recorded **0 MiB GPU allocation on both cards** and 14912 MiB free immediately after phase1 child exited, before starting phase2. Stage2 streamed six original shards to strict split: GPU0 10,009,149,440 bytes, GPU1 9,881,355,264 bytes; single transformer block cut index4. The two GPU phases run serially on separate assigned blocks (not an independent model on each card and not simultaneous 2× speedup). All outputs finite; 100/100 native CFG passes on each GPU. Real observed host RSS contradicts speculative <3–4GiB RAM claim; no sustained guard lows. Torch2.11.0+cu130, Diffusers0.43.0, Transformers5.27.1. Exact source patches and runtime metadata included.

## Scope and limitations

T01 is successful, **49 remaining prompts not run**. At the measured 1595.864s/image, 49 more require approximately21.72h of inference alone on this path, incompatible with the approximately4h remaining free Kaggle quota at teardown. GPU was turned OFF after verified output/archive export. A native BF16 A100 route is a separate untested alternative, not a timing comparison. The two-process approach removes the simultaneous text encoder/DiT resident stack while preserving the original FP32 math; it does not make T4 natively BF16 or fast.

## Reproduction and evidence

- [Exact executed notebook](executed.ipynb), [phase1 source](phase1.py), [phase2 source](phase2.py), [exact source changes](source_patch.diff).
- [Canonical 50 prompts](canonical_cases.json), [completion](completion.json), [T01 result and timings](results/T01.json), [runtime metadata and hashes](run_metadata.json), [verified checkpoint manifest](verified_weight_snapshot.json).
- [Separate text stage and embedding hashes](phase1_text_stage.json), [stage1 memory](phase1_memory_watch.json), [stage2 memory](phase2_memory_watch.json), [stage1 gate](phase1_fp32_efficient_sdpa_gate.json), [stage2 gate](phase2_fp32_efficient_sdpa_gate.json).
- [Archive member SHA-256 and sizes](actual_archive_members.json). Complete original output archive SHA-256 `5beabf30ac9b409dcd01ba8a12272b2e1e2d4f567a2d3aa03d73aa86606614bc` (60,492,260 bytes) preserved privately in user Library with both exact prompt embeddings; embeddings are not redistributed here. Contains 35 members, all CRC validated. No auth credentials or model weights published.
- Prior FP16/host evidence retained separately in [dual-T4 preflight](../sefi-5b-rl-dualt4-preflight/README.md) and [FP32 hostguard](../sefi-5b-rl-fp32-hostguard/README.md). [Guarded source plan](../sefi-5b-rl-fp32-two-process/README.md) preceded this actual run.

## Future exact resume (source prepared; not executed)

[Resume T02–T50 notebook](resume_T02_T50.ipynb) is based on the actual successful precision path. It requires the previous exact evidence ZIP (at least the original T01), verifies T01 SHA and full original configuration and refuses to overwrite previous results. It checks all prior result/image pairs and skips verified IDs. It preserves the same canonical prompt, resolution, steps, CFG, seed, exact immutable weights and execution route. Authorization defaults false; manually set a bounded START/END range only with sufficient quota, then enable. GPU initialization, gate, strict weight assignment and finite diagnostics remain required. New orchestration is compile- and original-archive-lock-tested only, not executed; this does not change the result of 1/50. Remaining 49 estimated ≥21.72h from one measured T4 output, plus setup, so do not waste the remaining ~4h attempting all. Consider separate native BF16 hardware once available.
