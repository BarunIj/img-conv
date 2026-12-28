# FLUX.3 Image Klein vs MOSS Image — benchmark comparison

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


## All remaining 38 + 38 cases — inline comparison by capability

The cases below are all the remaining outputs from both benchmarks. **Not paired:** prompts or reference bytes differ. The rows are grouped by comparable capabilities, not matched one-to-one; no unfair pairwise winner. Each actual output was reviewed in contact sheets and selected text/layout inputs inspected. Ratings are qualitative: Strong = visibly fulfills main instructions, Partial = recognizable partial success or uncertain exact preservation, Failed = material requested change absent. These are not pixel-perfect or OCR scores and do not establish statistically controlled model superiority.

The source/model reference images are both shown where available. All links use the already-published original evidence. FLUX prompt and graph timing are shown separately; MOSS CLI wall time includes loading/writing.

## Category A — additional text-to-image (8 each)

Both produce recognizable high-detail photo and illustration subjects and coherent typography. Different prompts prevent a winner; FLUX menu has all three strings while MOSS poster has both requested strings.

### FLUX — additional text-to-image

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **13** — A red ceramic mug on a wooden table beside a small green plant, soft morning window light, realistic product photography. | None (text-only) | <img src="flux3-image-klein/13/output.png" width="220" alt="flux3-image-klein/13/output.png"> | PUP 37.74s + gen 16.20s = 53.94s; Kaggle; 512×512<br>**Strong:** Red mug, wood table, plant and soft window light all clearly present. |
| **14** — Portrait photograph of an adult woman with shoulder-length dark hair wearing a teal jacket, seated beside a window, soft daylight, neutral room background. | None (text-only) | <img src="flux3-image-klein/14/output.png" width="220" alt="flux3-image-klein/14/output.png"> | PUP 33.43s + gen 16.07s = 49.51s; Kaggle; 512×512<br>**Strong:** Teal jacket, window-lit adult portrait and neutral room all visible. |
| **15** — A golden retriever puppy sitting on a quiet grassy path at sunrise, full body, natural outdoor photography. | None (text-only) | <img src="flux3-image-klein/15/output.png" width="220" alt="flux3-image-klein/15/output.png"> | PUP 42.69s + gen 16.22s = 58.91s; Kaggle; 512×512<br>**Strong:** Full puppy sitting on grassy path at sunrise. |
| **16** — A red bicycle leaning against a white brick wall with one blue flowerpot nearby, clean photographic composition. | None (text-only) | <img src="flux3-image-klein/16/output.png" width="220" alt="flux3-image-klein/16/output.png"> | PUP 38.54s + gen 16.25s = 54.79s; Kaggle; 512×512<br>**Strong:** Red bike, white bricks, exactly one blue flowerpot. |
| **17** — A detailed watercolor of a quiet lakeside village backed by snowy mountains, paper texture, soft pastel tones. | None (text-only) | <img src="flux3-image-klein/17/output.png" width="220" alt="flux3-image-klein/17/output.png"> | PUP 41.44s + gen 16.27s = 57.71s; Kaggle; 512×512<br>**Strong:** Watercolor-like village, lake and snowy mountains with soft palette. |
| **18** — A clean cafe menu poster reading exactly "MORNING BREW" at top, "Espresso $3.00" and "Flat White $4.50" below, cream paper, dark blue type, no other text. | None (text-only) | <img src="flux3-image-klein/18/output.png" width="220" alt="flux3-image-klein/18/output.png"> | PUP 19.35s + gen 19.08s = 38.44s; Kaggle; 512×768<br>**Strong:** All three requested text strings readable; no obvious added text. |
| **19** — An architectural photograph of a sunlit modern library, warm oak shelves, a geometric skylight, strong depth and symmetry. | None (text-only) | <img src="flux3-image-klein/19/output.png" width="220" alt="flux3-image-klein/19/output.png"> | PUP 49.75s + gen 17.08s = 66.83s; Kaggle; 512×512<br>**Strong:** Symmetric oak library and geometric skylight clear. |
| **20** — A blue silk scarf folded neatly on a plain white tabletop, studio product photo. | None (text-only) | <img src="flux3-image-klein/20/output.png" width="220" alt="flux3-image-klein/20/output.png"> | PUP 29.36s + gen 16.08s = 45.44s; Kaggle; 512×512<br>**Strong:** Folded blue scarf on white tabletop; silk-like sheen. |

### MOSS SFT — additional text-to-image

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **T13** — Portrait photograph of a woman with curly hair wearing a green jacket in soft window light | None (text-only) | <img src="moss-image/outputs/sft_T13.png" width="220" alt="moss-image/outputs/sft_T13.png"> | CLI wall 131.87s; Kaggle; 512×512<br>**Strong:** Curly hair, green jacket and soft side window light clear. |
| **T14** — A brass compass beside an antique map on a walnut desk | None (text-only) | <img src="moss-image/outputs/sft_T14.png" width="220" alt="moss-image/outputs/sft_T14.png"> | CLI wall 130.65s; Kaggle; 512×512<br>**Strong:** Brass compass and antique map on dark wooden desk. |
| **T15** — An empty modern library with sweeping wooden staircases and natural light | None (text-only) | <img src="moss-image/outputs/sft_T15.png" width="220" alt="moss-image/outputs/sft_T15.png"> | CLI wall 130.68s; Kaggle; 512×512<br>**Strong:** Empty modern wood library with sweeping stairs and natural light. |
| **T16** — A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet | None (text-only) | <img src="moss-image/outputs/sft_T16.png" width="220" alt="moss-image/outputs/sft_T16.png"> | CLI wall 130.75s; Kaggle; 512×512<br>**Strong:** Exactly two astronauts on rocky moon-like ground beneath planet. |
| **T17** — A white porcelain teapot and two cups on a blue linen cloth | None (text-only) | <img src="moss-image/outputs/sft_T17.png" width="220" alt="moss-image/outputs/sft_T17.png"> | CLI wall 131.37s; Kaggle; 512×512<br>**Strong:** White teapot and two cups on blue cloth. |
| **T18** — A watercolor painting of a rainy old city alley with umbrellas | None (text-only) | <img src="moss-image/outputs/sft_T18.png" width="220" alt="moss-image/outputs/sft_T18.png"> | CLI wall 130.71s; Kaggle; 512×512<br>**Strong:** Rainy alley, umbrellas and watercolor style. |
| **T19** — A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY" | None (text-only) | <img src="moss-image/outputs/sft_T19.png" width="220" alt="moss-image/outputs/sft_T19.png"> | CLI wall 131.73s; Kaggle; 512×512<br>**Strong:** Exact NIGHT GARDEN / OPEN SATURDAY lettering visible. |
| **T20** — A colorful tropical fruit market with pineapples, mangoes and baskets of oranges | None (text-only) | <img src="moss-image/outputs/sft_T20.png" width="220" alt="moss-image/outputs/sft_T20.png"> | CLI wall 131.05s; Kaggle; 512×512<br>**Strong:** Pineapples, mangoes and oranges displayed in market. |

## Category B — visual edits and style transformations

FLUX native reference editing visibly changes requested object colors, removes/adds objects and preserves broad composition; some style transformations remain too photographic. MOSS img2img at strength 0.55 tends to retain its simple synthetic source geometry; color changes sometimes work, but several requested style/realism transformations do not. This is only a qualitative contrast because original source complexity, pipelines and requests differ.

### FLUX — object and scene edits

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **21** — Change only the red ceramic mug to cobalt blue. Preserve the wooden table, small green plant, composition and natural morning lighting. | <img src="flux3-image-klein/21/ref_00_original.png" width="110" alt="flux3-image-klein/21/ref_00_original.png"> <img src="flux3-image-klein/21/ref_00_model.png" width="110" alt="flux3-image-klein/21/ref_00_model.png"> | <img src="flux3-image-klein/21/output.png" width="220" alt="flux3-image-klein/21/output.png"> | PUP 32.55s + gen 25.09s = 57.64s; Kaggle; 512×512<br>**Strong:** Mug is cobalt blue; plant, composition and wood visually consistent. |
| **22** — Make the tiger white. | <img src="flux3-image-klein/22/ref_00_original.png" width="110" alt="flux3-image-klein/22/ref_00_original.png"> <img src="flux3-image-klein/22/ref_00_model.png" width="110" alt="flux3-image-klein/22/ref_00_model.png"> | <img src="flux3-image-klein/22/output.png" width="220" alt="flux3-image-klein/22/output.png"> | PUP 37.44s + gen 24.09s = 61.53s; Kaggle; 512×512<br>**Strong:** Tiger is white with black stripes, forest scene recognizable. |
| **23** — Remove the lion. | <img src="flux3-image-klein/23/ref_00_original.png" width="110" alt="flux3-image-klein/23/ref_00_original.png"> <img src="flux3-image-klein/23/ref_00_model.png" width="110" alt="flux3-image-klein/23/ref_00_model.png"> | <img src="flux3-image-klein/23/output.png" width="220" alt="flux3-image-klein/23/output.png"> | PUP 37.44s + gen 23.35s = 60.78s; Kaggle; 512×512<br>**Strong:** Lion removed, tiger and scene retained. |
| **24** — Add a small red balloon to the left side of the scene. Keep all existing subjects and background unchanged. | <img src="flux3-image-klein/24/ref_00_original.png" width="110" alt="flux3-image-klein/24/ref_00_original.png"> <img src="flux3-image-klein/24/ref_00_model.png" width="110" alt="flux3-image-klein/24/ref_00_model.png"> | <img src="flux3-image-klein/24/output.png" width="220" alt="flux3-image-klein/24/output.png"> | PUP 34.42s + gen 23.11s = 57.53s; Kaggle; 512×512<br>**Strong:** Small red balloon appears on left; station and lion recognizable. |
| **25** — Make it nighttime. | <img src="flux3-image-klein/25/ref_00_original.png" width="110" alt="flux3-image-klein/25/ref_00_original.png"> <img src="flux3-image-klein/25/ref_00_model.png" width="110" alt="flux3-image-klein/25/ref_00_model.png"> | <img src="flux3-image-klein/25/output.png" width="220" alt="flux3-image-klein/25/output.png"> | PUP 37.42s + gen 23.27s = 60.69s; Kaggle; 512×512<br>**Strong:** Street outside window darkened, café remains recognizable. |
| **26** — Change the teal jacket to warm mustard yellow, preserve the face, hair and background. | <img src="flux3-image-klein/26/ref_00_original.png" width="110" alt="flux3-image-klein/26/ref_00_original.png"> <img src="flux3-image-klein/26/ref_00_model.png" width="110" alt="flux3-image-klein/26/ref_00_model.png"> | <img src="flux3-image-klein/26/output.png" width="220" alt="flux3-image-klein/26/output.png"> | PUP 32.59s + gen 23.09s = 55.68s; Kaggle; 512×512<br>**Strong:** Mustard jacket, face, hair and room retained visually. |
| **27** — Put a red bandana around the puppy's neck. Keep its identity and pose. | <img src="flux3-image-klein/27/ref_00_original.png" width="110" alt="flux3-image-klein/27/ref_00_original.png"> <img src="flux3-image-klein/27/ref_00_model.png" width="110" alt="flux3-image-klein/27/ref_00_model.png"> | <img src="flux3-image-klein/27/output.png" width="220" alt="flux3-image-klein/27/output.png"> | PUP 35.41s + gen 23.10s = 58.52s; Kaggle; 512×512<br>**Strong:** Red bandana added and puppy remains recognizable. |
| **28** — Remove the blue flowerpot. Preserve the bicycle and wall. | <img src="flux3-image-klein/28/ref_00_original.png" width="110" alt="flux3-image-klein/28/ref_00_original.png"> <img src="flux3-image-klein/28/ref_00_model.png" width="110" alt="flux3-image-klein/28/ref_00_model.png"> | <img src="flux3-image-klein/28/output.png" width="220" alt="flux3-image-klein/28/output.png"> | PUP 33.47s + gen 23.13s = 56.59s; Kaggle; 512×512<br>**Strong:** Pot disappears, bike and brick wall retained. |

### FLUX — style transformations

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **31** — Turn it into watercolor. | <img src="flux3-image-klein/31/ref_00_original.png" width="110" alt="flux3-image-klein/31/ref_00_original.png"> <img src="flux3-image-klein/31/ref_00_model.png" width="110" alt="flux3-image-klein/31/ref_00_model.png"> | <img src="flux3-image-klein/31/output.png" width="220" alt="flux3-image-klein/31/output.png"> | PUP 37.47s + gen 23.10s = 60.57s; Kaggle; 512×512<br>**Partial:** Subject and composition retained, but result looks more like textured photography than distinctly watercolor. |
| **32** — Render the same scene as a soft pastel illustration, keeping subject and composition. | <img src="flux3-image-klein/32/ref_00_original.png" width="110" alt="flux3-image-klein/32/ref_00_original.png"> <img src="flux3-image-klein/32/ref_00_model.png" width="110" alt="flux3-image-klein/32/ref_00_model.png"> | <img src="flux3-image-klein/32/output.png" width="220" alt="flux3-image-klein/32/output.png"> | PUP 34.49s + gen 23.11s = 57.60s; Kaggle; 512×512<br>**Partial:** Portrait retained, but pastel illustration effect is subtle and photographic. |
| **33** — Make a cinematic black-and-white photograph from this image; preserve the pose and framing. | <img src="flux3-image-klein/33/ref_00_original.png" width="110" alt="flux3-image-klein/33/ref_00_original.png"> <img src="flux3-image-klein/33/ref_00_model.png" width="110" alt="flux3-image-klein/33/ref_00_model.png"> | <img src="flux3-image-klein/33/output.png" width="220" alt="flux3-image-klein/33/output.png"> | PUP 34.46s + gen 23.09s = 57.55s; Kaggle; 512×512<br>**Strong:** Black-and-white and same pose/framing recognizable. |
| **34** — Re-render this library as a warm 3D architectural miniature; keep the spatial layout. | <img src="flux3-image-klein/34/ref_00_original.png" width="110" alt="flux3-image-klein/34/ref_00_original.png"> <img src="flux3-image-klein/34/ref_00_model.png" width="110" alt="flux3-image-klein/34/ref_00_model.png"> | <img src="flux3-image-klein/34/output.png" width="220" alt="flux3-image-klein/34/output.png"> | PUP 34.47s + gen 23.08s = 57.55s; Kaggle; 512×512<br>**Partial:** Library spatial layout retained; miniature treatment not clearly distinguishable from architectural photo. |
| **35** — Reimagine the same mountain scene as a vintage travel poster without text. | <img src="flux3-image-klein/35/ref_00_original.png" width="110" alt="flux3-image-klein/35/ref_00_original.png"> <img src="flux3-image-klein/35/ref_00_model.png" width="110" alt="flux3-image-klein/35/ref_00_model.png"> | <img src="flux3-image-klein/35/output.png" width="220" alt="flux3-image-klein/35/output.png"> | PUP 35.62s + gen 22.39s = 58.01s; Kaggle; 512×512<br>**Partial:** Mountain recognizable; vintage poster effect is subtle, with predominantly photographic texture. |

### MOSS SFT — image-to-image

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **I01** — A realistic blue ceramic mug on a wooden table, preserve the mug and table positions | <img src="moss-image/inputs/mug.png" width="200" alt="moss-image/inputs/mug.png"> | <img src="moss-image/outputs/sft_I01.png" width="220" alt="moss-image/outputs/sft_I01.png"> | CLI wall 95.42s; Kaggle; 512×512<br>**Failed:** Mug stays red, not blue; source flat style remains. |
| **I02** — A red ceramic mug in a watercolor illustration, preserve the original composition | <img src="moss-image/inputs/mug.png" width="200" alt="moss-image/inputs/mug.png"> | <img src="moss-image/outputs/sft_I02.png" width="220" alt="moss-image/outputs/sft_I02.png"> | CLI wall 96.31s; Kaggle; 512×512<br>**Partial:** Red mug and arrangement retained, but watercolor style not convincingly achieved. |
| **I03** — A matte white mug beside a small plant, bright morning window light | <img src="moss-image/inputs/mug.png" width="200" alt="moss-image/inputs/mug.png"> | <img src="moss-image/outputs/sft_I03.png" width="220" alt="moss-image/outputs/sft_I03.png"> | CLI wall 95.82s; Kaggle; 512×512<br>**Failed:** Mug remains red/brown, not white; flat source style remains. |
| **I04** — A sleek bright yellow sports car on a grey road, preserve side profile and road layout | <img src="moss-image/inputs/car.png" width="200" alt="moss-image/inputs/car.png"> | <img src="moss-image/outputs/sft_I04.png" width="220" alt="moss-image/outputs/sft_I04.png"> | CLI wall 96.01s; Kaggle; 512×512<br>**Partial:** Yellow color applied and layout kept, but car still flat schematic rather than realistic sleek car. |
| **I05** — A vintage dark green sports car on the same road, preserve composition | <img src="moss-image/inputs/car.png" width="200" alt="moss-image/inputs/car.png"> | <img src="moss-image/outputs/sft_I05.png" width="220" alt="moss-image/outputs/sft_I05.png"> | CLI wall 96.89s; Kaggle; 512×512<br>**Failed:** Car remains red/orange, not dark green; vintage styling absent. |
| **I06** — A detailed pencil sketch of a red sports car on the same road | <img src="moss-image/inputs/car.png" width="200" alt="moss-image/inputs/car.png"> | <img src="moss-image/outputs/sft_I06.png" width="220" alt="moss-image/outputs/sft_I06.png"> | CLI wall 96.29s; Kaggle; 512×512<br>**Failed:** Still flat colored car, not a pencil sketch. |
| **I07** — A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees | <img src="moss-image/inputs/mountain.png" width="200" alt="moss-image/inputs/mountain.png"> | <img src="moss-image/outputs/sft_I07.png" width="220" alt="moss-image/outputs/sft_I07.png"> | CLI wall 97.25s; Kaggle; 512×512<br>**Partial:** Snow cap and geometry preserved, but sunset lighting absent. |
| **I08** — A misty green mountain landscape in spring, preserve the scene geometry | <img src="moss-image/inputs/mountain.png" width="200" alt="moss-image/inputs/mountain.png"> | <img src="moss-image/outputs/sft_I08.png" width="220" alt="moss-image/outputs/sft_I08.png"> | CLI wall 97.66s; Kaggle; 512×512<br>**Partial:** Mountains become greener; misty spring transformation not clear, flat style retained. |
| **I09** — A vivid watercolor rendering of the mountain and forest scene | <img src="moss-image/inputs/mountain.png" width="200" alt="moss-image/inputs/mountain.png"> | <img src="moss-image/outputs/sft_I09.png" width="220" alt="moss-image/outputs/sft_I09.png"> | CLI wall 97.10s; Kaggle; 512×512<br>**Failed:** Mountain geometry preserved but no convincing vivid watercolor texture. |
| **I10** — A photorealistic white cottage with a red roof, preserve building geometry and path | <img src="moss-image/inputs/house.png" width="200" alt="moss-image/inputs/house.png"> | <img src="moss-image/outputs/sft_I10.png" width="220" alt="moss-image/outputs/sft_I10.png"> | CLI wall 97.69s; Kaggle; 512×512<br>**Partial:** White cottage and red roof retained but no photorealistic transformation. |
| **I11** — A cozy cottage at nighttime with warm lit windows and a starry sky | <img src="moss-image/inputs/house.png" width="200" alt="moss-image/inputs/house.png"> | <img src="moss-image/outputs/sft_I11.png" width="220" alt="moss-image/outputs/sft_I11.png"> | CLI wall 96.94s; Kaggle; 512×512<br>**Partial:** Windows become warm-toned, but sky stays pale without stars/night. |
| **I12** — An architectural watercolor cottage, same roof, door, windows and path | <img src="moss-image/inputs/house.png" width="200" alt="moss-image/inputs/house.png"> | <img src="moss-image/outputs/sft_I12.png" width="220" alt="moss-image/outputs/sft_I12.png"> | CLI wall 95.82s; Kaggle; 512×512<br>**Failed:** Geometry retained, no convincing architectural watercolor treatment. |
| **I13** — A blue sphere beside a golden cube on a wooden desk, preserve object placement | <img src="moss-image/inputs/shapes.png" width="200" alt="moss-image/inputs/shapes.png"> | <img src="moss-image/outputs/sft_I13.png" width="220" alt="moss-image/outputs/sft_I13.png"> | CLI wall 96.74s; Kaggle; 512×512<br>**Partial:** Blue circle and yellow square retained, but 3D sphere/cube and wooden desk texture not clear. |
| **I14** — A silver metallic sphere and a red cube in studio lighting, same composition | <img src="moss-image/inputs/shapes.png" width="200" alt="moss-image/inputs/shapes.png"> | <img src="moss-image/outputs/sft_I14.png" width="220" alt="moss-image/outputs/sft_I14.png"> | CLI wall 96.18s; Kaggle; 512×512<br>**Partial:** Gray circle and red square appear, without convincing metallic sphere/cube or studio lighting. |
| **I15** — A claymation sphere and cube on the same table with soft shadows | <img src="moss-image/inputs/shapes.png" width="200" alt="moss-image/inputs/shapes.png"> | <img src="moss-image/outputs/sft_I15.png" width="220" alt="moss-image/outputs/sft_I15.png"> | CLI wall 96.83s; Kaggle; 512×512<br>**Failed:** Shapes retained but no obvious claymation or dimensional soft shadows. |

## Category C — precise text edits

Both successfully replace some target strings. FLUX 29 and 30 retain readable neighboring text but layout shifts remain; MOSS HQ commonly replaces the center target while several cases corrupt headings, omit target or change the target ink color. The fixtures and surrounding text differ, including the two shared replacement themes A7X-25 → A7X-29 and 19:30 → 19:45, so this is not a controlled text-edit shootout.

### FLUX — precise instruction edits

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **29** — Replace only the exact text "A7X-25" with "A7X-29" in the large upper ID. Leave the lower Reference A7X-25 unchanged. | <img src="flux3-image-klein/29/ref_00_original.png" width="110" alt="flux3-image-klein/29/ref_00_original.png"> <img src="flux3-image-klein/29/ref_00_model.png" width="110" alt="flux3-image-klein/29/ref_00_model.png"> | <img src="flux3-image-klein/29/output.png" width="220" alt="flux3-image-klein/29/output.png"> | PUP 34.50s + gen 21.09s = 55.59s; Kaggle; 512×512<br>**Partial:** Target A7X-29 and lower A7X-25 are both readable; text/heading positioning shifts somewhat relative to reference. Not exact preservation. |
| **30** — Replace only "19:30" with "19:45", leave every other word and position unchanged. | <img src="flux3-image-klein/30/ref_00_original.png" width="110" alt="flux3-image-klein/30/ref_00_original.png"> <img src="flux3-image-klein/30/ref_00_model.png" width="110" alt="flux3-image-klein/30/ref_00_model.png"> | <img src="flux3-image-klein/30/output.png" width="220" alt="flux3-image-klein/30/output.png"> | PUP 30.53s + gen 23.16s = 53.69s; Kaggle; 512×512<br>**Partial:** 19:45 and other text visible; layout and font spacing not demonstrated pixel-identical. |

### MOSS SFT — HQ text edits

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **E01** — Replace only the exact centered text "REJOAN" with "MOJAM". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E01_reference.png" width="200" alt="moss-image/inputs/E01_reference.png"> | <img src="moss-image/outputs/sft_E01.png" width="220" alt="moss-image/outputs/sft_E01.png"> | CLI wall 307.32s; Kaggle; 512×512<br>**Strong:** MOJAM readable; header, border and control text visually intact. |
| **E02** — Replace only the exact centered text "A7X-25" with "A7X-29". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E02_reference.png" width="200" alt="moss-image/inputs/E02_reference.png"> | <img src="moss-image/outputs/sft_E02.png" width="220" alt="moss-image/outputs/sft_E02.png"> | CLI wall 305.43s; Kaggle; 512×512<br>**Strong:** A7X-29 readable and control text/header recognizable. |
| **E03** — Replace only the exact centered text "126 ms" with "128 ms". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E03_reference.png" width="200" alt="moss-image/inputs/E03_reference.png"> | <img src="moss-image/outputs/sft_E03.png" width="220" alt="moss-image/outputs/sft_E03.png"> | CLI wall 305.73s; Kaggle; 512×512<br>**Failed:** Target 128 ms absent from center; header lettering corrupted. |
| **E04** — Replace only the exact centered text "19:30" with "19:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E04_reference.png" width="200" alt="moss-image/inputs/E04_reference.png"> | <img src="moss-image/outputs/sft_E04.png" width="220" alt="moss-image/outputs/sft_E04.png"> | CLI wall 306.16s; Kaggle; 512×512<br>**Strong:** 19:45 readable; surrounding control text/heading visually intact. |
| **E05** — Replace only the exact centered text "$4.50" with "$5.50". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E05_reference.png" width="200" alt="moss-image/inputs/E05_reference.png"> | <img src="moss-image/outputs/sft_E05.png" width="220" alt="moss-image/outputs/sft_E05.png"> | CLI wall 305.23s; Kaggle; 512×512<br>**Strong:** $5.50 readable; heading and border visibly retained. |
| **E06** — Replace only the exact centered text "MIRA SEN" with "MIRA DAS". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E06_reference.png" width="200" alt="moss-image/inputs/E06_reference.png"> | <img src="moss-image/outputs/sft_E06.png" width="220" alt="moss-image/outputs/sft_E06.png"> | CLI wall 305.93s; Kaggle; 512×512<br>**Partial:** MIRA DAS readable but FICTIONAL AUTHOR header visibly corrupted. |
| **E07** — Replace only the exact centered text "Quiet zone" with "Rest zone". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E07_reference.png" width="200" alt="moss-image/inputs/E07_reference.png"> | <img src="moss-image/outputs/sft_E07.png" width="220" alt="moss-image/outputs/sft_E07.png"> | CLI wall 307.06s; Kaggle; 512×512<br>**Strong:** Rest zone readable; heading and controls visually retained. |
| **E08** — Replace only the exact centered text "15 min" with "10 min". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E08_reference.png" width="200" alt="moss-image/inputs/E08_reference.png"> | <img src="moss-image/outputs/sft_E08.png" width="220" alt="moss-image/outputs/sft_E08.png"> | CLI wall 306.65s; Kaggle; 512×512<br>**Strong:** 10 min readable; heading and controls visually retained. |
| **E09** — Replace only the exact centered text "sparrows" with "swallows". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E09_reference.png" width="200" alt="moss-image/inputs/E09_reference.png"> | <img src="moss-image/outputs/sft_E09.png" width="220" alt="moss-image/outputs/sft_E09.png"> | CLI wall 305.87s; Kaggle; 512×512<br>**Partial:** swallows readable, but former header BIRDS OF THE GARDEN visibly corrupted. |
| **E10** — Replace only the exact centered text "Volume One" with "Volume Two". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E10_reference.png" width="200" alt="moss-image/inputs/E10_reference.png"> | <img src="moss-image/outputs/sft_E10.png" width="220" alt="moss-image/outputs/sft_E10.png"> | CLI wall 306.27s; Kaggle; 512×512<br>**Strong:** Volume Two readable, heading and controls retained visually. |
| **E11** — Replace only the exact centered text "ZX-731" with "ZX-738". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E11_reference.png" width="200" alt="moss-image/inputs/E11_reference.png"> | <img src="moss-image/outputs/sft_E11.png" width="220" alt="moss-image/outputs/sft_E11.png"> | CLI wall 306.64s; Kaggle; 512×512<br>**Strong:** ZX-738 readable, heading and controls retained visually. |
| **E12** — Replace only the exact centered text "OPEN" with "CLOSED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E12_reference.png" width="200" alt="moss-image/inputs/E12_reference.png"> | <img src="moss-image/outputs/sft_E12.png" width="220" alt="moss-image/outputs/sft_E12.png"> | CLI wall 306.38s; Kaggle; 512×512<br>**Strong:** CLOSED readable, heading and controls retained visually. |
| **E13** — Replace only the exact centered text "Nova" with "Orion". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E13_reference.png" width="200" alt="moss-image/inputs/E13_reference.png"> | <img src="moss-image/outputs/sft_E13.png" width="220" alt="moss-image/outputs/sft_E13.png"> | CLI wall 305.82s; Kaggle; 512×512<br>**Strong:** Orion readable, heading and controls retained visually. |
| **E14** — Replace only the exact centered text "8:30" with "9:45". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E14_reference.png" width="200" alt="moss-image/inputs/E14_reference.png"> | <img src="moss-image/outputs/sft_E14.png" width="220" alt="moss-image/outputs/sft_E14.png"> | CLI wall 305.61s; Kaggle; 512×512<br>**Strong:** 9:45 readable, heading and controls retained visually. |
| **E15** — Replace only the exact centered text "BLUE" with "RED". Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged. | <img src="moss-image/inputs/E15_reference.png" width="200" alt="moss-image/inputs/E15_reference.png"> | <img src="moss-image/outputs/sft_E15.png" width="220" alt="moss-image/outputs/sft_E15.png"> | CLI wall 306.36s; Kaggle; 512×512<br>**Partial:** RED readable, but its ink changes from dark blue to red, contrary to exact color preservation. |

## Category D — multi-reference and bounding-box layout

FLUX shows strong visible layout adherence including a ten-icon grid and object relocation/recoloring. MOSS did not run corresponding multi-reference/bbox cases; its comparative ability is untested, not failed.

### FLUX — multi-reference

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **36** — Combine the product mug from the first reference with the blue silk scarf in the second. Create a natural studio still life. | <img src="flux3-image-klein/36/ref_00_original.png" width="110" alt="flux3-image-klein/36/ref_00_original.png"> <img src="flux3-image-klein/36/ref_00_model.png" width="110" alt="flux3-image-klein/36/ref_00_model.png"><br><img src="flux3-image-klein/36/ref_01_original.png" width="110" alt="flux3-image-klein/36/ref_01_original.png"> <img src="flux3-image-klein/36/ref_01_model.png" width="110" alt="flux3-image-klein/36/ref_01_model.png"> | <img src="flux3-image-klein/36/output.png" width="220" alt="flux3-image-klein/36/output.png"> | PUP 35.48s + gen 30.12s = 65.61s; Kaggle; 512×512<br>**Strong:** Both red mug and blue scarf recognizable together. |
| **37** — Place the puppy from the first reference next to the red bicycle in the second, outdoors on a quiet path. | <img src="flux3-image-klein/37/ref_00_original.png" width="110" alt="flux3-image-klein/37/ref_00_original.png"> <img src="flux3-image-klein/37/ref_00_model.png" width="110" alt="flux3-image-klein/37/ref_00_model.png"><br><img src="flux3-image-klein/37/ref_01_original.png" width="110" alt="flux3-image-klein/37/ref_01_original.png"> <img src="flux3-image-klein/37/ref_01_model.png" width="110" alt="flux3-image-klein/37/ref_01_model.png"> | <img src="flux3-image-klein/37/output.png" width="220" alt="flux3-image-klein/37/output.png"> | PUP 37.53s + gen 30.24s = 67.76s; Kaggle; 512×512<br>**Partial:** Puppy and bicycle visible together outdoors; flowerpot/wall context carried over and path composition changed. |
| **38** — Use the person from image one, scarf from image two, and library environment from image three. Create a full portrait in the library. | <img src="flux3-image-klein/38/ref_00_original.png" width="110" alt="flux3-image-klein/38/ref_00_original.png"> <img src="flux3-image-klein/38/ref_00_model.png" width="110" alt="flux3-image-klein/38/ref_00_model.png"><br><img src="flux3-image-klein/38/ref_01_original.png" width="110" alt="flux3-image-klein/38/ref_01_original.png"> <img src="flux3-image-klein/38/ref_01_model.png" width="110" alt="flux3-image-klein/38/ref_01_model.png"><br><img src="flux3-image-klein/38/ref_02_original.png" width="110" alt="flux3-image-klein/38/ref_02_original.png"> <img src="flux3-image-klein/38/ref_02_model.png" width="110" alt="flux3-image-klein/38/ref_02_model.png"> | <img src="flux3-image-klein/38/output.png" width="220" alt="flux3-image-klein/38/output.png"> | PUP 37.49s + gen 24.10s = 61.59s; Kaggle; 512×512<br>**Partial:** Person, scarf and library recognizable; lower legs cropped, so full portrait request not fully met. |
| **39** — Arrange the first four reference icons in a 2 by 2 grid in attachment order, exactly one of each. | <img src="flux3-image-klein/39/ref_00_original.png" width="110" alt="flux3-image-klein/39/ref_00_original.png"> <img src="flux3-image-klein/39/ref_00_model.png" width="110" alt="flux3-image-klein/39/ref_00_model.png"><br><img src="flux3-image-klein/39/ref_01_original.png" width="110" alt="flux3-image-klein/39/ref_01_original.png"> <img src="flux3-image-klein/39/ref_01_model.png" width="110" alt="flux3-image-klein/39/ref_01_model.png"><br><img src="flux3-image-klein/39/ref_02_original.png" width="110" alt="flux3-image-klein/39/ref_02_original.png"> <img src="flux3-image-klein/39/ref_02_model.png" width="110" alt="flux3-image-klein/39/ref_02_model.png"><br><img src="flux3-image-klein/39/ref_03_original.png" width="110" alt="flux3-image-klein/39/ref_03_original.png"> <img src="flux3-image-klein/39/ref_03_model.png" width="110" alt="flux3-image-klein/39/ref_03_model.png"> | <img src="flux3-image-klein/39/output.png" width="220" alt="flux3-image-klein/39/output.png"> | PUP 32.44s + gen 23.10s = 55.54s; Kaggle; 512×512<br>**Strong:** Four shapes arranged in correct 2×2 order. |
| **40** — Make a clean two-row grid of ten separate icons, in attachment order left to right. Preserve each reference color and shape. No extra icons or words. | <img src="flux3-image-klein/40/ref_00_original.png" width="110" alt="flux3-image-klein/40/ref_00_original.png"> <img src="flux3-image-klein/40/ref_00_model.png" width="110" alt="flux3-image-klein/40/ref_00_model.png"><br><img src="flux3-image-klein/40/ref_01_original.png" width="110" alt="flux3-image-klein/40/ref_01_original.png"> <img src="flux3-image-klein/40/ref_01_model.png" width="110" alt="flux3-image-klein/40/ref_01_model.png"><br><img src="flux3-image-klein/40/ref_02_original.png" width="110" alt="flux3-image-klein/40/ref_02_original.png"> <img src="flux3-image-klein/40/ref_02_model.png" width="110" alt="flux3-image-klein/40/ref_02_model.png"><br><img src="flux3-image-klein/40/ref_03_original.png" width="110" alt="flux3-image-klein/40/ref_03_original.png"> <img src="flux3-image-klein/40/ref_03_model.png" width="110" alt="flux3-image-klein/40/ref_03_model.png"><br><img src="flux3-image-klein/40/ref_04_original.png" width="110" alt="flux3-image-klein/40/ref_04_original.png"> <img src="flux3-image-klein/40/ref_04_model.png" width="110" alt="flux3-image-klein/40/ref_04_model.png"><br><img src="flux3-image-klein/40/ref_05_original.png" width="110" alt="flux3-image-klein/40/ref_05_original.png"> <img src="flux3-image-klein/40/ref_05_model.png" width="110" alt="flux3-image-klein/40/ref_05_model.png"><br><img src="flux3-image-klein/40/ref_06_original.png" width="110" alt="flux3-image-klein/40/ref_06_original.png"> <img src="flux3-image-klein/40/ref_06_model.png" width="110" alt="flux3-image-klein/40/ref_06_model.png"><br><img src="flux3-image-klein/40/ref_07_original.png" width="110" alt="flux3-image-klein/40/ref_07_original.png"> <img src="flux3-image-klein/40/ref_07_model.png" width="110" alt="flux3-image-klein/40/ref_07_model.png"><br><img src="flux3-image-klein/40/ref_08_original.png" width="110" alt="flux3-image-klein/40/ref_08_original.png"> <img src="flux3-image-klein/40/ref_08_model.png" width="110" alt="flux3-image-klein/40/ref_08_model.png"><br><img src="flux3-image-klein/40/ref_09_original.png" width="110" alt="flux3-image-klein/40/ref_09_original.png"> <img src="flux3-image-klein/40/ref_09_model.png" width="110" alt="flux3-image-klein/40/ref_09_model.png"> | <img src="flux3-image-klein/40/output.png" width="220" alt="flux3-image-klein/40/output.png"> | PUP 34.65s + gen 26.12s = 60.77s; Kaggle; 512×512<br>**Strong:** Ten icons in two rows, correct apparent shape/color order; no extra words. |

### FLUX — layout generation

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **41** — A minimalist graphic poster with red circle &lt;red&gt; upper left and blue square &lt;blue&gt; lower right on cream paper.<br>Boxes: [{"id": "red", "desc": "red circle", "bbox": [100, 80, 400, 380]}, {"id": "blue", "desc": "blue square", "bbox": [600, 620, 900, 920]}] | None (text-only) | <img src="flux3-image-klein/41/output.png" width="220" alt="flux3-image-klein/41/output.png"> | PUP 31.73s + gen 16.09s = 47.82s; Kaggle; 512×512<br>**Strong:** Red circle upper left and blue square lower right on cream. |
| **42** — Product still life with an amber bottle &lt;bottle&gt; on left and a clear tumbler &lt;glass&gt; on right, studio light.<br>Boxes: [{"id": "bottle", "desc": "amber glass bottle", "bbox": [140, 100, 850, 450]}, {"id": "glass", "desc": "clear tumbler", "bbox": [350, 580, 850, 900]}] | None (text-only) | <img src="flux3-image-klein/42/output.png" width="220" alt="flux3-image-klein/42/output.png"> | PUP 47.48s + gen 17.08s = 64.56s; Kaggle; 512×512<br>**Strong:** Amber bottle left and glass right in studio-style light. |
| **43** — Landscape illustration with sun &lt;sun&gt; upper right, mountain &lt;peak&gt; centered, river &lt;river&gt; at bottom.<br>Boxes: [{"id": "sun", "desc": "golden sun", "bbox": [50, 720, 230, 900]}, {"id": "peak", "desc": "snowy mountain", "bbox": [250, 200, 750, 800]}, {"id": "river", "desc": "winding blue river", "bbox": [750, 50, 980, 950]}] | None (text-only) | <img src="flux3-image-klein/43/output.png" width="220" alt="flux3-image-klein/43/output.png"> | PUP 40.49s + gen 17.08s = 57.58s; Kaggle; 512×512<br>**Strong:** Sun upper right, centered mountain and river at bottom. |
| **44** — A clean poster: exact text "HELLO WORLD" &lt;headline&gt; top center, green leaf &lt;leaf&gt; below, plain white background.<br>Boxes: [{"id": "headline", "desc": "exact words HELLO WORLD in large black typography", "bbox": [100, 100, 250, 900]}, {"id": "leaf", "desc": "single green leaf", "bbox": [420, 350, 800, 650]}] | None (text-only) | <img src="flux3-image-klein/44/output.png" width="220" alt="flux3-image-klein/44/output.png"> | PUP 31.64s + gen 16.07s = 47.71s; Kaggle; 512×512<br>**Strong:** HELLO WORLD appears above green leaf on white. |
| **45** — A clean diagram of three colored objects: red cube &lt;cube&gt;, yellow ball &lt;ball&gt;, green cone &lt;cone&gt; left to right.<br>Boxes: [{"id": "cube", "desc": "red cube", "bbox": [400, 30, 750, 300]}, {"id": "ball", "desc": "yellow ball", "bbox": [400, 365, 750, 635]}, {"id": "cone", "desc": "green cone", "bbox": [400, 700, 750, 970]}] | None (text-only) | <img src="flux3-image-klein/45/output.png" width="220" alt="flux3-image-klein/45/output.png"> | PUP 41.44s + gen 16.32s = 57.77s; Kaggle; 512×512<br>**Strong:** Red cube, yellow ball, green cone in left-to-right order. |

### FLUX — layout editing

| Case and exact prompt | Actual inputs | Original output | Time / visual judgment |
|---|---|---|---|
| **46** — Move red circle &lt;red&gt; to upper right. Keep blue square and label in place.<br>Boxes: [{"id": "red", "desc": "red circle", "from": "ref_image_0", "src_bbox": [125, 78, 428, 381], "tgt_bbox": [125, 600, 428, 903]}, {"id": "blue", "desc": "blue square", "from": "ref_image_0", "src_bbox": [611, 598, 924, 910], "tgt_bbox": [611, 598, 924, 910]}, {"id": "label", "desc": "KEEP THIS LABEL", "from": "ref_image_0", "src_bbox": [510, 25, 580, 520], "tgt_bbox": [510, 25, 580, 520]}] | <img src="flux3-image-klein/46/ref_00_original.png" width="110" alt="flux3-image-klein/46/ref_00_original.png"> <img src="flux3-image-klein/46/ref_00_model.png" width="110" alt="flux3-image-klein/46/ref_00_model.png"> | <img src="flux3-image-klein/46/output.png" width="220" alt="flux3-image-klein/46/output.png"> | PUP 53.54s + gen 23.36s = 76.89s; Kaggle; 512×512<br>**Strong:** Red circle moved to top right; label and square stay in corresponding places visually. |
| **47** — Recolor red circle &lt;red&gt; yellow without moving it. Keep other elements unchanged.<br>Boxes: [{"id": "red", "desc": "yellow circle", "from": "ref_image_0", "src_bbox": [125, 78, 428, 381], "tgt_bbox": [125, 78, 428, 381]}] | <img src="flux3-image-klein/47/ref_00_original.png" width="110" alt="flux3-image-klein/47/ref_00_original.png"> <img src="flux3-image-klein/47/ref_00_model.png" width="110" alt="flux3-image-klein/47/ref_00_model.png"> | <img src="flux3-image-klein/47/output.png" width="220" alt="flux3-image-klein/47/output.png"> | PUP 47.50s + gen 23.35s = 70.84s; Kaggle; 512×512<br>**Strong:** Circle yellow in original location, label and square retained visually. |
| **48** — Remove blue square &lt;blue&gt;; restore the plain cream background in that area.<br>Boxes: [{"id": "blue", "desc": "blue square", "from": "ref_image_0", "src_bbox": [611, 598, 924, 910], "tgt_bbox": null}] | <img src="flux3-image-klein/48/ref_00_original.png" width="110" alt="flux3-image-klein/48/ref_00_original.png"> <img src="flux3-image-klein/48/ref_00_model.png" width="110" alt="flux3-image-klein/48/ref_00_model.png"> | <img src="flux3-image-klein/48/output.png" width="220" alt="flux3-image-klein/48/output.png"> | PUP 33.72s + gen 22.40s = 56.11s; Kaggle; 512×512<br>**Strong:** Blue square removed and cream background restored visually. |
| **49** — Add a green triangle &lt;triangle&gt; at bottom left, preserve red circle and blue square.<br>Boxes: [{"id": "triangle", "desc": "green triangle", "from": "target", "src_bbox": null, "tgt_bbox": [640, 80, 900, 380]}, {"id": "red", "desc": "red circle", "from": "ref_image_0", "src_bbox": [125, 78, 428, 381], "tgt_bbox": [125, 78, 428, 381]}, {"id": "blue", "desc": "blue square", "from": "ref_image_0", "src_bbox": [611, 598, 924, 910], "tgt_bbox": [611, 598, 924, 910]}] | <img src="flux3-image-klein/49/ref_00_original.png" width="110" alt="flux3-image-klein/49/ref_00_original.png"> <img src="flux3-image-klein/49/ref_00_model.png" width="110" alt="flux3-image-klein/49/ref_00_model.png"> | <img src="flux3-image-klein/49/output.png" width="220" alt="flux3-image-klein/49/output.png"> | PUP 61.50s + gen 24.13s = 85.63s; Kaggle; 512×512<br>**Strong:** Green triangle added bottom left; circle, square and label recognizable. |
| **50** — Move blue square &lt;blue&gt; to upper right, make it orange, keep label unchanged.<br>Boxes: [{"id": "blue", "desc": "orange square", "from": "ref_image_0", "src_bbox": [611, 598, 924, 910], "tgt_bbox": [125, 600, 428, 903]}, {"id": "label", "desc": "KEEP THIS LABEL", "from": "ref_image_0", "src_bbox": [510, 25, 580, 520], "tgt_bbox": [510, 25, 580, 520]}] | <img src="flux3-image-klein/50/ref_00_original.png" width="110" alt="flux3-image-klein/50/ref_00_original.png"> <img src="flux3-image-klein/50/ref_00_model.png" width="110" alt="flux3-image-klein/50/ref_00_model.png"> | <img src="flux3-image-klein/50/output.png" width="220" alt="flux3-image-klein/50/output.png"> | PUP 40.50s + gen 23.10s = 63.60s; Kaggle; 512×512<br>**Strong:** Orange square moved top right; circle and label retained visually. |

## Conclusion

The 12 exact-prompt text-to-image pairs show 7 FLUX preferences, 2 MOSS SFT preferences, and 3 ties. In the separate unmatched suites, both models show strong text-to-image examples; FLUX native spatial and object editing appeared robust, MOSS image-to-image on synthetic shapes often retained the source too strongly, and HQ text editing had both clear successes and failures. No numerical head-to-head winner is valid for differing inputs. The separate later matched tiny-text benchmark is not included here.
