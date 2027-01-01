# Recovered original GenFirst CPU/GPU and SeFi Turbo pilot evidence

Exact original bytes recovered from retained benchmark archives, both ZIP CRC checked, all 25 PNG SHA256 compared with archived manifests/timing rows, all PNG dimensions verified. No image regenerated or resized. These historical-but-recovered runs are separate from earlier transcript-only images that could not be recovered. Dates December 27–28, 2026.

GenFirst Variant A official [checkpoint](https://huggingface.co/ByteDance-Seed/GenFirst/tree/5a2fdd943c444e2b019cab922e0391bf8f9163c3), source revision `138509545c1adcec14da7638c0fe3539ff962821`, 573 exact EMA tensors 1,336,051,008 denoiser parameters, reported pipeline total 1,541,751,523 including CLIP and VAE. CPU: 8 threads BF16 denoiser, FP32 text encoder/VAE; GPU T4 FP16 denoiser FP32 text encoder/VAE. Both 384², seed42, 10 steps CFG4, exact prompt-only native inference path (checkpoint trained 512). Noncommercial weight terms. CPU S01 earlier different session 188.473s; newer S02–12 CPU end-to-end mean39.114s; GPU cold4.843s, warm generation1.627s. CPU end-to-end and GPU generation intervals are not identical; no normalized speedup claim. [Case records + original SHA256](genfirst/results.json).

| ID and exact prompt | CPU original + end-to-end seconds | T4 original + generation seconds |
|---|---|---|
| S01 — lion | ![S01 CPU](genfirst/cpu/S01.png) 188.473s | ![S01 T4](genfirst/gpu/S01.png) 4.843s |
| S02 — tiger | ![S02 CPU](genfirst/cpu/S02.png) 35.883s | ![S02 T4](genfirst/gpu/S02.png) 1.607s |
| S03 — lion and tiger | ![S03 CPU](genfirst/cpu/S03.png) 40.556s | ![S03 T4](genfirst/gpu/S03.png) 1.604s |
| S04 — lion fighting tiger | ![S04 CPU](genfirst/cpu/S04.png) 48.712s | ![S04 T4](genfirst/gpu/S04.png) 1.626s |
| S05 — lion at train station | ![S05 CPU](genfirst/cpu/S05.png) 45.276s | ![S05 T4](genfirst/gpu/S05.png) 1.629s |
| S06 — mountain | ![S06 CPU](genfirst/cpu/S06.png) 40.991s | ![S06 T4](genfirst/gpu/S06.png) 1.621s |
| S07 — coffee shop | ![S07 CPU](genfirst/cpu/S07.png) 38.610s | ![S07 T4](genfirst/gpu/S07.png) 1.638s |
| S08 — city street | ![S08 CPU](genfirst/cpu/S08.png) 41.819s | ![S08 T4](genfirst/gpu/S08.png) 1.622s |
| S09 — robot | ![S09 CPU](genfirst/cpu/S09.png) 41.020s | ![S09 T4](genfirst/gpu/S09.png) 1.632s |
| S10 — red sports car | ![S10 CPU](genfirst/cpu/S10.png) 33.535s | ![S10 T4](genfirst/gpu/S10.png) 1.632s |
| S11 — two elephants | ![S11 CPU](genfirst/cpu/S11.png) 32.310s | ![S11 T4](genfirst/gpu/S11.png) 1.640s |
| S12 — dragon | ![S12 CPU](genfirst/cpu/S12.png) 31.548s | ![S12 T4](genfirst/gpu/S12.png) 1.651s |

## SeFi-Image-1B Turbo pilot

Exact input `lion`, native1024², seed42, official BF16 CPU, 4 steps CFG1. Load21.804s + generation406.401s; peak RSS5,802,700KiB. Recognizable lion, visual artifacts resembling pseudo-text and grid; technical generation is not a quality pass. Original SHA256 `5660420ece2812ee7c2e16eeeabc149eb9703d5d5b26b5d97ebcec5c8a8da2b3`. [Exact result](sefi-turbo/result.json), [official model](https://huggingface.co/SeFi-Image/SeFi-Image-1B-turbo).

![Original SeFi Turbo pilot](sefi-turbo/S01.png)

1B Base loaded but 50-step CPU run did not produce a retained PNG. 1B RL was not an official listed variant; verified 5B RL is separate and had no completed original in dual-T4 tests. [Actual latter evidence](../consolidated-six-model/sefi-5b-rl-dualt4-preflight/README.md).

## Earlier transcript-only evidence

An earlier benchmark reported 22 GenFirst CPU images (18 common, two 4-step and two 50-step repeats), MOSS community distilled CPU scenario results, prior SeFi Turbo 1024² lion and interrupted Base, various earlier image/editing tests. Those exact former archive bytes cannot be recovered from current evidence, and no replacement images or invented prompts are presented. The 25 verified originals above are the actual recoverable new-session records, not the earlier missing archive. Later specialist originals are preserved in their full respective reports.

## GenFirst video-editing scope clarification (1 January 2027)
The exact tested EiT T2I Variant A is a prompt-to-still-image generative prior with a VAE and CLIP text encoder. The [pinned official source README](https://github.com/ByteDance-Seed/GenFirst/tree/138509545c1adcec14da7638c0fe3539ff962821) documents class-conditional image generation, text-to-image generation (Variants A/B), shared visual latent understanding, unified text–image modeling, and image autoregressive/diffusion training. The [official model card](https://huggingface.co/ByteDance-Seed/GenFirst) describes image generation rather than a native video-input editing pipeline. No native prompt-guided video editing interface, temporal editing checkpoint, or verified supported video-editing feature was found for the exact benchmark model. No edited video was generated or scored; the existing 24 verified still images are unchanged. A separate model identifier/checkpoint is required if the intended video editor has the same name. Frame-by-frame independent image generation would not establish video editing or temporal consistency.
