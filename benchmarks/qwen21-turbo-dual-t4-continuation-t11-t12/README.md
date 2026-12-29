# Qwen-Image 2.1 Turbo bounded continuation — T11/T12 actual originals

**Two new actual outputs verified; cumulative matched benchmark 12/50 (previous 10 unchanged).** [Previous ten-case report](../qwen21-turbo-dual-t4-10/README.md). The planned fresh four-case run stopped before T13 on the explicit safe-time guard; T13 and T14 were not inferred. No new GPU allocation after this session. Remaining 38/50 cases untested.

## Actual runtime and configuration

- Exact [official Qwen Turbo revision fc13ba...](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/tree/fc13ba1986fcb905854dc8de2f52eee395f49b5b), pinned Diffusers c15a6b0e; identical prior native sigma sequence `[1.0,0.978453,0.95418,0.926626,0.89508,0.845148,0.704534,0.414568]` / 8 steps / seed 42 / true CFG 1 / 1024×1024. Experimental FP16 original-weight encoder and DiT, FP32 VAE, two Tesla T4 SM75. No change in weight bytes, no quantized substitutes, no native BF16 parity claim.
- Prior proven source-native repeat_kv branch forced, actual per-case 36 encoder audited outputs and 256 DiT block outputs, all eight finite scheduler steps. Both VAE decodes used FP32 EFFICIENT_ATTENTION. Direct official monolith and two DiT shards plus VAE file hashes verified and manifest SHA matches the previous run; raw derived embedding/latent SHA chain and original PNG SHA independently checked. [Actual hardware](evidence/hardware.json), [dependencies](evidence/dependencies.json), [exact manifest](evidence/weight_manifest.json).
- Fresh GPU at start showed 29:33 / 30 h quota used, 27 min available. Set 21 min work cap from preflight and require at least 195 s before beginning a fresh isolated case. Jupyter Run All unexpectedly ended after dependency cell; only unexecuted worker and download cells were resumed in same live session. Dependency setup 37.338 s; original weight retrieval/verification 254.081 s. First fresh case had longer cold startup than prior warm-cache cases. GPU stopped at approximately 20 min elapsed, with archive and notebook downloaded and verified first. Conservative residual about 7 min; no new setup attempted.
- Budget stop recorded: T13 `RuntimeError: Bounded remaining GPU time insufficient for next 3-phase case`. Not a model or image-generation failure: guard refused before any T13 model execution, no T14 attempt. [Actual completion ledger](evidence/batch_completion.json), [planned exact cases](evidence/canonical_cases.json).

## Actual timing and original outputs

| Case | Prompt | TE encode s | DiT latent s | VAE decode s | Core sum s | Isolated process wall s |
|---|---|---:|---:|---:|---:|---:|
| T11 | two elephants | 3.620 | 30.960 | 10.913 | 45.492 | 252.516 |
| T12 | dragon | 2.144 | 33.144 | 11.523 | 46.810 | 197.888 |

Two new-case core mean 46.151 s; fresh isolated-process mean 225.202 s (cold T11, T12 subsequent). Core excludes loading, process initialization, archive and download; isolated process wall still excludes setup/download. Do not compare directly to other models’ different timing boundaries. Prior 10 mean 42.848 s core and 166.778 s isolated-process wall from the earlier session, so report fresh run separately.

## Matched visual review

Both new Qwen images met the literal broad prompts, visually inspected. Cumulative strict literal fidelity now **8 full / 1 partial / 3 failed of 12 originals**. This does not establish an overall winner on the 50 prompts. Existing [prior five-model review](../consolidated-six-model/GENERATION_COMPARISON.md) found all five also satisfied T11 and T12; no clear new sole winner, different style and compression. Inline exact original comparisons below. No input image for T2I.

### T11 — two elephants

**Exact prompt**: `two elephants` · seed 42 · 1024×1024 · Qwen 8 steps. Exactly two distinct elephants; realistic skin wrinkles, plausible front-facing anatomy and neutral field/background. Prior five all matched the requested count. Full fidelity.

Output SHA256: `ae395a54e127af4938e88ec610782e8d93323d2b99ed50f75bddd0d1913a3c98`. Actual sampled TE repeat-kv parity worst RMS relative error 0.000234143, VAE backend `SDPBackend.EFFICIENT_ATTENTION`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T11 Qwen original](outputs/T11.png) | ![T11 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T11.png) | ![T11 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T11.png) | ![T11 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T11.png) | ![T11 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T11.png) | ![T11 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T11.png) |
| [Qwen actual record](results/T11.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T11.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T11.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T11.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T11.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T11.json) |

### T12 — dragon

**Exact prompt**: `dragon` · seed 42 · 1024×1024 · Qwen 8 steps. Recognizable horned dragon with fine scales, visible teeth and spines, detailed portrait. The prompt did not require wings or a full body. Other earlier outputs use different plausible fantasy styles. Full fidelity.

Output SHA256: `c8bfb56e1d9490d12e6e81fcc75e5e2df0ca1fe1239f1d87d8b7e64c787f6b87`. Actual sampled TE repeat-kv parity worst RMS relative error 0.000235397, VAE backend `SDPBackend.EFFICIENT_ATTENTION`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![T12 Qwen original](outputs/T12.png) | ![T12 FLUX2 4B](../consolidated-six-model/flux2-klein-4b/outputs/T12.png) | ![T12 FLUX2 9B](../consolidated-six-model/flux2-klein-9b/outputs/T12.png) | ![T12 DreamLite Mobile](../consolidated-six-model/dreamlite-mobile/outputs/T12.png) | ![T12 DreamLite Base](../consolidated-six-model/dreamlite-base/outputs/T12.png) | ![T12 Pruna DWD](../consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T12.png) |
| [Qwen actual record](results/T12.json) | [prior record](../consolidated-six-model/flux2-klein-4b/results/T12.json) | [prior record](../consolidated-six-model/flux2-klein-9b/results/T12.json) | [prior record](../consolidated-six-model/dreamlite-mobile/results/T12.json) | [prior record](../consolidated-six-model/dreamlite-base/results/T12.json) | [prior record](../consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T12.json) |

## Reproduction

[Exact bounded notebook](source/Qwen_Turbo_T11_T14_Bounded.ipynb). Designed only for authorized compatible dual-T4 runtime with budget; previous tests not rerun. T13 onward remains for a later verified session, not begun.
