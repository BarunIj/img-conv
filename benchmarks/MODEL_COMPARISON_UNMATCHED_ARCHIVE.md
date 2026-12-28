# Archived FLUX.3 Image Klein vs MOSS Image — historical unmatched comparison

> ARCHIVE: Superseded by [the corrected 50-case exact matched report](MODEL_COMPARISON.md). Only the first 12 cases here are exact matches; the remaining 38 are historically paired by theme and are **not** valid head-to-head comparisons. Preserved for provenance.

[FLUX.3 report and complete evidence](flux3-image-klein/README.md) · [MOSS report and complete evidence](moss-image/MOSS_BENCHMARK_REPORT.md)

## Scope

Both models completed 50 benchmark cases, plus 12 optional MOSS Base cases. These are execution counts, not scored quality. The suites differ except for the 12 identical short text-to-image prompts below. No equal input-image SHA-256 was found between the completed MOSS and FLUX reference inputs; the 12 short text-only prompts are the only exact prompt matches; the new matched synthetic-card benchmark is separate.

| Setting | FLUX.3 | MOSS SFT |
|---|---|---|
| Hardware | Colab T4 for 01–03; Kaggle T4×2 configured, default GPU for 04–50 | Kaggle T4×2 configured, CLI one GPU |
| Generation | 16 Euler, CFG 1, seed 42, INT8 DiT/encoder, W4A8 required PUP | 50 requested Euler, CFG 3, seed 42, UD-Q4_K_XL |
| Resolution | 512×512 except typography case 18 (512×768) | 512×512 |
| Timing | Sum of PUP and generation graph times; excludes initial setup/download | CLI subprocess wall time incl load and output write; excludes setup/download |
| Editing | Native reference-conditioned instructions, multi-ref and bbox layouts; no hard masks | img2img strength .55; HQ community LoRA 1.0 for text edits |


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



## Remaining 38 comparisons — side by side

All remaining 38 FLUX and 38 MOSS SFT outputs are shown **next to each other** like the first 12. The closest available task or subject is paired where possible; no two rows reuse an output. IMPORTANT: unlike the first 12, the prompts, source image bytes or task modes differ. A qualitative observed-adherence preference is not a matched benchmark win. Where task types differ substantially, no meaningful direct comparator exists. Every output was visually reviewed; ratings describe individual instruction adherence (Strong / Partial / Failed), not OCR/pixel-perfect certification.

### 13 — Product photography
**FLUX 13 vs MOSS T17 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A red ceramic mug on a wooden table beside a small green plant, soft morning window light, realistic product photography. | **Input prompt:** A white porcelain teapot and two cups on a blue linen cloth |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br>None (text-to-image) |
| <img src="flux3-image-klein/13/output.png" width="300" alt="flux3-image-klein/13/output.png"> | <img src="moss-image/outputs/sft_T17.png" width="300" alt="moss-image/outputs/sft_T17.png"> |
| PUP 37.74s + generation 16.20s = 53.94s (Kaggle), 512×512 | CLI wall 131.37s (Kaggle), 512×512 |
| **Strong:** Red mug, wood table, plant and soft window light all clearly present. | **Strong:** White teapot and two cups on blue cloth. |

**Visual verdict (unmatched):** Both strong; mug/plant and tea set are different product compositions.

### 14 — Window-lit portrait
**FLUX 14 vs MOSS T13 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Portrait photograph of an adult woman with shoulder-length dark hair wearing a teal jacket, seated beside a window, soft daylight, neutral room background. | **Input prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br>None (text-to-image) |
| <img src="flux3-image-klein/14/output.png" width="300" alt="flux3-image-klein/14/output.png"> | <img src="moss-image/outputs/sft_T13.png" width="300" alt="moss-image/outputs/sft_T13.png"> |
| PUP 33.43s + generation 16.07s = 49.51s (Kaggle), 512×512 | CLI wall 131.87s (Kaggle), 512×512 |
| **Strong:** Teal jacket, window-lit adult portrait and neutral room all visible. | **Strong:** Curly hair, green jacket and soft side window light clear. |

**Visual verdict (unmatched):** Both strong; both satisfy their respective clothing and hair requirements.

### 15 — Full-subject outdoor scene
**FLUX 15 vs MOSS T16 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A golden retriever puppy sitting on a quiet grassy path at sunrise, full body, natural outdoor photography. | **Input prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br>None (text-to-image) |
| <img src="flux3-image-klein/15/output.png" width="300" alt="flux3-image-klein/15/output.png"> | <img src="moss-image/outputs/sft_T16.png" width="300" alt="moss-image/outputs/sft_T16.png"> |
| PUP 42.69s + generation 16.22s = 58.91s (Kaggle), 512×512 | CLI wall 130.75s (Kaggle), 512×512 |
| **Strong:** Full puppy sitting on grassy path at sunrise. | **Strong:** Exactly two astronauts on rocky moon-like ground beneath planet. |

**Visual verdict (unmatched):** Both strong; different subjects and environments prevent a direct winner.

### 16 — Object-rich scene
**FLUX 16 vs MOSS T20 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A red bicycle leaning against a white brick wall with one blue flowerpot nearby, clean photographic composition. | **Input prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br>None (text-to-image) |
| <img src="flux3-image-klein/16/output.png" width="300" alt="flux3-image-klein/16/output.png"> | <img src="moss-image/outputs/sft_T20.png" width="300" alt="moss-image/outputs/sft_T20.png"> |
| PUP 38.54s + generation 16.25s = 54.79s (Kaggle), 512×512 | CLI wall 131.05s (Kaggle), 512×512 |
| **Strong:** Red bike, white bricks, exactly one blue flowerpot. | **Strong:** Pineapples, mangoes and oranges displayed in market. |

**Visual verdict (unmatched):** Both strong; bike/flowerpot versus fruit market, not the same request.

### 17 — Watercolor scenes
**FLUX 17 vs MOSS T18 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A detailed watercolor of a quiet lakeside village backed by snowy mountains, paper texture, soft pastel tones. | **Input prompt:** A watercolor painting of a rainy old city alley with umbrellas |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br>None (text-to-image) |
| <img src="flux3-image-klein/17/output.png" width="300" alt="flux3-image-klein/17/output.png"> | <img src="moss-image/outputs/sft_T18.png" width="300" alt="moss-image/outputs/sft_T18.png"> |
| PUP 41.44s + generation 16.27s = 57.71s (Kaggle), 512×512 | CLI wall 130.71s (Kaggle), 512×512 |
| **Strong:** Watercolor-like village, lake and snowy mountains with soft palette. | **Strong:** Rainy alley, umbrellas and watercolor style. |

**Visual verdict (unmatched):** Both strong; landscape and rainy city are distinct tasks.

### 18 — Exact text generation
**FLUX 18 vs MOSS T19 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A clean cafe menu poster reading exactly "MORNING BREW" at top, "Espresso $3.00" and "Flat White $4.50" below, cream paper, dark blue type, no other text. | **Input prompt:** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY" |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br>None (text-to-image) |
| <img src="flux3-image-klein/18/output.png" width="300" alt="flux3-image-klein/18/output.png"> | <img src="moss-image/outputs/sft_T19.png" width="300" alt="moss-image/outputs/sft_T19.png"> |
| PUP 19.35s + generation 19.08s = 38.44s (Kaggle), 512×768 | CLI wall 131.73s (Kaggle), 512×512 |
| **Strong:** All three requested text strings readable; no obvious added text. | **Strong:** Exact NIGHT GARDEN / OPEN SATURDAY lettering visible. |

**Visual verdict (unmatched):** Both strong; readable requested text, different strings and typography.

### 19 — Library architecture
**FLUX 19 vs MOSS T15 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** An architectural photograph of a sunlit modern library, warm oak shelves, a geometric skylight, strong depth and symmetry. | **Input prompt:** An empty modern library with sweeping wooden staircases and natural light |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br>None (text-to-image) |
| <img src="flux3-image-klein/19/output.png" width="300" alt="flux3-image-klein/19/output.png"> | <img src="moss-image/outputs/sft_T15.png" width="300" alt="moss-image/outputs/sft_T15.png"> |
| PUP 49.75s + generation 17.08s = 66.83s (Kaggle), 512×512 | CLI wall 130.68s (Kaggle), 512×512 |
| **Strong:** Symmetric oak library and geometric skylight clear. | **Strong:** Empty modern wood library with sweeping stairs and natural light. |

**Visual verdict (unmatched):** Both strong; FLUX geometric skylight versus MOSS sweeping staircase.

### 20 — Still life photography
**FLUX 20 vs MOSS T14 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A blue silk scarf folded neatly on a plain white tabletop, studio product photo. | **Input prompt:** A brass compass beside an antique map on a walnut desk |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br>None (text-to-image) |
| <img src="flux3-image-klein/20/output.png" width="300" alt="flux3-image-klein/20/output.png"> | <img src="moss-image/outputs/sft_T14.png" width="300" alt="moss-image/outputs/sft_T14.png"> |
| PUP 29.36s + generation 16.08s = 45.44s (Kaggle), 512×512 | CLI wall 130.65s (Kaggle), 512×512 |
| **Strong:** Folded blue scarf on white tabletop; silk-like sheen. | **Strong:** Brass compass and antique map on dark wooden desk. |

**Visual verdict (unmatched):** Both strong; distinct object materials and settings.

### 21 — Mug recoloring
**FLUX 21 vs MOSS I01 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Change only the red ceramic mug to cobalt blue. Preserve the wooden table, small green plant, composition and natural morning lighting. | **Input prompt:** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions |
| **Input image(s):**<br><img src="flux3-image-klein/21/ref_00_original.png" width="120" alt="flux3-image-klein/21/ref_00_original.png"> <img src="flux3-image-klein/21/ref_00_model.png" width="120" alt="flux3-image-klein/21/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/mug.png" width="250" alt="moss-image/inputs/mug.png"> |
| <img src="flux3-image-klein/21/output.png" width="300" alt="flux3-image-klein/21/output.png"> | <img src="moss-image/outputs/sft_I01.png" width="300" alt="moss-image/outputs/sft_I01.png"> |
| PUP 32.55s + generation 25.09s = 57.64s (Kaggle), 512×512 | CLI wall 95.42s (Kaggle), 512×512 |
| **Strong:** Mug is cobalt blue; plant, composition and wood visually consistent. | **Failed:** Mug stays red, not blue; source flat style remains. |

**Visual verdict (unmatched):** FLUX stronger observed adherence: cobalt blue realized; MOSS requested blue, but mug remains red.

### 22 — White-object recoloring
**FLUX 22 vs MOSS I03 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Make the tiger white. | **Input prompt:** A matte white mug beside a small plant, bright morning window light |
| **Input image(s):**<br><img src="flux3-image-klein/22/ref_00_original.png" width="120" alt="flux3-image-klein/22/ref_00_original.png"> <img src="flux3-image-klein/22/ref_00_model.png" width="120" alt="flux3-image-klein/22/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/mug.png" width="250" alt="moss-image/inputs/mug.png"> |
| <img src="flux3-image-klein/22/output.png" width="300" alt="flux3-image-klein/22/output.png"> | <img src="moss-image/outputs/sft_I03.png" width="300" alt="moss-image/outputs/sft_I03.png"> |
| PUP 37.44s + generation 24.09s = 61.53s (Kaggle), 512×512 | CLI wall 95.82s (Kaggle), 512×512 |
| **Strong:** Tiger is white with black stripes, forest scene recognizable. | **Failed:** Mug remains red/brown, not white; flat source style remains. |

**Visual verdict (unmatched):** FLUX stronger observed adherence: white tiger produced, whereas MOSS mug remains red/brown.

### 23 — Reference scene alteration
**FLUX 23 vs MOSS I07 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Remove the lion. | **Input prompt:** A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees |
| **Input image(s):**<br><img src="flux3-image-klein/23/ref_00_original.png" width="120" alt="flux3-image-klein/23/ref_00_original.png"> <img src="flux3-image-klein/23/ref_00_model.png" width="120" alt="flux3-image-klein/23/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/mountain.png" width="250" alt="moss-image/inputs/mountain.png"> |
| <img src="flux3-image-klein/23/output.png" width="300" alt="flux3-image-klein/23/output.png"> | <img src="moss-image/outputs/sft_I07.png" width="300" alt="moss-image/outputs/sft_I07.png"> |
| PUP 37.44s + generation 23.35s = 60.78s (Kaggle), 512×512 | CLI wall 97.25s (Kaggle), 512×512 |
| **Strong:** Lion removed, tiger and scene retained. | **Partial:** Snow cap and geometry preserved, but sunset lighting absent. |

**Visual verdict (unmatched):** FLUX removal succeeds; MOSS keeps the mountain silhouette but misses requested sunset. Different transformations; no matched winner.

### 24 — Localized scene/color alteration
**FLUX 24 vs MOSS I04 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Add a small red balloon to the left side of the scene. Keep all existing subjects and background unchanged. | **Input prompt:** A sleek bright yellow sports car on a grey road, preserve side profile and road layout |
| **Input image(s):**<br><img src="flux3-image-klein/24/ref_00_original.png" width="120" alt="flux3-image-klein/24/ref_00_original.png"> <img src="flux3-image-klein/24/ref_00_model.png" width="120" alt="flux3-image-klein/24/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/car.png" width="250" alt="moss-image/inputs/car.png"> |
| <img src="flux3-image-klein/24/output.png" width="300" alt="flux3-image-klein/24/output.png"> | <img src="moss-image/outputs/sft_I04.png" width="300" alt="moss-image/outputs/sft_I04.png"> |
| PUP 34.42s + generation 23.11s = 57.53s (Kaggle), 512×512 | CLI wall 96.01s (Kaggle), 512×512 |
| **Strong:** Small red balloon appears on left; station and lion recognizable. | **Partial:** Yellow color applied and layout kept, but car still flat schematic rather than realistic sleek car. |

**Visual verdict (unmatched):** FLUX adds requested balloon; MOSS recolors car yellow but stays schematic. Different operation and source, not a matched winner.

### 25 — Nighttime transformation
**FLUX 25 vs MOSS I11 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Make it nighttime. | **Input prompt:** A cozy cottage at nighttime with warm lit windows and a starry sky |
| **Input image(s):**<br><img src="flux3-image-klein/25/ref_00_original.png" width="120" alt="flux3-image-klein/25/ref_00_original.png"> <img src="flux3-image-klein/25/ref_00_model.png" width="120" alt="flux3-image-klein/25/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/house.png" width="250" alt="moss-image/inputs/house.png"> |
| <img src="flux3-image-klein/25/output.png" width="300" alt="flux3-image-klein/25/output.png"> | <img src="moss-image/outputs/sft_I11.png" width="300" alt="moss-image/outputs/sft_I11.png"> |
| PUP 37.42s + generation 23.27s = 60.69s (Kaggle), 512×512 | CLI wall 96.94s (Kaggle), 512×512 |
| **Strong:** Street outside window darkened, café remains recognizable. | **Partial:** Windows become warm-toned, but sky stays pale without stars/night. |

**Visual verdict (unmatched):** FLUX shows dark street outside café; MOSS cottage windows warm up, but no clear night/stars. FLUX stronger observed adherence, not matched.

### 26 — Color change
**FLUX 26 vs MOSS I05 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Change the teal jacket to warm mustard yellow, preserve the face, hair and background. | **Input prompt:** A vintage dark green sports car on the same road, preserve composition |
| **Input image(s):**<br><img src="flux3-image-klein/26/ref_00_original.png" width="120" alt="flux3-image-klein/26/ref_00_original.png"> <img src="flux3-image-klein/26/ref_00_model.png" width="120" alt="flux3-image-klein/26/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/car.png" width="250" alt="moss-image/inputs/car.png"> |
| <img src="flux3-image-klein/26/output.png" width="300" alt="flux3-image-klein/26/output.png"> | <img src="moss-image/outputs/sft_I05.png" width="300" alt="moss-image/outputs/sft_I05.png"> |
| PUP 32.59s + generation 23.09s = 55.68s (Kaggle), 512×512 | CLI wall 96.89s (Kaggle), 512×512 |
| **Strong:** Mustard jacket, face, hair and room retained visually. | **Failed:** Car remains red/orange, not dark green; vintage styling absent. |

**Visual verdict (unmatched):** FLUX achieves mustard jacket; MOSS car remains orange/red rather than green. FLUX stronger observed adherence, not matched.

### 27 — Reference preservation while changing appearance
**FLUX 27 vs MOSS I15 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Put a red bandana around the puppy's neck. Keep its identity and pose. | **Input prompt:** A claymation sphere and cube on the same table with soft shadows |
| **Input image(s):**<br><img src="flux3-image-klein/27/ref_00_original.png" width="120" alt="flux3-image-klein/27/ref_00_original.png"> <img src="flux3-image-klein/27/ref_00_model.png" width="120" alt="flux3-image-klein/27/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/shapes.png" width="250" alt="moss-image/inputs/shapes.png"> |
| <img src="flux3-image-klein/27/output.png" width="300" alt="flux3-image-klein/27/output.png"> | <img src="moss-image/outputs/sft_I15.png" width="300" alt="moss-image/outputs/sft_I15.png"> |
| PUP 35.41s + generation 23.10s = 58.52s (Kaggle), 512×512 | CLI wall 96.83s (Kaggle), 512×512 |
| **Strong:** Red bandana added and puppy remains recognizable. | **Failed:** Shapes retained but no obvious claymation or dimensional soft shadows. |

**Visual verdict (unmatched):** FLUX bandana is visible; MOSS keeps geometry but claymation not convincing. Different instructions, no matched winner.

### 28 — Preserve surrounding scene during edit
**FLUX 28 vs MOSS I08 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Remove the blue flowerpot. Preserve the bicycle and wall. | **Input prompt:** A misty green mountain landscape in spring, preserve the scene geometry |
| **Input image(s):**<br><img src="flux3-image-klein/28/ref_00_original.png" width="120" alt="flux3-image-klein/28/ref_00_original.png"> <img src="flux3-image-klein/28/ref_00_model.png" width="120" alt="flux3-image-klein/28/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/mountain.png" width="250" alt="moss-image/inputs/mountain.png"> |
| <img src="flux3-image-klein/28/output.png" width="300" alt="flux3-image-klein/28/output.png"> | <img src="moss-image/outputs/sft_I08.png" width="300" alt="moss-image/outputs/sft_I08.png"> |
| PUP 33.47s + generation 23.13s = 56.59s (Kaggle), 512×512 | CLI wall 97.66s (Kaggle), 512×512 |
| **Strong:** Pot disappears, bike and brick wall retained. | **Partial:** Mountains become greener; misty spring transformation not clear, flat style retained. |

**Visual verdict (unmatched):** FLUX removes pot; MOSS greens mountain but lacks obvious spring mist. Different objectives, no matched winner.

### 29 — Same identifier replacement, different fixture
**FLUX 29 vs MOSS E02 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Replace only the exact text "A7X-25" with "A7X-29" in the large upper ID. Leave the lower Reference A7X-25 unchanged. | **Input prompt:** Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/29/ref_00_original.png" width="120" alt="flux3-image-klein/29/ref_00_original.png"> <img src="flux3-image-klein/29/ref_00_model.png" width="120" alt="flux3-image-klein/29/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/E02_reference.png" width="250" alt="moss-image/inputs/E02_reference.png"> |
| <img src="flux3-image-klein/29/output.png" width="300" alt="flux3-image-klein/29/output.png"> | <img src="moss-image/outputs/sft_E02.png" width="300" alt="moss-image/outputs/sft_E02.png"> |
| PUP 34.50s + generation 21.09s = 55.59s (Kaggle), 512×512 | CLI wall 305.43s (Kaggle), 512×512 |
| **Partial:** Target A7X-29 and lower A7X-25 are both readable; text/heading positioning shifts somewhat relative to reference. Not exact preservation. | **Strong:** A7X-29 readable and control text/header recognizable. |

**Visual verdict (unmatched):** Both targets read A7X-29. MOSS retains its header/control layout more convincingly in its simpler fixture; FLUX retains separate lower A7X-25 but has shifts. No matched winner.

### 30 — Same time replacement, different fixture
**FLUX 30 vs MOSS E04 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Replace only "19:30" with "19:45", leave every other word and position unchanged. | **Input prompt:** Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/30/ref_00_original.png" width="120" alt="flux3-image-klein/30/ref_00_original.png"> <img src="flux3-image-klein/30/ref_00_model.png" width="120" alt="flux3-image-klein/30/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/E04_reference.png" width="250" alt="moss-image/inputs/E04_reference.png"> |
| <img src="flux3-image-klein/30/output.png" width="300" alt="flux3-image-klein/30/output.png"> | <img src="moss-image/outputs/sft_E04.png" width="300" alt="moss-image/outputs/sft_E04.png"> |
| PUP 30.53s + generation 23.16s = 53.69s (Kaggle), 512×512 | CLI wall 306.16s (Kaggle), 512×512 |
| **Partial:** 19:45 and other text visible; layout and font spacing not demonstrated pixel-identical. | **Strong:** 19:45 readable; surrounding control text/heading visually intact. |

**Visual verdict (unmatched):** Both visibly produce 19:45; MOSS preserves its simpler centered reference layout, while FLUX preserves poster wording but has spacing shifts. No matched winner.

### 31 — Watercolor from mug reference
**FLUX 31 vs MOSS I02 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Turn it into watercolor. | **Input prompt:** A red ceramic mug in a watercolor illustration, preserve the original composition |
| **Input image(s):**<br><img src="flux3-image-klein/31/ref_00_original.png" width="120" alt="flux3-image-klein/31/ref_00_original.png"> <img src="flux3-image-klein/31/ref_00_model.png" width="120" alt="flux3-image-klein/31/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/mug.png" width="250" alt="moss-image/inputs/mug.png"> |
| <img src="flux3-image-klein/31/output.png" width="300" alt="flux3-image-klein/31/output.png"> | <img src="moss-image/outputs/sft_I02.png" width="300" alt="moss-image/outputs/sft_I02.png"> |
| PUP 37.47s + generation 23.10s = 60.57s (Kaggle), 512×512 | CLI wall 96.31s (Kaggle), 512×512 |
| **Partial:** Subject and composition retained, but result looks more like textured photography than distinctly watercolor. | **Partial:** Red mug and arrangement retained, but watercolor style not convincingly achieved. |

**Visual verdict (unmatched):** Both keep composition; FLUX output textured but photo-like, MOSS stays flat. No convincing full watercolor effect in either, different inputs.

### 32 — Illustration/style transformation
**FLUX 32 vs MOSS I12 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Render the same scene as a soft pastel illustration, keeping subject and composition. | **Input prompt:** An architectural watercolor cottage, same roof, door, windows and path |
| **Input image(s):**<br><img src="flux3-image-klein/32/ref_00_original.png" width="120" alt="flux3-image-klein/32/ref_00_original.png"> <img src="flux3-image-klein/32/ref_00_model.png" width="120" alt="flux3-image-klein/32/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/house.png" width="250" alt="moss-image/inputs/house.png"> |
| <img src="flux3-image-klein/32/output.png" width="300" alt="flux3-image-klein/32/output.png"> | <img src="moss-image/outputs/sft_I12.png" width="300" alt="moss-image/outputs/sft_I12.png"> |
| PUP 34.49s + generation 23.11s = 57.60s (Kaggle), 512×512 | CLI wall 95.82s (Kaggle), 512×512 |
| **Partial:** Portrait retained, but pastel illustration effect is subtle and photographic. | **Failed:** Geometry retained, no convincing architectural watercolor treatment. |

**Visual verdict (unmatched):** FLUX pastel treatment subtle; MOSS watercolor effect absent. Different source images and requested styles; no matched winner.

### 33 — Monochrome artistic transformation
**FLUX 33 vs MOSS I06 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Make a cinematic black-and-white photograph from this image; preserve the pose and framing. | **Input prompt:** A detailed pencil sketch of a red sports car on the same road |
| **Input image(s):**<br><img src="flux3-image-klein/33/ref_00_original.png" width="120" alt="flux3-image-klein/33/ref_00_original.png"> <img src="flux3-image-klein/33/ref_00_model.png" width="120" alt="flux3-image-klein/33/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/car.png" width="250" alt="moss-image/inputs/car.png"> |
| <img src="flux3-image-klein/33/output.png" width="300" alt="flux3-image-klein/33/output.png"> | <img src="moss-image/outputs/sft_I06.png" width="300" alt="moss-image/outputs/sft_I06.png"> |
| PUP 34.46s + generation 23.09s = 57.55s (Kaggle), 512×512 | CLI wall 96.29s (Kaggle), 512×512 |
| **Strong:** Black-and-white and same pose/framing recognizable. | **Failed:** Still flat colored car, not a pencil sketch. |

**Visual verdict (unmatched):** FLUX visibly black-and-white; MOSS requested pencil sketch but retains flat red car. FLUX stronger observed adherence, not matched.

### 34 — Architectural reference transformation
**FLUX 34 vs MOSS I10 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Re-render this library as a warm 3D architectural miniature; keep the spatial layout. | **Input prompt:** A photorealistic white cottage with a red roof, preserve building geometry and path |
| **Input image(s):**<br><img src="flux3-image-klein/34/ref_00_original.png" width="120" alt="flux3-image-klein/34/ref_00_original.png"> <img src="flux3-image-klein/34/ref_00_model.png" width="120" alt="flux3-image-klein/34/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/house.png" width="250" alt="moss-image/inputs/house.png"> |
| <img src="flux3-image-klein/34/output.png" width="300" alt="flux3-image-klein/34/output.png"> | <img src="moss-image/outputs/sft_I10.png" width="300" alt="moss-image/outputs/sft_I10.png"> |
| PUP 34.47s + generation 23.08s = 57.55s (Kaggle), 512×512 | CLI wall 97.69s (Kaggle), 512×512 |
| **Partial:** Library spatial layout retained; miniature treatment not clearly distinguishable from architectural photo. | **Partial:** White cottage and red roof retained but no photorealistic transformation. |

**Visual verdict (unmatched):** FLUX holds library layout but miniature look subtle; MOSS cottage stays flat rather than realistic. Both partial; different directions.

### 35 — Mountain image style transformation
**FLUX 35 vs MOSS I09 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Reimagine the same mountain scene as a vintage travel poster without text. | **Input prompt:** A vivid watercolor rendering of the mountain and forest scene |
| **Input image(s):**<br><img src="flux3-image-klein/35/ref_00_original.png" width="120" alt="flux3-image-klein/35/ref_00_original.png"> <img src="flux3-image-klein/35/ref_00_model.png" width="120" alt="flux3-image-klein/35/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/mountain.png" width="250" alt="moss-image/inputs/mountain.png"> |
| <img src="flux3-image-klein/35/output.png" width="300" alt="flux3-image-klein/35/output.png"> | <img src="moss-image/outputs/sft_I09.png" width="300" alt="moss-image/outputs/sft_I09.png"> |
| PUP 35.62s + generation 22.39s = 58.01s (Kaggle), 512×512 | CLI wall 97.10s (Kaggle), 512×512 |
| **Partial:** Mountain recognizable; vintage poster effect is subtle, with predominantly photographic texture. | **Failed:** Mountain geometry preserved but no convincing vivid watercolor texture. |

**Visual verdict (unmatched):** FLUX retains mountain but poster effect subtle; MOSS flat mountains lack vivid watercolor. Different source/style targets; no matched winner.

### 36 — Compose multiple objects / preserve object positions
**FLUX 36 vs MOSS I13 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Combine the product mug from the first reference with the blue silk scarf in the second. Create a natural studio still life. | **Input prompt:** A blue sphere beside a golden cube on a wooden desk, preserve object placement |
| **Input image(s):**<br><img src="flux3-image-klein/36/ref_00_original.png" width="120" alt="flux3-image-klein/36/ref_00_original.png"> <img src="flux3-image-klein/36/ref_00_model.png" width="120" alt="flux3-image-klein/36/ref_00_model.png"><br><img src="flux3-image-klein/36/ref_01_original.png" width="120" alt="flux3-image-klein/36/ref_01_original.png"> <img src="flux3-image-klein/36/ref_01_model.png" width="120" alt="flux3-image-klein/36/ref_01_model.png"> | **Input image:**<br><img src="moss-image/inputs/shapes.png" width="250" alt="moss-image/inputs/shapes.png"> |
| <img src="flux3-image-klein/36/output.png" width="300" alt="flux3-image-klein/36/output.png"> | <img src="moss-image/outputs/sft_I13.png" width="300" alt="moss-image/outputs/sft_I13.png"> |
| PUP 35.48s + generation 30.12s = 65.61s (Kaggle), 512×512 | CLI wall 96.74s (Kaggle), 512×512 |
| **Strong:** Both red mug and blue scarf recognizable together. | **Partial:** Blue circle and yellow square retained, but 3D sphere/cube and wooden desk texture not clear. |

**Visual verdict (unmatched):** FLUX combines the mug and scarf; MOSS keeps 2D shapes but dimensional materials are weak. Different reference count and target.

### 37 — Two-subject visual composition
**FLUX 37 vs MOSS I14 — related but unmatched inputs/prompts.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Place the puppy from the first reference next to the red bicycle in the second, outdoors on a quiet path. | **Input prompt:** A silver metallic sphere and a red cube in studio lighting, same composition |
| **Input image(s):**<br><img src="flux3-image-klein/37/ref_00_original.png" width="120" alt="flux3-image-klein/37/ref_00_original.png"> <img src="flux3-image-klein/37/ref_00_model.png" width="120" alt="flux3-image-klein/37/ref_00_model.png"><br><img src="flux3-image-klein/37/ref_01_original.png" width="120" alt="flux3-image-klein/37/ref_01_original.png"> <img src="flux3-image-klein/37/ref_01_model.png" width="120" alt="flux3-image-klein/37/ref_01_model.png"> | **Input image:**<br><img src="moss-image/inputs/shapes.png" width="250" alt="moss-image/inputs/shapes.png"> |
| <img src="flux3-image-klein/37/output.png" width="300" alt="flux3-image-klein/37/output.png"> | <img src="moss-image/outputs/sft_I14.png" width="300" alt="moss-image/outputs/sft_I14.png"> |
| PUP 37.53s + generation 30.24s = 67.76s (Kaggle), 512×512 | CLI wall 96.18s (Kaggle), 512×512 |
| **Partial:** Puppy and bicycle visible together outdoors; flowerpot/wall context carried over and path composition changed. | **Partial:** Gray circle and red square appear, without convincing metallic sphere/cube or studio lighting. |

**Visual verdict (unmatched):** FLUX combines puppy and bicycle with some context drift; MOSS changes shape colors but lacks convincing 3D. Different objectives, no matched winner.

### 38 — Unmatched capability: multi-reference vs local text editing
**FLUX 38 vs MOSS E01 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Use the person from image one, scarf from image two, and library environment from image three. Create a full portrait in the library. | **Input prompt:** Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/38/ref_00_original.png" width="120" alt="flux3-image-klein/38/ref_00_original.png"> <img src="flux3-image-klein/38/ref_00_model.png" width="120" alt="flux3-image-klein/38/ref_00_model.png"><br><img src="flux3-image-klein/38/ref_01_original.png" width="120" alt="flux3-image-klein/38/ref_01_original.png"> <img src="flux3-image-klein/38/ref_01_model.png" width="120" alt="flux3-image-klein/38/ref_01_model.png"><br><img src="flux3-image-klein/38/ref_02_original.png" width="120" alt="flux3-image-klein/38/ref_02_original.png"> <img src="flux3-image-klein/38/ref_02_model.png" width="120" alt="flux3-image-klein/38/ref_02_model.png"> | **Input image:**<br><img src="moss-image/inputs/E01_reference.png" width="250" alt="moss-image/inputs/E01_reference.png"> |
| <img src="flux3-image-klein/38/output.png" width="300" alt="flux3-image-klein/38/output.png"> | <img src="moss-image/outputs/sft_E01.png" width="300" alt="moss-image/outputs/sft_E01.png"> |
| PUP 37.49s + generation 24.10s = 61.59s (Kaggle), 512×512 | CLI wall 307.32s (Kaggle), 512×512 |
| **Partial:** Person, scarf and library recognizable; lower legs cropped, so full portrait request not fully met. | **Strong:** MOJAM readable; header, border and control text visually intact. |

**Visual verdict (unmatched):** FLUX combines person/scarf/library with cropped lower legs; MOSS replaces center text. No meaningful direct comparison.

### 39 — Unmatched capability: icon-grid arrangement vs local text editing
**FLUX 39 vs MOSS E10 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Arrange the first four reference icons in a 2 by 2 grid in attachment order, exactly one of each. | **Input prompt:** Replace only the exact centered text "Volume One" with "Volume Two". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/39/ref_00_original.png" width="120" alt="flux3-image-klein/39/ref_00_original.png"> <img src="flux3-image-klein/39/ref_00_model.png" width="120" alt="flux3-image-klein/39/ref_00_model.png"><br><img src="flux3-image-klein/39/ref_01_original.png" width="120" alt="flux3-image-klein/39/ref_01_original.png"> <img src="flux3-image-klein/39/ref_01_model.png" width="120" alt="flux3-image-klein/39/ref_01_model.png"><br><img src="flux3-image-klein/39/ref_02_original.png" width="120" alt="flux3-image-klein/39/ref_02_original.png"> <img src="flux3-image-klein/39/ref_02_model.png" width="120" alt="flux3-image-klein/39/ref_02_model.png"><br><img src="flux3-image-klein/39/ref_03_original.png" width="120" alt="flux3-image-klein/39/ref_03_original.png"> <img src="flux3-image-klein/39/ref_03_model.png" width="120" alt="flux3-image-klein/39/ref_03_model.png"> | **Input image:**<br><img src="moss-image/inputs/E10_reference.png" width="250" alt="moss-image/inputs/E10_reference.png"> |
| <img src="flux3-image-klein/39/output.png" width="300" alt="flux3-image-klein/39/output.png"> | <img src="moss-image/outputs/sft_E10.png" width="300" alt="moss-image/outputs/sft_E10.png"> |
| PUP 32.44s + generation 23.10s = 55.54s (Kaggle), 512×512 | CLI wall 306.27s (Kaggle), 512×512 |
| **Strong:** Four shapes arranged in correct 2×2 order. | **Strong:** Volume Two readable, heading and controls retained visually. |

**Visual verdict (unmatched):** FLUX four-icon grid and MOSS Volume Two edit visibly meet their different requests. No meaningful direct comparison.

### 40 — Unmatched capability: ten-reference composition vs local text editing
**FLUX 40 vs MOSS E11 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Make a clean two-row grid of ten separate icons, in attachment order left to right. Preserve each reference color and shape. No extra icons or words. | **Input prompt:** Replace only the exact centered text "ZX-731" with "ZX-738". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/40/ref_00_original.png" width="120" alt="flux3-image-klein/40/ref_00_original.png"> <img src="flux3-image-klein/40/ref_00_model.png" width="120" alt="flux3-image-klein/40/ref_00_model.png"><br><img src="flux3-image-klein/40/ref_01_original.png" width="120" alt="flux3-image-klein/40/ref_01_original.png"> <img src="flux3-image-klein/40/ref_01_model.png" width="120" alt="flux3-image-klein/40/ref_01_model.png"><br><img src="flux3-image-klein/40/ref_02_original.png" width="120" alt="flux3-image-klein/40/ref_02_original.png"> <img src="flux3-image-klein/40/ref_02_model.png" width="120" alt="flux3-image-klein/40/ref_02_model.png"><br><img src="flux3-image-klein/40/ref_03_original.png" width="120" alt="flux3-image-klein/40/ref_03_original.png"> <img src="flux3-image-klein/40/ref_03_model.png" width="120" alt="flux3-image-klein/40/ref_03_model.png"><br><img src="flux3-image-klein/40/ref_04_original.png" width="120" alt="flux3-image-klein/40/ref_04_original.png"> <img src="flux3-image-klein/40/ref_04_model.png" width="120" alt="flux3-image-klein/40/ref_04_model.png"><br><img src="flux3-image-klein/40/ref_05_original.png" width="120" alt="flux3-image-klein/40/ref_05_original.png"> <img src="flux3-image-klein/40/ref_05_model.png" width="120" alt="flux3-image-klein/40/ref_05_model.png"><br><img src="flux3-image-klein/40/ref_06_original.png" width="120" alt="flux3-image-klein/40/ref_06_original.png"> <img src="flux3-image-klein/40/ref_06_model.png" width="120" alt="flux3-image-klein/40/ref_06_model.png"><br><img src="flux3-image-klein/40/ref_07_original.png" width="120" alt="flux3-image-klein/40/ref_07_original.png"> <img src="flux3-image-klein/40/ref_07_model.png" width="120" alt="flux3-image-klein/40/ref_07_model.png"><br><img src="flux3-image-klein/40/ref_08_original.png" width="120" alt="flux3-image-klein/40/ref_08_original.png"> <img src="flux3-image-klein/40/ref_08_model.png" width="120" alt="flux3-image-klein/40/ref_08_model.png"><br><img src="flux3-image-klein/40/ref_09_original.png" width="120" alt="flux3-image-klein/40/ref_09_original.png"> <img src="flux3-image-klein/40/ref_09_model.png" width="120" alt="flux3-image-klein/40/ref_09_model.png"> | **Input image:**<br><img src="moss-image/inputs/E11_reference.png" width="250" alt="moss-image/inputs/E11_reference.png"> |
| <img src="flux3-image-klein/40/output.png" width="300" alt="flux3-image-klein/40/output.png"> | <img src="moss-image/outputs/sft_E11.png" width="300" alt="moss-image/outputs/sft_E11.png"> |
| PUP 34.65s + generation 26.12s = 60.77s (Kaggle), 512×512 | CLI wall 306.64s (Kaggle), 512×512 |
| **Strong:** Ten icons in two rows, correct apparent shape/color order; no extra words. | **Strong:** ZX-738 readable, heading and controls retained visually. |

**Visual verdict (unmatched):** FLUX ten-icon arrangement and MOSS ZX-738 edit both visibly work; no comparable input or task.

### 41 — Graphic color/layout versus color-word text edit
**FLUX 41 vs MOSS E15 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A minimalist graphic poster with red circle &lt;red&gt; upper left and blue square &lt;blue&gt; lower right on cream paper.<br>Exact boxes: [{"id": "red", "desc": "red circle", "bbox": [100, 80, 400, 380]}, {"id": "blue", "desc": "blue square", "bbox": [600, 620, 900, 920]}] | **Input prompt:** Replace only the exact centered text "BLUE" with "RED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br><img src="moss-image/inputs/E15_reference.png" width="250" alt="moss-image/inputs/E15_reference.png"> |
| <img src="flux3-image-klein/41/output.png" width="300" alt="flux3-image-klein/41/output.png"> | <img src="moss-image/outputs/sft_E15.png" width="300" alt="moss-image/outputs/sft_E15.png"> |
| PUP 31.73s + generation 16.09s = 47.82s (Kaggle), 512×512 | CLI wall 306.36s (Kaggle), 512×512 |
| **Strong:** Red circle upper left and blue square lower right on cream. | **Partial:** RED readable, but its ink changes from dark blue to red, contrary to exact color preservation. |

**Visual verdict (unmatched):** FLUX positions colored shapes; MOSS spells RED but changes ink color. Different task types; no matched winner.

### 42 — Unmatched capability: product layout vs price edit
**FLUX 42 vs MOSS E05 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Product still life with an amber bottle &lt;bottle&gt; on left and a clear tumbler &lt;glass&gt; on right, studio light.<br>Exact boxes: [{"id": "bottle", "desc": "amber glass bottle", "bbox": [140, 100, 850, 450]}, {"id": "glass", "desc": "clear tumbler", "bbox": [350, 580, 850, 900]}] | **Input prompt:** Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br><img src="moss-image/inputs/E05_reference.png" width="250" alt="moss-image/inputs/E05_reference.png"> |
| <img src="flux3-image-klein/42/output.png" width="300" alt="flux3-image-klein/42/output.png"> | <img src="moss-image/outputs/sft_E05.png" width="300" alt="moss-image/outputs/sft_E05.png"> |
| PUP 47.48s + generation 17.08s = 64.56s (Kaggle), 512×512 | CLI wall 305.23s (Kaggle), 512×512 |
| **Strong:** Amber bottle left and glass right in studio-style light. | **Strong:** $5.50 readable; heading and border visibly retained. |

**Visual verdict (unmatched):** FLUX bottle/glass positioning and MOSS price replacement satisfy distinct requests. No meaningful direct comparator.

### 43 — Unmatched capability: landscape spatial layout vs text edit
**FLUX 43 vs MOSS E09 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Landscape illustration with sun &lt;sun&gt; upper right, mountain &lt;peak&gt; centered, river &lt;river&gt; at bottom.<br>Exact boxes: [{"id": "sun", "desc": "golden sun", "bbox": [50, 720, 230, 900]}, {"id": "peak", "desc": "snowy mountain", "bbox": [250, 200, 750, 800]}, {"id": "river", "desc": "winding blue river", "bbox": [750, 50, 980, 950]}] | **Input prompt:** Replace only the exact centered text "sparrows" with "swallows". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br><img src="moss-image/inputs/E09_reference.png" width="250" alt="moss-image/inputs/E09_reference.png"> |
| <img src="flux3-image-klein/43/output.png" width="300" alt="flux3-image-klein/43/output.png"> | <img src="moss-image/outputs/sft_E09.png" width="300" alt="moss-image/outputs/sft_E09.png"> |
| PUP 40.49s + generation 17.08s = 57.58s (Kaggle), 512×512 | CLI wall 305.87s (Kaggle), 512×512 |
| **Strong:** Sun upper right, centered mountain and river at bottom. | **Partial:** swallows readable, but former header BIRDS OF THE GARDEN visibly corrupted. |

**Visual verdict (unmatched):** FLUX sun/mountain/river composition succeeds; MOSS changes word but corrupts header. No meaningful direct comparator.

### 44 — Text in layout generation versus text editing
**FLUX 44 vs MOSS E12 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A clean poster: exact text "HELLO WORLD" &lt;headline&gt; top center, green leaf &lt;leaf&gt; below, plain white background.<br>Exact boxes: [{"id": "headline", "desc": "exact words HELLO WORLD in large black typography", "bbox": [100, 100, 250, 900]}, {"id": "leaf", "desc": "single green leaf", "bbox": [420, 350, 800, 650]}] | **Input prompt:** Replace only the exact centered text "OPEN" with "CLOSED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br><img src="moss-image/inputs/E12_reference.png" width="250" alt="moss-image/inputs/E12_reference.png"> |
| <img src="flux3-image-klein/44/output.png" width="300" alt="flux3-image-klein/44/output.png"> | <img src="moss-image/outputs/sft_E12.png" width="300" alt="moss-image/outputs/sft_E12.png"> |
| PUP 31.64s + generation 16.07s = 47.71s (Kaggle), 512×512 | CLI wall 306.38s (Kaggle), 512×512 |
| **Strong:** HELLO WORLD appears above green leaf on white. | **Strong:** CLOSED readable, heading and controls retained visually. |

**Visual verdict (unmatched):** FLUX exact HELLO WORLD above leaf; MOSS exact CLOSED on its card. Both readable; different input and task, no matched winner.

### 45 — Unmatched capability: object ordering vs text replacement
**FLUX 45 vs MOSS E13 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** A clean diagram of three colored objects: red cube &lt;cube&gt;, yellow ball &lt;ball&gt;, green cone &lt;cone&gt; left to right.<br>Exact boxes: [{"id": "cube", "desc": "red cube", "bbox": [400, 30, 750, 300]}, {"id": "ball", "desc": "yellow ball", "bbox": [400, 365, 750, 635]}, {"id": "cone", "desc": "green cone", "bbox": [400, 700, 750, 970]}] | **Input prompt:** Replace only the exact centered text "Nova" with "Orion". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br>None (text-to-image) | **Input image:**<br><img src="moss-image/inputs/E13_reference.png" width="250" alt="moss-image/inputs/E13_reference.png"> |
| <img src="flux3-image-klein/45/output.png" width="300" alt="flux3-image-klein/45/output.png"> | <img src="moss-image/outputs/sft_E13.png" width="300" alt="moss-image/outputs/sft_E13.png"> |
| PUP 41.44s + generation 16.32s = 57.77s (Kaggle), 512×512 | CLI wall 305.82s (Kaggle), 512×512 |
| **Strong:** Red cube, yellow ball, green cone in left-to-right order. | **Strong:** Orion readable, heading and controls retained visually. |

**Visual verdict (unmatched):** FLUX colored objects arranged left to right; MOSS Orion edit readable. No meaningful direct comparator.

### 46 — Preserve existing layout while editing
**FLUX 46 vs MOSS E07 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Move red circle &lt;red&gt; to upper right. Keep blue square and label in place.<br>Exact boxes: [{"id": "red", "desc": "red circle", "from": "ref_image_0", "src_bbox": [125, 78, 428, 381], "tgt_bbox": [125, 600, 428, 903]}, {"id": "blue", "desc": "blue square", "from": "ref_image_0", "src_bbox": [611, 598, 924, 910], "tgt_bbox": [611, 598, 924, 910]}, {"id": "label", "desc": "KEEP THIS LABEL", "from": "ref_image_0", "src_bbox": [510, 25, 580, 520], "tgt_bbox": [510, 25, 580, 520]}] | **Input prompt:** Replace only the exact centered text "Quiet zone" with "Rest zone". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/46/ref_00_original.png" width="120" alt="flux3-image-klein/46/ref_00_original.png"> <img src="flux3-image-klein/46/ref_00_model.png" width="120" alt="flux3-image-klein/46/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/E07_reference.png" width="250" alt="moss-image/inputs/E07_reference.png"> |
| <img src="flux3-image-klein/46/output.png" width="300" alt="flux3-image-klein/46/output.png"> | <img src="moss-image/outputs/sft_E07.png" width="300" alt="moss-image/outputs/sft_E07.png"> |
| PUP 53.54s + generation 23.36s = 76.89s (Kaggle), 512×512 | CLI wall 307.06s (Kaggle), 512×512 |
| **Strong:** Red circle moved to top right; label and square stay in corresponding places visually. | **Strong:** Rest zone readable; heading and controls visually retained. |

**Visual verdict (unmatched):** FLUX circle moved and label/square stay; MOSS text replacement visually retains surrounding card. Different operation/input.

### 47 — Preserve surrounding content during edit
**FLUX 47 vs MOSS E08 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Recolor red circle &lt;red&gt; yellow without moving it. Keep other elements unchanged.<br>Exact boxes: [{"id": "red", "desc": "yellow circle", "from": "ref_image_0", "src_bbox": [125, 78, 428, 381], "tgt_bbox": [125, 78, 428, 381]}] | **Input prompt:** Replace only the exact centered text "15 min" with "10 min". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/47/ref_00_original.png" width="120" alt="flux3-image-klein/47/ref_00_original.png"> <img src="flux3-image-klein/47/ref_00_model.png" width="120" alt="flux3-image-klein/47/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/E08_reference.png" width="250" alt="moss-image/inputs/E08_reference.png"> |
| <img src="flux3-image-klein/47/output.png" width="300" alt="flux3-image-klein/47/output.png"> | <img src="moss-image/outputs/sft_E08.png" width="300" alt="moss-image/outputs/sft_E08.png"> |
| PUP 47.50s + generation 23.35s = 70.84s (Kaggle), 512×512 | CLI wall 306.65s (Kaggle), 512×512 |
| **Strong:** Circle yellow in original location, label and square retained visually. | **Strong:** 10 min readable; heading and controls visually retained. |

**Visual verdict (unmatched):** FLUX circle recolored without moving; MOSS 10 min readable. Different tasks, no matched winner.

### 48 — Localized edit with surrounding preservation
**FLUX 48 vs MOSS E03 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Remove blue square &lt;blue&gt;; restore the plain cream background in that area.<br>Exact boxes: [{"id": "blue", "desc": "blue square", "from": "ref_image_0", "src_bbox": [611, 598, 924, 910], "tgt_bbox": null}] | **Input prompt:** Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/48/ref_00_original.png" width="120" alt="flux3-image-klein/48/ref_00_original.png"> <img src="flux3-image-klein/48/ref_00_model.png" width="120" alt="flux3-image-klein/48/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/E03_reference.png" width="250" alt="moss-image/inputs/E03_reference.png"> |
| <img src="flux3-image-klein/48/output.png" width="300" alt="flux3-image-klein/48/output.png"> | <img src="moss-image/outputs/sft_E03.png" width="300" alt="moss-image/outputs/sft_E03.png"> |
| PUP 33.72s + generation 22.40s = 56.11s (Kaggle), 512×512 | CLI wall 305.73s (Kaggle), 512×512 |
| **Strong:** Blue square removed and cream background restored visually. | **Failed:** Target 128 ms absent from center; header lettering corrupted. |

**Visual verdict (unmatched):** FLUX square removed; MOSS target missing and header corrupt. Different tasks, not a matched winner.

### 49 — Preserve surrounding content during edit
**FLUX 49 vs MOSS E06 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Add a green triangle &lt;triangle&gt; at bottom left, preserve red circle and blue square.<br>Exact boxes: [{"id": "triangle", "desc": "green triangle", "from": "target", "src_bbox": null, "tgt_bbox": [640, 80, 900, 380]}, {"id": "red", "desc": "red circle", "from": "ref_image_0", "src_bbox": [125, 78, 428, 381], "tgt_bbox": [125, 78, 428, 381]}, {"id": "blue", "desc": "blue square", "from": "ref_image_0", "src_bbox": [611, 598, 924, 910], "tgt_bbox": [611, 598, 924, 910]}] | **Input prompt:** Replace only the exact centered text "MIRA SEN" with "MIRA DAS". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/49/ref_00_original.png" width="120" alt="flux3-image-klein/49/ref_00_original.png"> <img src="flux3-image-klein/49/ref_00_model.png" width="120" alt="flux3-image-klein/49/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/E06_reference.png" width="250" alt="moss-image/inputs/E06_reference.png"> |
| <img src="flux3-image-klein/49/output.png" width="300" alt="flux3-image-klein/49/output.png"> | <img src="moss-image/outputs/sft_E06.png" width="300" alt="moss-image/outputs/sft_E06.png"> |
| PUP 61.50s + generation 24.13s = 85.63s (Kaggle), 512×512 | CLI wall 305.93s (Kaggle), 512×512 |
| **Strong:** Green triangle added bottom left; circle, square and label recognizable. | **Partial:** MIRA DAS readable but FICTIONAL AUTHOR header visibly corrupted. |

**Visual verdict (unmatched):** FLUX triangle added and original shapes retained; MOSS target text changed but header corrupted. Different tasks, not matched.

### 50 — Preserve layout during targeted change
**FLUX 50 vs MOSS E14 — different tasks; illustrative side-by-side only.**

| FLUX.3 Image Klein | MOSS Image SFT |
|---|---|
| **Input prompt:** Move blue square &lt;blue&gt; to upper right, make it orange, keep label unchanged.<br>Exact boxes: [{"id": "blue", "desc": "orange square", "from": "ref_image_0", "src_bbox": [611, 598, 924, 910], "tgt_bbox": [125, 600, 428, 903]}, {"id": "label", "desc": "KEEP THIS LABEL", "from": "ref_image_0", "src_bbox": [510, 25, 580, 520], "tgt_bbox": [510, 25, 580, 520]}] | **Input prompt:** Replace only the exact centered text "8:30" with "9:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. |
| **Input image(s):**<br><img src="flux3-image-klein/50/ref_00_original.png" width="120" alt="flux3-image-klein/50/ref_00_original.png"> <img src="flux3-image-klein/50/ref_00_model.png" width="120" alt="flux3-image-klein/50/ref_00_model.png"> | **Input image:**<br><img src="moss-image/inputs/E14_reference.png" width="250" alt="moss-image/inputs/E14_reference.png"> |
| <img src="flux3-image-klein/50/output.png" width="300" alt="flux3-image-klein/50/output.png"> | <img src="moss-image/outputs/sft_E14.png" width="300" alt="moss-image/outputs/sft_E14.png"> |
| PUP 40.50s + generation 23.10s = 63.60s (Kaggle), 512×512 | CLI wall 305.61s (Kaggle), 512×512 |
| **Strong:** Orange square moved top right; circle and label retained visually. | **Strong:** 9:45 readable, heading and controls retained visually. |

**Visual verdict (unmatched):** FLUX square moved/recolored; MOSS time text changed, controls visually retained. Different operations, no direct matched winner.

## Interpretation across all 50 comparison rows

The 12 truly matched rows retain the prior 7 FLUX / 2 MOSS SFT / 3 ties. The subsequent 38 rows are not scored as head-to-head wins because the input/request differs. The observed outputs suggest FLUX is strong at count, native object edits, multi-reference and spatial layouts, while MOSS SFT produced credible text-to-image subjects and a number of successful HQ text edits. MOSS img2img at strength 0.55 often stays too close to flat synthetic references. FLUX style changes sometimes remain too photographic. Neither result proves overall superiority or pixel-exact editing; a matched benchmark is necessary.
