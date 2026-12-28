# FLUX.3 Image Klein vs MOSS Image — exact matched 50-case benchmark comparison

[FLUX.3 original report and evidence](flux3-image-klein/README.md) · [MOSS original report and evidence](moss-image/MOSS_BENCHMARK_REPORT.md) · [Corrected matched evidence (38)](flux3-moss-strict-38/README.md) · [Matched tiny-text editing benchmark (20)](synthetic-card-tiny-text/README.md)

## Scope

This supersedes the earlier unpaired 38-case section: **50 matched MOSS SFT vs FLUX comparisons — 20 text-to-image, 15 image-to-image and 15 text edits.** The original first 12 matched prompt-only sections are reproduced verbatim below; MOSS Base is displayed there for context. The remaining 38 FLUX outputs are from the corrected rerun, matching each original MOSS prompt and, for the 30 reference-conditioned cases, the exact original PNG bytes. Original unmatched FLUX outputs remain separately available in the original FLUX report; they are not counted in this head-to-head comparison. The separately published tiny-text benchmark does not overlap these 50 cases.

| Setting | FLUX.3 | MOSS SFT |
|---|---|---|
| Hardware | Colab T4 cases 01–03; Kaggle T4 default GPU for 04–50; dual T4 configured | Kaggle T4×2 configured, CLI one GPU |
| Generation | 16 Euler, CFG 1, seed 42, INT8 DiT/encoder, W4A8 required PUP | 50 requested Euler, CFG 3, seed 42, UD-Q4_K_XL |
| Resolution | 512×512 all 50 cases | 512×512 all 50 cases |
| Timing | Original 12 report graph sums retained; corrected 38 also log full case wall time | CLI subprocess wall time incl load and output write; excludes setup/download |
| Editing | Native reference-conditioned instructions, no hard masks | img2img strength .55; HQ community LoRA 1.0 for text edits |

### Overall subjective visual preferences (50 matched pairs)

| FLUX | MOSS SFT | Tie | No exact winner | Total |
|---:|---:|---:|---:|---:|
| 36 | 3 | 9 | 2 | 50 |

The counts are visual preferences on this specific benchmark; they are not exact-task pass rates.

## Matched cases: visual judgments

The literal same user prompt (no reference image) was submitted to each system. FLUX uses its required learned prompt upsampler, so model-internal conditioning is different. I inspected the actual originals in three contact sheets and opened close cases at 512×512. The winner compares FLUX versus MOSS **SFT**; Base is shown for context only. Judgments prioritize explicit subject/count/location/action, then coherent composition and visible artifacts. For underspecified requests, style differences alone are generally ties. This is one subjective visual review, not a blinded multi-rater score, not a production accuracy estimate.

| Result | Count |
|---|---:|
| FLUX preference | 7 |
| MOSS SFT preference | 2 |
| Tie | 3 |

### All 12 matched results

#### 01 — lion
**Input prompt (exact):** lion  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/01/output.png" width="250" alt="flux3-image-klein/01/output.png"> | <img src="moss-image/outputs/sft_T01.png" width="250" alt="moss-image/outputs/sft_T01.png"> | <img src="moss-image/outputs/base_T01.png" width="250" alt="moss-image/outputs/base_T01.png"> |
| PUP 70.53s + generation 51.59s = 122.12s (Colab) | CLI wall 129.58s (Kaggle) | CLI wall 131.27s (Kaggle) |

**Winner: Tie.** FLUX shows a full-body standing lion in savanna; MOSS SFT is an intimate sleeping lion close-up, with credible fur and whiskers. Both depict a lion; framing and pose were not specified.

#### 02 — tiger
**Input prompt (exact):** tiger  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/02/output.png" width="250" alt="flux3-image-klein/02/output.png"> | <img src="moss-image/outputs/sft_T02.png" width="250" alt="moss-image/outputs/sft_T02.png"> | <img src="moss-image/outputs/base_T02.png" width="250" alt="moss-image/outputs/base_T02.png"> |
| PUP 63.76s + generation 49.26s = 113.02s (Colab) | CLI wall 130.92s (Kaggle) | CLI wall 129.68s (Kaggle) |

**Winner: Tie.** FLUX renders a full-body tiger in a forest; MOSS SFT gives a centered, sharp-eyed face portrait with strong whisker and stripe detail. Neither approach is required by the prompt.

#### 03 — lion and tiger
**Input prompt (exact):** lion and tiger  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/03/output.png" width="250" alt="flux3-image-klein/03/output.png"> | <img src="moss-image/outputs/sft_T03.png" width="250" alt="moss-image/outputs/sft_T03.png"> | <img src="moss-image/outputs/base_T03.png" width="250" alt="moss-image/outputs/base_T03.png"> |
| PUP 64.75s + generation 49.25s = 114.00s (Colab) | CLI wall 131.10s (Kaggle) | CLI wall 129.88s (Kaggle) |

**Winner: FLUX.** Both species are unmistakable and independently readable, standing together with mostly visible bodies. MOSS SFT has both too, but its close crop and open-mouthed lion obscure part of the animals; FLUX is the clearer two-subject composition.

#### 04 — lion fighting tiger
**Input prompt (exact):** lion fighting tiger  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/04/output.png" width="250" alt="flux3-image-klein/04/output.png"> | <img src="moss-image/outputs/sft_T04.png" width="250" alt="moss-image/outputs/sft_T04.png"> | <img src="moss-image/outputs/base_T04.png" width="250" alt="moss-image/outputs/base_T04.png"> |
| PUP 47.40s + generation 40.39s = 87.78s (Kaggle) | CLI wall 130.84s (Kaggle) | CLI wall 131.16s (Kaggle) |

**Winner: FLUX.** Both animals visibly grapple with active forelegs and kicked-up dust. MOSS SFT shows a close confrontation, but the lion tongue/mouth area looks exaggerated and much of the tiger is cropped. FLUX has a clearer physical struggle, though touching paws overlap awkwardly.

#### 05 — lion at train station
**Input prompt (exact):** lion at train station  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/05/output.png" width="250" alt="flux3-image-klein/05/output.png"> | <img src="moss-image/outputs/sft_T05.png" width="250" alt="moss-image/outputs/sft_T05.png"> | <img src="moss-image/outputs/base_T05.png" width="250" alt="moss-image/outputs/base_T05.png"> |
| PUP 52.48s + generation 29.25s = 81.73s (Kaggle) | CLI wall 131.33s (Kaggle) | CLI wall 131.32s (Kaggle) |

**Winner: FLUX.** Both place a lion beside a train. FLUX includes a readable CENTRAL STATION sign, platform, carriage, and commuters, making the unusual requested location especially explicit. MOSS SFT is a convincing alternative with a resting lion and passing train.

#### 06 — mountain
**Input prompt (exact):** mountain  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/06/output.png" width="250" alt="flux3-image-klein/06/output.png"> | <img src="moss-image/outputs/sft_T06.png" width="250" alt="moss-image/outputs/sft_T06.png"> | <img src="moss-image/outputs/base_T06.png" width="250" alt="moss-image/outputs/base_T06.png"> |
| PUP 38.80s + generation 21.31s = 60.11s (Kaggle) | CLI wall 129.08s (Kaggle) | CLI wall 130.39s (Kaggle) |

**Winner: FLUX (slight).** Both are faithful mountain scenes. FLUX has a sharply defined snowy peak and clear foreground/forest/valley layers; MOSS SFT presents softer, atmospheric distant slopes. Preference for FLUX is compositional clarity, not a missing subject in MOSS.

#### 07 — coffee shop
**Input prompt (exact):** coffee shop  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/07/output.png" width="250" alt="flux3-image-klein/07/output.png"> | <img src="moss-image/outputs/sft_T07.png" width="250" alt="moss-image/outputs/sft_T07.png"> | <img src="moss-image/outputs/base_T07.png" width="250" alt="moss-image/outputs/base_T07.png"> |
| PUP 56.50s + generation 20.08s = 76.58s (Kaggle) | CLI wall 130.29s (Kaggle) | CLI wall 131.20s (Kaggle) |

**Winner: FLUX.** FLUX depicts an actual café interior, counter, barista and patrons; MOSS SFT gives a coffee-cup promotional graphic and unnecessary distorted lettering. MOSS Base is a logo with misspelled text. FLUX best realizes the literal location.

#### 08 — city street
**Input prompt (exact):** city street  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/08/output.png" width="250" alt="flux3-image-klein/08/output.png"> | <img src="moss-image/outputs/sft_T08.png" width="250" alt="moss-image/outputs/sft_T08.png"> | <img src="moss-image/outputs/base_T08.png" width="250" alt="moss-image/outputs/base_T08.png"> |
| PUP 48.58s + generation 17.19s = 65.77s (Kaggle) | CLI wall 129.71s (Kaggle) | CLI wall 129.83s (Kaggle) |

**Winner: MOSS SFT (slight).** Both clearly depict city streets. MOSS SFT has a strong centered avenue, coherent vanishing point and evening lighting; FLUX has more foreground activity (cyclist and crossing) but a cluttered composition. Subjective preference for MOSS composition, not a semantic failure by FLUX.

#### 09 — robot
**Input prompt (exact):** robot  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/09/output.png" width="250" alt="flux3-image-klein/09/output.png"> | <img src="moss-image/outputs/sft_T09.png" width="250" alt="moss-image/outputs/sft_T09.png"> | <img src="moss-image/outputs/base_T09.png" width="250" alt="moss-image/outputs/base_T09.png"> |
| PUP 46.41s + generation 18.08s = 64.49s (Kaggle) | CLI wall 129.81s (Kaggle) | CLI wall 129.72s (Kaggle) |

**Winner: FLUX.** FLUX presents a detailed, coherent full-body humanoid robot in a workshop. MOSS SFT has a charming robot but includes large garbled, unsolicited text, while Base is a minimal drawing. FLUX avoids that distraction.

#### 10 — red sports car
**Input prompt (exact):** red sports car  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/10/output.png" width="250" alt="flux3-image-klein/10/output.png"> | <img src="moss-image/outputs/sft_T10.png" width="250" alt="moss-image/outputs/sft_T10.png"> | <img src="moss-image/outputs/base_T10.png" width="250" alt="moss-image/outputs/base_T10.png"> |
| PUP 39.72s + generation 17.08s = 56.79s (Kaggle) | CLI wall 129.76s (Kaggle) | CLI wall 130.58s (Kaggle) |

**Winner: Tie.** Both depict realistic red sports cars in motion. FLUX adds a race-track setting, detailed reflections and race number; MOSS SFT shows a coherent road-going sports car with attractive motion blur. Neither road/track nor car type was specified.

#### 11 — two elephants
**Input prompt (exact):** two elephants  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/11/output.png" width="250" alt="flux3-image-klein/11/output.png"> | <img src="moss-image/outputs/sft_T11.png" width="250" alt="moss-image/outputs/sft_T11.png"> | <img src="moss-image/outputs/base_T11.png" width="250" alt="moss-image/outputs/base_T11.png"> |
| PUP 37.17s + generation 16.27s = 53.44s (Kaggle) | CLI wall 131.25s (Kaggle) | CLI wall 131.28s (Kaggle) |

**Winner: FLUX.** FLUX unmistakably shows two elephants (adult and calf). MOSS SFT depicts one visible elephant and MOSS Base also one; the explicit count is a material prompt failure.

#### 12 — dragon
**Input prompt (exact):** dragon  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/12/output.png" width="250" alt="flux3-image-klein/12/output.png"> | <img src="moss-image/outputs/sft_T12.png" width="250" alt="moss-image/outputs/sft_T12.png"> | <img src="moss-image/outputs/base_T12.png" width="250" alt="moss-image/outputs/base_T12.png"> |
| PUP 46.66s + generation 17.08s = 63.74s (Kaggle) | CLI wall 131.41s (Kaggle) | CLI wall 130.25s (Kaggle) |

**Winner: MOSS SFT (slight).** Both are compelling dragons. MOSS SFT has a better isolated whole-body silhouette with broadly visible wings and a warm sky; FLUX has intricate scales, claws and glowing throat, but crops large parts of the wings. Subjective composition preference only.

## Interpretation

The clearest semantic differentiators are numerical counting (two elephants), actual scene versus promotional graphics (coffee shop), and the unsolicited text in the robot output. The full-bodied versus portrait cases are not grounds for a semantic winner. The timing columns are different measured scopes: FLUX graph sums include PUP/generation but not setup/download and MOSS CLI wall includes per-case model load and PNG write. Different quantization, sampling steps, and runtime sessions prohibit a controlled speed ranking.



## Remaining 38 comparisons — corrected exact matched inputs

The original MOSS SFT cases T13–T20, I01–I15 and E01–E15 were used as the ground truth for **benchmark inputs** (not for expected quality). FLUX was newly executed with the identical literal prompt, seed 42 and 512×512 output size. All 30 reference uses have identical input PNG bytes in the original MOSS archive, canonical fixture, and both FLUX original/model-input copies; no resizing or re-encoding. The first eight are prompt-only. No MOSS generated output was ever provided as FLUX input.

**Native pipelines differ:** FLUX uses required prompt upsampling, native reference conditioning, 16 Euler steps, CFG 1 (INT8 DiT/encoder; W4A8 upsampler). MOSS SFT requested 50 Euler steps, CFG 3, strength .55 for img2img, community Edit-HQ LoRA 1.0 for text edits; CLI loads per case. Both Kaggle sessions used one Tesla T4 with dual T4 configured. Times are different scopes and do not establish a controlled throughput ranking.

**Review rule:** Each visual verdict prioritizes the explicit transformation or prompt content, then composition, preservation of the common reference and visible artifacts. Strong/Partial/Failed are subjective visual adherence categories, not pass certification. Tie means both satisfy the specified content comparably. No exact winner means neither meets all important requirements; a closer result is named where justified. The reported RGB difference is the average absolute per-channel pixel change from the original source, not a proxy for prompt adherence (large change can be desirable when restyling). This is a finite fixture set, not a universal quality score.

| Category | Matched pairs | FLUX preference | MOSS SFT preference | Tie | No exact winner |
|---|---:|---:|---:|---:|---:|
| Text-to-image T13–T20 | 8 | 2 | 1 | 5 | 0 |
| Image-to-image I01–I15 | 15 | 13 | 0 | 0 | 2 |
| Text editing E01–E15 | 15 | 14 | 0 | 1 | 0 |
| Corrected set total | 38 | 29 | 1 | 6 | 2 |

### Text-edit diagnostic (15 large-text synthetic reference cards)

Whole-image OCR detected exact replacement targets in **11/15 FLUX and 9/15 MOSS** outputs. The visual review found the intended replacement visibly readable in 15/15 FLUX and 14/15 MOSS (MOSS E03 deletes the target), but full fidelity is stricter than just target legibility. Both systems alter some non-target pixels and MOSS damages several protected headings/typographic constraints; this is not a pixel-exact edit success rate. OCR missed visible punctuation/numeric or short targets even in source images (E04, E05, E12, E14), and misread the MOSS E02 code. Mean whole-image RGB MAE from the input for these 15 editing cases was 3.026 FLUX versus 8.071 MOSS (lower image change is desirable here but not proof of exact text). For actual OCR strings and metrics, see each case's matched result and original OCR metadata.

### Timing summary
| Task | Cases | FLUX PUP mean (s) | FLUX generation mean (s) | FLUX graph mean (s) | FLUX full case mean (s) | MOSS CLI mean (s) |
|---|---:|---:|---:|---:|---:|---:|
| Text-to-image | 8 | 45.426 | 25.248 | 70.674 | 74.721 | 131.101 |
| Image-to-image | 15 | 35.074 | 26.511 | 61.585 | 65.667 | 96.597 |
| Text editing | 15 | 30.732 | 26.197 | 56.928 | 61.021 | 306.164 |
| Total | 38 | 35.539 | 26.121 | 61.660 | 65.739 | 186.585 |

### 13 — T13 (text-to-image)
**Input prompt (exact, identical for both):** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light  
**Input image:** none (text-to-image).

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux3-moss-strict-38/cases/T13/flux.png" width="300" alt="T13 FLUX original"> | <img src="flux3-moss-strict-38/cases/T13/moss.png" width="300" alt="T13 MOSS original"> |
| PUP 35.17s + generation 45.16s = 80.34s; full case wall 84.38s | CLI wall 131.87s |
| **Strong** | **Strong** |

**Visual verdict: Tie.** Both are convincing portraits of a woman with curly hair in a green jacket in soft window light. The FLUX window and jacket are more visible; MOSS uses a closer, warmer portrait. No pose, ethnicity, or crop was required.
**Output PNG SHA-256:** FLUX `aae4eacb7d8da8673c931c1e086f4e3f3ec8983adbbdab57289a785c3242b0d4`; MOSS `a9eb3eec2df015238a6aef66468fd52951524792e62a173cfdc8c4e4abfad78f`.

### 14 — T14 (text-to-image)
**Input prompt (exact, identical for both):** A brass compass beside an antique map on a walnut desk  
**Input image:** none (text-to-image).

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux3-moss-strict-38/cases/T14/flux.png" width="300" alt="T14 FLUX original"> | <img src="flux3-moss-strict-38/cases/T14/moss.png" width="300" alt="T14 MOSS original"> |
| PUP 49.51s + generation 33.11s = 82.62s; full case wall 86.68s | CLI wall 130.65s |
| **Strong** | **Strong** |

**Visual verdict: MOSS SFT (slight).** Both render a brass compass and antique map on wood. MOSS clearly places the compass beside the map; FLUX shows an attractive open brass compass resting on the map, rather than beside it. The literal spatial placement favors MOSS slightly.
**Output PNG SHA-256:** FLUX `a6d190b60e440ce3dfe86261a14573ff54d1df35217f91193ef04a356cd391fa`; MOSS `0c0b1e192a3b8df281510b40a32681d735e3ad3787f17f4fda085fbaae640c5a`.

### 15 — T15 (text-to-image)
**Input prompt (exact, identical for both):** An empty modern library with sweeping wooden staircases and natural light  
**Input image:** none (text-to-image).

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux3-moss-strict-38/cases/T15/flux.png" width="300" alt="T15 FLUX original"> | <img src="flux3-moss-strict-38/cases/T15/moss.png" width="300" alt="T15 MOSS original"> |
| PUP 49.57s + generation 25.11s = 74.68s; full case wall 78.73s | CLI wall 130.68s |
| **Strong** | **Strong** |

**Visual verdict: Tie.** Both libraries are empty, modern and sunlit, with sweeping wooden stairs. FLUX emphasizes rows of shelves and a grand curved stair; MOSS emphasizes the spiral circulation and warm timber architecture. Both satisfy the request.
**Output PNG SHA-256:** FLUX `f1dcd6a2236016224d1a3d5557e15d781ca20302b76499cdea12bb252822a66d`; MOSS `85d7ffcae3e86827963b9ec8eaf3f80d9940319245b53465012518f8bfa7b68f`.

### 16 — T16 (text-to-image)
**Input prompt (exact, identical for both):** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet  
**Input image:** none (text-to-image).

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux3-moss-strict-38/cases/T16/flux.png" width="300" alt="T16 FLUX original"> | <img src="flux3-moss-strict-38/cases/T16/moss.png" width="300" alt="T16 MOSS original"> |
| PUP 49.65s + generation 22.08s = 71.73s; full case wall 75.78s | CLI wall 130.75s |
| **Strong** | **Strong** |

**Visual verdict: Tie.** Both show exactly two astronauts walking on a rocky lunar surface beneath pale celestial bodies. FLUX faces the astronauts toward us; MOSS shows them from behind. The direction of travel was not specified.
**Output PNG SHA-256:** FLUX `bd91df781617db4e64b638c9dedd3a62f9a9ccdc69fac96e5863fdb7e3a54fc5`; MOSS `ba49b163ce32a3583e6d6ca6138115545cea4e6f6eb4f69a78fa2816038eeaa0`.

### 17 — T17 (text-to-image)
**Input prompt (exact, identical for both):** A white porcelain teapot and two cups on a blue linen cloth  
**Input image:** none (text-to-image).

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux3-moss-strict-38/cases/T17/flux.png" width="300" alt="T17 FLUX original"> | <img src="flux3-moss-strict-38/cases/T17/moss.png" width="300" alt="T17 MOSS original"> |
| PUP 39.40s + generation 18.25s = 57.65s; full case wall 61.71s | CLI wall 131.37s |
| **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both show white porcelain teapots and two white cups on blue fabric. FLUX displays both cups entirely, coherent handles, and the requested still life more readably; MOSS partly clips the left cup at the image edge. Both satisfy the count.
**Output PNG SHA-256:** FLUX `684d9645bab6fdfbb566946b752d4aaa066fa9dbc2484dd80d977f12fd1dbd75`; MOSS `83151b39c6de4587bdec6e111e480cb3db1670e48570896a19609b8e5a54664d`.

### 18 — T18 (text-to-image)
**Input prompt (exact, identical for both):** A watercolor painting of a rainy old city alley with umbrellas  
**Input image:** none (text-to-image).

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux3-moss-strict-38/cases/T18/flux.png" width="300" alt="T18 FLUX original"> | <img src="flux3-moss-strict-38/cases/T18/moss.png" width="300" alt="T18 MOSS original"> |
| PUP 49.73s + generation 20.10s = 69.82s; full case wall 73.87s | CLI wall 130.71s |
| **Strong** | **Strong** |

**Visual verdict: Tie.** Both are watercolor-style rainy old alleys with people using umbrellas. FLUX uses tighter rendering, distinct umbrellas and cobblestone puddles; MOSS uses looser washes and atmospheric mist. Style within watercolor was unspecified.
**Output PNG SHA-256:** FLUX `c6f9c6d7fc5b83d60fcbd8bc367cba793783508afa448523c803a1270bbd872f`; MOSS `aebfd6e9df1a8646b685f3c76a6c2e9d2d293527f42792646b14b9545ed42816`.

### 19 — T19 (text-to-image)
**Input prompt (exact, identical for both):** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"  
**Input image:** none (text-to-image).

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux3-moss-strict-38/cases/T19/flux.png" width="300" alt="T19 FLUX original"> | <img src="flux3-moss-strict-38/cases/T19/moss.png" width="300" alt="T19 MOSS original"> |
| PUP 40.81s + generation 19.09s = 59.90s; full case wall 63.94s | CLI wall 131.73s |
| **Strong** | **Strong** |

**Visual verdict: Tie.** Both poster title and subtitle are spelled exactly NIGHT GARDEN and OPEN SATURDAY. FLUX adds a detailed illustrated nighttime flower garden; MOSS uses bold minimalist typography. Both communicate the literal requested words clearly.
**Output PNG SHA-256:** FLUX `9290937049fdedbe18bd4572a7a5bc87ad4fa373af377490996daebbd470b05d`; MOSS `ca1fa9c25ef59fea654fb6a670fef2507794f9b6c6c551f6500ec15ef5e164fd`.

### 20 — T20 (text-to-image)
**Input prompt (exact, identical for both):** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges  
**Input image:** none (text-to-image).

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| <img src="flux3-moss-strict-38/cases/T20/flux.png" width="300" alt="T20 FLUX original"> | <img src="flux3-moss-strict-38/cases/T20/moss.png" width="300" alt="T20 MOSS original"> |
| PUP 49.57s + generation 19.08s = 68.65s; full case wall 72.69s | CLI wall 131.05s |
| **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both include mangoes, pineapples and orange-filled baskets. FLUX also makes the tropical market unmistakable with stalls, striped canopies, palms and signs; MOSS is a close-up fruit display with background traders. FLUX conveys the full setting more clearly.
**Output PNG SHA-256:** FLUX `f325cfb19799817260953386de21a9395a45894815b23285c2bcec788d031bd8`; MOSS `ba15174105448913b788a231b556a90b5225a418be659e7ed264e5442ef44f1e`.

### 21 — I01 (image-to-image)
**Input prompt (exact, identical for both):** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I01/input.png" width="300" alt="I01 exact shared source"> | <img src="flux3-moss-strict-38/cases/I01/flux.png" width="300" alt="I01 FLUX original"> | <img src="flux3-moss-strict-38/cases/I01/moss.png" width="300" alt="I01 MOSS original"> |
| 512×512 | PUP 36.56s + generation 28.36s = 64.92s; full case wall 69.13s | CLI wall 95.42s |
| **Input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9` | **Strong** | **Failed** |

**Visual verdict: FLUX.** FLUX changes the red cup to blue, realistic reflective ceramic on wood, retaining the cup and plant positions. MOSS retains the red flat illustration with only small color/contrast changes. Source layout preservation alone does not satisfy the requested transformation.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 43.687; MOSS 14.262.
**Output PNG SHA-256:** FLUX `55b914585a03e4a2715553f688d104b7fc85e6f0f20151f4f9d809ea063032ec`; MOSS `b49036b463ff6339e0793a1488f533b352ea21948b1a9ef5089da9ad00809824`.

### 22 — I02 (image-to-image)
**Input prompt (exact, identical for both):** A red ceramic mug in a watercolor illustration, preserve the original composition  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I02/input.png" width="300" alt="I02 exact shared source"> | <img src="flux3-moss-strict-38/cases/I02/flux.png" width="300" alt="I02 FLUX original"> | <img src="flux3-moss-strict-38/cases/I02/moss.png" width="300" alt="I02 MOSS original"> |
| 512×512 | PUP 35.65s + generation 28.16s = 63.81s; full case wall 67.86s | CLI wall 96.31s |
| **Input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX produces actual watercolor pigment texture and paper grain while retaining the red cup, plant and table composition. MOSS retains the composition and red cup but remains a nearly flat vector-style illustration.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 18.493; MOSS 15.130.
**Output PNG SHA-256:** FLUX `9cba605b3a28be382f434d1356f6b566d8f953db8e9c414ccb9c45e46c5195a9`; MOSS `5a6cac7e88258e6c41d68c380b21ab8960a4d35de3c2a80ceda03d71fd3fd111`.

### 23 — I03 (image-to-image)
**Input prompt (exact, identical for both):** A matte white mug beside a small plant, bright morning window light  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I03/input.png" width="300" alt="I03 exact shared source"> | <img src="flux3-moss-strict-38/cases/I03/flux.png" width="300" alt="I03 FLUX original"> | <img src="flux3-moss-strict-38/cases/I03/moss.png" width="300" alt="I03 MOSS original"> |
| 512×512 | PUP 33.69s + generation 26.12s = 59.81s; full case wall 63.85s | CLI wall 95.82s |
| **Input SHA-256:** `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9` | **Strong** | **Failed** |

**Visual verdict: FLUX.** FLUX changes the mug to matte white, keeps the plant to the right and adds a visible diagonal sunbeam and shadow. MOSS leaves a muted red mug with no distinct morning window illumination.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 32.255; MOSS 17.258.
**Output PNG SHA-256:** FLUX `85dd848f22bfcf8baa76e6fec593d7ec6306d1df340276cadd4d72eebb2990ce`; MOSS `5cff13aa3dd8c161f8dc0a0bf72655bd80b8d36550e362cfc3a2e4ba69f7c0ca`.

### 24 — I04 (image-to-image)
**Input prompt (exact, identical for both):** A sleek bright yellow sports car on a grey road, preserve side profile and road layout  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I04/input.png" width="300" alt="I04 exact shared source"> | <img src="flux3-moss-strict-38/cases/I04/flux.png" width="300" alt="I04 FLUX original"> | <img src="flux3-moss-strict-38/cases/I04/moss.png" width="300" alt="I04 MOSS original"> |
| 512×512 | PUP 35.62s + generation 27.12s = 62.74s; full case wall 66.92s | CLI wall 96.01s |
| **Input SHA-256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad` | **Partial** | **Partial** |

**Visual verdict: No exact winner.** FLUX renders a sleek yellow sports car in side view on the grey road, but turns the car toward the left and changes its outline compared with the original right-facing profile. MOSS recolors the right-facing geometry yellow and preserves the road, but retains the very boxy flat original car. The requested shape transformation and preserve-profile constraint are not both clearly met.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 22.068; MOSS 26.925.
**Output PNG SHA-256:** FLUX `05a93e1849d75b91f6bf68bdad5f002c953fed2c82ca86675c0dcb72c9539c58`; MOSS `3697d2f3a71c10366c9749b942a6738ef10cfbc0db6f01e931374afc5489253b`.

### 25 — I05 (image-to-image)
**Input prompt (exact, identical for both):** A vintage dark green sports car on the same road, preserve composition  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I05/input.png" width="300" alt="I05 exact shared source"> | <img src="flux3-moss-strict-38/cases/I05/flux.png" width="300" alt="I05 FLUX original"> | <img src="flux3-moss-strict-38/cases/I05/moss.png" width="300" alt="I05 MOSS original"> |
| 512×512 | PUP 35.38s + generation 26.24s = 61.63s; full case wall 65.68s | CLI wall 96.89s |
| **Input SHA-256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad` | **Partial** | **Failed** |

**Visual verdict: FLUX (partial).** FLUX produces a dark-green vintage-style side-view coupe and preserves the road stripe and overall layout, but turns the car left and shifts its size. MOSS retains the red original car and thus misses the explicit green vintage change.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 21.184; MOSS 12.422.
**Output PNG SHA-256:** FLUX `58a7e68325a02b2c257f3480326c0aa2f72a5948a0b4ebb99650e214f13c100e`; MOSS `9330065bbd6674b28b72bfc5c57729fda167ec23c32941249296078d24af4014`.

### 26 — I06 (image-to-image)
**Input prompt (exact, identical for both):** A detailed pencil sketch of a red sports car on the same road  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I06/input.png" width="300" alt="I06 exact shared source"> | <img src="flux3-moss-strict-38/cases/I06/flux.png" width="300" alt="I06 FLUX original"> | <img src="flux3-moss-strict-38/cases/I06/moss.png" width="300" alt="I06 MOSS original"> |
| 512×512 | PUP 35.39s + generation 26.14s = 61.54s; full case wall 65.58s | CLI wall 96.29s |
| **Input SHA-256:** `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad` | **Partial** | **Failed** |

**Visual verdict: No exact winner (FLUX closer).** FLUX makes a detailed graphite-pencil sports car with a road and stripe, but renders it monochrome rather than visibly red. MOSS keeps red and the exact simple road arrangement but does not make a pencil sketch. Neither meets both explicit requirements.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 40.492; MOSS 14.048.
**Output PNG SHA-256:** FLUX `6a97667404d10fe805688bc5cb179f2a4d726b3e627b7657328d90288d0ff2cf`; MOSS `f58071fec95dd897a1a06f81e130531d75a199fca41461b0b75f7aef1af5e01c`.

### 27 — I07 (image-to-image)
**Input prompt (exact, identical for both):** A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I07/input.png" width="300" alt="I07 exact shared source"> | <img src="flux3-moss-strict-38/cases/I07/flux.png" width="300" alt="I07 FLUX original"> | <img src="flux3-moss-strict-38/cases/I07/moss.png" width="300" alt="I07 MOSS original"> |
| 512×512 | PUP 34.41s + generation 26.10s = 60.51s; full case wall 64.63s | CLI wall 97.25s |
| **Input SHA-256:** `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX creates a sunset sky with orange/purple light, snow caps, and the two-mountain/tree geometry still recognizable. MOSS retains virtually the same blue-grey mountains and pale daylight sky, missing sunset.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 72.452; MOSS 11.066.
**Output PNG SHA-256:** FLUX `be08fecc7f0af2559a1dff09ce221cb03318fb50bca6621a1b4c360af5c08827`; MOSS `1a641ed56978c24f9eac2effd53328365345812d86ed928e7b263ffffe6d24de`.

### 28 — I08 (image-to-image)
**Input prompt (exact, identical for both):** A misty green mountain landscape in spring, preserve the scene geometry  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I08/input.png" width="300" alt="I08 exact shared source"> | <img src="flux3-moss-strict-38/cases/I08/flux.png" width="300" alt="I08 FLUX original"> | <img src="flux3-moss-strict-38/cases/I08/moss.png" width="300" alt="I08 MOSS original"> |
| 512×512 | PUP 36.43s + generation 26.38s = 62.80s; full case wall 66.85s | CLI wall 97.66s |
| **Input SHA-256:** `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX adds layered translucent spring mist and greener mountain slopes, retaining the main peaks and rows of evergreen trees. MOSS retains the geometry and makes the slopes a little greener, but does not convincingly depict mist.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 47.068; MOSS 13.476.
**Output PNG SHA-256:** FLUX `8e56770244a5c50f456fdb14e378fd159f6445f1abc1780d6a07f55f5b229b7f`; MOSS `971ed95458d25da068b93e4ab8bab97fc274d57853f0163ddd6f115a961547bc`.

### 29 — I09 (image-to-image)
**Input prompt (exact, identical for both):** A vivid watercolor rendering of the mountain and forest scene  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I09/input.png" width="300" alt="I09 exact shared source"> | <img src="flux3-moss-strict-38/cases/I09/flux.png" width="300" alt="I09 FLUX original"> | <img src="flux3-moss-strict-38/cases/I09/moss.png" width="300" alt="I09 MOSS original"> |
| 512×512 | PUP 35.47s + generation 26.10s = 61.58s; full case wall 65.62s | CLI wall 97.10s |
| **Input SHA-256:** `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX uses watercolor paper, pigment pooling and textured washes while keeping both peaks and foreground forest alignment. MOSS mainly recolors the flat mountain and trees; the watercolor request is not convincingly fulfilled.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 25.211; MOSS 12.256.
**Output PNG SHA-256:** FLUX `b94428fc78aa2922e1aabf63619cab2c3bc2e47fbe49af8156ea292a2ed32d93`; MOSS `e6488be34714b6ef45d0dfea57b26e9c9c2cf22a17b625bcdba5d5e89403079e`.

### 30 — I10 (image-to-image)
**Input prompt (exact, identical for both):** A photorealistic white cottage with a red roof, preserve building geometry and path  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I10/input.png" width="300" alt="I10 exact shared source"> | <img src="flux3-moss-strict-38/cases/I10/flux.png" width="300" alt="I10 FLUX original"> | <img src="flux3-moss-strict-38/cases/I10/moss.png" width="300" alt="I10 MOSS original"> |
| 512×512 | PUP 35.39s + generation 26.44s = 61.83s; full case wall 66.00s | CLI wall 97.69s |
| **Input SHA-256:** `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX makes a photorealistic white cottage, red tile roof, two windows, centered door and paved path. MOSS changes the walls toward white and preserves geometry but stays a flat illustration.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 30.132; MOSS 18.097.
**Output PNG SHA-256:** FLUX `203cd39ceb4d5f42886ef80a9185d8932961097321b7e1682afb574af8f5f5f0`; MOSS `df9bc52dd22317ab092a3fd07e5380607d4f3a91ff510a538276666b3fdf0288`.

### 31 — I11 (image-to-image)
**Input prompt (exact, identical for both):** A cozy cottage at nighttime with warm lit windows and a starry sky  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I11/input.png" width="300" alt="I11 exact shared source"> | <img src="flux3-moss-strict-38/cases/I11/flux.png" width="300" alt="I11 FLUX original"> | <img src="flux3-moss-strict-38/cases/I11/moss.png" width="300" alt="I11 MOSS original"> |
| 512×512 | PUP 35.40s + generation 26.11s = 61.51s; full case wall 65.55s | CLI wall 96.94s |
| **Input SHA-256:** `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX clearly shows a dark star-filled night, glowing warm windows and porch light at the same cottage location. MOSS warms the walls and window colors a little but keeps a light sky with no stars.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 128.456; MOSS 11.461.
**Output PNG SHA-256:** FLUX `45e31833abefe612a9373c7985c7f62e8c1228a4151fd83d51bd6073db1c2de3`; MOSS `59d9b96212433e6d9f156e0b1f56caa52a9d19b0b66f96f641158546c93ef604`.

### 32 — I12 (image-to-image)
**Input prompt (exact, identical for both):** An architectural watercolor cottage, same roof, door, windows and path  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I12/input.png" width="300" alt="I12 exact shared source"> | <img src="flux3-moss-strict-38/cases/I12/flux.png" width="300" alt="I12 FLUX original"> | <img src="flux3-moss-strict-38/cases/I12/moss.png" width="300" alt="I12 MOSS original"> |
| 512×512 | PUP 34.39s + generation 26.09s = 60.48s; full case wall 64.52s | CLI wall 95.82s |
| **Input SHA-256:** `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX visibly renders watercolor washes while preserving the roof, two windows, door and centered path. MOSS preserves the architecture but remains flat and largely unchanged.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 26.823; MOSS 15.620.
**Output PNG SHA-256:** FLUX `3ffcf8c479f3c8f4fb2fd7de32e155ce8c1510e3ef41aac3f77c8de0ac0208e1`; MOSS `e69109216f8989a282add13a85f377cb20d912e4dfe40cfd88c047c00a4cbcc5`.

### 33 — I13 (image-to-image)
**Input prompt (exact, identical for both):** A blue sphere beside a golden cube on a wooden desk, preserve object placement  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I13/input.png" width="300" alt="I13 exact shared source"> | <img src="flux3-moss-strict-38/cases/I13/flux.png" width="300" alt="I13 FLUX original"> | <img src="flux3-moss-strict-38/cases/I13/moss.png" width="300" alt="I13 MOSS original"> |
| 512×512 | PUP 33.42s + generation 26.11s = 59.53s; full case wall 63.64s | CLI wall 96.74s |
| **Input SHA-256:** `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab` | **Strong** | **Partial** |

**Visual verdict: FLUX (slight).** Both preserve the left blue sphere and right golden cube. FLUX gives the sphere shading and a visibly wood-grained desk; MOSS retains nearly flat shapes and brown surface, so the object and material rendition is stronger in FLUX.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 9.331; MOSS 10.553.
**Output PNG SHA-256:** FLUX `502b0e5ccbe6a027026f8d0e01ffb3b4c676f6bb6f0e28ef806707b0bf423456`; MOSS `c9aad86b760d7ca6c1d27e8253105c5b2f52e8b586fcbb919b395400edafab7f`.

### 34 — I14 (image-to-image)
**Input prompt (exact, identical for both):** A silver metallic sphere and a red cube in studio lighting, same composition  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I14/input.png" width="300" alt="I14 exact shared source"> | <img src="flux3-moss-strict-38/cases/I14/flux.png" width="300" alt="I14 FLUX original"> | <img src="flux3-moss-strict-38/cases/I14/moss.png" width="300" alt="I14 MOSS original"> |
| 512×512 | PUP 36.45s + generation 26.10s = 62.54s; full case wall 66.59s | CLI wall 96.18s |
| **Input SHA-256:** `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX gives the sphere clear silver-metal reflections, a red cube, studio lighting and shadows while preserving positions. MOSS recolors the circle grey and cube red, but no convincing metallic material or studio lighting is visible.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 18.703; MOSS 18.190.
**Output PNG SHA-256:** FLUX `babf6e4d474078fa9423235f54eac648d30ab18b1889314ef3ea0129e1dea6e8`; MOSS `ffcce430f913ca48640ae2047a84324646cf1fba4a70236d0c9de428531229c6`.

### 35 — I15 (image-to-image)
**Input prompt (exact, identical for both):** A claymation sphere and cube on the same table with soft shadows  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I15/input.png" width="300" alt="I15 exact shared source"> | <img src="flux3-moss-strict-38/cases/I15/flux.png" width="300" alt="I15 FLUX original"> | <img src="flux3-moss-strict-38/cases/I15/moss.png" width="300" alt="I15 MOSS original"> |
| 512×512 | PUP 32.46s + generation 26.09s = 58.55s; full case wall 62.59s | CLI wall 96.83s |
| **Input SHA-256:** `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab` | **Strong** | **Partial** |

**Visual verdict: FLUX.** FLUX visibly gives both objects kneaded clay textures and soft cast shadows, preserving the left sphere and right cube. MOSS remains nearly flat and lacks clay texture or cast shadows.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 18.648; MOSS 10.528.
**Output PNG SHA-256:** FLUX `25e175b6d4407b3cec37a2e5a041240d87a51967ea6642e866b74fb51d4cb003`; MOSS `7dd11650db25ef03022355eddb67160c16766c58b57b6604dab968ca720a59a4`.

### 36 — E01 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E01/input.png" width="300" alt="E01 exact shared source"> | <img src="flux3-moss-strict-38/cases/E01/flux.png" width="300" alt="E01 FLUX original"> | <img src="flux3-moss-strict-38/cases/E01/moss.png" width="300" alt="E01 MOSS original"> |
| 512×512 | PUP 41.57s + generation 26.10s = 67.67s; full case wall 71.71s | CLI wall 307.32s |
| **Input SHA-256:** `bfc08f41cf2a304e292ca9109a6d5a91c0ae74a1c9a4a292bd953a3094ae7efb` | **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both visibly replace the centered word with MOJAM and preserve the heading, divider and controls. FLUX's target baseline and cream background are closer to the input; MOSS shifts the replacement slightly upward and warms the entire card.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.102; MOSS 8.410.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `14d805ea9c9c6ad183ddf0c6b3da514955ccf0b5eb583c883c9e0c9aed83d519`; MOSS `67407d8bbeb95f2656cdf3c4478c64bddd6bcfd6239af215ac2b66b3c75f298f`.

### 37 — E02 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E02/input.png" width="300" alt="E02 exact shared source"> | <img src="flux3-moss-strict-38/cases/E02/flux.png" width="300" alt="E02 FLUX original"> | <img src="flux3-moss-strict-38/cases/E02/moss.png" width="300" alt="E02 MOSS original"> |
| 512×512 | PUP 27.51s + generation 28.12s = 55.63s; full case wall 59.67s | CLI wall 305.43s |
| **Input SHA-256:** `056212f6ac5db02de8dcd025a16ffdb7ae0e956f629d08cbff0f2a95f45c483c` | **Strong** | **Partial** |

**Visual verdict: FLUX (slight).** Both visibly read A7X-29, but MOSS makes the central glyphs substantially narrower and smaller; OCR misreads its result as ATX-29. FLUX preserves the original font scale and centered placement more closely.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.248; MOSS 8.789.
Whole-image OCR target detected: FLUX **True**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `47ec4895ff8137b172cd0bc6dcf9752c32f54aac389817f3b52c08ed05047c81`; MOSS `7bd3e104f1529fcebd82a9b8eda5acf2bc59c8f4227dc338c5b23d3b8486fb40`.

### 38 — E03 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E03/input.png" width="300" alt="E03 exact shared source"> | <img src="flux3-moss-strict-38/cases/E03/flux.png" width="300" alt="E03 FLUX original"> | <img src="flux3-moss-strict-38/cases/E03/moss.png" width="300" alt="E03 MOSS original"> |
| 512×512 | PUP 30.42s + generation 26.12s = 56.55s; full case wall 60.66s | CLI wall 305.73s |
| **Input SHA-256:** `a0c5fa7a785049c45c024aecadce94808a4b095d962604cf656aa748e294226d` | **Strong** | **Failed** |

**Visual verdict: FLUX.** FLUX visibly produces 128 ms in the proper center, with the original RESPONSE LATENCY header, divider and controls intact. MOSS deletes the central target and corrupts the header into garbled lettering.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.078; MOSS 8.041.
Whole-image OCR target detected: FLUX **True**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `03ad8d8b579bd8e4f70c9c4e0831fbd7ba436c21d81dad65145ce8240d2f1b1e`; MOSS `697fb29a92ebac8b2399ea5f71d434f44dbf3a1b78bdf1ce63a224270ca0b314`.

### 39 — E04 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E04/input.png" width="300" alt="E04 exact shared source"> | <img src="flux3-moss-strict-38/cases/E04/flux.png" width="300" alt="E04 FLUX original"> | <img src="flux3-moss-strict-38/cases/E04/moss.png" width="300" alt="E04 MOSS original"> |
| 512×512 | PUP 30.45s + generation 25.25s = 55.69s; full case wall 59.74s | CLI wall 306.16s |
| **Input SHA-256:** `ed7aa1ffea5d55d7999130e06dd7f47af50e5668e2b6cfdc915eecdc90e9765a` | **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both visibly read 19:45 and preserve all other words. FLUX matches the original character size and reference background more closely; MOSS enlarges the time and warms the cream. Whole-image OCR misses the numeric target in both original and outputs.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.262; MOSS 9.117.
Whole-image OCR target detected: FLUX **False**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `a9db2494405046e8f229d8652041ef7eb1eb47ed9e4541d62fb5d2463dea7a1f`; MOSS `c2722115f2468ef80e9fb70377de8b0a2bdca056256e3a4538fafb00f9533dee`.

### 40 — E05 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E05/input.png" width="300" alt="E05 exact shared source"> | <img src="flux3-moss-strict-38/cases/E05/flux.png" width="300" alt="E05 FLUX original"> | <img src="flux3-moss-strict-38/cases/E05/moss.png" width="300" alt="E05 MOSS original"> |
| 512×512 | PUP 27.75s + generation 26.13s = 53.88s; full case wall 57.99s | CLI wall 305.23s |
| **Input SHA-256:** `0c9de78f64854fe4400229bd665f075074274281782c6a45600027d2dd74e4bc` | **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both visibly render $5.50, retaining heading and controls. FLUX's background and character weight are closer to the source; MOSS makes the price slightly bolder and subtly yellows the background. OCR misses the price in all three images.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.414; MOSS 5.128.
Whole-image OCR target detected: FLUX **False**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `d0f273568c28f5901a24239cf5d18c630fbd880ddb5b7b1d339e1f7aae9db8cf`; MOSS `6714d92ff9509161fd6a8779b13f8ad6803301f433225d6d7c78217e7b4fea40`.

### 41 — E06 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "MIRA SEN" with "MIRA DAS". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E06/input.png" width="300" alt="E06 exact shared source"> | <img src="flux3-moss-strict-38/cases/E06/flux.png" width="300" alt="E06 FLUX original"> | <img src="flux3-moss-strict-38/cases/E06/moss.png" width="300" alt="E06 MOSS original"> |
| 512×512 | PUP 29.69s + generation 26.14s = 55.83s; full case wall 59.95s | CLI wall 305.93s |
| **Input SHA-256:** `0f2c4902d24cc82e940214f6d0a84c490751ab51d909de8226ba9ff178da5240` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both visibly produce MIRA DAS, but MOSS also changes the protected FICTIONAL AUTHOR heading to FICINAL AUTHOR, whereas FLUX preserves it.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.021; MOSS 10.256.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `6a7d9329a7ca7f049e4dca779dc727313ddc5484bf84ca177052b59ade573624`; MOSS `c79223e6d95fd4a3ed7fd8b5874d790b3d60dfa978ffc7557564b109dd39c856`.

### 42 — E07 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "Quiet zone" with "Rest zone". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E07/input.png" width="300" alt="E07 exact shared source"> | <img src="flux3-moss-strict-38/cases/E07/flux.png" width="300" alt="E07 FLUX original"> | <img src="flux3-moss-strict-38/cases/E07/moss.png" width="300" alt="E07 MOSS original"> |
| 512×512 | PUP 30.47s + generation 26.12s = 56.60s; full case wall 60.72s | CLI wall 307.06s |
| **Input SHA-256:** `00f36374b317b8df04b583151b78cb116b9cf272d2f5ca2ab57d955cb258a62f` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both produce Rest zone; FLUX matches the reference text scale, while MOSS enlarges the centered phrase substantially and shifts its baseline upward. Other words stay readable.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.536; MOSS 7.919.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `b2e43801c2b90f8cc1f273a89184a93b6971cfdcab2001c0fe1981fec25b49b9`; MOSS `354d9f9cdfdbc11682a71ce61e0848a2bace47a89034b711f9475b4740b4abab`.

### 43 — E08 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "15 min" with "10 min". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E08/input.png" width="300" alt="E08 exact shared source"> | <img src="flux3-moss-strict-38/cases/E08/flux.png" width="300" alt="E08 FLUX original"> | <img src="flux3-moss-strict-38/cases/E08/moss.png" width="300" alt="E08 MOSS original"> |
| 512×512 | PUP 30.72s + generation 26.12s = 56.85s; full case wall 60.95s | CLI wall 306.65s |
| **Input SHA-256:** `8646dc170ffc3b965322ee2005f84915311b362ddd5d6b1448db05dc3cd34681` | **Strong** | **Strong** |

**Visual verdict: Tie.** Both visibly produce 10 min, keep the original heading/control lines and maintain the card structure. MOSS's background is warmer, FLUX's background is closer, and the typographic differences are small enough that both satisfy the main edit comparably.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.119; MOSS 8.693.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `4a8d387cdff35f4605cb34ba006b6a920bcb54079a51e7482a921a52d09eb34d`; MOSS `926653eeb0c692f9fb27a28fb37202ac781e6713b8f808d120992b9a1642b9fc`.

### 44 — E09 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "sparrows" with "swallows". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E09/input.png" width="300" alt="E09 exact shared source"> | <img src="flux3-moss-strict-38/cases/E09/flux.png" width="300" alt="E09 FLUX original"> | <img src="flux3-moss-strict-38/cases/E09/moss.png" width="300" alt="E09 MOSS original"> |
| 512×512 | PUP 31.57s + generation 26.11s = 57.68s; full case wall 61.72s | CLI wall 305.87s |
| **Input SHA-256:** `0a25ce0f2c2c2aec4685b2072c3edbc9b40edfda0df91ae4184137131e2f2b2f` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both center the word swallows, but MOSS destroys the protected BIRDS OF THE GARDEN heading by adding garbled text. FLUX keeps the heading and controls legible and unchanged.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.138; MOSS 7.855.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `cd3e45ea1d8664f5a9b96cda7c067a7fae128ac406a27ffa3a6a7fd4ed3ff43b`; MOSS `ef0458e5fdf62a8f64e8ae698c97cfdc245709b632e5385f9c2edf1daa7a46b6`.

### 45 — E10 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "Volume One" with "Volume Two". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E10/input.png" width="300" alt="E10 exact shared source"> | <img src="flux3-moss-strict-38/cases/E10/flux.png" width="300" alt="E10 FLUX original"> | <img src="flux3-moss-strict-38/cases/E10/moss.png" width="300" alt="E10 MOSS original"> |
| 512×512 | PUP 29.47s + generation 26.13s = 55.60s; full case wall 59.71s | CLI wall 306.27s |
| **Input SHA-256:** `6e28ef7990237ed124020033741203cc5cd67ff6038f6337f1fd265e9e1be1cb` | **Strong** | **Strong** |

**Visual verdict: FLUX (slight).** Both show Volume Two and protect FIELD NOTES and the two control lines. FLUX keeps the target font weight and reference background closer; MOSS moves the phrase slightly upward and warms the card.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 3.221; MOSS 7.843.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `f4e9c04d728a915ad42cef1f544d8bb96396a0a7a0d0800969ee25523006d5e9`; MOSS `e3ef54056d8f5ffd94c853ce33998b2cc6cfca90e74c61130771a9dccd81bcb6`.

### 46 — E11 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "ZX-731" with "ZX-738". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E11/input.png" width="300" alt="E11 exact shared source"> | <img src="flux3-moss-strict-38/cases/E11/flux.png" width="300" alt="E11 FLUX original"> | <img src="flux3-moss-strict-38/cases/E11/moss.png" width="300" alt="E11 MOSS original"> |
| 512×512 | PUP 29.62s + generation 26.12s = 55.74s; full case wall 59.86s | CLI wall 306.64s |
| **Input SHA-256:** `61a830f4670ab0a91ca5a57574b060527c1b74057ef7caa79f7ef1b6b0f86c6e` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both render ZX-738; FLUX retains the source character size and baseline while MOSS visibly shrinks the product code and changes the overall background tone.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.225; MOSS 7.302.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `f911a767bf9f2a280fb823307123f10ad0b1dc4066950f748b8ee4b962194d42`; MOSS `b1bcd32d379c69054d7cc41b7b4dacc5b36f052e8138176b05a85120407161b4`.

### 47 — E12 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "OPEN" with "CLOSED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E12/input.png" width="300" alt="E12 exact shared source"> | <img src="flux3-moss-strict-38/cases/E12/flux.png" width="300" alt="E12 FLUX original"> | <img src="flux3-moss-strict-38/cases/E12/moss.png" width="300" alt="E12 MOSS original"> |
| 512×512 | PUP 30.47s + generation 26.11s = 56.59s; full case wall 60.69s | CLI wall 306.38s |
| **Input SHA-256:** `08d47e8428a1da75551652fb9014ca723346cd56cec727e771b8d4e9a5ac8c0a` | **Strong** | **Partial** |

**Visual verdict: FLUX (slight).** Both visibly replace OPEN with CLOSED and preserve the other words. FLUX retains the original font scale; MOSS draws noticeably larger glyphs and shifts the target baseline upward. Source OCR misses OPEN, but both outputs are recognized.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 6.063; MOSS 8.317.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `1d85c62403c0746fb7baa9243e367091e4d3327c7deed9a02382b3e03dfe5b58`; MOSS `ddf537ade1914525fd0e4f18c2085cde62e1cbf8bb67e4160342c4e4a8d8f3e9`.

### 48 — E13 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "Nova" with "Orion". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E13/input.png" width="300" alt="E13 exact shared source"> | <img src="flux3-moss-strict-38/cases/E13/flux.png" width="300" alt="E13 FLUX original"> | <img src="flux3-moss-strict-38/cases/E13/moss.png" width="300" alt="E13 MOSS original"> |
| 512×512 | PUP 31.43s + generation 26.12s = 57.54s; full case wall 61.59s | CLI wall 305.82s |
| **Input SHA-256:** `ae65a830280d9c7787890d89f9480488d25779ed43c17295808d50986030f14a` | **Strong** | **Partial** |

**Visual verdict: FLUX (slight).** Both produce Orion; FLUX matches the original Nova font scale, while MOSS renders a larger and heavier Orion and shifts its baseline upward.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.547; MOSS 8.018.
Whole-image OCR target detected: FLUX **True**; MOSS **True**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `71e6d87749abe23cdb43a26773aec0bb1eaa3287740fe019e868cc15a0599b88`; MOSS `651853f58924017e6fa101ff39844efd38c47682b9a7c787d94cc621cac71e50`.

### 49 — E14 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "8:30" with "9:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E14/input.png" width="300" alt="E14 exact shared source"> | <img src="flux3-moss-strict-38/cases/E14/flux.png" width="300" alt="E14 FLUX original"> | <img src="flux3-moss-strict-38/cases/E14/moss.png" width="300" alt="E14 MOSS original"> |
| 512×512 | PUP 31.42s + generation 26.12s = 57.54s; full case wall 61.70s | CLI wall 305.61s |
| **Input SHA-256:** `f954da97157acd0ca95a91eec28fdc30922378df5101350bef3ee4bc1372af8c` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both visibly show 9:45, heading and controls preserved. FLUX stays close to the original size and location; MOSS enlarges the time and lifts its baseline. OCR fails to detect the time even in the source, so this is a visual verdict.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 2.386; MOSS 8.328.
Whole-image OCR target detected: FLUX **False**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `d11148cd61871d1b385a191e55861d8951452ed9b061cc156cc40501fb5e7feb`; MOSS `6cb3269d2b942aa901de9b1ac26c9b159adc50b8d09dd20460ee52c38dd8ab51`.

### 50 — E15 (text editing (HQ LoRA baseline))
**Input prompt (exact, identical for both):** Replace only the exact centered text "BLUE" with "RED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.  
**Input image:** same original PNG bytes, verified SHA-256.

| Shared original input | FLUX.3 Image Klein | MOSS Image SFT |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/E15/input.png" width="300" alt="E15 exact shared source"> | <img src="flux3-moss-strict-38/cases/E15/flux.png" width="300" alt="E15 FLUX original"> | <img src="flux3-moss-strict-38/cases/E15/moss.png" width="300" alt="E15 MOSS original"> |
| 512×512 | PUP 28.42s + generation 26.13s = 54.55s; full case wall 58.66s | CLI wall 306.36s |
| **Input SHA-256:** `a695eb439dfeaf54fa41208e618b6656c02faa2348ef68c68cc5a836b0c086e9` | **Strong** | **Partial** |

**Visual verdict: FLUX.** Both visibly replace BLUE with RED, but FLUX keeps the text dark blue-grey as explicitly instructed. MOSS changes the target font color to bright red, violating the color-preservation constraint. OCR misses RED in both outputs despite visual legibility.
Full-image source RGB MAE (0–255; transformation magnitude, not independent quality score): FLUX 4.027; MOSS 7.051.
Whole-image OCR target detected: FLUX **False**; MOSS **False**. This diagnostic may miss visible text or misread glyphs; visual assessment is separate.
**Output PNG SHA-256:** FLUX `4ab1d6f282a2b777ce5a3115e2f3148e79ae1074ddc0a010203fb107a86346ff`; MOSS `f8c553482e33ff9dc7ca6ee9de63ff6383a8f9ee25bd1d6a763b05a765bb9a1b`.

