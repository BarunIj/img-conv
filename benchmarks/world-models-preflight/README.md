# Seoul World Model v1 and WorldCam 1.3B — pinned preflight and bounded experimental results

**Status:** SWM has 0 model-generated videos; WorldCam's originally failed attempt was followed by a successful **experimental T4 one-AR smoke** with 37 decoded frames including only four new model-generated tail frames. [View actual output, visual evidence and timings](worldcam/T4_SHORT_HORIZON_SMOKE.md). [Ten distinct bounded short-horizon scene/control case comparison](worldcam/T4_SHORT10_SCENE_CONTROL_COMPARISON.md) completed 10/10 actual verified scenarios (40 new generated tail frames); the original evidence and final executed notebook are backed up and the GPU released. Native H100 50-AR benchmark remains unrun. The original neutral conditioning MP4 is a self-authored analytic **input**, not model output.

| Model | Pinned official code | Weight/release | Runtime and licensing |
|---|---|---|---|
| Seoul World Model v1 | [naver-ai/seoul-world-model](https://github.com/naver-ai/seoul-world-model/tree/a31efb591470e5803ef6d6d79fb5f21b2264fea5), v1.0.0 | [HF revision](https://huggingface.co/naver-ai/seoul-world-model/tree/d15271324c5e1890d03584bbaa4a372250706955), model.pt 4,119,827,119 bytes, SHA256 `35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f`. Approximately 2B denoiser plus Cosmos Reason1 7B text encoder, Wan VAE; separate mandatory safety models. | Official H100 native BF16, flash-attn/natten/transformer-engine, uv cu128 route. Code Apache-2.0; checkpoint/sample CC BY-NC 4.0 plus NVIDIA Open Model License dependencies. Mandatory gated Cosmos-Guardrail1. |
| WorldCam | [cvlab-kaist/WorldCam](https://github.com/cvlab-kaist/WorldCam/tree/8e31bf7d5ea2e51e0ba7e4da29f9d9fff8af6dbb) | [HF fine-tuned revision](https://huggingface.co/worldcam/worldcam/tree/a32a306173edbe8bc15f982a4d370e26851d48e1), 3,125,906,624 bytes SHA256 `0ac46dbe6fa7ce1365b7a112760ca00d01c11f2b388640a0bc8e633b76c17454`. Wan2.1 1.3B base + UMT5 XXL + VAE. Base bundle 17.57 GB plus fine-tune. | Official H100 native BF16; schedule uses BF16 and moves encoder, VAE and denoiser to GPU. No explicit code/checkpoint licence located in the published repos; Wan base Apache-2.0 does not establish WorldCam licence. Do not assume commercial redistribution rights. |

[SWM2 repository](https://github.com/naver-ai/seoul-world-model-2) announces release plans; this test is explicitly **v1**, not SWM2.

## SWM v1

[Reproduction notebook](swm/Seoul_World_Model_v1_10_Trajectory_Benchmark.ipynb) (default preflight). [Official inference documentation](https://github.com/naver-ai/seoul-world-model/blob/a31efb591470e5803ef6d6d79fb5f21b2264fea5/INFERENCE.md) describes 2 chained chunks of 77 frames, 5-frame overlap. Native expected output 149 total frames at 1280×704, 10 fps. Seed 42, guidance 7, 35 steps/chunk. Full native smoke = first case; run all ten only on supported hardware.

Official [sample README](https://huggingface.co/naver-ai/seoul-world-model/blob/d15271324c5e1890d03584bbaa4a372250706955/swm_sample/README.md): 52 prealigned 1280×720 RGB frames; route_00–11 and five eight-direction panoramic locations, with metric estimated depth arrays, intrinsics and W2C extrinsics. No Depth Anything3 preprocessing needed. Notebook records exact downloaded files' SHA256, reference names, upstream camera trajectory arrays, exact prompt/pose path. No street imagery redistributed here. Only official guarded output may be retained; raw reference visualization is deliberately excluded. Gate acceptance required [Cosmos-Guardrail1](https://huggingface.co/nvidia/Cosmos-Guardrail1/tree/d6d4bfa899a71454a700907664f3e88f503950cf), ~7 GB plus Qwen3Guard and SigLIP, no bypass. Additional [Cosmos Reason1 7B](https://huggingface.co/nvidia/Cosmos-Reason1-7B/tree/375e24000b24baed78f4618d3dd779e47cd96323) ~16.6 GB and [Wan2.1 VAE](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B/tree/37ec512624d61f7aa208f7ea8140a131f93afc9a) ~0.51 GB. Gate access not verified (no credential requested or used); notebook checks authorized private HF_Token at runtime.

Prompt: A natural daytime street-view camera trajectory along a peaceful urban street. Preserve the existing buildings, road markings, trees and spatial structure as the camera follows the supplied trajectory.

| ID | Start ref | Motion | m/frame | Turn magnitude |
|--|--|--|--:|--:|
| SWM01 | route_00 | straight | .12 | 20° (ignored) |
| SWM02 | route_00 | smooth_left | .12 | 20° |
| SWM03 | route_00 | smooth_right | .12 | 20° |
| SWM04 | route_01 | straight_left90 | .10 | 30° |
| SWM05 | route_01 | straight_right90 | .10 | 30° |
| SWM06 | route_02 | left90_right90 | .10 | 20° |
| SWM07 | route_02 | right90_left90 | .10 | 20° |
| SWM08 | route_03 | straight | .10 | 20° (ignored) |
| SWM09 | route_04 | smooth_left | .10 | 15° |
| SWM10 | route_05 | smooth_right | .10 | 15° |

All pending. Nearest reference retrieval may be out of coverage along some tracks; document failures without substituting. Guarded video, actual elapsed time and decoded representative frames will be retained per case if inference succeeds and reviewed before publication.

## WorldCam

[Reproduction notebook](worldcam/WorldCam_1p3B_10_Neutral_Trajectory_Benchmark.ipynb) / [fixture archive](worldcam/WorldCam_Neutral_Camera10_Fixtures.zip). [Official inference script](https://github.com/cvlab-kaist/WorldCam/blob/8e31bf7d5ea2e51e0ba7e4da29f9d9fff8af6dbb/inference.py): 65 conditioning frames, 832×480, 30 fps, 50 autoregressive rollouts, CFG 4; benchmark seed 42. Native output expected 233 frames INCLUDING conditioning. One-AR-step smoke is not full result. Neutral synthetic input and neutral prompt intentionally omit original shooter-domain prefix; potential distribution shift, not official quality reproduction.

### Actual shared neutral input (not inference)
![Decoded first conditioning frame](worldcam/neutral_fixtures/conditioning_decoded_000.png)
![Decoded center conditioning frame](worldcam/neutral_fixtures/conditioning_decoded_032.png)
![Decoded last conditioning frame](worldcam/neutral_fixtures/conditioning_decoded_064.png)

[Silent conditioning MP4](worldcam/neutral_fixtures/common_conditioning.mp4) · [Exact fixture metadata + source/pose SHA256](worldcam/neutral_fixtures/fixture_manifest.json) · [Procedural input generator](worldcam/build_neutral_fixtures.py). Verified FFprobe 65 frames, 832×480, 30 fps, zero audio streams. Ten proper C2W rotations, exact 233×4×4 pose arrays and 233×4 K vectors (fx/fy/cx/cy, original 1920×1080 coordinate convention), first 65 poses identical and aligned to the common renderer. All declared file SHA256 verified. No human subjects, weapons or branding. Pose sequence filenames and exact prompts in manifest.

| ID | Motion (generated tail target) | Result |
|--|--|--|
| WC01 | Straight forward | Pending |
| WC02 | Strafe left | Pending |
| WC03 | Strafe right | Pending |
| WC04 | Gentle left arc | Pending |
| WC05 | Gentle right arc | Pending |
| WC06 | Yaw right | Pending |
| WC07 | Yaw left | Pending |
| WC08 | Camera rise | Pending |
| WC09 | Camera lower | Pending |
| WC10 | Forward-return | Pending |

The official base/model hashes, pinned source and strict FT weight loading are in the notebook. Save exact original silent MP4 plus decoded frames and timings on actual inference and inspect visual safety/temporal coherence before publishing. No model result is substituted with the analytic fixture.

## Reproducibility boundary

Notebook code was syntax checked and compared with published source. Fixture was generated and validated on CPU. Neither native H100 notebook has been executed. The original T4 WorldCam trial failed at UMT5 loading; the staged mmap exact-BF16 CPU text retry subsequently succeeded on a single native one-AR smoke. Long-horizon behavior remains untested. Do not run on a free T4 by changing dtype or bypassing mandatory safety checks. No paid compute. On a supported environment, preflight first, then one smoke, then ten. Record actual time, hardware, precision, peak VRAM, output hashes and frame counts; no speed comparison before inference.

Separate [experimental T4 one-AR smoke notebook](worldcam/WorldCam_Experimental_T4_OneAR_Smoke.ipynb) was initially prepared as a preflight-only source; the actual adapted Kaggle attempt is documented below. The upstream offload and SDPA paths exist, but the AR scheduler has seven hard-coded BF16 casts. The experimental route makes only those casts computation-dtype configurable, retains BF16 storage, checks every loaded weight for finite FP16 range, uses the official CPU-offload wrapper, forces memory-efficient SDPA (no dense fallback), and checks small-probe numerical parity, prompt embeddings and denoiser outputs. BF16 and FP16 are not bit-equivalent; quality and runtime are unverified. One AR rollout on the native dimensions is strictly a smoke, not one complete trajectory or evidence of a feasible full T4 benchmark. Run only when a GPU slot has been assigned. The first separately recorded attempt failed before inference, but the materially different staged retry produced one valid one-AR smoke (linked above).

## Actual WorldCam bounded experimental T4 run — failed before inference

[Executed Kaggle notebook](https://www.kaggle.com/code/rejoansardardd/worldcam-1-3b-experimental-t4-one-ar-smoke/edit) · [Original executed download with logs](worldcam/WorldCam_T4_OneAR_EXECUTED_FAILED.ipynb) (SHA256 `86ccd2c441e2bd3d792b115e25f3501e12cac348cc7ef9ddc6fb8a50c43f1a02`). **0 actual model-generated videos and frames.** This is a failure record, not a speed or quality result. The original notebook source matches the uploaded run cell-for-cell.

- Kaggle interactive **Run All**, GPU T4×2 selected, computation intended on GPU0. Real Tesla T4 14.56219482421875 GiB, Torch 2.11.0+cu130; hardware preflight passed.
- Exact original base files reconstructed (17.6 GB) and fine-tuned checkpoint (3.13 GB) downloaded; the setup cell completed all four official weight SHA256 assertions plus exact neutral fixture archive and conditioning hashes. No alternative checkpoint was loaded.
- Actual T4 memory-efficient FP16 SDPA parity probe passed: maximal absolute difference vs FP32 math `0.0002986788749694824` (threshold .01). This checks only the small attention kernel probe, not the full denoiser.
- Inference/setup cell reported `Loading models from: .../models_t5_umt5-xxl-enc-bf16.pth` and `model_name: wan_video_text_encoder model_class: WanTextEncoder`. Then Kaggle displayed: **Kernel Restarting — The kernel for __notebook_source__.ipynb appears to have died. It will restart automatically.** No completed UMT5 load, no inference step, no model output; no traceback confirming OOM. Host-memory pressure is a plausible hypothesis, not a confirmed cause. Run stopped with Draft Session off after saving executed notebook; no duplicate GPU session was created.
- Separate [staged mmap text retry preflight](worldcam/WorldCam_T4_OneAR_Staged_MMap_Text_RETRY_PREFLIGHT.ipynb) is prepared **not executed** (default preflight). Source investigation: upstream [ModelManager](https://github.com/cvlab-kaist/WorldCam/blob/8e31bf7d5ea2e51e0ba7e4da29f9d9fff8af6dbb/diffsynth/models/model_manager.py) reads the full checkpoint then allocates a second complete model via `to_empty` and copies tensors; the [WanTextEncoder converter](https://github.com/cvlab-kaist/WorldCam/blob/8e31bf7d5ea2e51e0ba7e4da29f9d9fff8af6dbb/diffsynth/models/wan_video_text_encoder.py) returns the same keys. Retry uses safe `torch.load(weights_only=True,mmap=True)` only if ZIP-format, meta initialization + strict `assign=True`, shape/dtype/finite checks for exact original BF16 tensors, original tokenizer and full padded 512-token CPU encoder on both CFG branches, then unloads the encoder before loading VAE/DiT. Cached exact prompt contexts cast to FP16 with finite checks. Original model weights unchanged; CPU BF16 and GPU FP16 precision paths are not bit-identical to native GPU BF16. Actual file-layout compatibility, memory and inference not yet validated. One retry may be attempted only after GPU slot is assigned.
