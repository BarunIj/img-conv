# MOSS Image SFT — 38 unpaired visual cases

[Back to matched comparison](MODEL_COMPARISON.md) · [Full execution report](moss-image/MOSS_BENCHMARK_REPORT.md)

These requests were not executed by FLUX with identical prompt/input bytes. The original benchmark synthetic fixtures are reproduced inline, not new personal uploads. No comparative winner asserted. All times are CLI subprocess wall including model load and PNG write. Seed42, 50 requested Euler steps, CFG3, 512×512; img2img strength .55 and HQ Edit LoRA1.0 as applicable.

## T13 — txt2img
**Exact prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light

**Input:** none.

**Original output:**
<img src="moss-image/outputs/sft_T13.png" width="320" alt="moss-image/outputs/sft_T13.png">

**Timing:** 131.87s (Kaggle).

## T14 — txt2img
**Exact prompt:** A brass compass beside an antique map on a walnut desk

**Input:** none.

**Original output:**
<img src="moss-image/outputs/sft_T14.png" width="320" alt="moss-image/outputs/sft_T14.png">

**Timing:** 130.65s (Kaggle).

## T15 — txt2img
**Exact prompt:** An empty modern library with sweeping wooden staircases and natural light

**Input:** none.

**Original output:**
<img src="moss-image/outputs/sft_T15.png" width="320" alt="moss-image/outputs/sft_T15.png">

**Timing:** 130.68s (Kaggle).

## T16 — txt2img
**Exact prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet

**Input:** none.

**Original output:**
<img src="moss-image/outputs/sft_T16.png" width="320" alt="moss-image/outputs/sft_T16.png">

**Timing:** 130.75s (Kaggle).

## T17 — txt2img
**Exact prompt:** A white porcelain teapot and two cups on a blue linen cloth

**Input:** none.

**Original output:**
<img src="moss-image/outputs/sft_T17.png" width="320" alt="moss-image/outputs/sft_T17.png">

**Timing:** 131.37s (Kaggle).

## T18 — txt2img
**Exact prompt:** A watercolor painting of a rainy old city alley with umbrellas

**Input:** none.

**Original output:**
<img src="moss-image/outputs/sft_T18.png" width="320" alt="moss-image/outputs/sft_T18.png">

**Timing:** 130.71s (Kaggle).

## T19 — txt2img
**Exact prompt:** A poster with the exact title &quot;NIGHT GARDEN&quot; and subtitle &quot;OPEN SATURDAY&quot;

**Input:** none.

**Original output:**
<img src="moss-image/outputs/sft_T19.png" width="320" alt="moss-image/outputs/sft_T19.png">

**Timing:** 131.73s (Kaggle).

## T20 — txt2img
**Exact prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges

**Input:** none.

**Original output:**
<img src="moss-image/outputs/sft_T20.png" width="320" alt="moss-image/outputs/sft_T20.png">

**Timing:** 131.05s (Kaggle).

## I01 — img2img
**Exact prompt:** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions

**Actual original input:**
<img src="moss-image/inputs/mug.png" width="320" alt="moss-image/inputs/mug.png">

**Original output:**
<img src="moss-image/outputs/sft_I01.png" width="320" alt="moss-image/outputs/sft_I01.png">

**Timing:** 95.42s (Kaggle).

## I02 — img2img
**Exact prompt:** A red ceramic mug in a watercolor illustration, preserve the original composition

**Actual original input:**
<img src="moss-image/inputs/mug.png" width="320" alt="moss-image/inputs/mug.png">

**Original output:**
<img src="moss-image/outputs/sft_I02.png" width="320" alt="moss-image/outputs/sft_I02.png">

**Timing:** 96.31s (Kaggle).

## I03 — img2img
**Exact prompt:** A matte white mug beside a small plant, bright morning window light

**Actual original input:**
<img src="moss-image/inputs/mug.png" width="320" alt="moss-image/inputs/mug.png">

**Original output:**
<img src="moss-image/outputs/sft_I03.png" width="320" alt="moss-image/outputs/sft_I03.png">

**Timing:** 95.82s (Kaggle).

## I04 — img2img
**Exact prompt:** A sleek bright yellow sports car on a grey road, preserve side profile and road layout

**Actual original input:**
<img src="moss-image/inputs/car.png" width="320" alt="moss-image/inputs/car.png">

**Original output:**
<img src="moss-image/outputs/sft_I04.png" width="320" alt="moss-image/outputs/sft_I04.png">

**Timing:** 96.01s (Kaggle).

## I05 — img2img
**Exact prompt:** A vintage dark green sports car on the same road, preserve composition

**Actual original input:**
<img src="moss-image/inputs/car.png" width="320" alt="moss-image/inputs/car.png">

**Original output:**
<img src="moss-image/outputs/sft_I05.png" width="320" alt="moss-image/outputs/sft_I05.png">

**Timing:** 96.89s (Kaggle).

## I06 — img2img
**Exact prompt:** A detailed pencil sketch of a red sports car on the same road

**Actual original input:**
<img src="moss-image/inputs/car.png" width="320" alt="moss-image/inputs/car.png">

**Original output:**
<img src="moss-image/outputs/sft_I06.png" width="320" alt="moss-image/outputs/sft_I06.png">

**Timing:** 96.29s (Kaggle).

## I07 — img2img
**Exact prompt:** A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees

**Actual original input:**
<img src="moss-image/inputs/mountain.png" width="320" alt="moss-image/inputs/mountain.png">

**Original output:**
<img src="moss-image/outputs/sft_I07.png" width="320" alt="moss-image/outputs/sft_I07.png">

**Timing:** 97.25s (Kaggle).

## I08 — img2img
**Exact prompt:** A misty green mountain landscape in spring, preserve the scene geometry

**Actual original input:**
<img src="moss-image/inputs/mountain.png" width="320" alt="moss-image/inputs/mountain.png">

**Original output:**
<img src="moss-image/outputs/sft_I08.png" width="320" alt="moss-image/outputs/sft_I08.png">

**Timing:** 97.66s (Kaggle).

## I09 — img2img
**Exact prompt:** A vivid watercolor rendering of the mountain and forest scene

**Actual original input:**
<img src="moss-image/inputs/mountain.png" width="320" alt="moss-image/inputs/mountain.png">

**Original output:**
<img src="moss-image/outputs/sft_I09.png" width="320" alt="moss-image/outputs/sft_I09.png">

**Timing:** 97.10s (Kaggle).

## I10 — img2img
**Exact prompt:** A photorealistic white cottage with a red roof, preserve building geometry and path

**Actual original input:**
<img src="moss-image/inputs/house.png" width="320" alt="moss-image/inputs/house.png">

**Original output:**
<img src="moss-image/outputs/sft_I10.png" width="320" alt="moss-image/outputs/sft_I10.png">

**Timing:** 97.69s (Kaggle).

## I11 — img2img
**Exact prompt:** A cozy cottage at nighttime with warm lit windows and a starry sky

**Actual original input:**
<img src="moss-image/inputs/house.png" width="320" alt="moss-image/inputs/house.png">

**Original output:**
<img src="moss-image/outputs/sft_I11.png" width="320" alt="moss-image/outputs/sft_I11.png">

**Timing:** 96.94s (Kaggle).

## I12 — img2img
**Exact prompt:** An architectural watercolor cottage, same roof, door, windows and path

**Actual original input:**
<img src="moss-image/inputs/house.png" width="320" alt="moss-image/inputs/house.png">

**Original output:**
<img src="moss-image/outputs/sft_I12.png" width="320" alt="moss-image/outputs/sft_I12.png">

**Timing:** 95.82s (Kaggle).

## I13 — img2img
**Exact prompt:** A blue sphere beside a golden cube on a wooden desk, preserve object placement

**Actual original input:**
<img src="moss-image/inputs/shapes.png" width="320" alt="moss-image/inputs/shapes.png">

**Original output:**
<img src="moss-image/outputs/sft_I13.png" width="320" alt="moss-image/outputs/sft_I13.png">

**Timing:** 96.74s (Kaggle).

## I14 — img2img
**Exact prompt:** A silver metallic sphere and a red cube in studio lighting, same composition

**Actual original input:**
<img src="moss-image/inputs/shapes.png" width="320" alt="moss-image/inputs/shapes.png">

**Original output:**
<img src="moss-image/outputs/sft_I14.png" width="320" alt="moss-image/outputs/sft_I14.png">

**Timing:** 96.18s (Kaggle).

## I15 — img2img
**Exact prompt:** A claymation sphere and cube on the same table with soft shadows

**Actual original input:**
<img src="moss-image/inputs/shapes.png" width="320" alt="moss-image/inputs/shapes.png">

**Original output:**
<img src="moss-image/outputs/sft_I15.png" width="320" alt="moss-image/outputs/sft_I15.png">

**Timing:** 96.83s (Kaggle).

## E01 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;REJOAN&quot; with &quot;MOJAM&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E01_reference.png" width="320" alt="moss-image/inputs/E01_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E01.png" width="320" alt="moss-image/outputs/sft_E01.png">

**Timing:** 307.32s (Kaggle).

## E02 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;A7X-25&quot; with &quot;A7X-29&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E02_reference.png" width="320" alt="moss-image/inputs/E02_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E02.png" width="320" alt="moss-image/outputs/sft_E02.png">

**Timing:** 305.43s (Kaggle).

## E03 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;126 ms&quot; with &quot;128 ms&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E03_reference.png" width="320" alt="moss-image/inputs/E03_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E03.png" width="320" alt="moss-image/outputs/sft_E03.png">

**Timing:** 305.73s (Kaggle).

## E04 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;19:30&quot; with &quot;19:45&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E04_reference.png" width="320" alt="moss-image/inputs/E04_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E04.png" width="320" alt="moss-image/outputs/sft_E04.png">

**Timing:** 306.16s (Kaggle).

## E05 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;$4.50&quot; with &quot;$5.50&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E05_reference.png" width="320" alt="moss-image/inputs/E05_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E05.png" width="320" alt="moss-image/outputs/sft_E05.png">

**Timing:** 305.23s (Kaggle).

## E06 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;MIRA SEN&quot; with &quot;MIRA DAS&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E06_reference.png" width="320" alt="moss-image/inputs/E06_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E06.png" width="320" alt="moss-image/outputs/sft_E06.png">

**Timing:** 305.93s (Kaggle).

## E07 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;Quiet zone&quot; with &quot;Rest zone&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E07_reference.png" width="320" alt="moss-image/inputs/E07_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E07.png" width="320" alt="moss-image/outputs/sft_E07.png">

**Timing:** 307.06s (Kaggle).

## E08 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;15 min&quot; with &quot;10 min&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E08_reference.png" width="320" alt="moss-image/inputs/E08_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E08.png" width="320" alt="moss-image/outputs/sft_E08.png">

**Timing:** 306.65s (Kaggle).

## E09 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;sparrows&quot; with &quot;swallows&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E09_reference.png" width="320" alt="moss-image/inputs/E09_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E09.png" width="320" alt="moss-image/outputs/sft_E09.png">

**Timing:** 305.87s (Kaggle).

## E10 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;Volume One&quot; with &quot;Volume Two&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E10_reference.png" width="320" alt="moss-image/inputs/E10_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E10.png" width="320" alt="moss-image/outputs/sft_E10.png">

**Timing:** 306.27s (Kaggle).

## E11 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;ZX-731&quot; with &quot;ZX-738&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E11_reference.png" width="320" alt="moss-image/inputs/E11_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E11.png" width="320" alt="moss-image/outputs/sft_E11.png">

**Timing:** 306.64s (Kaggle).

## E12 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;OPEN&quot; with &quot;CLOSED&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E12_reference.png" width="320" alt="moss-image/inputs/E12_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E12.png" width="320" alt="moss-image/outputs/sft_E12.png">

**Timing:** 306.38s (Kaggle).

## E13 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;Nova&quot; with &quot;Orion&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E13_reference.png" width="320" alt="moss-image/inputs/E13_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E13.png" width="320" alt="moss-image/outputs/sft_E13.png">

**Timing:** 305.82s (Kaggle).

## E14 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;8:30&quot; with &quot;9:45&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E14_reference.png" width="320" alt="moss-image/inputs/E14_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E14.png" width="320" alt="moss-image/outputs/sft_E14.png">

**Timing:** 305.61s (Kaggle).

## E15 — hq_text_edit
**Exact prompt:** Replace only the exact centered text &quot;BLUE&quot; with &quot;RED&quot;. Preserve the font, size, color, position and background. Leave every other word, border, graphic and heading unchanged.

**Actual original input:**
<img src="moss-image/inputs/E15_reference.png" width="320" alt="moss-image/inputs/E15_reference.png">

**Original output:**
<img src="moss-image/outputs/sft_E15.png" width="320" alt="moss-image/outputs/sft_E15.png">

**Timing:** 306.36s (Kaggle).

