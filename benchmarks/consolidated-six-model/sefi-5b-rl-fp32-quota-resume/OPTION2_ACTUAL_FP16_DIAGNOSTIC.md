# SeFi-Image 5B RL: actual T02 FP16 overflow investigation

**Result: rejected FP16 calibration; no new image.** Original FP32 benchmark stays at **12/50**. The original T02 tiger image and reference were not overwritten. Next investigate the user's Option 3 (FP32 pipeline overlap), not a lower-precision replacement.

## Exact calibration
- Model: `SeFi-Image/SeFi-Image-5B-RL`, revision `4e1fbe9162c68f434aa505fcd1395902c798be72`; author source `f5d85ef656b974a25f2e45fce4a17a3eeeea7eef`.
- Prompt: `tiger`; seed 42, 1024×1024, 50 steps, CFG 4, alpha 0.3, delta-t 0.1. Exact original FP32 text/blank conditioning and FP32 noise, solver and VAE; experimental FP16 DiT only.
- Two Tesla T4s detected, 15,636,037,632 bytes each, CUDA 13.0 driver 580.178.04. Single FP16 DiT on GPU 0; GPU 1 deliberately not used for this isolation, no second model copy. Full-shape efficient SDPA verified in FP16 and FP32, max sampled absolute errors 0.00003011525 and 0.000000182539.
- Original T02 PNG SHA-256 `256e25fc3580938632e988dda0ae79b6ca8cdce33e145898efb73a776228fd3a`; FP32 baseline inference 1536.00985 s. [Original public result report](actual/README.md).
- Both actual attempts matched FP32 initial noise SHA-256 `8f4ff00a6be7c58a0b686dde5f21e04ac623e8adac9e3d2743b5af7412060ecb`.

## Actual attempts
| Run | Outcome |
|---|---|
| Initial guarded run (160.574 s including setup) | All weights verified; failed before denoising because temporary checkpoint folder name omitted family. |
| Cached-weight family-name correction | Same immutable weights, config, and worker; first forward reached block 5 output, with 622 exact FP16 saturation values, zero nonfinite at that boundary. |
| Targeted forward 1 (74.536 s including setup) | Detected first overflowing functional operation before the block's final clipping: 601 nonfinite values. |

## Exact first bad operation
| Field | Observed |
|---|---|
| Step / DiT call / branch | 1 / 1 / conditional |
| Module | `backbone.transformer_blocks.5::aten.mul.Tensor` |
| Boundary | Functional output |
| Shape | [1, 1024, 3328] |
| Precision | torch.float16 |
| Finite max magnitude | 65,152 |
| Nonfinite count | 601 |
| Exact saturation count at this operator | 0 |

Preceding context path: block 4 output max 40,800; block 5 context input max 40,800; context normalization max 36.0625; context FF activation max 22,352; context FF linear output max 56,544 (all finite). The very next multiplication is the first nonfinite output. The earlier coarse block output caught 622 values at 65,504, not NaNs.

The installed implementation is [Diffusers v0.43.0 Flux2 double-stream transformer block](https://github.com/huggingface/diffusers/blob/v0.43.0/src/diffusers/models/transformers/transformer_flux2.py). The trace maps to the context MLP residual update, where the context modulation gate multiplies context FF output and adds it to the persistent text residual. The implementation clips FP16 text output after that update; this can hide the original overflow. Merely casting an individual FF/norm leaf to FP32 and then narrowing its result cannot preserve an out-of-range gated product. A wider residual path would need separate design and validation; no clipping, rescaling, or unverified speedup was introduced. This is different from the prior step-12 failure because this diagnostic deliberately uses the original FP32 conditioning/noise/solver path.

## Integrity and next action
- Exact evidence ZIPs independently checked for SHA-256 and ZIP CRC; no raw conditioning or credentials are published here.
- Initial pre-denoise archive: `fc5f407fc738ff4291a26830cab5e0df8d7c90140fc3cd0582408eafda98b975`.
- Coarse actual archive: `51da79a8dce11bf0c23b6e190bf34a136eaba2aadfe94bd93c058afb24a6e4ff`.
- Targeted actual archive: `add606ecfe838c76ea608b728aea3a80f03eb8a6f6f63d436c1d7662976037ba`.
- Executed notebook: `c0ccfce92d5b26407e4658bce86b8cbda316da76d20e43db4a6bfa5b8d5a48a5`, all original six source cells verified unchanged, two explicit retry/trace cells.
- GPU session stopped, accelerator None, no active events. Latest visible quota 40:31 / 45h. No new mixed image, no PSNR/SSIM, no mixed speed estimate claimed.
- Option 3: exact FP32 balanced stage pipeline, conditional/unconditional microbatches, preserve original schedule and exact model. Require verified CUDA event overlap, memory limits, output parity and actual throughput before batch generation.
