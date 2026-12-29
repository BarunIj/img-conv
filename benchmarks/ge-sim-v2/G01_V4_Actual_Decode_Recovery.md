# GE-Sim V2 G01 — actual successful 3-view decoded replay (demo_001)

**1 of 3 distinct official G01 scenarios now has genuine generated decoded output.** This is a bounded replay of the first 25 recorded actions of the 299-action original episode, not a complete manipulation episode or policy success claim. Native G02 still has zero actual generated rollouts.

The actual original model denoised the video in 4m31s (67.94s/step) and pose in ~4s using FP32, original public G01+OmniPicker checkpoint, seed 42, four denoising steps and T4 memory-efficient SDPA only. The exact post-denoise transformer CPU offload took 7.0091596s and reclaimed 11.81 GiB GPU memory. The official VAE batch slicing was enabled after both phases; the stock 300s HTTP client timed out before decode returned. No OOM is confirmed for V4. **The actual normalized FP32 latents and actual pose prediction were preserved before decode.** Both SHA-256 values were independently verified.

In a separate decoder-only T4 session, those unchanged exact latent bytes (shape 3×16×7×48×64, FP32) were decoded with precisely the original public VAE config and checkpoint. The official source and VAE weight SHA-256 were verified, and all 194 state tensor keys/shapes matched. No denoiser rerun, no data substitution, no precision conversion, no temporal/spatial tiling, no frame reduction. Each independent camera batch slice traversed the unchanged official VAE with complete temporal context, then returned in original order. No resident transformer or HTTP timeout. GPU batch slicing may select different numerical kernels; bitwise equivalence to a non-sliced invocation was not measured.

## Actual input and output

- Exact official source: [demo_001](https://github.com/AgibotTech/GE-Sim-V2/tree/508c60f1a737a54ad2aaa974e63489c7f0c1b1a2/assets/demo_001), task: move facial cleanser into a basket. This is a recorded-action replay, not a free text prompt or closed-loop policy.
- 25 decoded frames for each of three views, native 384×512 pixels. Playback 30 FPS, 25-frame ~0.833s clip; 1536×384 tiled video without audio.

![Real decoded views at frames 0, 12 and 24](demo001_actual_3view_contact.jpg)

[Original decoded three-view silent MP4](demo001_actual_multiview_silent.mp4)

| View | Actual frames | Decode wall time (separate decoder-only session) |
|---|---:|---:|
| Head | 25 | 24.894624 s |
| Left wrist | 25 | 22.272853 s |
| Right wrist | 25 | 23.536309 s |
| **Total** | **75 original PNG frames** | **70.703786 s** |

Visual review: the table, containers, food packaging and both robot grippers remain coherent; positions change in the expected motion direction over this short replay. No task completion or quantitative ground-truth agreement is asserted.

## Exact output evidence

All 114 manifest entries in the full archive were independently SHA-verified; raw VAE arrays and API-equivalent RGB arrays, 75 original individual-view PNGs, 25 tiled PNGs, actual latents and actual pose prediction, exact VAE/runtime evidence, and silent MP4. Separate sessions' durations are not pooled into a native uninterrupted end-to-end score.

- [Full original raw evidence archive](https://chatgpt.com/api/library/files/libfile_da51ab6fdd5c8191a6f764eebcfacb68/download), 506,909,861 bytes, SHA256 `31b4bd54969266c03a22eaa8e8dee026b31cf1d55dd43ed5a5fd554c2d554946` (authorized Library).
- [Compact original 75 PNGs, MP4, exact latent/pose archive](https://chatgpt.com/api/library/files/libfile_1ba841973a788191bbea56bb82f93ea4/download), 21,358,884 bytes, SHA256 `4fa984fb72ae04bc9177622b5a39814dce7c323ba9bbd13576fec620cec2b092`.
- [Original actual V4 latent and timeout evidence](https://chatgpt.com/api/library/files/libfile_01ddaff99fa08191a15a8f1803b1b8a5/download), SHA256 `83d9872ee490448870c789cfb90f16fd4baff951b19654d785bb81d7680fd074`.
- [Exact V4 decode-only notebook](https://chatgpt.com/api/library/files/libfile_86d002aec86081919053805c24550c0b/download), SHA256 `468026d1b71dd2c18a7b87f8e13bc47cfdda7e92f05b49642d8b64af4811eb94`.
- [Original V4 slicing notebook](GE_Sim_V2_G01_FP32_T4_Official_Slicing_v4.ipynb).

Original latent SHA256 `54919488e02315b87f31eb3b1709772966a6dec8c0e0d5ea6345e7099626c123`; normalized pose SHA256 `e37d688a07de4fcf8b5c3c70fa3bf9f1da014e5b53eeec0383223b31a81f8008`. The output video is authentic decoded model data, not a synthetic procedural fixture.
