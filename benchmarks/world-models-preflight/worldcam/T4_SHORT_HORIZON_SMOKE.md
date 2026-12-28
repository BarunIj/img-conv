# WorldCam 1.3B experimental T4 one-AR smoke — actual result

**One valid native-size bounded smoke, not one of the ten distinct scene/control evaluations.** Exact original model weights and neutral source; 37 decoded frames, four new model-generated tail frames (indices 33–36), 33 retained/reconstructed decoded prior frames. The source clip has 65 input frames, so this is a progressive-generation window inside a complete input guide, not a 37-frame novel-video result or continuation past all 65 input images. No claims about long-term memory or full native 50-AR horizon.

## Exact input and original output
Prompt: An empty peaceful stylized 3D architectural game environment, first-person camera exploring a clean indoor courtyard with geometric teal and ochre sculptures, softly lit walls and tiled floor. Keep architecture, geometry and object appearance stable as the viewpoint changes.

| Setting | Actual |
|---|---|
| Input | Original self-authored courtyard analytic render, 65 silent frames at 832×480 30 fps; shared camera trajectory. [Input MP4](neutral_fixtures/common_conditioning.mp4) |
| Pose control | WC01 [Exact source pose/intrinsics archive](WorldCam_Neutral_Camera10_Fixtures.zip), hash verified. Smoke does not reach divergence after pose65. |
| Model | Official pinned WorldCam fine-tune on official Wan 2.1 1.3B base, exact four checkpoint SHA checks passed |
| Precision | Original UMT5 CPU BF16 loaded via safe mmap and strict meta-device assign; exact positive and negative 512-token embeddings finite. GPU FP16 context/DiT/VAE compute with original pinned weights, upstream CPU offload and no attention truncation. Not native BF16-equivalent. |
| Compute | Kaggle T4 GPU0 (14.562 GiB), Torch 2.11.0+cu130, seed42, CFG4, native 832×480, one AR, internal native progressive schedule unchanged |
| Text stage | 264.090948312 s including mmap/validation and both CFG branches; peak host RSS 13,029,308 KiB |
| SDPA probe | Actual T4 memory-efficient vs FP32 math max abs difference 0.0002986788749694824 |
| Context conversion | Both original BF16 contexts converted finite to FP16, max abs error 2.9802322387695312e-08 |
| AR denoise | 242.502 s, exactly one rollout |
| End-to-end inference | 302.86143098 s, includes VAE encode/decode, excludes text stage and checkpoint download |
| Peak allocated CUDA | 4.940002918243408 GiB |
| Full output | 37 frames 832×480 30 fps, 0 audio streams, actual MP4 original SHA256 `6e0250d07e8bd5aa4e40cc3e5dcead999d9cceb87dc3ac21f14360ce839ae291` |
| New tail | Four actual decoded model-generated PNGs below; separate 4-frame preview MP4 derived from those PNGs. |

**Original input guide frame** (decoded at source frame32, not inference):

![Original input conditioning frame32](neutral_fixtures/conditioning_decoded_032.png)

**Actual model-generated frames** (original decoded PNGs, not the first 33 reconstruction frames):

| New frame 33 | New frame 34 |
|---|---|
| ![Generated 33](bounded-smoke/WC01/new_generated_033.png) | ![Generated 34](bounded-smoke/WC01/new_generated_034.png) |
| **New frame 35** | **New frame 36** |
| ![Generated 35](bounded-smoke/WC01/new_generated_035.png) | ![Generated 36](bounded-smoke/WC01/new_generated_036.png) |

[Full original output MP4 (37 decoded frames)](bounded-smoke/WC01/output.mp4) · [Four-frame generated-tail preview derivative](bounded-smoke/WorldCam_Smoke_Generated_Tail_4_Frames.mp4) · [Exact original output metadata and hashes](bounded-smoke/WC01/result.json) · [Original executed success notebook](bounded-smoke/WorldCam_T4_OneAR_Staged_RETRY_EXECUTED.ipynb).

Visual inspection: coherent, recognizable neutral original geometric courtyard; teal and ochre blocks preserve approximate geometry, color and layout. Floor tile grout is slightly softened and textured; walls/columns have minor variation. No weapon, person, or harmful scene. This is a successful smoke only; original WC01 camera path does not diverge within the first generated four frames, so it is not a meaningful tested motion trajectory. The subsequent ten short-horizon target cases change scene geometry and camera control immediately at pose33 and will be evaluated separately.

The first attempt died loading UMT5; no OOM traceback. The second actual run passed strict original 242-key BF16 assignment using weights-only mmap, then encoded both full 512-token contexts on CPU and unloaded UMT5. All downloaded weight SHA256, original source hashes and generated PNG/video hashes were independently verified. FFprobe verified full 37 silent frames and separate four-frame 30 fps derivative. No alternative model, quantized substitute or simulation was used.

Kaggle: [actual interactive notebook](https://www.kaggle.com/code/rejoansardardd/worldcam-t4-staged-mmap-umt5-one-ar-retry/edit). Original executed notebook source matches uploaded staged run cells exactly. Separate fixture builder and ten-case scripts save each output checkpoint atomically; the separate [ten distinct bounded evaluations are now complete](T4_SHORT10_SCENE_CONTROL_COMPARISON.md), with 40 actual new tail frames and final original evidence. The separate smoke remains outside the count.
