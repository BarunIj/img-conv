# Direct3D-V3 1.1 albedo: final tenth genuine texture (A07) — 10/10

**Complete: 10/10 distinct actual model-textured objects, 10 original 2048² UV RGB maps, 10 baked GLBs and 20 front/back diagnostic renders.** This is texture-only: input geometry was supplied and verified immutable; no generated geometry is claimed. The A07 red apple is the final recovered case after two actual CUDA OOMs. No previous failures are erased.

## Original A07 result

| Exact original color reference | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original A07 input](actual_recovery_A07/A07/input_reference.png) | ![Actual A07 front](actual_recovery_A07/A07/model_front_albedo.png) | ![Actual A07 back](actual_recovery_A07/A07/model_back_albedo.png) |

![Actual original 2048×2048 UV texture](actual_recovery_A07/A07/model_albedo.png)

[Original supplied OBJ](actual_recovery_A07/A07/input_mesh.obj) · [Actual generated texture GLB](actual_recovery_A07/A07/model_textured.glb) · [Machine-readable exact result and output SHA256](actual_recovery_A07/A07/result.json).

Visual review: recognizable vivid red fruit, separate green leaf and muted brown/olive stem in both views; some small seam-like lines and broad red tonal gradient on fruit. Diagnostic images are unlit original model UV previews; source reference is shaded with grain. Geometry remains the supplied 2,268 triangles and exact face positions.

## Exact original model, settings and materially distinct allocator

- Original model revision `f0054d67677fdc33b627d7420092ea44764421fa`, checkpoint SHA256 `eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493`; exact original DINOv3 SHA256 and all source pins verified in [weight/source provenance](actual_fresh_expandable_A07/weights_verified.json). Same experimental T4 FP16 SDPA adapter, not native BF16. All original 22 blocks split 12/10, original parameter+buffer element counts 776,572,416 and 796,276,043, bytes 1,553,144,832 and 1,592,552,086. Same native 1024³ voxel grid, 2048² intended texture, 15 steps, CFG2, shift2, seed42. No altered weights, resolution, precision or attention.
- Prior official one-card attempt failed; prior dual attempt (A07 after A04 in same process) OOM after 2/15, GPU0 allocation 1.19GiB, free662.81MiB, PyTorch allocated10.92GiB, reserved/unallocated2.86GiB. [Actual previous failure](actual_capture_A04_A07/A07/result.json). [Prior A04 + A07 report](A04_Exact_Staged_Bake_Actual_Recovery_A07_OOM.md).
- New A07-only fresh process used explicit native caching allocator with `expandable_segments:True` before Torch import. Pinned [v2.11.0 config parser](https://github.com/pytorch/pytorch/blob/v2.11.0/c10/core/AllocatorConfig.cpp) and [snapshot flags](https://github.com/pytorch/pytorch/blob/v2.11.0/torch/csrc/cuda/Module.cpp) support checking actual segment metadata. Exact installed Torch2.11.0+cu130, CUDA13.0, Python3.13.16; real 48MiB test tensor on each T4 was located inside an active segment where `is_expandable=true` (60MiB segment on each). Both probes freed before model download; native allocator and all live-model segments explicitly verified. [Actual preflight JSON](actual_fresh_expandable_A07/actual_expandable_allocator_preflight.json) · [Actual model-memory JSON](actual_fresh_expandable_A07/actual_expandable_allocator_live_model.json) · [Actual before-inference snapshot](actual_fresh_expandable_A07/A07/actual_allocator_before_inference.json). Fragmentation and memory history were plausible prior contributors; this combined fresh-process and expandable allocation experiment succeeded, but does not isolate their individual causal effects.

## Measured original generation and separate native bake

| Measurement | Actual observed |
|---|---|
| Complete denoise display; sparse shape | 15/15 in 33:41; 104,268 × 1,536 |
| Full capture route time | 2068.256s, includes capture, not just denoise |
| First forward CUDA events | GPU0 34.334s; GPU1 41.467s (sequential actual model stages) |
| Per-device peak allocated | 13,610,013,184 B / 7,937,235,968 B |
| Per-device peak reserved | 14,692,646,912 B / 9,072,279,552 B |
| Original actual normalized colors | 6,821,288 × 3 float32; min0, max0.9206543, std0.2108845 |
| Fresh model-free native restore | 4.128102s |
| Fresh original native bake only | 2.548822s — **not full model inference** |
| Native 2048² RGB UV | std53.4536, nonconstant |
| Fresh bake peak allocated/reserved | 833,102,336 B / 864,026,624 B |

The exact color+Surface capture ZIP is 138,197,330 bytes, SHA256 `10bb1175d9ff08f164321b8edc8185b632242155b1e0a121b5530c904536e692`; [actual manifest](actual_fresh_expandable_A07/A07/exact_post_denoise/manifest.json) SHA256 `4164cdcf1baf00c2bccb4dfb30d36faa66354a3a0eb9ec1cf455a403d551fb1b`, colors raw SHA256 `bc18f484c5c9ee0c80a91f98a5c3389bf1ab0ae0b045837b4ce01bedca73e397`. All 12 actual array files, raw SHA, shape, dtype and exact input hashes independently verified. Large arrays retained in owner's private archive with access URL omitted. [Actual capture result and exact telemetry](actual_fresh_expandable_A07/A07/result.json); [source capture helper](actual_fresh_expandable_A07/exact_capture_only_source.py). Native bake was separate, fresh, original xatlas/nvdiffrast routine with no model weights or denoising and no changed inputs/settings. All output file hashes reverified and GLB header/bytes plus original PNG dimensions validated. Output archive 4,442,600 bytes SHA256 `6567df9a252c32cbef842e988529bd5a134ed75d4baef4ed527fca91736e9c1b`.

## Reproducibility

- [A07 fresh dual T4 exact allocator source notebook](Direct3D_A07_Fresh_Dual_T4_Expandable_Exact_CaptureOnly_UNEXECUTED.ipynb), SHA256 `c62c6495420b467cf6dafacea9145d7ecdbada54ed9ac71f80a3d1d39fa67729`.
- [Executed actual complete original denoise capture notebook](Direct3D_A07_Fresh_Expandable_Actual_Capture_Executed.ipynb), SHA256 `727d4c239d8b61a7adaf007d5359f46de5cd091b938fe31aecf6f604c36b170a`.
- [Exact A07 native model-free bake-only source](Direct3D_A07_Actual_Fresh_Expandable_Exact_Native_Bake_Only_AUTHORIZED.ipynb), SHA256 `c8ab8e53a761c0985fb6fcd344a0f2d015b289e7f41a523a3e08453c41328f10`.
- [Executed actual final native A07 bake success notebook](Direct3D_A07_Actual_Native_BakeOnly_Success_Executed.ipynb), SHA256 `147811cf91e388195e3eeb56f602961f9943f048a2b7e6a982c66bfd58dd64d8`.
- Native BF16 A100 manual alternative remained unexecuted and is unnecessary for this completed T4 FP16 benchmark; no A100 result is claimed.

Both A07 actual model-generation runtime and model-free native bake runtime explicitly stopped after durable backup. Last free Kaggle quota display 25:26/30h used (4h34 remaining). This benchmark used no paid accelerator. [Full 10-category source and output report](README.md).
