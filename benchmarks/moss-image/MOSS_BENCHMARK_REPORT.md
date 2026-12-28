# MOSS Image benchmark: complete prompt-to-output evidence

**Checkpoint: 2026-12-28, 11:38 IST.** 50/50 SFT cases and 12/35 optional Base comparison cases completed. All 62 distinct original PNGs and all used input fixture hashes matched their recorded SHA-256 values. All completed runs returned exit code 0. The originally planned community 4-step comparison was not run (0/35), and no color/depth adapter inference was run. We stopped the optional comparisons to release the Kaggle GPU for FLUX.3.

This report records the exact benchmark prompts, actual inputs, original outputs, per-case wall times and reproducible model settings. Click any thumbnail to open its original PNG at full size. Technical generation success is not a claim that the result matches every instruction; visual comparison is left to the reader. The OCR section is a separately measured, approximate check, not a human-rated score.

## Benchmark settings

- Hardware: Kaggle interactive Run All, configured Tesla T4 x2 (15,360 MiB reported per GPU, compute capability 7.5); stable-diffusion.cpp reported one CUDA device used in recorded CLI logs. CPU offload enabled. No parallel dual-GPU speed claim.
- Implementation: stable-diffusion.cpp official CUDA 12 release [400a530](https://github.com/leejet/stable-diffusion.cpp/tree/400a53052b71177602590abfb33f8a39829d7d0a) (Ubuntu 24.04 x86_64), [official MOSS model guide](https://github.com/leejet/stable-diffusion.cpp/blob/400a53052b71177602590abfb33f8a39829d7d0a/docs/models/moss_image.md). The notebook contains corrected CUDA symlink/driver handling.
- SFT and Base: GGUF UD-Q4_K_XL; 512 × 512 RGB; seed 42; 50 requested Euler steps; CFG 3.0. Same quantization and settings on matched text-to-image cases.
- Image-to-image: synthetic source fixture with `--strength 0.55` and `-i`. HQ text edits: reference image `-r`, BF16 vision projector, community HQ Edit LoRA at strength 1.0 via exactly appended `<lora:armV5-moss-edit-lora:1.0>`. No prompt enhancer.
- Wall time: subprocess duration including model load, text/image encoding, denoising, decoding and PNG write. Excludes notebook/kernel startup, model downloads and queue wait. Do not compare directly to per-denoising-step or warm-cache measurements.

## Aggregate latency (seconds)

| Variant | Mode | n | Mean | Median | Min | Max | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| SFT | Text-to-image | 20 | 130.69 | 130.79 | 129.08 | 131.87 | 2613.89 |
| SFT | Image-to-image | 15 | 96.60 | 96.74 | 95.42 | 97.69 | 1448.96 |
| SFT | HQ text editing | 15 | 306.16 | 306.16 | 305.23 | 307.32 | 4592.45 |
| SFT | All SFT | 50 | 173.11 | 130.79 | 95.42 | 307.32 | 8655.30 |
| BASE | Text-to-image (first 12 only) | 12 | 130.55 | 130.48 | 129.68 | 131.32 | 1566.57 |
| SFT | Text-to-image (matched first 12) | 12 | 130.42 | 130.57 | 129.08 | 131.41 | 1565.08 |

## Verified checkpoint manifest

Model components and exact identities are preserved; files are downloadable from the source repositories, and no weight files are checked into this repository. Base and SFT are separate models; editing and color/depth are community adapters and must be checked for their own license terms. OpenMOSS official Base/SFT license is reported as Apache-2.0; consult source model cards before redistribution/commercial use.

| Component | Pinned model repository | File | Bytes | SHA-256 |
|---|---|---|---:|---|
| base | [unsloth/MOSS-Image-Base-GGUF](https://huggingface.co/unsloth/MOSS-Image-Base-GGUF/tree/f621aa285f779e8305553686c8fe8826d3b65bde) | `MOSS-Image-Base-UD-Q4_K_XL.gguf` | 3,419,844,768 | `0274efa9945413c456c9c3ec2ed9989e13c57a3241c513889e1a03f591004354` |
| sft | [unsloth/MOSS-Image-SFT-GGUF](https://huggingface.co/unsloth/MOSS-Image-SFT-GGUF/tree/40d3b35cea314e6069cd09bd5ac9a4005760b3b1) | `MOSS-Image-SFT-UD-Q4_K_XL.gguf` | 3,419,844,768 | `efe318d6ba48e9012fc650f642f9956e6ea382ee4098a6d7e903455ba2d58f0f` |
| distilled | [mischiefaudio/MOSS-Image-SFT-4step-merged-GGUF](https://huggingface.co/mischiefaudio/MOSS-Image-SFT-4step-merged-GGUF/tree/14f3b3b547e1a72bc91bf5fd753fac57d7a8cae2) | `MOSS-Image-SFT-4step-v2.0-merged-Q4_0.gguf` | 3,327,400,800 | `f23faecd6fe0ddb3e6fedb7dd31f760c5c67f917b5078e8fee343d2635be556d` |
| llm | [unsloth/Qwen3.5-9B-GGUF](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/3885219b6810b007914f3a7950a8d1b469d598a5) | `Qwen3.5-9B-Q4_K_M.gguf` | 5,680,522,464 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| vision | [unsloth/Qwen3.5-9B-GGUF](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/3885219b6810b007914f3a7950a8d1b469d598a5) | `mmproj-BF16.gguf` | 921,705,024 | `853698ce7aa6c7ba732478bad280240969ddf7b0fcbf93900046f63903a83383` |
| vae | [Comfy-Org/MOSS-Image](https://huggingface.co/Comfy-Org/MOSS-Image/tree/2929efe3cdd506c0a430bcfca70a9a8d805cc095) | `vae/flux2-vae_small.safetensors` | 249,521,340 | `d8d52ba036475f5fb07c8b435e176d3d97ebfa82f0d1a1c317f9cc1e25bd013b` |
| tokenizer | [OpenMOSS-Team/MOSS-Image-Base](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base/tree/85975793d8b3d432f1b6e27f352abaa4c2a4c0d3) | `tokenizer/tokenizer.json` | 19,989,325 | `06b9509352d2af50381ab2247e083b80d32d5c0aba91c272ca9ff729b6a0e523` |
| edit | [akhaliq/MOSS-Image-Edit-HQ](https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ/tree/ee1493ba577437e70b88bc4499b85cc7aa4594ca) | `armV5-moss-edit-lora.safetensors` | 495,529,280 | `5f17fd0a8e7ef3080601e5cd161b70288a635659a5f9afb6b27aaf3d1b895273` |
| control | [Comfy-Org/MOSS-Image](https://huggingface.co/Comfy-Org/MOSS-Image/tree/2929efe3cdd506c0a430bcfca70a9a8d805cc095) | `loras/moss_image_color_depth_control.safetensors` | 313,063,368 | `e5c0c3efd05e4269207a39de6005798f14c90c6687c89c54eaffe4b76c43a763` |

**Provenance:** Model manifest includes planned weights; inclusion does not mean the distilled or control model was actually used. The [download timing record](metadata/download_timings.json) identifies weights actually downloaded in this checkpoint; [CLI artifact](metadata/cli_artifact.json), [exact command plan (120 planned runs)](metadata/command_plan.json) and [run results](metadata/results.json) distinguish planned from executed.

## 1. Text-to-image — 20/20 SFT; first 12 Base outputs

The first twelve short prompts are the shared cross-model set. Prompts T13–T20 expand composition, portraits, typography and illustration coverage.

| ID | Exact text prompt | SFT original / seconds | Base original / seconds |
|---|---|---|---|
| T01 | lion | <a href="outputs/sft_T01.png"><img src="outputs/sft_T01.png" alt="sft T01" width="170"></a><br>129.584 s | <a href="outputs/base_T01.png"><img src="outputs/base_T01.png" alt="base T01" width="170"></a><br>131.273 s |
| T02 | tiger | <a href="outputs/sft_T02.png"><img src="outputs/sft_T02.png" alt="sft T02" width="170"></a><br>130.924 s | <a href="outputs/base_T02.png"><img src="outputs/base_T02.png" alt="base T02" width="170"></a><br>129.681 s |
| T03 | lion and tiger | <a href="outputs/sft_T03.png"><img src="outputs/sft_T03.png" alt="sft T03" width="170"></a><br>131.097 s | <a href="outputs/base_T03.png"><img src="outputs/base_T03.png" alt="base T03" width="170"></a><br>129.882 s |
| T04 | lion fighting tiger | <a href="outputs/sft_T04.png"><img src="outputs/sft_T04.png" alt="sft T04" width="170"></a><br>130.840 s | <a href="outputs/base_T04.png"><img src="outputs/base_T04.png" alt="base T04" width="170"></a><br>131.162 s |
| T05 | lion at train station | <a href="outputs/sft_T05.png"><img src="outputs/sft_T05.png" alt="sft T05" width="170"></a><br>131.333 s | <a href="outputs/base_T05.png"><img src="outputs/base_T05.png" alt="base T05" width="170"></a><br>131.324 s |
| T06 | mountain | <a href="outputs/sft_T06.png"><img src="outputs/sft_T06.png" alt="sft T06" width="170"></a><br>129.076 s | <a href="outputs/base_T06.png"><img src="outputs/base_T06.png" alt="base T06" width="170"></a><br>130.389 s |
| T07 | coffee shop | <a href="outputs/sft_T07.png"><img src="outputs/sft_T07.png" alt="sft T07" width="170"></a><br>130.291 s | <a href="outputs/base_T07.png"><img src="outputs/base_T07.png" alt="base T07" width="170"></a><br>131.196 s |
| T08 | city street | <a href="outputs/sft_T08.png"><img src="outputs/sft_T08.png" alt="sft T08" width="170"></a><br>129.711 s | <a href="outputs/base_T08.png"><img src="outputs/base_T08.png" alt="base T08" width="170"></a><br>129.832 s |
| T09 | robot | <a href="outputs/sft_T09.png"><img src="outputs/sft_T09.png" alt="sft T09" width="170"></a><br>129.810 s | <a href="outputs/base_T09.png"><img src="outputs/base_T09.png" alt="base T09" width="170"></a><br>129.719 s |
| T10 | red sports car | <a href="outputs/sft_T10.png"><img src="outputs/sft_T10.png" alt="sft T10" width="170"></a><br>129.759 s | <a href="outputs/base_T10.png"><img src="outputs/base_T10.png" alt="base T10" width="170"></a><br>130.577 s |
| T11 | two elephants | <a href="outputs/sft_T11.png"><img src="outputs/sft_T11.png" alt="sft T11" width="170"></a><br>131.253 s | <a href="outputs/base_T11.png"><img src="outputs/base_T11.png" alt="base T11" width="170"></a><br>131.285 s |
| T12 | dragon | <a href="outputs/sft_T12.png"><img src="outputs/sft_T12.png" alt="sft T12" width="170"></a><br>131.408 s | <a href="outputs/base_T12.png"><img src="outputs/base_T12.png" alt="base T12" width="170"></a><br>130.248 s |
| T13 | Portrait photograph of a woman with curly hair wearing a green jacket in soft window light | <a href="outputs/sft_T13.png"><img src="outputs/sft_T13.png" alt="sft T13" width="170"></a><br>131.871 s | Not run |
| T14 | A brass compass beside an antique map on a walnut desk | <a href="outputs/sft_T14.png"><img src="outputs/sft_T14.png" alt="sft T14" width="170"></a><br>130.651 s | Not run |
| T15 | An empty modern library with sweeping wooden staircases and natural light | <a href="outputs/sft_T15.png"><img src="outputs/sft_T15.png" alt="sft T15" width="170"></a><br>130.677 s | Not run |
| T16 | A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet | <a href="outputs/sft_T16.png"><img src="outputs/sft_T16.png" alt="sft T16" width="170"></a><br>130.748 s | Not run |
| T17 | A white porcelain teapot and two cups on a blue linen cloth | <a href="outputs/sft_T17.png"><img src="outputs/sft_T17.png" alt="sft T17" width="170"></a><br>131.371 s | Not run |
| T18 | A watercolor painting of a rainy old city alley with umbrellas | <a href="outputs/sft_T18.png"><img src="outputs/sft_T18.png" alt="sft T18" width="170"></a><br>130.707 s | Not run |
| T19 | A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY" | <a href="outputs/sft_T19.png"><img src="outputs/sft_T19.png" alt="sft T19" width="170"></a><br>131.731 s | Not run |
| T20 | A colorful tropical fruit market with pineapples, mangoes and baskets of oranges | <a href="outputs/sft_T20.png"><img src="outputs/sft_T20.png" alt="sft T20" width="170"></a><br>131.054 s | Not run |

## 2. Image-to-image — 15/15 SFT

All inputs are newly made deterministic synthetic fixtures, not recovered historical inputs. Strength 0.55. Base and 4-step matched comparison cases were not run.

| ID | Exact text prompt | Original input | SFT original / seconds |
|---|---|---|---|
| I01 | A realistic blue ceramic mug on a wooden table, preserve the mug and table positions | <a href="inputs/mug.png"><img src="inputs/mug.png" alt="mug.png" width="170"></a> | <a href="outputs/sft_I01.png"><img src="outputs/sft_I01.png" alt="sft I01" width="170"></a><br>95.420 s |
| I02 | A red ceramic mug in a watercolor illustration, preserve the original composition | <a href="inputs/mug.png"><img src="inputs/mug.png" alt="mug.png" width="170"></a> | <a href="outputs/sft_I02.png"><img src="outputs/sft_I02.png" alt="sft I02" width="170"></a><br>96.315 s |
| I03 | A matte white mug beside a small plant, bright morning window light | <a href="inputs/mug.png"><img src="inputs/mug.png" alt="mug.png" width="170"></a> | <a href="outputs/sft_I03.png"><img src="outputs/sft_I03.png" alt="sft I03" width="170"></a><br>95.818 s |
| I04 | A sleek bright yellow sports car on a grey road, preserve side profile and road layout | <a href="inputs/car.png"><img src="inputs/car.png" alt="car.png" width="170"></a> | <a href="outputs/sft_I04.png"><img src="outputs/sft_I04.png" alt="sft I04" width="170"></a><br>96.008 s |
| I05 | A vintage dark green sports car on the same road, preserve composition | <a href="inputs/car.png"><img src="inputs/car.png" alt="car.png" width="170"></a> | <a href="outputs/sft_I05.png"><img src="outputs/sft_I05.png" alt="sft I05" width="170"></a><br>96.893 s |
| I06 | A detailed pencil sketch of a red sports car on the same road | <a href="inputs/car.png"><img src="inputs/car.png" alt="car.png" width="170"></a> | <a href="outputs/sft_I06.png"><img src="outputs/sft_I06.png" alt="sft I06" width="170"></a><br>96.290 s |
| I07 | A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees | <a href="inputs/mountain.png"><img src="inputs/mountain.png" alt="mountain.png" width="170"></a> | <a href="outputs/sft_I07.png"><img src="outputs/sft_I07.png" alt="sft I07" width="170"></a><br>97.246 s |
| I08 | A misty green mountain landscape in spring, preserve the scene geometry | <a href="inputs/mountain.png"><img src="inputs/mountain.png" alt="mountain.png" width="170"></a> | <a href="outputs/sft_I08.png"><img src="outputs/sft_I08.png" alt="sft I08" width="170"></a><br>97.663 s |
| I09 | A vivid watercolor rendering of the mountain and forest scene | <a href="inputs/mountain.png"><img src="inputs/mountain.png" alt="mountain.png" width="170"></a> | <a href="outputs/sft_I09.png"><img src="outputs/sft_I09.png" alt="sft I09" width="170"></a><br>97.101 s |
| I10 | A photorealistic white cottage with a red roof, preserve building geometry and path | <a href="inputs/house.png"><img src="inputs/house.png" alt="house.png" width="170"></a> | <a href="outputs/sft_I10.png"><img src="outputs/sft_I10.png" alt="sft I10" width="170"></a><br>97.693 s |
| I11 | A cozy cottage at nighttime with warm lit windows and a starry sky | <a href="inputs/house.png"><img src="inputs/house.png" alt="house.png" width="170"></a> | <a href="outputs/sft_I11.png"><img src="outputs/sft_I11.png" alt="sft I11" width="170"></a><br>96.937 s |
| I12 | An architectural watercolor cottage, same roof, door, windows and path | <a href="inputs/house.png"><img src="inputs/house.png" alt="house.png" width="170"></a> | <a href="outputs/sft_I12.png"><img src="outputs/sft_I12.png" alt="sft I12" width="170"></a><br>95.824 s |
| I13 | A blue sphere beside a golden cube on a wooden desk, preserve object placement | <a href="inputs/shapes.png"><img src="inputs/shapes.png" alt="shapes.png" width="170"></a> | <a href="outputs/sft_I13.png"><img src="outputs/sft_I13.png" alt="sft I13" width="170"></a><br>96.741 s |
| I14 | A silver metallic sphere and a red cube in studio lighting, same composition | <a href="inputs/shapes.png"><img src="inputs/shapes.png" alt="shapes.png" width="170"></a> | <a href="outputs/sft_I14.png"><img src="outputs/sft_I14.png" alt="sft I14" width="170"></a><br>96.177 s |
| I15 | A claymation sphere and cube on the same table with soft shadows | <a href="inputs/shapes.png"><img src="inputs/shapes.png" alt="shapes.png" width="170"></a> | <a href="outputs/sft_I15.png"><img src="outputs/sft_I15.png" alt="sft I15" width="170"></a><br>96.831 s |

## 3. HQ text editing — 15/15 SFT

Text edit prompts below are the exact natural-language input; the CLI appended the same explicit LoRA marker to every one. The reference images and generated files are included unchanged. We ran Tesseract OCR (PSM 6) locally on each generated PNG as an independent rough check. “Found” below means a case-insensitive substring match only; it does not prove other text or layout was preserved, and OCR may misread generated text.

**OCR result:** exact target string found in 9/15 generated outputs. Full recognized output text is in [text_edit_ocr.json](metadata/text_edit_ocr.json).

| ID | Exact natural-language prompt | Reference input | SFT original / seconds | OCR target found? |
|---|---|---|---|---|
| E01 | Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E01_reference.png"><img src="inputs/E01_reference.png" alt="E01_reference.png" width="170"></a> | <a href="outputs/sft_E01.png"><img src="outputs/sft_E01.png" alt="sft E01" width="170"></a><br>307.321 s | Yes |
| E02 | Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E02_reference.png"><img src="inputs/E02_reference.png" alt="E02_reference.png" width="170"></a> | <a href="outputs/sft_E02.png"><img src="outputs/sft_E02.png" alt="sft E02" width="170"></a><br>305.433 s | No |
| E03 | Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E03_reference.png"><img src="inputs/E03_reference.png" alt="E03_reference.png" width="170"></a> | <a href="outputs/sft_E03.png"><img src="outputs/sft_E03.png" alt="sft E03" width="170"></a><br>305.728 s | No |
| E04 | Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E04_reference.png"><img src="inputs/E04_reference.png" alt="E04_reference.png" width="170"></a> | <a href="outputs/sft_E04.png"><img src="outputs/sft_E04.png" alt="sft E04" width="170"></a><br>306.158 s | No |
| E05 | Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E05_reference.png"><img src="inputs/E05_reference.png" alt="E05_reference.png" width="170"></a> | <a href="outputs/sft_E05.png"><img src="outputs/sft_E05.png" alt="sft E05" width="170"></a><br>305.235 s | No |
| E06 | Replace only the exact centered text "MIRA SEN" with "MIRA DAS". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E06_reference.png"><img src="inputs/E06_reference.png" alt="E06_reference.png" width="170"></a> | <a href="outputs/sft_E06.png"><img src="outputs/sft_E06.png" alt="sft E06" width="170"></a><br>305.926 s | Yes |
| E07 | Replace only the exact centered text "Quiet zone" with "Rest zone". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E07_reference.png"><img src="inputs/E07_reference.png" alt="E07_reference.png" width="170"></a> | <a href="outputs/sft_E07.png"><img src="outputs/sft_E07.png" alt="sft E07" width="170"></a><br>307.057 s | Yes |
| E08 | Replace only the exact centered text "15 min" with "10 min". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E08_reference.png"><img src="inputs/E08_reference.png" alt="E08_reference.png" width="170"></a> | <a href="outputs/sft_E08.png"><img src="outputs/sft_E08.png" alt="sft E08" width="170"></a><br>306.651 s | Yes |
| E09 | Replace only the exact centered text "sparrows" with "swallows". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E09_reference.png"><img src="inputs/E09_reference.png" alt="E09_reference.png" width="170"></a> | <a href="outputs/sft_E09.png"><img src="outputs/sft_E09.png" alt="sft E09" width="170"></a><br>305.870 s | Yes |
| E10 | Replace only the exact centered text "Volume One" with "Volume Two". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E10_reference.png"><img src="inputs/E10_reference.png" alt="E10_reference.png" width="170"></a> | <a href="outputs/sft_E10.png"><img src="outputs/sft_E10.png" alt="sft E10" width="170"></a><br>306.273 s | Yes |
| E11 | Replace only the exact centered text "ZX-731" with "ZX-738". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E11_reference.png"><img src="inputs/E11_reference.png" alt="E11_reference.png" width="170"></a> | <a href="outputs/sft_E11.png"><img src="outputs/sft_E11.png" alt="sft E11" width="170"></a><br>306.640 s | Yes |
| E12 | Replace only the exact centered text "OPEN" with "CLOSED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E12_reference.png"><img src="inputs/E12_reference.png" alt="E12_reference.png" width="170"></a> | <a href="outputs/sft_E12.png"><img src="outputs/sft_E12.png" alt="sft E12" width="170"></a><br>306.377 s | Yes |
| E13 | Replace only the exact centered text "Nova" with "Orion". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E13_reference.png"><img src="inputs/E13_reference.png" alt="E13_reference.png" width="170"></a> | <a href="outputs/sft_E13.png"><img src="outputs/sft_E13.png" alt="sft E13" width="170"></a><br>305.823 s | Yes |
| E14 | Replace only the exact centered text "8:30" with "9:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E14_reference.png"><img src="inputs/E14_reference.png" alt="E14_reference.png" width="170"></a> | <a href="outputs/sft_E14.png"><img src="outputs/sft_E14.png" alt="sft E14" width="170"></a><br>305.608 s | No |
| E15 | Replace only the exact centered text "BLUE" with "RED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <a href="inputs/E15_reference.png"><img src="inputs/E15_reference.png" alt="E15_reference.png" width="170"></a> | <a href="outputs/sft_E15.png"><img src="outputs/sft_E15.png" alt="sft E15" width="170"></a><br>306.356 s | No |

## 4. Limits and pending variants

- **Base:** T01–T12 only (12/35), paused. T13–T20 and I01–I15 not run. No Base HQ-edit support claimed.
- **4-step merged community variant:** 0/35; planned Q4_0, Euler 4 steps, CFG1.0; no speed or quality results claimed.
- **Color/depth native control:** not run. The combined MOSS color/depth adapter requires native routing unsupported by the tested generic sd.cpp command path. See [control status](metadata/control_status.json), [color fixture](inputs/control_color_map.png) and [depth fixture](inputs/control_depth_map.png).
- **Image quality:** no human scores, automated CLIP score, pixel-preservation metric or claimed semantic/typographic pass rate. Main benchmark measures completion and latency; use originals for direct comparison.

## 5. Reproduce and audit

- [Kaggle notebook source](MOSS_Benchmark_Kaggle.ipynb) (saved source, outputs cleared to avoid duplicating originals). On a clean runtime, verify the notebook execution plan and resume/skip configuration before rerunning; prior checkpoints are already collected here.
- [All 62 result rows JSON](metadata/results.json) and [CSV](metadata/results.csv), containing raw wall times, exact hashes, seed, size, steps, CFG, sampler, input filenames and status.
- [Exact 50 case plan](metadata/cases.json), [all planned jobs](metadata/jobs.json), [exact CLI arguments](metadata/command_plan.json), [CLI help](metadata/cli_help.txt), [artifact provenance](metadata/cli_artifact.json), [model manifest](metadata/weights_manifest.json).
- Original CLI logs are in [logs](logs/). Every original output is in [outputs](outputs/), and reference fixtures in [inputs](inputs/).
- Verify repository files with `python verify_evidence.py` (standard-library Python, run from this directory).
