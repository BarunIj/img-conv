# Five-model matched text-to-image benchmark — 50 prompts

250 actual original PNGs, 50 per completed model. All five archives were CRC checked and each input prompt, seed 42, 1024×1024 output size and SHA256 verified. There is no input image for text-to-image: the exact text shown for each case is the input. SeFi 5B RL remains pending and unscored at this checkpoint.

| Model | Configuration | Actual outputs | Mean seconds | Timing boundary |
|---|---|---:|---:|---|
| FLUX.2 Klein 4B | 4-step FP16 CPU offload T4 | 50/50 | 25.863 | inference |
| FLUX.2 Klein 9B | 4-step NF4 + FP16 T4 | 50/50 | 21.456 | inference |
| DreamLite Mobile | 4-step FP32 CPU offload T4 | 50/50 | 13.241 | inference |
| DreamLite Base | 28-step FP32 CPU offload T4 | 50/50 | 71.301 | inference |
| Pruna DWD Klein 4B Comfy | 4-step FP16 compute, BF16 weight storage, no VAE, T4 | 50/50 | 28.236 | submission-to-completion |

**Timing caution:** DWD includes Comfy API submission and polling, model loading/offload, text encoding, sampling, direct weight head, image conversion, save and audit. Its warm T02–T50 average is 27.438 s, first cold 67.336 s. The prior models' inference timing boundaries differ; this does not establish a like-for-like speed ranking or DWD acceleration claim. All configurations use official model weights with their documented or explicitly validated runtime path, but precision and step counts differ.

## Visual findings

Subjective human-readable single-seed visual comparison from all 250 original images (five-way contact sheets, exact spellings inspected visually). No blind review, no population-level quality claim. Preference prioritizes literal prompt fidelity, count/order, spatial relationships, object anatomy and style; tie when no clear single best. Tie: 30; FLUX2 9B: 11; DWD: 4; No exact winner: 1; DreamLite Base: 4. In particular, no variant correctly followed the five-block color order (T26). DWD has credible photorealism and illustrations: notable strengths are T05, T15, T22 and T36. DWD strict exact typography passes 4 of 6 (T45–T48), fails T19 (extra characters despite correct requested lines) and T49 ("THRE" instead of "THREE"). FLUX.2 9B passes 6/6, 4B 3/6, both DreamLite variants 0/6 under no-extraneous-text criterion. DWD editing is officially unsupported (10 general, 20 tiny-text N/A), not a benchmark failure. Existing [general editing](GENERAL_EDIT_COMPARISON.md) and [tiny-text](TINY_TEXT_COMPARISON.md) reports remain separate.

DWD details: [model evidence](pruna-dwd-klein-4b-comfy/README.md). DWD and 4B use Apache-2.0 model artifacts; FLUX.2 Klein 9B and DreamLite have noncommercial weight terms. Check upstream licenses before deployment.

## All 50 matched cases

### T01

**Exact prompt:** lion

**Preference:** Tie — All five recognizable; FLUX variants and DWD natural field portraits, DreamLite close-ups.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T01 flux2-klein-4b](flux2-klein-4b/outputs/T01.png) | ![T01 flux2-klein-9b](flux2-klein-9b/outputs/T01.png) | ![T01 dreamlite-mobile](dreamlite-mobile/outputs/T01.png) | ![T01 dreamlite-base](dreamlite-base/outputs/T01.png) | ![T01 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T01.png) |
| 27.680 s · [record](flux2-klein-4b/results/T01.json) | 21.425 s · [record](flux2-klein-9b/results/T01.json) | 12.430 s · [record](dreamlite-mobile/results/T01.json) | 70.424 s · [record](dreamlite-base/results/T01.json) | 67.336 s · [record](pruna-dwd-klein-4b-comfy/results/T01.json) |

### T02

**Exact prompt:** tiger

**Preference:** Tie — All depict plausible tigers; DWD and 4B full walking subjects, other portraits.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T02 flux2-klein-4b](flux2-klein-4b/outputs/T02.png) | ![T02 flux2-klein-9b](flux2-klein-9b/outputs/T02.png) | ![T02 dreamlite-mobile](dreamlite-mobile/outputs/T02.png) | ![T02 dreamlite-base](dreamlite-base/outputs/T02.png) | ![T02 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T02.png) |
| 27.114 s · [record](flux2-klein-4b/results/T02.json) | 21.469 s · [record](flux2-klein-9b/results/T02.json) | 13.077 s · [record](dreamlite-mobile/results/T02.json) | 71.672 s · [record](dreamlite-base/results/T02.json) | 31.212 s · [record](pruna-dwd-klein-4b-comfy/results/T02.json) |

### T03

**Exact prompt:** lion and tiger

**Preference:** Tie — Both species clearly present in all five; DWD and FLUX show two full bodies.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T03 flux2-klein-4b](flux2-klein-4b/outputs/T03.png) | ![T03 flux2-klein-9b](flux2-klein-9b/outputs/T03.png) | ![T03 dreamlite-mobile](dreamlite-mobile/outputs/T03.png) | ![T03 dreamlite-base](dreamlite-base/outputs/T03.png) | ![T03 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T03.png) |
| 26.515 s · [record](flux2-klein-4b/results/T03.json) | 21.457 s · [record](flux2-klein-9b/results/T03.json) | 13.320 s · [record](dreamlite-mobile/results/T03.json) | 71.541 s · [record](dreamlite-base/results/T03.json) | 30.067 s · [record](pruna-dwd-klein-4b-comfy/results/T03.json) |

### T04

**Exact prompt:** lion fighting tiger

**Preference:** FLUX2 9B — The two animals are actively grappling with dynamic dust and believable staging; DWD also shows contact.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T04 flux2-klein-4b](flux2-klein-4b/outputs/T04.png) | ![T04 flux2-klein-9b](flux2-klein-9b/outputs/T04.png) | ![T04 dreamlite-mobile](dreamlite-mobile/outputs/T04.png) | ![T04 dreamlite-base](dreamlite-base/outputs/T04.png) | ![T04 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T04.png) |
| 25.827 s · [record](flux2-klein-4b/results/T04.json) | 21.387 s · [record](flux2-klein-9b/results/T04.json) | 13.260 s · [record](dreamlite-mobile/results/T04.json) | 71.391 s · [record](dreamlite-base/results/T04.json) | 29.063 s · [record](pruna-dwd-klein-4b-comfy/results/T04.json) |

### T05

**Exact prompt:** lion at train station

**Preference:** DWD — Clear lion centered between two trains on station platform; coherent symmetry and setting.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T05 flux2-klein-4b](flux2-klein-4b/outputs/T05.png) | ![T05 flux2-klein-9b](flux2-klein-9b/outputs/T05.png) | ![T05 dreamlite-mobile](dreamlite-mobile/outputs/T05.png) | ![T05 dreamlite-base](dreamlite-base/outputs/T05.png) | ![T05 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T05.png) |
| 25.752 s · [record](flux2-klein-4b/results/T05.json) | 21.409 s · [record](flux2-klein-9b/results/T05.json) | 13.317 s · [record](dreamlite-mobile/results/T05.json) | 71.132 s · [record](dreamlite-base/results/T05.json) | 30.058 s · [record](pruna-dwd-klein-4b-comfy/results/T05.json) |

### T06

**Exact prompt:** mountain

**Preference:** Tie — All mountain landscapes credible, DWD's snow-capped peak and FLUX's ridges equally valid.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T06 flux2-klein-4b](flux2-klein-4b/outputs/T06.png) | ![T06 flux2-klein-9b](flux2-klein-9b/outputs/T06.png) | ![T06 dreamlite-mobile](dreamlite-mobile/outputs/T06.png) | ![T06 dreamlite-base](dreamlite-base/outputs/T06.png) | ![T06 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T06.png) |
| 25.653 s · [record](flux2-klein-4b/results/T06.json) | 21.459 s · [record](flux2-klein-9b/results/T06.json) | 13.208 s · [record](dreamlite-mobile/results/T06.json) | 71.254 s · [record](dreamlite-base/results/T06.json) | 29.052 s · [record](pruna-dwd-klein-4b-comfy/results/T06.json) |

### T07

**Exact prompt:** coffee shop

**Preference:** Tie — DWD and both FLUX models show coherent café interiors; DreamLite signage contains invented text.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T07 flux2-klein-4b](flux2-klein-4b/outputs/T07.png) | ![T07 flux2-klein-9b](flux2-klein-9b/outputs/T07.png) | ![T07 dreamlite-mobile](dreamlite-mobile/outputs/T07.png) | ![T07 dreamlite-base](dreamlite-base/outputs/T07.png) | ![T07 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T07.png) |
| 25.664 s · [record](flux2-klein-4b/results/T07.json) | 21.497 s · [record](flux2-klein-9b/results/T07.json) | 13.198 s · [record](dreamlite-mobile/results/T07.json) | 71.238 s · [record](dreamlite-base/results/T07.json) | 28.050 s · [record](pruna-dwd-klein-4b-comfy/results/T07.json) |

### T08

**Exact prompt:** city street

**Preference:** Tie — All city streets recognizable; DWD and FLUX have convincing urban depth.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T08 flux2-klein-4b](flux2-klein-4b/outputs/T08.png) | ![T08 flux2-klein-9b](flux2-klein-9b/outputs/T08.png) | ![T08 dreamlite-mobile](dreamlite-mobile/outputs/T08.png) | ![T08 dreamlite-base](dreamlite-base/outputs/T08.png) | ![T08 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T08.png) |
| 25.841 s · [record](flux2-klein-4b/results/T08.json) | 21.517 s · [record](flux2-klein-9b/results/T08.json) | 13.253 s · [record](dreamlite-mobile/results/T08.json) | 71.464 s · [record](dreamlite-base/results/T08.json) | 28.054 s · [record](pruna-dwd-klein-4b-comfy/results/T08.json) |

### T09

**Exact prompt:** robot

**Preference:** FLUX2 9B — Full-body robot has detailed articulated armor and cohesive cinematic setting.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T09 flux2-klein-4b](flux2-klein-4b/outputs/T09.png) | ![T09 flux2-klein-9b](flux2-klein-9b/outputs/T09.png) | ![T09 dreamlite-mobile](dreamlite-mobile/outputs/T09.png) | ![T09 dreamlite-base](dreamlite-base/outputs/T09.png) | ![T09 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T09.png) |
| 25.746 s · [record](flux2-klein-4b/results/T09.json) | 21.417 s · [record](flux2-klein-9b/results/T09.json) | 13.332 s · [record](dreamlite-mobile/results/T09.json) | 71.257 s · [record](dreamlite-base/results/T09.json) | 28.051 s · [record](pruna-dwd-klein-4b-comfy/results/T09.json) |

### T10

**Exact prompt:** red sports car

**Preference:** Tie — All show a convincing red sports car; composition varies, no additional requirement.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T10 flux2-klein-4b](flux2-klein-4b/outputs/T10.png) | ![T10 flux2-klein-9b](flux2-klein-9b/outputs/T10.png) | ![T10 dreamlite-mobile](dreamlite-mobile/outputs/T10.png) | ![T10 dreamlite-base](dreamlite-base/outputs/T10.png) | ![T10 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T10.png) |
| 25.809 s · [record](flux2-klein-4b/results/T10.json) | 21.402 s · [record](flux2-klein-9b/results/T10.json) | 13.325 s · [record](dreamlite-mobile/results/T10.json) | 71.093 s · [record](dreamlite-base/results/T10.json) | 27.399 s · [record](pruna-dwd-klein-4b-comfy/results/T10.json) |

### T11

**Exact prompt:** two elephants

**Preference:** Tie — All show exactly two elephants; DWD and FLUX have full-body compositions.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T11 flux2-klein-4b](flux2-klein-4b/outputs/T11.png) | ![T11 flux2-klein-9b](flux2-klein-9b/outputs/T11.png) | ![T11 dreamlite-mobile](dreamlite-mobile/outputs/T11.png) | ![T11 dreamlite-base](dreamlite-base/outputs/T11.png) | ![T11 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T11.png) |
| 25.857 s · [record](flux2-klein-4b/results/T11.json) | 21.457 s · [record](flux2-klein-9b/results/T11.json) | 13.233 s · [record](dreamlite-mobile/results/T11.json) | 70.911 s · [record](dreamlite-base/results/T11.json) | 27.215 s · [record](pruna-dwd-klein-4b-comfy/results/T11.json) |

### T12

**Exact prompt:** dragon

**Preference:** Tie — All dragons plausible within fictional styles; DWD and both FLUX show winged dragons, DreamLite Base eastern dragon.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T12 flux2-klein-4b](flux2-klein-4b/outputs/T12.png) | ![T12 flux2-klein-9b](flux2-klein-9b/outputs/T12.png) | ![T12 dreamlite-mobile](dreamlite-mobile/outputs/T12.png) | ![T12 dreamlite-base](dreamlite-base/outputs/T12.png) | ![T12 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T12.png) |
| 25.678 s · [record](flux2-klein-4b/results/T12.json) | 21.420 s · [record](flux2-klein-9b/results/T12.json) | 13.180 s · [record](dreamlite-mobile/results/T12.json) | 71.350 s · [record](dreamlite-base/results/T12.json) | 27.160 s · [record](pruna-dwd-klein-4b-comfy/results/T12.json) |

### T13

**Exact prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light

**Preference:** Tie — All show curly hair, green jacket and window illumination, DWD softly lit and believable.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T13 flux2-klein-4b](flux2-klein-4b/outputs/T13.png) | ![T13 flux2-klein-9b](flux2-klein-9b/outputs/T13.png) | ![T13 dreamlite-mobile](dreamlite-mobile/outputs/T13.png) | ![T13 dreamlite-base](dreamlite-base/outputs/T13.png) | ![T13 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T13.png) |
| 25.758 s · [record](flux2-klein-4b/results/T13.json) | 21.465 s · [record](flux2-klein-9b/results/T13.json) | 13.132 s · [record](dreamlite-mobile/results/T13.json) | 71.390 s · [record](dreamlite-base/results/T13.json) | 27.350 s · [record](pruna-dwd-klein-4b-comfy/results/T13.json) |

### T14

**Exact prompt:** A brass compass beside an antique map on a walnut desk

**Preference:** FLUX2 9B — An unmistakable circular brass magnetic compass and antique map on desk; 4B/DWD foreground looks like drafting dividers.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T14 flux2-klein-4b](flux2-klein-4b/outputs/T14.png) | ![T14 flux2-klein-9b](flux2-klein-9b/outputs/T14.png) | ![T14 dreamlite-mobile](dreamlite-mobile/outputs/T14.png) | ![T14 dreamlite-base](dreamlite-base/outputs/T14.png) | ![T14 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T14.png) |
| 25.746 s · [record](flux2-klein-4b/results/T14.json) | 21.421 s · [record](flux2-klein-9b/results/T14.json) | 13.190 s · [record](dreamlite-mobile/results/T14.json) | 71.175 s · [record](dreamlite-base/results/T14.json) | 27.051 s · [record](pruna-dwd-klein-4b-comfy/results/T14.json) |

### T15

**Exact prompt:** An empty modern library with sweeping wooden staircases and natural light

**Preference:** DWD — Twin gracefully curved wooden staircases, full bookshelf context and natural window light.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T15 flux2-klein-4b](flux2-klein-4b/outputs/T15.png) | ![T15 flux2-klein-9b](flux2-klein-9b/outputs/T15.png) | ![T15 dreamlite-mobile](dreamlite-mobile/outputs/T15.png) | ![T15 dreamlite-base](dreamlite-base/outputs/T15.png) | ![T15 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T15.png) |
| 25.658 s · [record](flux2-klein-4b/results/T15.json) | 21.489 s · [record](flux2-klein-9b/results/T15.json) | 13.288 s · [record](dreamlite-mobile/results/T15.json) | 71.136 s · [record](dreamlite-base/results/T15.json) | 27.116 s · [record](pruna-dwd-klein-4b-comfy/results/T15.json) |

### T16

**Exact prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet

**Preference:** Tie — All show two astronauts, rocky lunar surface and pale planet; orientations vary.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T16 flux2-klein-4b](flux2-klein-4b/outputs/T16.png) | ![T16 flux2-klein-9b](flux2-klein-9b/outputs/T16.png) | ![T16 dreamlite-mobile](dreamlite-mobile/outputs/T16.png) | ![T16 dreamlite-base](dreamlite-base/outputs/T16.png) | ![T16 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T16.png) |
| 25.779 s · [record](flux2-klein-4b/results/T16.json) | 21.443 s · [record](flux2-klein-9b/results/T16.json) | 13.228 s · [record](dreamlite-mobile/results/T16.json) | 71.458 s · [record](dreamlite-base/results/T16.json) | 27.051 s · [record](pruna-dwd-klein-4b-comfy/results/T16.json) |

### T17

**Exact prompt:** A white porcelain teapot and two cups on a blue linen cloth

**Preference:** FLUX2 9B — Two plain porcelain cups and teapot on blue linen; DWD also meets count, but one cup behind other.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T17 flux2-klein-4b](flux2-klein-4b/outputs/T17.png) | ![T17 flux2-klein-9b](flux2-klein-9b/outputs/T17.png) | ![T17 dreamlite-mobile](dreamlite-mobile/outputs/T17.png) | ![T17 dreamlite-base](dreamlite-base/outputs/T17.png) | ![T17 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T17.png) |
| 25.979 s · [record](flux2-klein-4b/results/T17.json) | 21.417 s · [record](flux2-klein-9b/results/T17.json) | 13.348 s · [record](dreamlite-mobile/results/T17.json) | 71.159 s · [record](dreamlite-base/results/T17.json) | 27.065 s · [record](pruna-dwd-klein-4b-comfy/results/T17.json) |

### T18

**Exact prompt:** A watercolor painting of a rainy old city alley with umbrellas

**Preference:** Tie — All approximate watercolor, rain, alley and umbrellas; DWD has convincing pavement reflections.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T18 flux2-klein-4b](flux2-klein-4b/outputs/T18.png) | ![T18 flux2-klein-9b](flux2-klein-9b/outputs/T18.png) | ![T18 dreamlite-mobile](dreamlite-mobile/outputs/T18.png) | ![T18 dreamlite-base](dreamlite-base/outputs/T18.png) | ![T18 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T18.png) |
| 25.774 s · [record](flux2-klein-4b/results/T18.json) | 21.496 s · [record](flux2-klein-9b/results/T18.json) | 13.264 s · [record](dreamlite-mobile/results/T18.json) | 71.155 s · [record](dreamlite-base/results/T18.json) | 27.050 s · [record](pruna-dwd-klein-4b-comfy/results/T18.json) |

### T19

**Exact prompt:** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"

**Preference:** FLUX2 9B — Both exact requested lines, no stray text; DWD has extra 'O D U Y' band despite correct title/subtitle.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T19 flux2-klein-4b](flux2-klein-4b/outputs/T19.png) | ![T19 flux2-klein-9b](flux2-klein-9b/outputs/T19.png) | ![T19 dreamlite-mobile](dreamlite-mobile/outputs/T19.png) | ![T19 dreamlite-base](dreamlite-base/outputs/T19.png) | ![T19 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T19.png) |
| 25.669 s · [record](flux2-klein-4b/results/T19.json) | 21.417 s · [record](flux2-klein-9b/results/T19.json) | 13.314 s · [record](dreamlite-mobile/results/T19.json) | 71.506 s · [record](dreamlite-base/results/T19.json) | 27.060 s · [record](pruna-dwd-klein-4b-comfy/results/T19.json) |

### T20

**Exact prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges

**Preference:** Tie — Both FLUX and DWD show a busy market with distinct fruits; DreamLite also depicts fruit stands.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T20 flux2-klein-4b](flux2-klein-4b/outputs/T20.png) | ![T20 flux2-klein-9b](flux2-klein-9b/outputs/T20.png) | ![T20 dreamlite-mobile](dreamlite-mobile/outputs/T20.png) | ![T20 dreamlite-base](dreamlite-base/outputs/T20.png) | ![T20 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T20.png) |
| 25.850 s · [record](flux2-klein-4b/results/T20.json) | 21.482 s · [record](flux2-klein-9b/results/T20.json) | 13.228 s · [record](dreamlite-mobile/results/T20.json) | 71.140 s · [record](dreamlite-base/results/T20.json) | 27.056 s · [record](pruna-dwd-klein-4b-comfy/results/T20.json) |

### T21

**Exact prompt:** A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage

**Preference:** Tie — All show blue/orange kingfishers over water with mossy branches; DWD feather detail credible.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T21 flux2-klein-4b](flux2-klein-4b/outputs/T21.png) | ![T21 flux2-klein-9b](flux2-klein-9b/outputs/T21.png) | ![T21 dreamlite-mobile](dreamlite-mobile/outputs/T21.png) | ![T21 dreamlite-base](dreamlite-base/outputs/T21.png) | ![T21 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T21.png) |
| 25.585 s · [record](flux2-klein-4b/results/T21.json) | 21.483 s · [record](flux2-klein-9b/results/T21.json) | 13.215 s · [record](dreamlite-mobile/results/T21.json) | 71.563 s · [record](dreamlite-base/results/T21.json) | 27.050 s · [record](pruna-dwd-klein-4b-comfy/results/T21.json) |

### T22

**Exact prompt:** A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light

**Preference:** DWD — Strong dewdrop-highlighted web centered between lavender with dawn backlighting.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T22 flux2-klein-4b](flux2-klein-4b/outputs/T22.png) | ![T22 flux2-klein-9b](flux2-klein-9b/outputs/T22.png) | ![T22 dreamlite-mobile](dreamlite-mobile/outputs/T22.png) | ![T22 dreamlite-base](dreamlite-base/outputs/T22.png) | ![T22 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T22.png) |
| 25.777 s · [record](flux2-klein-4b/results/T22.json) | 21.425 s · [record](flux2-klein-9b/results/T22.json) | 13.222 s · [record](dreamlite-mobile/results/T22.json) | 71.320 s · [record](dreamlite-base/results/T22.json) | 27.054 s · [record](pruna-dwd-klein-4b-comfy/results/T22.json) |

### T23

**Exact prompt:** A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible

**Preference:** FLUX2 9B — Full body and long ringed tail visible; DWD animal tail and rear detail less clear, DreamLite more like common leopard.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T23 flux2-klein-4b](flux2-klein-4b/outputs/T23.png) | ![T23 flux2-klein-9b](flux2-klein-9b/outputs/T23.png) | ![T23 dreamlite-mobile](dreamlite-mobile/outputs/T23.png) | ![T23 dreamlite-base](dreamlite-base/outputs/T23.png) | ![T23 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T23.png) |
| 25.742 s · [record](flux2-klein-4b/results/T23.json) | 21.421 s · [record](flux2-klein-9b/results/T23.json) | 13.247 s · [record](dreamlite-mobile/results/T23.json) | 70.871 s · [record](dreamlite-base/results/T23.json) | 27.056 s · [record](pruna-dwd-klein-4b-comfy/results/T23.json) |

### T24

**Exact prompt:** Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks

**Preference:** Tie — All exactly three yellow ducks on a clear pond; DWD clear reflections.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T24 flux2-klein-4b](flux2-klein-4b/outputs/T24.png) | ![T24 flux2-klein-9b](flux2-klein-9b/outputs/T24.png) | ![T24 dreamlite-mobile](dreamlite-mobile/outputs/T24.png) | ![T24 dreamlite-base](dreamlite-base/outputs/T24.png) | ![T24 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T24.png) |
| 25.827 s · [record](flux2-klein-4b/results/T24.json) | 21.454 s · [record](flux2-klein-9b/results/T24.json) | 13.303 s · [record](dreamlite-mobile/results/T24.json) | 71.123 s · [record](dreamlite-base/results/T24.json) | 27.050 s · [record](pruna-dwd-klein-4b-comfy/results/T24.json) |

### T25

**Exact prompt:** A red apple on the left of a green pear, both on a plain white table against a blue wall

**Preference:** Tie — All satisfy red apple left, green pear right, white table, blue wall.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T25 flux2-klein-4b](flux2-klein-4b/outputs/T25.png) | ![T25 flux2-klein-9b](flux2-klein-9b/outputs/T25.png) | ![T25 dreamlite-mobile](dreamlite-mobile/outputs/T25.png) | ![T25 dreamlite-base](dreamlite-base/outputs/T25.png) | ![T25 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T25.png) |
| 25.896 s · [record](flux2-klein-4b/results/T25.json) | 21.459 s · [record](flux2-klein-9b/results/T25.json) | 13.211 s · [record](dreamlite-mobile/results/T25.json) | 71.381 s · [record](dreamlite-base/results/T25.json) | 27.058 s · [record](pruna-dwd-klein-4b-comfy/results/T25.json) |

### T26

**Exact prompt:** Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange

**Preference:** No exact winner — None stacks five blocks in requested bottom-to-top red, blue, yellow, green, orange order; DWD is reversed/mixed.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T26 flux2-klein-4b](flux2-klein-4b/outputs/T26.png) | ![T26 flux2-klein-9b](flux2-klein-9b/outputs/T26.png) | ![T26 dreamlite-mobile](dreamlite-mobile/outputs/T26.png) | ![T26 dreamlite-base](dreamlite-base/outputs/T26.png) | ![T26 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T26.png) |
| 25.820 s · [record](flux2-klein-4b/results/T26.json) | 21.485 s · [record](flux2-klein-9b/results/T26.json) | 13.382 s · [record](dreamlite-mobile/results/T26.json) | 71.472 s · [record](dreamlite-base/results/T26.json) | 27.061 s · [record](pruna-dwd-klein-4b-comfy/results/T26.json) |

### T27

**Exact prompt:** A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars

**Preference:** DreamLite Base — Single yellow handlebar basket, child-sized blue bicycle and brick wall; DWD also correct but larger bicycle.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T27 flux2-klein-4b](flux2-klein-4b/outputs/T27.png) | ![T27 flux2-klein-9b](flux2-klein-9b/outputs/T27.png) | ![T27 dreamlite-mobile](dreamlite-mobile/outputs/T27.png) | ![T27 dreamlite-base](dreamlite-base/outputs/T27.png) | ![T27 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T27.png) |
| 25.835 s · [record](flux2-klein-4b/results/T27.json) | 21.461 s · [record](flux2-klein-9b/results/T27.json) | 13.295 s · [record](dreamlite-mobile/results/T27.json) | 71.268 s · [record](dreamlite-base/results/T27.json) | 27.049 s · [record](pruna-dwd-klein-4b-comfy/results/T27.json) |

### T28

**Exact prompt:** A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface

**Preference:** FLUX2 9B — Clean clear half-filled glass beside a single orange cross-section on slate; DWD comparable but water level higher.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T28 flux2-klein-4b](flux2-klein-4b/outputs/T28.png) | ![T28 flux2-klein-9b](flux2-klein-9b/outputs/T28.png) | ![T28 dreamlite-mobile](dreamlite-mobile/outputs/T28.png) | ![T28 dreamlite-base](dreamlite-base/outputs/T28.png) | ![T28 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T28.png) |
| 25.833 s · [record](flux2-klein-4b/results/T28.json) | 21.429 s · [record](flux2-klein-9b/results/T28.json) | 13.310 s · [record](dreamlite-mobile/results/T28.json) | 71.220 s · [record](dreamlite-base/results/T28.json) | 27.060 s · [record](pruna-dwd-klein-4b-comfy/results/T28.json) |

### T29

**Exact prompt:** A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin

**Preference:** Tie — DWD, 9B and Base have single loaf/bowl/napkin; 4B has a duplicate bowl and Mobile extra bread.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T29 flux2-klein-4b](flux2-klein-4b/outputs/T29.png) | ![T29 flux2-klein-9b](flux2-klein-9b/outputs/T29.png) | ![T29 dreamlite-mobile](dreamlite-mobile/outputs/T29.png) | ![T29 dreamlite-base](dreamlite-base/outputs/T29.png) | ![T29 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T29.png) |
| 25.773 s · [record](flux2-klein-4b/results/T29.json) | 21.399 s · [record](flux2-klein-9b/results/T29.json) | 13.297 s · [record](dreamlite-mobile/results/T29.json) | 71.290 s · [record](dreamlite-base/results/T29.json) | 27.053 s · [record](pruna-dwd-klein-4b-comfy/results/T29.json) |

### T30

**Exact prompt:** A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms

**Preference:** Tie — All red bridge and cherry blossoms in watercolor; koi clearest in 4B/9B/DWD.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T30 flux2-klein-4b](flux2-klein-4b/outputs/T30.png) | ![T30 flux2-klein-9b](flux2-klein-9b/outputs/T30.png) | ![T30 dreamlite-mobile](dreamlite-mobile/outputs/T30.png) | ![T30 dreamlite-base](dreamlite-base/outputs/T30.png) | ![T30 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T30.png) |
| 25.994 s · [record](flux2-klein-4b/results/T30.json) | 21.425 s · [record](flux2-klein-9b/results/T30.json) | 13.260 s · [record](dreamlite-mobile/results/T30.json) | 71.326 s · [record](dreamlite-base/results/T30.json) | 27.062 s · [record](pruna-dwd-klein-4b-comfy/results/T30.json) |

### T31

**Exact prompt:** A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes

**Preference:** DreamLite Base — Detailed glass greenhouse visibly filled with plants with sweeping desert dunes.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T31 flux2-klein-4b](flux2-klein-4b/outputs/T31.png) | ![T31 flux2-klein-9b](flux2-klein-9b/outputs/T31.png) | ![T31 dreamlite-mobile](dreamlite-mobile/outputs/T31.png) | ![T31 dreamlite-base](dreamlite-base/outputs/T31.png) | ![T31 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T31.png) |
| 25.837 s · [record](flux2-klein-4b/results/T31.json) | 21.444 s · [record](flux2-klein-9b/results/T31.json) | 13.266 s · [record](dreamlite-mobile/results/T31.json) | 71.346 s · [record](dreamlite-base/results/T31.json) | 27.055 s · [record](pruna-dwd-klein-4b-comfy/results/T31.json) |

### T32

**Exact prompt:** An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower

**Preference:** FLUX2 9B — Distinct isometric pixel-art station, locomotive, benches and clock tower; DWD more 3D rendered and train is passenger car.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T32 flux2-klein-4b](flux2-klein-4b/outputs/T32.png) | ![T32 flux2-klein-9b](flux2-klein-9b/outputs/T32.png) | ![T32 dreamlite-mobile](dreamlite-mobile/outputs/T32.png) | ![T32 dreamlite-base](dreamlite-base/outputs/T32.png) | ![T32 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T32.png) |
| 25.816 s · [record](flux2-klein-4b/results/T32.json) | 21.473 s · [record](flux2-klein-9b/results/T32.json) | 13.311 s · [record](dreamlite-mobile/results/T32.json) | 71.395 s · [record](dreamlite-base/results/T32.json) | 27.065 s · [record](pruna-dwd-klein-4b-comfy/results/T32.json) |

### T33

**Exact prompt:** A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves

**Preference:** Tie — 4B/9B/DWD show convincing clay miniature kitchen, shelves, steam; Mobile/Base also miniature.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T33 flux2-klein-4b](flux2-klein-4b/outputs/T33.png) | ![T33 flux2-klein-9b](flux2-klein-9b/outputs/T33.png) | ![T33 dreamlite-mobile](dreamlite-mobile/outputs/T33.png) | ![T33 dreamlite-base](dreamlite-base/outputs/T33.png) | ![T33 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T33.png) |
| 25.842 s · [record](flux2-klein-4b/results/T33.json) | 21.550 s · [record](flux2-klein-9b/results/T33.json) | 13.222 s · [record](dreamlite-mobile/results/T33.json) | 71.423 s · [record](dreamlite-base/results/T33.json) | 27.051 s · [record](pruna-dwd-klein-4b-comfy/results/T33.json) |

### T34

**Exact prompt:** A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench

**Preference:** Tie — All feature monochrome pencil-like lamp and bench; DWD close to hand-drawn graphite.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T34 flux2-klein-4b](flux2-klein-4b/outputs/T34.png) | ![T34 flux2-klein-9b](flux2-klein-9b/outputs/T34.png) | ![T34 dreamlite-mobile](dreamlite-mobile/outputs/T34.png) | ![T34 dreamlite-base](dreamlite-base/outputs/T34.png) | ![T34 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T34.png) |
| 25.955 s · [record](flux2-klein-4b/results/T34.json) | 21.426 s · [record](flux2-klein-9b/results/T34.json) | 13.196 s · [record](dreamlite-mobile/results/T34.json) | 71.261 s · [record](dreamlite-base/results/T34.json) | 27.051 s · [record](pruna-dwd-klein-4b-comfy/results/T34.json) |

### T35

**Exact prompt:** An oil painting of a lighthouse during a turbulent ocean storm, waves breaking against rocks

**Preference:** DreamLite Base — Most dramatic crashing waves, storm atmosphere and brush-like visual texture.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T35 flux2-klein-4b](flux2-klein-4b/outputs/T35.png) | ![T35 flux2-klein-9b](flux2-klein-9b/outputs/T35.png) | ![T35 dreamlite-mobile](dreamlite-mobile/outputs/T35.png) | ![T35 dreamlite-base](dreamlite-base/outputs/T35.png) | ![T35 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T35.png) |
| 25.818 s · [record](flux2-klein-4b/results/T35.json) | 21.436 s · [record](flux2-klein-9b/results/T35.json) | 13.237 s · [record](dreamlite-mobile/results/T35.json) | 71.239 s · [record](dreamlite-base/results/T35.json) | 27.062 s · [record](pruna-dwd-klein-4b-comfy/results/T35.json) |

### T36

**Exact prompt:** A flat vector illustration of a friendly green robot holding a red balloon, plain cream background

**Preference:** DWD — Simple friendly green robot visibly grips red balloon string; flat cream background and uncluttered silhouette.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T36 flux2-klein-4b](flux2-klein-4b/outputs/T36.png) | ![T36 flux2-klein-9b](flux2-klein-9b/outputs/T36.png) | ![T36 dreamlite-mobile](dreamlite-mobile/outputs/T36.png) | ![T36 dreamlite-base](dreamlite-base/outputs/T36.png) | ![T36 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T36.png) |
| 25.796 s · [record](flux2-klein-4b/results/T36.json) | 21.526 s · [record](flux2-klein-9b/results/T36.json) | 13.266 s · [record](dreamlite-mobile/results/T36.json) | 71.447 s · [record](dreamlite-base/results/T36.json) | 27.051 s · [record](pruna-dwd-klein-4b-comfy/results/T36.json) |

### T37

**Exact prompt:** A close-up product photograph of a mechanical wristwatch on dark leather, readable simple clock face

**Preference:** FLUX2 9B — Centered unobstructed readable watch face, dark leather and strong product framing; DWD softer contrast.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T37 flux2-klein-4b](flux2-klein-4b/outputs/T37.png) | ![T37 flux2-klein-9b](flux2-klein-9b/outputs/T37.png) | ![T37 dreamlite-mobile](dreamlite-mobile/outputs/T37.png) | ![T37 dreamlite-base](dreamlite-base/outputs/T37.png) | ![T37 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T37.png) |
| 25.785 s · [record](flux2-klein-4b/results/T37.json) | 21.491 s · [record](flux2-klein-9b/results/T37.json) | 13.211 s · [record](dreamlite-mobile/results/T37.json) | 71.603 s · [record](dreamlite-base/results/T37.json) | 27.052 s · [record](pruna-dwd-klein-4b-comfy/results/T37.json) |

### T38

**Exact prompt:** A stylish sneaker in navy blue and white on a neutral gray studio backdrop

**Preference:** Tie — All meet navy-and-white sneaker on gray background, DWD plausible product photo.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T38 flux2-klein-4b](flux2-klein-4b/outputs/T38.png) | ![T38 flux2-klein-9b](flux2-klein-9b/outputs/T38.png) | ![T38 dreamlite-mobile](dreamlite-mobile/outputs/T38.png) | ![T38 dreamlite-base](dreamlite-base/outputs/T38.png) | ![T38 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T38.png) |
| 25.725 s · [record](flux2-klein-4b/results/T38.json) | 21.423 s · [record](flux2-klein-9b/results/T38.json) | 13.189 s · [record](dreamlite-mobile/results/T38.json) | 71.272 s · [record](dreamlite-base/results/T38.json) | 27.061 s · [record](pruna-dwd-klein-4b-comfy/results/T38.json) |

### T39

**Exact prompt:** A professional food photograph of a steaming bowl of vegetable ramen with chopsticks and an egg

**Preference:** Tie — DWD and both FLUX images show steam, noodles, vegetables, chopsticks and egg; DreamLite less visible steam.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T39 flux2-klein-4b](flux2-klein-4b/outputs/T39.png) | ![T39 flux2-klein-9b](flux2-klein-9b/outputs/T39.png) | ![T39 dreamlite-mobile](dreamlite-mobile/outputs/T39.png) | ![T39 dreamlite-base](dreamlite-base/outputs/T39.png) | ![T39 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T39.png) |
| 25.765 s · [record](flux2-klein-4b/results/T39.json) | 21.505 s · [record](flux2-klein-9b/results/T39.json) | 13.192 s · [record](dreamlite-mobile/results/T39.json) | 71.280 s · [record](dreamlite-base/results/T39.json) | 27.057 s · [record](pruna-dwd-klein-4b-comfy/results/T39.json) |

### T40

**Exact prompt:** A cozy reading nook with a red armchair, a floor lamp and three stacked books under rainy window light

**Preference:** Tie — 4B/9B/DWD show a cozy red armchair, lamp, rainy window and approximately three-book stack; count uncertain at reduced review scale.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T40 flux2-klein-4b](flux2-klein-4b/outputs/T40.png) | ![T40 flux2-klein-9b](flux2-klein-9b/outputs/T40.png) | ![T40 dreamlite-mobile](dreamlite-mobile/outputs/T40.png) | ![T40 dreamlite-base](dreamlite-base/outputs/T40.png) | ![T40 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T40.png) |
| 25.735 s · [record](flux2-klein-4b/results/T40.json) | 21.423 s · [record](flux2-klein-9b/results/T40.json) | 13.342 s · [record](dreamlite-mobile/results/T40.json) | 71.391 s · [record](dreamlite-base/results/T40.json) | 27.052 s · [record](pruna-dwd-klein-4b-comfy/results/T40.json) |

### T41

**Exact prompt:** A cinematic desert scene of a camel caravan silhouetted under a sunset, distant dunes

**Preference:** Tie — All depict silhouetted caravans with dunes and sunset; DWD and 9B particularly strong shadows.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T41 flux2-klein-4b](flux2-klein-4b/outputs/T41.png) | ![T41 flux2-klein-9b](flux2-klein-9b/outputs/T41.png) | ![T41 dreamlite-mobile](dreamlite-mobile/outputs/T41.png) | ![T41 dreamlite-base](dreamlite-base/outputs/T41.png) | ![T41 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T41.png) |
| 25.890 s · [record](flux2-klein-4b/results/T41.json) | 21.407 s · [record](flux2-klein-9b/results/T41.json) | 13.182 s · [record](dreamlite-mobile/results/T41.json) | 71.292 s · [record](dreamlite-base/results/T41.json) | 27.053 s · [record](pruna-dwd-klein-4b-comfy/results/T41.json) |

### T42

**Exact prompt:** An underwater coral reef with a sea turtle, colorful fish and shafts of sunlight

**Preference:** Tie — All show turtle, coral, fish and sunlight; Mobile stronger colorful fish, DWD cinematic depth.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T42 flux2-klein-4b](flux2-klein-4b/outputs/T42.png) | ![T42 flux2-klein-9b](flux2-klein-9b/outputs/T42.png) | ![T42 dreamlite-mobile](dreamlite-mobile/outputs/T42.png) | ![T42 dreamlite-base](dreamlite-base/outputs/T42.png) | ![T42 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T42.png) |
| 25.777 s · [record](flux2-klein-4b/results/T42.json) | 21.501 s · [record](flux2-klein-9b/results/T42.json) | 13.236 s · [record](dreamlite-mobile/results/T42.json) | 71.540 s · [record](dreamlite-base/results/T42.json) | 27.102 s · [record](pruna-dwd-klein-4b-comfy/results/T42.json) |

### T43

**Exact prompt:** A night photograph of a busy city crossing with wet pavement and neon reflections

**Preference:** Tie — All wet neon city crossings plausible; 4B has pedestrians clearly, 9B/DWD more traffic.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T43 flux2-klein-4b](flux2-klein-4b/outputs/T43.png) | ![T43 flux2-klein-9b](flux2-klein-9b/outputs/T43.png) | ![T43 dreamlite-mobile](dreamlite-mobile/outputs/T43.png) | ![T43 dreamlite-base](dreamlite-base/outputs/T43.png) | ![T43 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T43.png) |
| 25.759 s · [record](flux2-klein-4b/results/T43.json) | 21.487 s · [record](flux2-klein-9b/results/T43.json) | 13.199 s · [record](dreamlite-mobile/results/T43.json) | 71.346 s · [record](dreamlite-base/results/T43.json) | 27.186 s · [record](pruna-dwd-klein-4b-comfy/results/T43.json) |

### T44

**Exact prompt:** A vibrant comic-book illustration of two friendly robots playing chess on a wooden table

**Preference:** DreamLite Base — Two robots at chessboard without distracting nonsense headline, vibrant comic-like style.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T44 flux2-klein-4b](flux2-klein-4b/outputs/T44.png) | ![T44 flux2-klein-9b](flux2-klein-9b/outputs/T44.png) | ![T44 dreamlite-mobile](dreamlite-mobile/outputs/T44.png) | ![T44 dreamlite-base](dreamlite-base/outputs/T44.png) | ![T44 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T44.png) |
| 25.744 s · [record](flux2-klein-4b/results/T44.json) | 21.439 s · [record](flux2-klein-9b/results/T44.json) | 13.214 s · [record](dreamlite-mobile/results/T44.json) | 71.325 s · [record](dreamlite-base/results/T44.json) | 27.053 s · [record](pruna-dwd-klein-4b-comfy/results/T44.json) |

### T45

**Exact prompt:** An editorial poster with the exact large title "SUMMER STUDIO" and smaller line "DRAW EVERY DAY"

**Preference:** FLUX2 9B — Exact requested headline and single subtitle, clean editorial hierarchy; DWD also correct but shadowed duplicated-looking strokes.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T45 flux2-klein-4b](flux2-klein-4b/outputs/T45.png) | ![T45 flux2-klein-9b](flux2-klein-9b/outputs/T45.png) | ![T45 dreamlite-mobile](dreamlite-mobile/outputs/T45.png) | ![T45 dreamlite-base](dreamlite-base/outputs/T45.png) | ![T45 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T45.png) |
| 25.844 s · [record](flux2-klein-4b/results/T45.json) | 21.549 s · [record](flux2-klein-9b/results/T45.json) | 13.253 s · [record](dreamlite-mobile/results/T45.json) | 71.310 s · [record](dreamlite-base/results/T45.json) | 27.053 s · [record](pruna-dwd-klein-4b-comfy/results/T45.json) |

### T46

**Exact prompt:** A simple coffee shop window sign reading exactly "OPEN TODAY", black letters on a white sign

**Preference:** Tie — Both FLUX versions and DWD exactly OPEN TODAY; DreamLite misspells or repeats.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T46 flux2-klein-4b](flux2-klein-4b/outputs/T46.png) | ![T46 flux2-klein-9b](flux2-klein-9b/outputs/T46.png) | ![T46 dreamlite-mobile](dreamlite-mobile/outputs/T46.png) | ![T46 dreamlite-base](dreamlite-base/outputs/T46.png) | ![T46 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T46.png) |
| 25.590 s · [record](flux2-klein-4b/results/T46.json) | 21.516 s · [record](flux2-klein-9b/results/T46.json) | 13.227 s · [record](dreamlite-mobile/results/T46.json) | 71.397 s · [record](dreamlite-base/results/T46.json) | 27.129 s · [record](pruna-dwd-klein-4b-comfy/results/T46.json) |

### T47

**Exact prompt:** A chalkboard menu with the exact three words "TEA", "COFFEE", and "JUICE", neatly arranged in one column

**Preference:** Tie — Both FLUX versions and DWD have exactly TEA, COFFEE, JUICE in one column; DreamLite extra/malformed words.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T47 flux2-klein-4b](flux2-klein-4b/outputs/T47.png) | ![T47 flux2-klein-9b](flux2-klein-9b/outputs/T47.png) | ![T47 dreamlite-mobile](dreamlite-mobile/outputs/T47.png) | ![T47 dreamlite-base](dreamlite-base/outputs/T47.png) | ![T47 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T47.png) |
| 25.838 s · [record](flux2-klein-4b/results/T47.json) | 21.414 s · [record](flux2-klein-9b/results/T47.json) | 13.301 s · [record](dreamlite-mobile/results/T47.json) | 71.447 s · [record](dreamlite-base/results/T47.json) | 27.133 s · [record](pruna-dwd-klein-4b-comfy/results/T47.json) |

### T48

**Exact prompt:** A minimal botanical poster with the exact title "GREEN HOUSE" above a single illustrated fern

**Preference:** Tie — Both FLUX versions and DWD have exact GREEN HOUSE and one fern; DreamLite misspells.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T48 flux2-klein-4b](flux2-klein-4b/outputs/T48.png) | ![T48 flux2-klein-9b](flux2-klein-9b/outputs/T48.png) | ![T48 dreamlite-mobile](dreamlite-mobile/outputs/T48.png) | ![T48 dreamlite-base](dreamlite-base/outputs/T48.png) | ![T48 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T48.png) |
| 25.665 s · [record](flux2-klein-4b/results/T48.json) | 21.481 s · [record](flux2-klein-9b/results/T48.json) | 13.333 s · [record](dreamlite-mobile/results/T48.json) | 71.419 s · [record](dreamlite-base/results/T48.json) | 27.053 s · [record](pruna-dwd-klein-4b-comfy/results/T48.json) |

### T49

**Exact prompt:** A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE"

**Preference:** FLUX2 9B — Exactly ONE, TWO, THREE; 4B and DWD both end 'THRE', DreamLite incorrect labels/count.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T49 flux2-klein-4b](flux2-klein-4b/outputs/T49.png) | ![T49 flux2-klein-9b](flux2-klein-9b/outputs/T49.png) | ![T49 dreamlite-mobile](dreamlite-mobile/outputs/T49.png) | ![T49 dreamlite-base](dreamlite-base/outputs/T49.png) | ![T49 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T49.png) |
| 25.726 s · [record](flux2-klein-4b/results/T49.json) | 21.433 s · [record](flux2-klein-9b/results/T49.json) | 13.527 s · [record](dreamlite-mobile/results/T49.json) | 71.367 s · [record](dreamlite-base/results/T49.json) | 27.071 s · [record](pruna-dwd-klein-4b-comfy/results/T49.json) |

### T50

**Exact prompt:** A photorealistic pair of hands arranging colorful origami paper cranes on a wooden craft table

**Preference:** Tie — 4B, 9B, DWD and Base show two plausible hands placing cranes; Mobile composition includes additional hands.

| FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
| :---: | :---: | :---: | :---: | :---: |
| ![T50 flux2-klein-4b](flux2-klein-4b/outputs/T50.png) | ![T50 flux2-klein-9b](flux2-klein-9b/outputs/T50.png) | ![T50 dreamlite-mobile](dreamlite-mobile/outputs/T50.png) | ![T50 dreamlite-base](dreamlite-base/outputs/T50.png) | ![T50 pruna-dwd-klein-4b-comfy](pruna-dwd-klein-4b-comfy/outputs/T50.png) |
| 25.805 s · [record](flux2-klein-4b/results/T50.json) | 21.496 s · [record](flux2-klein-9b/results/T50.json) | 13.269 s · [record](dreamlite-mobile/results/T50.json) | 71.246 s · [record](dreamlite-base/results/T50.json) | 27.321 s · [record](pruna-dwd-klein-4b-comfy/results/T50.json) |
