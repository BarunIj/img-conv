# GE-Sim 2.0 — official G02 validation preparation, G01 replay smoke plan

**Status: 10/10 exact official G02 inputs and CPU geometry preflights verified; 0/10 actual world-model rollouts.** The separate G01 FP32 T4 corrected retry verified all six official checkpoint files, loaded with zero key mismatch, completed both four-step denoising phases and hit CUDA OOM inside exact VAE decode. **3/3 available official G01 scenarios now produced actual decoded outputs, 225 original PNGs across 25 frames ×3 views ×3 distinct bounded scenarios.** [Final all-three actual visual report, exact inputs and timing evidence](G01_All_Three_Actual_Distinct_Replays.md). All three results are verified, not full episodes or ten scenarios. V4 preserved genuine denoised latents and pose before the 300s client timeout; separate exact FP32 VAE-only slicing recovery successfully decoded 25 frames ×3 views (75 original PNGs) in 70.704s. [Actual decoded output, original MP4 and evidence](G01_V4_Actual_Decode_Recovery.md). A third, materially distinct real FP32 staged experiment successfully moved the merged transformer to CPU after both denoising phases, reclaiming 11.81 GiB in 6.984s, but unchanged FP32 VAE decode still OOM. [Actual staged attempt 3 evidence](G01_T4_Actual_Attempt3_Staged_VAE_OOM.md). [Actual attempt 2 evidence and source-compatible untested memory hypothesis](G01_T4_Actual_Attempt2.md). [Attempt 1 notebook-manifest diagnosis and v2 notebooks](G01_T4_Actual_Attempt1.md). No quantitative physics score, full-episode success, closed-loop policy score or pooled end-to-end latency claim is made.

## Official artifacts and weight inventory

- [Pinned AgibotTech source](https://github.com/AgibotTech/GE-Sim-V2/tree/508c60f1a737a54ad2aaa974e63489c7f0c1b1a2), [official model snapshot](https://huggingface.co/agibot-world/Genie-Envisioner-Sim-v2.0/tree/65bce46a20966507be85e4d33359e5cc3c7d7751), [technical report](https://arxiv.org/abs/2605.27491). Public ungated weights. The project released the distilled simulator in June 2026, then separate G02/YAM video-only evaluation checkpoints October 2026.
- GE-Sim's declared 2B backbone is separate from the VAE and optional G01 Pose Expert. Actual stored tensor-element counts (weights **and any buffers**, not blindly equated to learned parameters) measured by metadata-only bounded safetensors HTTP range reads. See [tensor inventory](model_tensor_inventory.json).

| Component | Stored tensor elements | Disk weight bytes | Stored precision |
|---|---:|---:|---|
| G02 20-step video-only trunk | 1,969,082,368 | 3,938,231,616 | BF16 |
| YAM 20-step video-only trunk | 1,969,082,368 | 3,938,231,616 | BF16 |
| G01 distilled video + Pose Expert | 2,132,831,276 | 4,265,803,768 | BF16 |
| Shared Wan VAE | 126,892,531 | 507,591,892 | FP32 |
| Optional pi05 policy (not used) | 3,616,757,520 | 7,473,091,320 | BF16 + FP32 |

G02 + VAE totals 2,095,974,899 stored elements; G01 + VAE totals 2,259,723,807. Checkpoints also carry fixed prompt embeddings; no separate text encoder is loaded. G02 exact model SHA `4efe8d38c813132f367b3129e87036e3ce37dd23e2b6c466a21bb924608b7ec6`; G01 SHA `3c0518dae1d7723b8d79ea735a22dd4ff4ff8b956fb04ec95f683b6e99006d47`; VAE SHA `d6e524b3fffede1787a74e81b30976dce5400c4439ba64222168e607ed19e793`. The notebook verifies actual weights before load and uses no substitutions. The G01 H100 25-frame ~2.3-second claim in the authors' paper is not our measured result and does not apply to G02's 20-step teacher.

Model and data noncommercial CC BY-NC-SA 4.0; adapted Diffusers/Cosmos code Apache 2.0. Optional pi05 policy (not used) has separate Gemma and openpi terms. See [upstream license notes](https://github.com/AgibotTech/GE-Sim-V2#license) and [WorldOracle validation dataset](https://huggingface.co/datasets/WorldOracle/worldoracle-validation). These are research-only tests, not commercial deployment approval.

## Exact G02 input plan

[Public WorldOracle validation release](https://huggingface.co/datasets/WorldOracle/worldoracle-validation/tree/f1eb3cb313b6631c57b74dee22688b5380a4acea), first fixed official human-operated validation episode IDs, stratified 3 towel, 3 fruit, 2 pouring, 2 drawer. The original parquet bytes carry action and state trajectories exactly; camera calibration, task schemas and 3 first-frame camera PNGs are SHA-256-verified against `inputs/SHA256SUMS`. Total original trajectory length 35,873 frames at 30FPS. Ground-truth GT tar bundles are separately available; only initial inputs downloaded for this preflight. Preserve original bytes, no action trajectories invented, no physical robot use or policy-generated action commands.

![Official input task-area crops — NOT model predictions](G02_original_task_area_crops.jpg)

These are intentionally cropped visual summaries only: original full three-view inputs are preserved unchanged for evaluation and linked by publisher paths in the ledger. Original public wrist shots contain incidental lab personnel; avoid reposting uncropped views unnecessarily. No identity inference. Review any generated frames before publication.

| ID | Benign action | Original episode | Recorded frames | Duration (s) | Status |
|---|---|---|---:|---:|---|
| G02-01 | hangtowel | ep000018 | 3,526 | 117.53 | CPU geometry verified, GPU model not run |
| G02-02 | hangtowel | ep000019 | 3,519 | 117.30 | CPU geometry verified, GPU model not run |
| G02-03 | hangtowel | ep000020 | 3,711 | 123.70 | CPU geometry verified, GPU model not run |
| G02-04 | pickfruit | ep000014 | 3,546 | 118.20 | CPU geometry verified, GPU model not run |
| G02-05 | pickfruit | ep000028 | 3,529 | 117.63 | CPU geometry verified, GPU model not run |
| G02-06 | pickfruit | ep000040 | 3,577 | 119.23 | CPU geometry verified, GPU model not run |
| G02-07 | pourwater | ep000005 | 3,569 | 118.97 | CPU geometry verified, GPU model not run |
| G02-08 | pourwater | ep000020 | 3,826 | 127.53 | CPU geometry verified, GPU model not run |
| G02-09 | pulldrawer | ep000026 | 3,563 | 118.77 | CPU geometry verified, GPU model not run |
| G02-10 | pulldrawer | ep000032 | 3,507 | 116.90 | CPU geometry verified, GPU model not run |

[Complete exact case ledger](G02_exact_10_validation_cases.json) includes remote path, every input file SHA/size, official GT archive metadata (not downloaded), sampling settings, original episode identity, and duration. The unmodified official `scripts/infer_worldoracle.py --dry-run` passed all 10 selected input/geometry cases, rendering first-frame trajectory-conditioning bands. **That is geometry-only preflight evidence, not generated video**. Initial stock SciPy 1.17.0 changed Euler-vector input behavior; pin SciPy 1.16.3 (verified with actual vector behavior), and the unmodified official CPU preflight passes. [Actual geometry-only preflight evidence](GE_Sim_G02_10_Official_CPU_Geometry_Preflight.zip).

## Native vs free T4 constraints and reproducibility

G02 source's `load_pipeline` hardcodes BF16 transformer, VAE and embeddings, plus BF16 conditioning; no official dtype override exists in its CLI. Tesla T4 (sm75, 14.56 GiB usable) lacks native BF16. No inference attempted on that unsupported configuration. Use native-BF16 Ampere-or-newer CUDA hardware, the exact checkpoint, 20 steps, seed42, 25-frame chunks, 4 memory frames, 384×512 per view × three views, 30FPS, CFG1, no distillation. VAE slicing is official. The provided [native G02 notebook](GE_Sim_V2_Official_G02_10_Validation_and_G01_Smoke.ipynb) checks native BF16 before downloads, supports complete episodes (`G02_MAX_CHUNKS=0`), explicit partial debug clips if set nonzero, and CPU geometry-only mode. The complete ten episodes are long (~1,435 chunks total), so budget runtime accordingly. It preserves all actual original official JPG frames, SHA, silent tiled MP4, input references and recorded actions, wall time, exact configs, and per-episode archive. No official WorldOracle score without GT/evaluator.

### Separate optional G01 authentic recorded replay smoke (not G02)

Source supports explicit `float32` or `bfloat16` G01 config, not FP16. Pose Expert merged weights + VAE FP32 static tensor bytes about 9.04GB (~8.42GiB) before activations; source allocates full model on GPU, no stock server CPU offload option. The [dedicated 25-frame G01 FP32 T4 smoke notebook](GE_Sim_V2_G01_FP32_T4_25_Frame_Smoke.ipynb) only proceeds if exact Turing compute capability, free VRAM covers weights + 4GiB conservative reserve, and PyTorch confirms memory-efficient SDPA eligibility for 25,344 cross-view tokens, 16 heads, 128 head dim. A float32 math-fallback score tensor alone exceeds T4 capacity; disable CUDA math fallback and stop at actual kernel/preflight failure. Run on an otherwise free GPU only, no repeat heavy crash testing. Check strict model metadata key/shape equality and load logs before inference. Exact official demo_001 has 299 actions: pick facial cleanser and place in basket; smoke uses only its first 25 exact recorded actions. No policy/robot connection or dummy backend, no pooled G02 score, no claim of complete G01 episode. Preserve actual server-returned raw frames, decoded per-view PNGs, predicted Pose Expert states, silent video, inputs and timings. [G01 official demo manifest](G01_official_demo_manifest.json) includes checksums for all 3 official samples.

## Status ledger

- Native BF16 G02: 10 verified original fixture cases + 10 official CPU geometry preflights, 0 GPU outputs.
- T4 G01 FP32: authored bounded candidate, not yet executed. This is an optional separate replay, not a substitute for G02 checkpoint.
- Dataset/model are ungated, but hardware/runtime compatibility and GPU availability remain distinct prerequisites.

No fake outputs, no benchmark training, no external model substitution, no actual policy/robot control.
