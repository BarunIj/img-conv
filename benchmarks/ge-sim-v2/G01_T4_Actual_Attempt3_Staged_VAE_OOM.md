# GE-Sim G01: experimental staged FP32 handoff, VAE OOM persists

**Result: 0 completed decoded frames; 0/3 available official distinct G01 scenarios produced video.** This one materially different experiment executed the genuine model's four-step video denoising and four-step pose denoising, then successfully moved the original transformer to CPU before the unchanged GPU FP32 VAE. The decoder still failed; no video, performance score, physical task success or closed-loop claim is made.

## Exact experiment

- G01+OmniPicker distilled public 2B checkpoint, all 6 official files passed size/hash checks (4,777,599,552B). The strict 1284-key/shape validation passed, and actual official server load logged `missing_keys=[]`, `unexpected_keys=[]`, `mismatched_keys=[]`. Original source revision `508c60f1a737a54ad2aaa974e63489c7f0c1b1a2`, model revision `65bce46a20966507be85e4d33359e5cc3c7d7751`.
- Same first 25 recorded actions of official `demo_001` cleanser-to-basket (299 total), three 384×512 views, native four-step video and pose phases, seed42, official float32 mode and original schedule, memory-efficient SDPA only (no math fallback).
- Only exact single source anchor at original `vae.decode` was patched. Original Git blob `6402bd77c64f8d2f35362b1e753b5326db712190` verified before editing. Original source SHA256 `0370c037ce24204d2706fbe70c30646a79cf431f27d3e83704fd4ad264297efe`; patched SHA256 `36ab12d1d16ea80e669d59cfe975c33f5cec305e013bd19b36362097e9be1422`; raw patch in evidence. No precision, weights, output dimensions, steps, latent normalization, attention backend or decoder change.
- Video internal denoising completed 4/4, 4m13s (63.42s/step); pose phase 4/4, ~3s. These are internal phases of a failed generation, not an end-to-end generation speed.

## Actual staged offload measurement

| Field | Verified runtime value |
|---|---:|
| FP32 transformer tensor bytes moved | 8,531,325,104 (7.945 GiB) |
| Host MemAvailable before | 23,246,311,424B (21.650 GiB) |
| GPU total | 14.562 GiB |
| GPU free before offload | 76.812 MiB |
| GPU free after offload + empty_cache | 11.888 GiB |
| GPU memory reclaimed | 11.812 GiB |
| Synchronized offload seconds | 6.983639 |

All transformer parameters confirmed FP32 on CPU, latents and original FP32 VAE remained on CUDA. The measured reclaimed memory includes allocator cache release (not purely tensor bytes). The guard succeeded; VAE decode entered. The actual server failed at temporal convolution padding `F.pad`, in `autoencoder_kl_wan.py:78` via decoder Conv1, trying to allocate 1.28 GiB with only 1.06 GiB available: 10.01 GiB allocated by PyTorch, 3.25 GiB reserved unallocated. Decode never returned. This is a stronger hardware/allocator constraint than the earlier all-resident [attempt 2](G01_T4_Actual_Attempt2.md).

No further T4 attempt; session explicitly stopped. For future work use suitable higher-memory native BF16 hardware or a separately benchmarked official slicing path if authorized, not silently relabeled as this exact experiment. G02 native 10 validation episodes remain 10/10 input/geometry preflight only, 0 actual, and require BF16 hardware.

## Evidence

- [Actual raw staged OOM evidence](GE_Sim_G01_T4_Actual_Attempt3_Staged_VAE_OOM.zip), SHA256 `c26008374356d37294083fb29503015528229effd85002269e09916d7b32781a`. Includes GPU/status records, load/denoise/offload/error log, exact runtime config, patch before/after hashes and anchor, measured stage JSON, verified checkpoint manifest, dependency log, internal checksums. No credentials.
- [Experimental exact source-pinned notebook v3](GE_Sim_V2_G01_FP32_T4_Staged_Decode_v3.ipynb).
