# FLUX.3 Image Klein vs MOSS Image — benchmark comparison

[FLUX.3 report and complete evidence](flux3-image-klein/README.md) · [MOSS report and complete evidence](moss-image/MOSS_BENCHMARK_REPORT.md)

## Scope

Both models completed 50 benchmark cases, plus 12 optional MOSS Base cases. These are execution counts, not scored quality. The suites differ except for the 12 identical short text-to-image prompts below. Neither MOSS input PNG hashes nor editing prompts match FLUX in the completed evidence; the new matched synthetic-card benchmark is separate.

| Setting | FLUX.3 | MOSS SFT |
|---|---|---|
| Hardware | Colab T4 for 01–03; Kaggle T4×2 configured, default GPU for 04–50 | Kaggle T4×2 configured, CLI one GPU |
| Generation | 16 Euler, CFG 1, seed 42, INT8 DiT/encoder, W4A8 required PUP | 50 requested Euler, CFG 3, seed 42, UD-Q4_K_XL |
| Resolution | 512×512 except typography case 18 (512×768) | 512×512 |
| Timing | Sum of PUP and generation graph times; excludes initial setup/download | CLI subprocess wall time incl load and output write; excludes setup/download |
| Editing | Native reference-conditioned instructions, multi-ref and bbox layouts; no hard masks | img2img strength .55; HQ community LoRA 1.0 for text edits |

## Same exact input prompts (no reference image)

| Prompt | FLUX original | FLUX PUP + gen (s) | MOSS SFT original | SFT wall (s) | MOSS Base original | Base wall (s) |
|---|---|---:|---|---:|---|---:|
| lion | [PNG](flux3-image-klein/01/output.png) | 70.53+51.59=122.12 | [PNG](moss-image/outputs/sft_T01.png) | 129.58 | [PNG](moss-image/outputs/base_T01.png) | 131.27 |
| tiger | [PNG](flux3-image-klein/02/output.png) | 63.76+49.26=113.02 | [PNG](moss-image/outputs/sft_T02.png) | 130.92 | [PNG](moss-image/outputs/base_T02.png) | 129.68 |
| lion and tiger | [PNG](flux3-image-klein/03/output.png) | 64.75+49.25=114.00 | [PNG](moss-image/outputs/sft_T03.png) | 131.10 | [PNG](moss-image/outputs/base_T03.png) | 129.88 |
| lion fighting tiger | [PNG](flux3-image-klein/04/output.png) | 47.40+40.39=87.78 | [PNG](moss-image/outputs/sft_T04.png) | 130.84 | [PNG](moss-image/outputs/base_T04.png) | 131.16 |
| lion at train station | [PNG](flux3-image-klein/05/output.png) | 52.48+29.25=81.73 | [PNG](moss-image/outputs/sft_T05.png) | 131.33 | [PNG](moss-image/outputs/base_T05.png) | 131.32 |
| mountain | [PNG](flux3-image-klein/06/output.png) | 38.80+21.31=60.11 | [PNG](moss-image/outputs/sft_T06.png) | 129.08 | [PNG](moss-image/outputs/base_T06.png) | 130.39 |
| coffee shop | [PNG](flux3-image-klein/07/output.png) | 56.50+20.08=76.58 | [PNG](moss-image/outputs/sft_T07.png) | 130.29 | [PNG](moss-image/outputs/base_T07.png) | 131.20 |
| city street | [PNG](flux3-image-klein/08/output.png) | 48.58+17.19=65.77 | [PNG](moss-image/outputs/sft_T08.png) | 129.71 | [PNG](moss-image/outputs/base_T08.png) | 129.83 |
| robot | [PNG](flux3-image-klein/09/output.png) | 46.41+18.08=64.49 | [PNG](moss-image/outputs/sft_T09.png) | 129.81 | [PNG](moss-image/outputs/base_T09.png) | 129.72 |
| red sports car | [PNG](flux3-image-klein/10/output.png) | 39.72+17.08=56.79 | [PNG](moss-image/outputs/sft_T10.png) | 129.76 | [PNG](moss-image/outputs/base_T10.png) | 130.58 |
| two elephants | [PNG](flux3-image-klein/11/output.png) | 37.17+16.27=53.44 | [PNG](moss-image/outputs/sft_T11.png) | 131.25 | [PNG](moss-image/outputs/base_T11.png) | 131.28 |
| dragon | [PNG](flux3-image-klein/12/output.png) | 46.66+17.08=63.74 | [PNG](moss-image/outputs/sft_T12.png) | 131.41 | [PNG](moss-image/outputs/base_T12.png) | 130.25 |

Timing is not a controlled speed comparison because hardware sessions, sampler steps, quantization and included phases differ. No visual winner is established. FLUX has additional tested multi-reference/layout capabilities, while MOSS has more dedicated synthetic text-edit cases and 12 Base comparisons; absence of matching tests is not evidence of inability.

## Complete original prompts, inputs and outputs

Every model-specific case is in its linked report. FLUX case folders contain exact user request, graph JSON, generated caption where available, original and model-resized reference PNGs, result JSON and original output PNG. The MOSS report links every actual input and output, settings, timing and CLI provenance. Both reports distinguish generation success from semantic correctness.
