# Direct3D-V3 1.1 — historical ninth genuine albedo recovery (A04), prior A07 OOM

**9/10 distinct real texture outputs.** This is not 10/10. A04 recovered the exact potted-plant case with the original model-generated colors on two T4 cards, persisted all 12 arrays before rasterization, then used a separate model-free native UV bake. A07 remained a genuine CUDA OOM during denoising; no output is claimed. First-pass and A01 recovery history are preserved in [README](README.md).

## A04 potted plant — genuine output

Same exact synthetic original reference and source mesh; native grid 1024³, 2048² UV, original seed 42, 15 denoise steps, CFG 2, time shift 2. Original model revision `f0054d67677fdc33b627d7420092ea44764421fa`, SHA256 `eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493`. Original DINOv3 weights, source, and exact fixture hashes were verified.

| Exact reference input | Actual front | Actual back |
|---|---|---|
| ![Original A04](actual_recovery_A04/A04/input_reference.png) | ![Actual model-textured A04 front](actual_recovery_A04/A04/model_front_albedo.png) | ![Actual model-textured A04 back](actual_recovery_A04/A04/model_back_albedo.png) |

![Actual original A04 2048x2048 UV map](actual_recovery_A04/A04/model_albedo.png)

[Original input mesh](actual_recovery_A04/A04/input_mesh.obj) · [Actual textured original GLB](actual_recovery_A04/A04/model_textured.glb) · [Exact result/output hashes](actual_recovery_A04/A04/result.json).

Observed visually: coherent muted green leaf/stem color regions and terracotta pot from both views; subtle UV edge streaks on narrow stems and less visible soil grain than the noisy shaded reference. These diagnostics show the actual unlit model UV texture, not generated geometry, and the shaded reference is not an exact photometric target.

| Measured evidence | Actual result |
|---|---|
| Denoise display, sparse transformer shape | 15/15, 32:05, 99,317 × 1,536 |
| Exact capture route elapsed | 1970.149s (includes capture, not just denoise) |
| First forward stage CUDA events | GPU0 32.868s; GPU1 40.285s, sequential model stages |
| Per-device peak allocated | GPU0 13,099,723,264B; GPU1 7,673,510,400B |
| Verified generated colors | 6,644,856 × 3 float32, normalized min 0.0805664, max 0.9306641, std 0.1678807 |
| Exact persisted array checkpoint | 12 arrays; all raw/file SHA, dtype and shape verified |
| Fresh model-free native restore | 3.980175s |
| Fresh original native bake only | 2.764916s (NOT complete model inference) |
| Baked output texture and geometry | 2048² RGB, std 44.8281; exact 5,712 geometry faces/positions preserved |
| Fresh bake peak allocated/reserved | 812,333,056 B / 849,346,560 B |

Original generated intermediate ZIP SHA256 `678a880567602105b1ccd9a39e42abc53920596bb79998eb4e55a0edc4733816` (136,624,658 bytes). Exact [12-array manifest](actual_capture_A04_A07/A04/exact_post_denoise/manifest.json) SHA256 `cf67febba600960b06ec1c043e762b0a28c7ee987949d1960fbd7f1db238dc2d`; original raw colors SHA256 `60f571f3daa46b5659e0548984dbde0a1496f7aaa9488f8e365c936677ebac11`. Original full intermediate in the owner’s authorized private Kaggle dataset (access URL deliberately omitted in this repository). [Actual capture status](actual_capture_A04_A07/A04/result.json) and [dual parameter map](actual_capture_A04_A07/A04/live_parameter_map.json). The 12 large NPY originals are retained in the immutable private checkpoint rather than duplicated to Git.

Fresh original bake-only produced four actual files; ZIP SHA256 `d0fec4d5f68e3d729794511d271822d2649f0c0e2f06804353d21b0e4113ddee` (5,434,068 bytes). No new weights, no new denoise, no alternative rasterizer, no smaller model/grid/texture. All originals and input/output bytes reverified. 

## A07 fruit — genuine second CUDA OOM, no texture

| Exact source reference | Actual output |
|---|---|
| ![Original red apple and green leaf](actual_capture_A04_A07/A07/input_reference.png) | No generated texture or GLB. CUDA OOM at actual 2/15 completed denoise steps, 03:07, sparse 104,268×1,536. |

The attempted GPU0 allocation was 1.19GiB; 662.81MiB free of 14.56GiB, 10.92GiB allocated, 2.86GiB reserved but unallocated. Actual first-forward stage CUDA events were 34.773s/42.061s and per-card peaks 13,008,583,680/7,971,096,064 B. These prove both stages executed; they do not imply pooled VRAM. Fragmentation is plausible, not proven. No final model colors persisted, no native bake attempted. A07 not retried unchanged. [Actual error with exact source and settings](actual_capture_A04_A07/A07/result.json) · [Actual source mesh](actual_capture_A04_A07/A07/input_mesh.obj). Verified failure ZIP SHA256 `35611c8d074f11a7761123f6d40aa0d488b5add6c830580d5db8956e896a8593` (341,881 bytes).

## Reproduction and final status

- [Actual executed A04/A07 capture notebook](Direct3D_A04_A07_Executed_PartialCapture.ipynb) (SHA256 `3eacf2f040975e42d7cb9a618504f9b7a7ef748578c5bf48f60f120909deb029`). [Actual capture source](actual_capture_A04_A07/exact_capture_only_source.py), [original weights provenance](actual_capture_A04_A07/weights_verified.json).
- [A04-only native bake source](Direct3D_A04_Actual_Exact_Native_Bake_Only_RunAll_AUTHORIZED.ipynb); [executed actual A04 recovery notebook](Direct3D_A04_Actual_Native_BakeOnly_Success_Executed.ipynb), SHA256 `784f1fb6a1af2b856d475cef0ae0ca32048a269c50a8dae6e60594f300272677`.
- Separate **unexecuted** [A07-only stock official native A100 manual Colab notebook](Direct3D_A07_Only_Official_Native_A100_Colab_Manual_UNEXECUTED.ipynb), SHA256 `fe61644733b681d82a6db3778518e3f4cd1e1d511a3645bd1d8ca45a5d1df41b`. The public copy removes the private file-access link from Markdown only; executable cells are identical to the privately delivered notebook. Upload canonical fixture ZIP, enable masked HF_Token, manually choose A100 only if available. This route is native BF16 + original FlashAttention2 (unlike prior experimental T4 FP16 SDPA), guards documented Python3.12/Torch2.14.1/CUDA13.0, ≥34GiB free device and ≥20GiB available host RAM, verifies exact weights/source and no fallback. No GPU started for A07 continuation and no performance/result claimed.
- All nine genuine originals and sole failure are documented; the actual A04/A07 denoise session and the actual successful model-free bake session both stopped after durable backups. Final observed free Kaggle quota 24:22/30 hours used (5h38 remaining at that display).


**Later verified result:** A07 ultimately succeeded through a materially distinct fresh T4 expandable allocation route and exact model-free native bake. This is a historical prior-failure checkpoint, not the current state. [Final actual 10/10 recovery](A07_Fresh_Expandable_Exact_Actual_Recovery_FINAL_10of10.md).
