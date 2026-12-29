# A01 actual dual Tesla T4 layer-split experiment — all denoise steps complete, native bake failed

**Actual result: 0 new texture files.** This is a genuine separate retry of A01 ceramic mug, previously OOM on one GPU after 3/15 steps. The two-device split completed all 15 original denoise steps at the unchanged native sparse shape80,920×1,536 in **20:57** (progress display); then after "Unwrapping 3,072 triangles" native UV bake failed `RuntimeError: Cuda error: 2[cudaMalloc(&m_gpuPtr, bytes);]`. No original model PNG or GLB was returned. Benchmark remains **7/10 genuine texture outputs across ten attempted categories**.

[Exact original input reference](actual_checkpoint_A03_A01/A01/input_reference.png) · [Original source mesh](actual_checkpoint_A03_A01/A01/input_mesh.obj) · [Actual prior single-device error](actual_checkpoint_A03_A01/A01/result.json).

![Original ceramic mug reference; no generated texture exists](actual_checkpoint_A03_A01/A01/input_reference.png)

## Actual two-card execution, not pooled memory

Official pinned model and encoder checksums unchanged, T4 experimental FP16/SDPA adapter unchanged, source `9e5dbb7604f8e641735939c6b53a68f8d451c610`, model `f0054d67677fdc33b627d7420092ea44764421fa`, seed42, native 1024³ texture-only grid, native 2048² atlas, 15 steps, CFG2, shift2.

The true original loaded SparseDiT has 22 transformer blocks. The guarded experimental map placed x/t embedders and blocks0–11 on CUDA0 (1,553,144,832 B original FP16 tensors), remaining 10 blocks and original decoder on CUDA1 (1,592,552,086B). Original U-shaped skip values and partition tensors transferred exactly between the cards. CUDA0 retained original sampler, generator, surface and bake. This is sequential layer model parallel, neither simultaneous inference speedup nor VRAM pooling. Both cards were actually enumerated and used for the first measured forward.

| Evidence | CUDA0 Tesla T4 | CUDA1 Tesla T4 |
|---|---:|---:|
| Total bytes | 15,636,037,632 | 15,636,037,632 |
| Free bytes preflight | 15,526,068,224 | 15,526,068,224 |
| Original param/buffer elements | 776,572,416 | 796,276,043 |
| Original FP16 parameter/buffer bytes | 1,553,144,832 | 1,592,552,086 |
| First-forward stage CUDA event elapsed ms | 21,003.342 | 25,855.701 |
| First-forward peak allocated bytes | 9,495,773,696 | 6,576,801,280 |
| Final peak allocated bytes | 10,989,093,376 | 6,576,802,304 |
| Final peak reserved bytes | 15,445,524,480 | 11,687,428,096 |

Actual timing proves that both sequential GPU stages executed. Native bake failure occurred after denoising, before any texture was returned; the exact normalized voxel colors were not persisted in this attempt, so no recoverable latent/color result exists. No alternate output is fabricated.

## Artifacts

- [Actual sanitized result](dual_actual_A01/A01/result.json), [actual hardware/nvidia-smi](dual_actual_A01/dual_hardware.json), [actual parameter map](dual_actual_A01/dual_parameter_map.json), [verified original weight hashes](dual_actual_A01/weights_verified.json), [final outcome](dual_actual_A01/status.json).
- [Exact real evidence ZIP](Direct3D_A01_Dual_T4_Actual_Denoise15_BakeCudaMalloc_Failure.zip), SHA256 `921a6f144f2b6e72cd1d9c9de32fc7c262d54099806e28f8cbb58945b75141d7`; [executed notebook](Direct3D_A01_Dual_T4_Actual_Completed_Attempt.ipynb), SHA256 `0879a875d374ba8e50717df4f9a8325b06fa7787bea09e85550d42abe34c6020`; [pre-run guarded source notebook](Direct3D_Albedo_A01_Dual_T4_Guarded_Individual_Cells.ipynb).
- [Dual experimental source](Direct3D_Albedo_Dual_GPU_Experimental.py), [offline mock path tests](test_direct3d_dual_device_mock.py) (actual original routing and skip order tested on mock tensors, not actual numerical model equivalence). [Actual Kaggle experiment](https://www.kaggle.com/code/rejoansardardd/direct3d-v3-1-1-a01-dual-t4-exact-smoke/edit). Both GPU sessions OFF after durable archive verification; no additional retry executed.

## Source-supported possible next step — unexecuted

Original pinned [pipeline.py:309–347](https://github.com/DreamTechAI/Direct3D-V3/blob/9e5dbb7604f8e641735939c6b53a68f8d451c610/direct3d/pipeline.py#L309-L347) produces full normalized voxel colors before invoking native bake; no further transformer use thereafter. Original [bake.py:67–121](https://github.com/DreamTechAI/Direct3D-V3/blob/9e5dbb7604f8e641735939c6b53a68f8d451c610/direct3d/texture/bake.py#L67-L121) CPU xatlas charts then nvdiffrast creates CUDA context/raster buffers; the exact failure follows the unwrap log, so native raster allocation is a plausible stage but no deeper traceback was saved. No official CPU rasterizer fallback. A materially different future experiment is to archive exact full sampled RGB and original Surface tensors before baking, offload both original transformer partitions to CPU, clear free CUDA caches, and invoke original native bake with unchanged geometry, size, grid, colors and no substituted rasterizer. If failed, recover in a fresh bake-only process from exact persisted arrays. This is a plan only, not a successful test.
