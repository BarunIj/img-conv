# G01 FP32 T4 bounded replay attempt 1: hardware passed, notebook manifest bug

**Actual replay outputs: 0 frames.** This is execution evidence, not a model quality, latency, VRAM peak or policy score. The previous report remains preflight-only.

- Run All on Kaggle dual Tesla T4; native official G01 float32 explicitly selected. Observed compute capability 7.5, Torch 2.11.0+cu130 / CUDA 13.0 / Python 3.13.16, 14.4597778 GiB free of 14.5621948 GiB.
- Exact 25,344-token, 16-head, 128 head-dimension FP32 cross-view SDPA eligibility passed; small actual efficient CUDA attention kernel test passed. No math fallback. 8.42 GiB estimated static weights plus 4GiB conservative reserve. This is a hardware preflight only, not a guarantee full inference fits.
- Official source and dependencies installed successfully. Strict model metadata validation then failed with `FileNotFoundError: No such file or directory: /tmp/ge_sim_v2/release/checkpoints/gesim_community_v2.0.1_g01op_distill_2B/model.safetensors`. The saved `weights_verified.json` was exactly `{}`.
- Investigation of attempt-1 notebook AST showed the builder reused `weights` for source-cell text and overwrote its weight manifest dict. This caused empty file selection; not a Hugging Face gate, model defect, or proven GPU incompatibility.
- Corrected v2 notebooks use a distinct static `weight_manifest` dict, assert exactly nine pinned official manifest entries and six chosen files per G01/G02 mode, require model/VAE filenames explicitly, verify published weight SHA-256 and Git blob SHA-1 for small non-LFS configs. Both notebook ASTs parsed and all nine metadata rows checked against pinned official publisher metadata. G01 selects 4,777,599,552 bytes; G02 4,446,876,302 bytes. No weight downloads or model inference were performed during offline validation.
- The GPU session was stopped promptly after saving evidence. The corrected source has not run on GPU. Any future retry remains a separate bounded attempt.

[Actual attempt 1 evidence ZIP](GE_Sim_G01_T4_Actual_Attempt1_Preflight_Failure.zip) contains status/hardware/ledger JSON, raw setup logs and empty weight verification JSON.

[Corrected G01 v2 notebook](GE_Sim_V2_G01_FP32_T4_25_Frame_Smoke_v2.ipynb) | [Corrected native G02 v2 notebook](GE_Sim_V2_Official_G02_10_Validation_and_G01_Smoke_v2.ipynb).
