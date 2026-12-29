# GE-Sim G02: actual dual-T4 FP32 bounded first-chunk benchmark

**In progress: 1/10 official distinct fixtures completed with actual model output, 75 RGB frames.** G02-04, G02-07 and G02-09 are the authorized continuation in the same Kaggle session; the remaining canonical fixtures have only exact verified inputs/geometry. Do not count latent checkpoints or preflight images as model outputs.

## Exact source and scope

- Official [GE-Sim](https://github.com/AgibotTech/Genie-Envisioner-Sim) source revision `508c60f1a737a54ad2aaa974e63489c7f0c1b1a2`.
- Official [model](https://huggingface.co/agibot-world/Genie-Envisioner-Sim-v2.0) revision `65bce46a20966507be85e4d33359e5cc3c7d7751` and [WorldOracle validation inputs](https://huggingface.co/datasets/WorldOracle/worldoracle-validation) revision `f1eb3cb313b6631c57b74dee22688b5380a4acea`.
- One 25-frame bounded first chunk, native 512×384 each of top_head, hand_left and hand_right camera views; seed 42, 20 full denoising steps, CFG 1, original 30 FPS prompt embedding (512 tokens), exact official action and state data. No replacement model, external text prompt, changed resolution, new weights or altered official source. Does not run full episode, real-time or closed-loop robot control.
- The native release's BF16 weights are expanded **exactly to FP32 for an experimental alternate T4 compute**, not official native BF16 output. Two separate T4 devices: FP32 DiT on GPU0; original FP32 VAE on GPU1, official whole-camera batch slicing without temporal/spatial reductions. All 570 original DiT state keys loaded strictly; original BF16 source weights 3,938,231,616 bytes.
- Prior FP16 experimental test failed at first denoise callback with `AssertionError: Nonfinite latent at step 0`, after genuine full-shape efficient-only SDPA probe and strict state load; zero decoded outputs. Actual failure evidence ZIP SHA-256 `5cb08b0855bec9dfad094506c1cead2c6d6451f0b862b9754b6a8358b61f10cb`. One materially different FP32 correction subsequently passed the complete actual inference.

## Actual case G02-01 – hang towel (episode ep000018)

| Item | Verified result |
|---|---|
| Input | Exact official initial three camera PNGs, recorded calibration and trajectory; 9 original source files hash-verified |
| Generated | 25 frames × 3 camera views, 75 original 512×384 RGB images. Raw array uint8 shape [25,3,3,384,512] |
| Denoise | All 20 finite callbacks, scheduler latent shape [3,16,7,48,64] FP32 |
| Time | Phase1 1423.670 s including model startup and denoising/encode 1379.850 s; phase2 78.956 s including decode 63.060 s; total 1502.627 s (~25.04 min) |
| Peak | GPU0 11.111 GiB, VAE GPU1 4.210 GiB |
| Actual efficient-only attention probes | 25344², 8448² and 25344×512; no GPU math fallback, small FP32 CPU dense-reference error 6.1989e-6 |
| Private original ZIP | SHA-256 `c0259064e4b147364f8170ebeede201972c8892ab7501a2a098d11b9471c03a9`; 40,875,571 bytes; CRC, all 98 manifest records, all 9 original source SHA-256 and all 20 callbacks independently verified |
| Raw original frame array SHA-256 | `4973c64a438e3c56350dd42a60a2e646c643a267550cfd7b361cafe54cd1efec` |
| Derived silent preview | 25 frames at 30fps, three native views horizontally concatenated, H.264 1536×384, 0.833 s, private original archive |

### Inline task-only diagnostic preview

![Task-only crop of original conditioning and actual model frames 0 and 24](G02-01/task_only_diagnostic_preview.png)

Explicit derivative preview: original conditioning overhead photo resized to model frame dimension then cropped; actual generated overhead frames 0 and 24 cropped identically, not raw model output. Crop x=132..469,y=226..379 of normalized 512×384 frame, excludes incidental lab background. Model output shows gripper advancing toward yellow towel; purple/yellow towel arrangement and table recognizable. Other camera views show viewpoint/arm motion. No claim that hanging completes, actual physical robot control or agreement with withheld ground truth (not downloaded). Full original actual frames and video are retained in private evidence delivered separately to the benchmark owner.

Preview includes material from WorldOracle/worldoracle-validation (WorldOracle), [dataset source and CC BY-NC-SA 4.0](https://huggingface.co/datasets/WorldOracle/worldoracle-validation). Task-only original crop derivative is offered under CC BY-NC-SA 4.0 with source attribution; no commercial-use claim. This asset-specific license is independent of repository's general source license.

## Reproducibility evidence

[G02-01 actual outputs manifest](G02-01/actual_output_manifest.json), [exact original input checksums](G02-01/exact_case.json), [recorded actions](G02-01/exact_recorded_action_first25.npy) (25×52 FP32), [state values](G02-01/exact_recorded_state_first25.npy) (25×208 FP32), [all denoising callbacks](G02-01/denoise_progress.json), [model key loading](G02-01/load_provenance.json), [actual SDPA probe](G02-01/sdpa_probe.json), [VAE stage](G02-01/decode_stage.json), [weight checksums](weights_verified.json) and [executed notebook source, outputs stripped](G02_Dual_T4_FP32_Executed_Source_Stripped.ipynb). Notebook continuation cell requires prior same-session actual first ZIP and source SHA; never Run All to duplicate a completed case. Raw personal/lab-background image assets and full original original video not republished here; private evidence retains exact bytes.
