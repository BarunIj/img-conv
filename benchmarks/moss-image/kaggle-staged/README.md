# MOSS Color/Depth staged dual-T4 smoke — source and limits

**Status: offline preparation and static validation only. 0/2 GPU inferences.** The earlier independent L4/A100 Color and Depth notebooks remain unchanged. No paid resources, actual GPU launch, or benchmark result is implied. This notebook implements a revised attempt to avoid W4A8 kernels and simultaneous model residency on a 2× T4 machine. Do not scale the run before both smoke PNGs, full logs and conditioning are reviewed.

## Source and weights

- ComfyUI pinned to [cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733](https://github.com/Comfy-Org/ComfyUI/tree/cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733). The notebook installs its exact revision's [requirements.txt](https://github.com/Comfy-Org/ComfyUI/blob/cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733/requirements.txt), excluding only exact torch, torchvision, torchaudio package names to preserve the Kaggle CUDA runtime. Auxiliary Hub package installed to fetch revision-pinned files. Transitive dependency versions and CUDA runtime are not independently locked/tested; record actual versions at smoke.
- [Official control workflow](https://github.com/Comfy-Org/workflow_templates/blob/0b7d926a3ea5e40a26e930dae06813d79c572b45/templates/image_moss_image_color_depth_control.json), supported in native ComfyUI by [PR #17206](https://github.com/Comfy-Org/ComfyUI/pull/17206).
- Official Comfy-Org public repository revision [2929efe3cdd506c0a430bcfca70a9a8d805cc095](https://huggingface.co/Comfy-Org/MOSS-Image/tree/2929efe3cdd506c0a430bcfca70a9a8d805cc095). All four files verified against provider-reported size and SHA metadata before use:

| Model file | Bytes | SHA-256 |
|---|---:|---|
| `diffusion_models/moss_image_sft_int8_convrot.safetensors` | 5,413,698,958 | `b4d1475bc7eeffd7b809e82ea13a1fba1fb85c4e18365af3813722faa5c0fe4f` |
| `text_encoders/qwen3.5_9b_int8_convrot.safetensors` | 9,748,121,532 | `32e3787472f708fa5f83624acbf5ef23f7fc89c439e05065ea57cfe5a97f025a` |
| `vae/flux2-vae_small.safetensors` | 249,521,340 | `d8d52ba036475f5fb07c8b435e176d3d97ebfa82f0d1a1c317f9cc1e25bd013b` |
| `loras/moss_image_color_depth_control.safetensors` | 313,063,368 | `e5c0c3efd05e4269207a39de6005798f14c90c6687c89c54eaffe4b76c43a763` |

Combined files: 15,724,405,198 bytes. No model weights included in this repository report.

## Why staged, and why FP32 rather than BF16 or FP16

The pinned [native MOSS model definition](https://github.com/Comfy-Org/ComfyUI/blob/cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733/comfy/supported_models.py) declares supported inference dtypes BF16 and FP32, not FP16. A T4 has SM75 and no native BF16 tensor-core compute. Therefore the notebook requests upstream FP32 UNet and VAE compute with unchanged INT8 DiT storage; it does not force unsupported FP16 or claim BF16 execution. [Native CLIP loader](https://github.com/Comfy-Org/ComfyUI/blob/cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733/nodes.py) accepts only default/CPU, so new processes expose a single physical GPU rather than inventing a loader device option. [Native CLIP patcher](https://github.com/Comfy-Org/ComfyUI/blob/cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733/comfy/sd.py) explicitly sets FP32 compute dtype. INT8 storage and runtime math are different concepts; actual operation-specific dtypes must be observed, not inferred from the storage format or CLI alone.

The earlier L4/A100 notebooks used W4A8 encoder weight storage. Its fast path declares a minimum SM80 in [Comfy Kitchen](https://github.com/Comfy-Org/comfy-kitchen/blob/main/comfy_kitchen/tensor/w4a8_int8.py). This attempt uses the workflow's standard INT8 ConvRot encoder instead, not W4A8. No alternative model or generic HF tokenizer/embedding scheme is used; [MOSS text encoder](https://github.com/Comfy-Org/ComfyUI/blob/cf82f2ac9899a04303c1b7cdbbfb17e5c74d0733/comfy/text_encoders/moss_image.py) applies its own open-think chat template. No claim of 100% BF16 precision, sharded encoder loading, or <3 GiB peak host RAM.

## Exact staging and evidence

1. Phase 1 exposes only physical GPU 1. Native CLIPLoader + CLIPTextEncode produce both positive and negative CONDITIONING lists. Serialize complete recursively CPU-copied tensor/list/dict metadata, preserving masks, shapes and dtypes. Unknown object types or nonfinite tensors fail. Cache boundary performs SHA and weights-only roundtrip. Unmodified exact prompt shared by C01/D01 makes a single conditioning pair sufficient.
2. Exit/wait for encoder subprocess before Phase 2. Phase 2 exposes only physical GPU 0, using original INT8 SFT + exact control LoRA + small VAE. Cache loader replaces only the native text loader and encoding nodes; native MOSSImageControl, sampler, guidance, latent creation and decode unchanged.
3. C01 and D01 both use the exact original synthetic 512² maps from the earlier notebooks. C01 SHA `0bce8c0d0c75ec822c98c9ddbfd50a4bc3e3ef5355371cbb37f4c5c4a5ada91b`; D01 SHA `3d08f53c1107e6a66176836801703c358abac24c61092d109082d0b89ea78776`. Prompt: `Two ceramic vases on a wooden shelf, tall vase left and round vase right, softly lit studio photo.` Color map identifiers represent regions, not guaranteed literal colors. Depth map synthetic grayscale, not photo depth estimation.
4. Same seed 42, native ER-SDE/simple 25 steps CFG3, flow shift5, TSR0.95, skip layer24 negative, LoRA strength1.0, control strength1.0, 0–0.6 window, full denoise. No resizing, substitute controls or changed sample parameters.
5. Exact T4×2 gate, >9 GiB host RAM at startup, >6 GiB per phase, 1.5 GiB watchdog floor, sufficient disk and exact weight hashes; local-only Comfy API, only cache boundary custom node whitelisted. No automatic fallback. Abort on unsupported kernels, process exit, explicit adapter mismatch, nonfinite/flat outputs or timeouts. These fail-closed guards are not proof of fit.
6. ZIP checkpoint after encoder and after each result/failure; retain inputs, exact graphs, conditioning/cache schema and SHA, environment, original PNGs, logs and per-case timings. Timings include queue/conditioning load/native workflow execution; separate phase-one time reported. Do not report output quality from static testing.

## Validation

Notebook code and embedded cache-node plugin parse successfully; both original map SHA256s and 512² sizes are unchanged; native 17-node source graph constructions verified offline and phase-two graph retains control/sampling settings. No CUDA model loaded, no actual images produced. Runtime dependencies, quantized kernel dispatch, output precision, peak GPU/host memory and control fidelity still require real smoke validation.

Notebook SHA256: `54b097fd6771d81c6c1f3b2bfb1115e047cd23fa02b765ab5185ea964e3eb099`.
