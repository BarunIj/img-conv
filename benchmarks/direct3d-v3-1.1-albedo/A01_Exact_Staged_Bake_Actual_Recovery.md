# A01 actual original color capture + native bake-only recovery — SUCCESS

**Eighth distinct genuine textured object.** A01 ceramic mug previously failed one-card denoising and then dual-card native bake after all steps. This recovery reran exact original dual denoising once with a pre-bake checkpoint, preserving actual full normalized voxel RGB and full Surface arrays before the host-RAM guard stopped attempted model offload. A separate fresh process restored those exact original model-generated arrays and called unchanged native original xatlas/nvdiffrast bake, with no model weights or diffusion in that process.

| Exact input | Actual model-textured front | Actual model-textured back |
|---|---|---|
| ![Original mug input](actual_recovery_A01/A01/input_reference.png) | ![Actual recovered mug front](actual_recovery_A01/A01/model_front_albedo.png) | ![Actual recovered mug back](actual_recovery_A01/A01/model_back_albedo.png) |

![Actual original UV map 2048×2048](actual_recovery_A01/A01/model_albedo.png)

[Original supplied OBJ](actual_recovery_A01/A01/input_mesh.obj) · [Actual original generated baked GLB](actual_recovery_A01/A01/model_textured.glb) · [Exact machine-readable result, input/output hashes](actual_recovery_A01/A01/result.json).

- Native original denoise settings: 1024³ grid, 2048² intended texture, 15 steps, seed42, CFG2, shift2; exact original official checkpoint/encoder and source SHA. Actual 15/15 denoise display **21:11**, real sparse shape80,920×1,536. The first forward actual CUDA events measured GPU0 27.122s + GPU1 24.277s sequential. Exact dual parameter map remains 22 blocks split12/10, 1,553,144,832 B/1,592,552,086 B original FP16 tensors.
- After denoise, capture actual 5,222,860×3 float32 normalized RGB plus 11 Surface/geometry arrays (12 total), actual capture+roundtrip validation8.449s. RGB min0.0561523, max0.989258, std0.195567. Every actual array file/raw SHA, dtype and shape independently verified. Exact [manifest](actual_staged_A01/A01/exact_post_denoise/manifest.json) SHA256 `d1334b68313a07a3f5ec755a606d55e5f66022297aa5eb55466d9905aaaf6f3c`, original RGB raw SHA256 `fdd5b7953d81a1c0dbaad78a3e3a04bbeb76b618b3569f15c1ed92db421fb310`; [real capture status](actual_staged_A01/A01/post_denoise_status.json).
- Host RAM safety guard stopped in model-heavy process before bake. [Actual staged result](actual_staged_A01/A01/result.json) with exact failure `Insufficient host RAM for exact transformer offload`, not an inference/texture output claim. Original full captured array ZIP SHA256 `488ce3daea3a0d44c5d5a8809adaa0e16726047713f9db7e04027005c7981d3b` 81,970,477 bytes, retained in private [actual saved input dataset](https://www.kaggle.com/datasets/rejoansardardd/direct3d-a01-actual-exact-post-denoise-12-arrays).
- Fresh original native bake-only process independently revalidated all exact saved arrays and original source geometry, no model initialization/weight download, no new denoising/color prediction. Restore **3.276s**, native bake **2.551s** (NOT full model inference). Original 3,072 faces/positions preserved, generated 2048² UV texture nonconstant RGB std52.8348. Peak CUDA allocated690,284,544 B, reserved725,614,592 B, vastly below prior combined denoise/raster failure. Genuine four output SHA values and source bytes reverified. 
- Visual: coherent blue mug and reddish handle in both views, small red artifact inside mug visible from backside. Source geometry is supplied, not generated.

Actual recovered output evidence ZIP SHA256 `b427d7cc6d6cd5fcfb6754cce605b6e7ba12abff2ee15df78bc0a0597cc4c1a3` 5,057,297 bytes. [Actual staged run notebook](Direct3D_A01_Staged_Actual_PostDenoiseSaved_HostRAMGuard.ipynb) and [actual successful bake-only executed notebook](Direct3D_A01_Actual_Native_BakeOnly_Success_Executed.ipynb). [Pinned staged helper](Direct3D_Exact_Staged_Native_Bake.py) and [offline array hash/roundtrip tests](test_direct3d_staged_bake_roundtrip.py). 

Status now 8/10 actual original textures; remaining A04/A07 are being evaluated individually through an independent original dual denoise capture and model-free native bake approach. No claim those remaining cases have succeeded.
