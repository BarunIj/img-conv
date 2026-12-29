# GE-Sim G02: actual dual-T4 FP32 bounded first-chunk benchmark

**Completed 4/10 canonical validation fixtures, covering all four distinct official task categories: 300 actual original RGB frames, 4 short silent videos.** Remaining six canonical fixtures have only verified inputs/geometry, not generated output. This is an explicitly bounded first-chunk test, not all ten or full episodes. No latent or preflight image counted as actual output.

## Exact source and scope

- Official [GE-Sim](https://github.com/AgibotTech/GE-Sim-V2) source revision `508c60f1a737a54ad2aaa974e63489c7f0c1b1a2`.
- Official [model](https://huggingface.co/agibot-world/Genie-Envisioner-Sim-v2.0) revision `65bce46a20966507be85e4d33359e5cc3c7d7751` and [WorldOracle validation inputs](https://huggingface.co/datasets/WorldOracle/worldoracle-validation) revision `f1eb3cb313b6631c57b74dee22688b5380a4acea`.
- One 25-frame bounded first chunk, native 512×384 each of top_head, hand_left and hand_right camera views; seed 42, 20 full denoising steps, CFG 1, original 30 FPS prompt embedding (512 tokens), exact official action and state data. No replacement model, external text prompt, changed resolution, new weights or altered official source. Does not run full episode, real-time or closed-loop robot control.
- The native release's BF16 weights are expanded **exactly to FP32 for an experimental alternate T4 compute**, not official native BF16 output. Two separate T4 devices: FP32 DiT on GPU0; original FP32 VAE on GPU1, official whole-camera batch slicing without temporal/spatial reductions. All 570 original DiT state keys loaded strictly; original BF16 source weights 3,938,231,616 bytes.
- Prior FP16 experimental test failed at first denoise callback with `AssertionError: Nonfinite latent at step 0`, after genuine full-shape efficient-only SDPA probe and strict state load; zero decoded outputs. Actual failure evidence ZIP SHA-256 `5cb08b0855bec9dfad094506c1cead2c6d6451f0b862b9754b6a8358b61f10cb`. One materially different FP32 correction subsequently passed the complete actual inference.

## Final four-category measured summary

| Case | Exact official task and episode | Actual frames | Encode+denoise (s) | VAE decode (s) | Both process phases (s) |
|---|---|---:|---:|---:|---:|
| G02-01 | hangtowel / ep000018 | 75 | 1379.850 | 63.060 | 1502.627 |
| G02-04 | pickfruit / ep000014 | 75 | 1381.970 | 63.246 | 1504.192 |
| G02-07 | pourwater / ep000005 | 75 | 1378.576 | 63.337 | 1500.402 |
| G02-09 | pulldrawer / ep000026 | 75 | 1378.387 | 63.522 | 1500.929 |
| **Mean** | **four actual cases** | **300 total** | **1379.696** | **63.291** | **1502.037 (~25.03 min)** |

Independent validation: final ZIP SHA-256 `903c0904de3886766005722f4df7f45aa6d0c0c4d92f370d870b76f45475381c`, 155,386,667 bytes, CRC clean; **395** manifest records, **36** exact source input checks, **80** finite denoising callbacks, 300 RGB JPEGs at native 512×384, all four 25-frame silent videos 1536×384 at30fps. Earlier 299 case files from three-case checkpoint byte-identical. Each exact raw original array shape [25,3,3,384,512] uint8; all individual latent arrays finite FP32. Original ZIP/individual videos are retained privately, supplied separately to owner. Final executed notebook SHA-256 `be99c51ab191bdfab6e81b5d5e0da4bb358482f2103c594a78d5b61c637da9b0`; all ten source cells verified exact and final status recorded. Repository source notebook stripped of outputs, same source cells.

GPU resource closeout: same exclusive Kaggle dual T4 session ~2h06m (includes setup, failed FP16, all four FP32 outputs and backups). Initial measured remaining weekly quota 2h34m; conservative residual estimate ~28m, sidebar rounded/stale during run and no exact refreshed post-stop balance available. Accelerator **None**, Draft Session **off**, `Session stopped` observed after final verified archive and notebook. No fifth case launched: a fifth ~25 min test would not leave safe buffer. Remaining G02-02/03 (hangtowel), G02-05/06 (pickfruit), G02-08 (pourwater), G02-10 (pulldrawer) unrun. No paid resources.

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

[G02-01 actual outputs manifest](G02-01/actual_output_manifest.json), [exact original input checksums](G02-01/exact_case.json), [recorded actions](G02-01/exact_recorded_action_first25.npy) (25×52 FP32), [state values](G02-01/exact_recorded_state_first25.npy) (25×208 FP32), [all denoising callbacks](G02-01/denoise_progress.json), [model key loading](G02-01/load_provenance.json), [actual SDPA probe](G02-01/sdpa_probe.json), [VAE stage](G02-01/decode_stage.json), [weight checksums](weights_verified.json) and [executed notebook source, outputs stripped](G02_Dual_T4_FP32_Executed_Source_Stripped.ipynb). Notebook continuation cell requires prior same-session actual first ZIP and source SHA; never Run All to duplicate a completed case. Raw personal/lab-background image assets and full original video not republished here; private evidence retains exact bytes.

## Actual G02-04 – pick fruit (episode ep000014)

![Task-only crop of original fruit conditioning and actual generated frames 0 and 24](G02-04/task_only_diagnostic_preview.png)

Same exact methodology, native size, seed, full 20 scheduler steps and official original camera/action inputs. Task crop x=66..486,y=175..360 on each 512×384 normalized overhead image. Fruit and baskets/bowls remain recognizable; right gripper moves inward toward center fruits while wrist views change perspective. This short model prediction does **not** demonstrate a completed grasp.

- Actual 75 RGB frames (25×3), all 20 callbacks finite. GPU0 peak11.111 GiB; VAE4.210 GiB.
- Encode+denoise1381.970 s; VAE63.246 s; total phases1504.192 s (25.070min).
- Raw original frame-array SHA-256 `1a19497472e5ecf01a0c80ebbf49d55cefdae04c6a00fa80e5441a4246aa9e49`.
- [Exact source checksums](G02-04/exact_case.json), [output manifest](G02-04/actual_output_manifest.json), [motion actions](G02-04/exact_recorded_action_first25.npy), [state](G02-04/exact_recorded_state_first25.npy), [finite scheduler callbacks](G02-04/denoise_progress.json), [timing/peak](G02-04/latent_stage.json), [decode](G02-04/decode_stage.json).

## Actual G02-07 – pour water (episode ep000005)

![Task-only crop of original water task conditioning and actual generated frames 0 and 24](G02-07/task_only_diagnostic_preview.png)

Same verified upstream source/weights/settings. Task crop x=88..454,y=174..338 on normalized overhead image; lab personnel omitted. Three vessels remain recognizable and their positions are visually consistent. Left gripper advances toward red vessel; wrist-view perspectives change. No successful liquid pour is demonstrated within generated 25-frame horizon.

- Actual 75 RGB frames (25×3), all 20 callbacks finite. GPU0 peak11.111 GiB; VAE4.210 GiB.
- Encode+denoise1378.576 s; VAE63.337 s; total phases1500.402 s (25.007min).
- Raw original frame-array SHA-256 `76cd1e87ef523b66f57c53567c54050ea37a1a78b90fbf8e7a248d63c43fc133`.
- [Exact source checksums](G02-07/exact_case.json), [output manifest](G02-07/actual_output_manifest.json), [motion actions](G02-07/exact_recorded_action_first25.npy), [state](G02-07/exact_recorded_state_first25.npy), [finite scheduler callbacks](G02-07/denoise_progress.json), [timing/peak](G02-07/latent_stage.json), [decode](G02-07/decode_stage.json).

Both above previews use actual task crops and original conditioning inputs under the same explicit CC BY-NC-SA 4.0 source attribution and share-alike license stated above. No claim of successful real robot operation, full episode success or general video model accuracy.

## Actual G02-09 – pull drawer (episode ep000026)

![Task-only crop of original drawer task conditioning and actual generated frames 0 and 24](G02-09/task_only_diagnostic_preview.png)

Same official exact original weights, actions, camera and geometry with explicitly experimental FP32 precision, no further compatibility changes. Task-only crop x=86..459,y=103..344 on normalized overhead image. The colorful drawer structure and banana remain recognizable; right gripper shifts inward toward the green drawer, wrist views show camera changes, but the visible bottom drawer starts open and no clear completed pull is established. This 0.833s prediction cannot be treated as task completion.

- Actual 75 RGB frames (25×3), all 20 callbacks finite. GPU0 peak11.111 GiB, original native sliced FP32 VAE4.210 GiB.
- Encode+denoise1378.387 s; VAE63.522 s; total process phases1500.929 s (25.015min).
- Raw original-frame-array SHA-256 `971d22268e254e1aa641a08aa524696fe45a0769b253f31f58e5f6f65e380e51`.
- [Exact original input checksums](G02-09/exact_case.json), [actual output manifest](G02-09/actual_output_manifest.json), [recorded actions](G02-09/exact_recorded_action_first25.npy), [state](G02-09/exact_recorded_state_first25.npy), [finite callbacks](G02-09/denoise_progress.json), [timing/peak](G02-09/latent_stage.json), [native decode](G02-09/decode_stage.json).

Preview is a task-only crop excluding lab personnel and scene background, derived from actual outputs and CC BY-NC-SA 4.0 WorldOracle source conditioning with the same asset-specific attribution and share-alike terms above.

Final run [machine-readable status](status.json) includes four independently verified cases. Output existence and visual plausibility are separate from quantitative ground-truth or task-success accuracy; ground truth withheld and not evaluated.
