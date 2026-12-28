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

## Unpaired tests — visual appendices

- [FLUX remaining 38 cases: exact prompts, image references, originals and timing](FLUX_UNPAIRED_VISUAL.md)
- [MOSS remaining 38 SFT cases: exact prompts, inputs, originals and timing](MOSS_UNPAIRED_VISUAL.md)

No head-to-head winners assigned to different prompts or different source image bytes. All appendices use only earlier public benchmark originals/fixtures, not any later personal uploaded source image.
