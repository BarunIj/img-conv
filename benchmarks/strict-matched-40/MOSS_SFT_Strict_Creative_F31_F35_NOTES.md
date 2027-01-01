# MOSS SFT five missing strict creative cases (F31–F35)

**Status: offline source preparation, 0/5 actual results, GPU quota unavailable.** Do not execute until GPU time is available and authorized. Notebook defaults to `ENABLE_GPU=False`, `SMOKE_ONLY=True`. Its offline dry-plan path ran with preverified fixture files: all five exact commands generated and no model weights or inference. Do not interpret planned runs as generated images.

- [Runnable Kaggle notebook](MOSS_SFT_Strict_Creative_F31_F35_Kaggle.ipynb)
- [Canonical reference provenance and exact hashes](MOSS_SFT_Strict_Creative_F31_F35_manifest.json)
- Original MOSS benchmark source: [pinned notebook](https://github.com/BarunIj/img-conv/blob/aac32c210db2eb0d97f5c7398d354e0cfa7e7eee/benchmarks/moss-image/MOSS_Benchmark_Kaggle.ipynb). Original SFT UD-Q4_K_XL, Qwen3.5-9B Q4_K_M, small FLUX2 VAE, native tokenizer, sd.cpp revision `400a53052b71177602590abfb33f8a39829d7d0a`; official CUDA12 release archive SHA `371de58a09cde25469771796e8d7fdd49d81d902bd8c722ec7bf110aa2abb4ef`. All selected weights pinned and SHA-verified at actual setup. No Base or community 4-step, no HQ edit LoRA or vision projector needed for the original native init-image mode.
- Exact original 512×512 RGB FLUX.3 source PNGs passed byte SHA and Git blob checks. The corresponding FLUX.3 model-input files have different PNG encodings but decoded RGB pixels identical in all five (independent decoded-pixel comparison). Original source fixture bytes are used directly in the MOSS CLI `-i` argument, no image resize/re-encode or prompt rewrite.
- Native MOSS seed42, 512×512, 50 requested Euler steps, CFG3, strength0.55, single-GPU offload-to-CPU exactly as original MOSS img2img. FLUX.3 used its model-specific 16 steps CFG1 reference workflow. Same input/prompt/size/seed, not same sampler or architecture; latent init conditioning is not native instruction-reference equivalence. Judge actual scene/style adherence after inference, not from plan.
- Excludes previously completed strict I02/I06/I09/I12/I15; no duplicates. When authorized, enable GPU and run one pending smoke. After actual successful smoke, disable SMOKE_ONLY; verified outputs/metadata skip by hash. First real error stops and archives; no silent fallback. Pinned release source-build fallback is disabled unless explicitly opted in. Checkpoint originals, exact commands, timings and logs per case.

| Case | Exact prompt | Original PNG SHA-256 | FLUX model reference pixel equivalence |
|---|---|---|---|
| F31 | Turn it into watercolor. | `6132f4bca8c657e0a475dcd8d4ebd274843550f1cf88f5fc23c874f18b7094ff` | exact decoded RGB |
| F32 | Render the same scene as a soft pastel illustration, keeping subject and composition. | `709d0d887ef894dc4471b9e2e384c13efbe9f4217addd97ef9afcfb940d6187d` | exact decoded RGB |
| F33 | Make a cinematic black-and-white photograph from this image; preserve the pose and framing. | `b87e2134d6ca8bce8cbe6f5299a74b7e8a2c488d097501b11c5d06904ed36091` | exact decoded RGB |
| F34 | Re-render this library as a warm 3D architectural miniature; keep the spatial layout. | `275bc58e46acf13f63638cb1a985cc3083231c7ab0b7db83fa097ba459d55ccf` | exact decoded RGB |
| F35 | Reimagine the same mountain scene as a vintage travel poster without text. | `8b18ae08ef8d2b60677f34e5817c0f76de7596e41c32a33e7f1eede68d508a3e` | exact decoded RGB |

Notebook SHA256: `f55953310a0f17942767f75caea6a63f21b1e953ee85c2d517a3b6775981e74d`.
