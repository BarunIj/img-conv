# Strict matched 40-case image benchmark

**40 unique literal prompts in four tasks, 10 per task. 311 actual retained outputs** across 17 model/variant/compute slots. This is a verified evidence consolidation, not 40 new executions per model. **39 known-compatible executions remain pending; 90 more slots require capability/adapter validation; 240 are N/A under the tested route.** No simulated or substitute outputs are included.

Machine-readable: [strict-matched-40-cases.json](strict-matched-40-cases.json) contains exact prompt, seed, canonical input SHA256 and Git blob, output PNG SHA256 and Git blob, dimensions, original result record, score/timing and missing reason. Images below are native originals inline; display width is presentation only.

## Missing-only continuation (65/65 actual, C/D complete)

At initial notebook preparation, Kaggle live quota dialog on 1 January displayed **0 hours remaining** under the 45h T4×2 weekly entitlement, global Active Events 0; accelerator left None, no GPU started. Local environment had no CUDA GPU and ~7GiB available RAM; no new inference. These two source-pinned notebooks prepare **all 65 known missing C/D edits/generated-reference outputs** without repeating the verified cases:

- [FLUX.2 4B/9B and DreamLite Base/Mobile missing-only notebook](strict-matched-40/Strict_Matched40_Flux2_DreamLite_Missing15_Kaggle_OFF.ipynb) · [instructions](strict-matched-40/Four_Model_Missing15_Kaggle_Continuation.md) · [exact canonical input ZIP](strict-matched-40/Strict_Matched40_Missing15_Exact_Original_Inputs.zip): initially 15 missing per model, 60 total, default OFF, exact original per-model workers/settings and 15/15 prompt/input SHA mapping to this ledger tested offline. Fresh quota allowed the FLUX.2 4B smoke and full 15/15 missing-only continuation. All native originals were independently verified, including the immutable I07 smoke. FLUX.2 4B now 40/40 in this strict panel; DreamLite Mobile subsequently completed all 15/15 missing exact originals using the original FP32 GPU0 CPU-offload route, 23 verified official weight files, total inference 163.541 s, mean 10.903 s. Mobile now 40/40. DreamLite Base completed all 15/15 missing exact originals with its original FP32 GPU0 CPU-offload route, 23 verified official weight files, 28 steps CFG3.5/image CFG1.5, total inference 521.607 s, mean 34.774 s. Base now 40/40; FLUX.2 9B subsequently completed 15/15 missing exact originals via its pinned NF4 double-quant FP16 GPU0 route and 21 official weight files; mean new inference 10.747 s (total 161.208 s). All 60 four-model continuation outputs are complete, each model now 40/40. For the 15 FLUX.2 4B C/D outputs, total inference 355.800 s, mean 23.720 s, original GPU0 FP16 CPU-offload and 17 official weight files. This is not model-parallel timing.
- [MOSS SFT missing D06–D10 (F31–F35) notebook](strict-matched-40/MOSS_SFT_Strict_Creative_F31_F35_Kaggle.ipynb) · [source manifest and notes](strict-matched-40/MOSS_SFT_Strict_Creative_F31_F35_NOTES.md): initially five missing, default OFF, exact original PNGs, 512² seed42 requested Euler50 CFG3 strength .55. All 5/5 now genuinely executed on GPU0 and independently verified; 28/28 effective denoise progress each. No HQ LoRA. CLI wall including model load mean 92.808 s; this latent init-image mechanism differs from FLUX3 reference conditioning. MOSS now 40/40; style compliance weak or absent across these five, not a quality pass.

39 pending A slots now remain. Qwen Base completed 10/10 exact prompts: six full literal T01/T02/T06/T08–T10, three visual failures T03 one tiger, T04 two tigers, T05 no station, and one partial T07 coffee cup, not shop. Exact 10 native RGBA originals, no technical failures; mean denoise 174.337 s, staged end-to-end mean 350.393 s, no raw tensors published. Remaining slots include previously assigned manual runs and gated Krea; collect originals first, never duplicate user-started jobs or bypass access/license gates. Qwen Base uses the original 40-step CFG1 dynamic native scheduler with experimental FP16 TE/DiT on two T4s and FP32 VAE, not native BF16. All 65 genuine FLUX.2 4B/9B, DreamLite Base/Mobile and MOSS SFT continuation results are now included. **B/C/D: 180/180 actual across six verified general editing configurations. All six configurations also have 10 A originals each, so 240/240 of their four-task panels are complete; quality failures remain explicit.**

## Rules

- Same exact literal user prompt and seed 42. For B/C/D, use the exact canonical original PNG bytes shown (no generated replacement). For D06–D10 the historical FLUX.3 preprocessing copy is separately shown; its encoded bytes differ, but independent decoded RGB512 pixel equality was verified. All future model runs must use the canonical original.
- Native output sizes differ in A: compare within 1024², 512² and 384² cohorts, not across sizes. Precision, schedules, hardware and loading vary; timings are contextual, not normalized. The one SeFi 1B Turbo CPU pilot is not folded into the historical seven-way quality ranking.
- B/C/D have native 512² outputs. B uses fictional demo cards, eight replacements and two removals, with prominent DEMO / NOT IDENTIFICATION warning preserved as a scored control. C requires source preservation; D intentionally allows creative re-rendering. Do not count C/D as interchangeable or repeat prior completed cases.
- All actual outputs are retained source artifacts, not regenerated; judgments are reproduced from the source review scope. No overall cross-task winner or six-way winner is invented where source review was split. A missing model output is never a visual failure or zero quality score.
- Pending = compatible route but no retained exact output. Validate = capability/adapter not independently established for this task; not currently executable pending. N/A = tested checkpoint/workflow does not support this input/output protocol; another checkpoint may differ. User-started manual notebooks should be collected first, not restarted.

## Coverage

| Task | Distinct prompts | Actual | Pending | Validate | N/A |
|---|---:|---:|---:|---:|---:|
| A — Text-to-image generation | 10 | 131 | 39 | 0 | 0 |
| B — Tiny text editing (replace/remove) | 10 | 60 | 0 | 30 | 80 |
| C — Source-preserving image-to-image editing | 10 | 60 | 0 | 30 | 80 |
| D — Creative reference-guided image-to-image generation | 10 | 60 | 0 | 30 | 80 |
| **Total** | **40** | **311** | **39** | **90** | **240** |

### Model support and exact missing counts

Each task cell contains actual and pending counts from its 10 distinct cases. Validate and N/A each indicate all ten inputs in that task. CPU and GPU GenFirst are separate compute slots, not distinct trained models.

| Slot / model | A native size | A | B | C | D | Actual / known-compatible | Settings and caveat |
|---|---:|---|---|---|---|---:|---|
| FLUX.2 Klein 4B | 1024² | 10✓  | 10✓  | 10✓  | 10✓  | 40/40 | 4 steps CFG1 FP16 CPU offload T4; B/C/D 512 |
| FLUX.2 Klein 9B | 1024² | 10✓  | 10✓  | 10✓  | 10✓  | 40/40 | 4 steps CFG1 NF4 + FP16 T4; B/C/D 512 |
| FLUX.3 Image Klein | 512² | 10✓  | 10✓  | 10✓  | 10✓  | 40/40 | 16 Euler CFG1, INT8 DiT/encoder, W4A8 required PUP; native512 |
| MOSS SFT (+HQ for B) | 512² | 10✓  | 10✓  | 10✓  | 10✓  | 40/40 | 50 Euler CFG3 UD-Q4_K_XL; B HQ LoRA1, C/D img2img strength .55 T4 |
| DreamLite Base | 1024² | 10✓  | 10✓  | 10✓  | 10✓  | 40/40 | A/C/D T4 FP32 CPU offload 28 steps; B historical CPU BF16 |
| DreamLite Mobile | 1024² | 10✓  | 10✓  | 10✓  | 10✓  | 40/40 | A/C/D T4 FP32 CPU offload 4 steps; B historical CPU BF16 |
| Pruna DWD Klein 4B | 1024² | 10✓  | N/A | N/A | N/A | 10/10 | 4 steps FP16 Comfy T4, BF16 store, no VAE; tested T2I only |
| Qwen Image 2.1 Turbo | 1024² | 10✓  | N/A | N/A | N/A | 10/10 | 8 CFG1 dual T4 experimental FP16 TE/DiT, FP32 VAE, not native BF16; distinct Edit model required |
| SeFi Image 5B RL | 1024² | 10✓  | N/A | N/A | N/A | 10/10 | 50 CFG4 FP32 dual T4 CPU FP32 VAE; exact sequential T01–10 |
| MOSS Base UD-Q4_K_XL | 512² | 10✓  | 10 validate | 10 validate | 10 validate | 10/10 | 50 Euler CFG3 T4; only T2I verified; reported manual I2I not independently collected |
| GenFirst Variant A CPU | 384² | 10✓  | N/A | N/A | N/A | 10/10 | 10 CFG4 BF16 denoiser, FP32 text/VAE CPU |
| GenFirst Variant A T4 | 384² | 10✓  | N/A | N/A | N/A | 10/10 | 10 CFG4 FP16 denoiser, FP32 text/VAE T4 |
| SeFi Image 1B Turbo | 1024² | 1✓ /9 pending | N/A | N/A | N/A | 1/10 | 4 CFG1 CPU BF16 only one retained original; extra manual cases uncollected |
| SeFi Image 1B Base | 1024² | 0✓ /10 pending | N/A | N/A | N/A | 0/10 | 50-step CPU interrupted; manual native BF16 notebook, no original |
| Qwen Image 2.1 Base | 1024² | 10✓  | N/A | N/A | N/A | 10/10 | 40 steps CFG1 native scheduler; experimental FP16 TE/DiT dual T4 + FP32 VAE, 1024² reduced; not native BF16 |
| MOSS community merged 4-step Q4_0 | 512² | 0✓ /10 pending | 10 validate | 10 validate | 10 validate | 0/10 | Manual-reported 20 T2I+15 I2I uncollected; exact compatible routes require validation |
| Krea2 Turbo INT8 | 1024² | 0✓ /10 pending | 10 validate | 10 validate | 10 validate | 0/10 | Prepared T4 route only; license/access and inference unverified |

### Separate specialist protocols

| Specialist | Why not counted in 40-case universal panel |
|---|---|
| PixText MeanFlow/Teacher | Requires bbox and replacement-text adapter rather than these general instruction inputs; separate text-repair protocol; validate before running. |
| ColorMF Tiny/S/B/L | Grayscale-to-color task, not these four protocols. |
| Moebius | Mask-based inpainting; different exact mask protocol. |
| FASHN VTON 1.5 | Garment/person virtual try-on input protocol. |
| MOSS Color/Depth adapters | Require color/depth conditioning maps; not tested as universal reference editing. |
| Direct3D-V3.1.1 albedo/geometry | 3D mesh or texture protocol, not 2D output comparisons. |
| FlashWorld; LingBot-World-V2; Seoul World Model; WorldCam; GE-Sim | 3D/video/robotic rollout protocols, not these four 2D tasks. |

### Task B subset score (10 ×5 =50 possible)

| Model | Composite /50 | Normalized /100 (this subset only) |
|---|---:|---:|
| FLUX.3 Image Klein | 42.5 | 85 |
| FLUX.2 Klein 9B | 38.5 | 77 |
| FLUX.2 Klein 4B | 31 | 62 |
| MOSS SFT (+HQ for B) | 9 | 18 |
| DreamLite Base | 0 | 0 |
| DreamLite Mobile | 0 | 0 |

FLUX.3 leads this subset, followed by FLUX.2 9B. Diagnostic scores combine visual exact/selective target credit 2.5 plus 0.5 for each of five shared OCR-protected strings. OCR errors and exact preservation are not equivalent; source annotations below explain each case. DreamLite B uses historical CPU outputs, not newer GPU outputs. This is not a score for all original 20 text edits or all 40 cases.

## A — Text-to-image generation

Prompt-only cases; no reference image. Same literal prompt and seed; rank native size cohorts separately.

### A01 (source T01)

**Exact prompt:** lion

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T01.png" width="300" alt="A01 FLUX.2 Klein 4B original"><br>1024×1024 · 27.680 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T01.png" width="300" alt="A01 FLUX.2 Klein 9B original"><br>1024×1024 · 21.425 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T01.png" width="300" alt="A01 DreamLite Base original"><br>1024×1024 · 70.424 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T01.png" width="300" alt="A01 DreamLite Mobile original"><br>1024×1024 · 12.430 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T01.png" width="300" alt="A01 Pruna DWD Klein 4B original"><br>1024×1024 · 67.336 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T01.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T01.png" width="300" alt="A01 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T01.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/outputs/T01.png" width="300" alt="A01 SeFi Image 5B RL original"><br>1024×1024 · 1595.864 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/results/T01.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: tie. SeFi has a realistic close-up, warm natural mane and clear eyes; Qwen also gives a convincing close portrait; FLUX.2 4B/9B and DWD provide different believable natural field portraits. Both DreamLite images are recognizable lions but have more stylized fur/eye/muzzle edges. The prompt does not specify framing; no sole winner among the strong faithful outputs.

**Historical six-model review:** Tie — All five recognizable; FLUX variants and DWD natural field portraits, DreamLite close-ups.

**Qwen source fidelity:** Full — Photorealistic male lion with individual mane hairs and clear eyes against a natural green backdrop.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| <img src="historical-models/sefi-turbo/S01.png" width="300" alt="A01 SeFi Image 1B Turbo original"><br>1024×1024 · 406.401 s<br>[result record](historical-models/sefi-turbo/result.json) | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T01.png" width="300" alt="A01 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 168.562 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T01.json) | **Pending — no exact original** |

Pilot note: Recognizable lion with pseudo-text/grid corruption; technical success only.

**Incremental Qwen Image 2.1 Base:** A highly realistic male lion portrait with clearly defined individual mane hairs, natural whiskers and eyes, strong sunlight and an unobtrusive green background. Full literal prompt fidelity; a strong additional same-resolution result alongside Qwen Turbo, SeFi, FLUX and DWD. Generic prompt does not establish framing preference; no sole winner added to the prior seven-way cohort.

**Qwen Base verification:** native original model/diffusers revisions, 26 exact weight/config files, 40 finite native scheduler steps CFG1, terminal .02; actual text-layer calls GPU0/1 13/23 and DiT block calls 640/640, no duplicate model copies. Experimental FP16 TE/DiT + FP32 VAE, native RGBA PNG 1024² SHA256 `7e846a644619e6128fd67f8b82818c1540105c989b76c50fa9932340640c2c11`. Encode 3.933 s, denoise 168.562 s, decode 11.258 s, entire staged case 395.730 s; timings differ from other models.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/01/output.png" width="300" alt="A01 FLUX.3 Image Klein original"><br>512×512 · 122.120 s<br>[result record](flux3-image-klein/01/result.json) | <img src="moss-image/outputs/sft_T01.png" width="300" alt="A01 MOSS SFT (+HQ for B) original"><br>512×512 · 129.584 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T01.png" width="300" alt="A01 MOSS Base UD-Q4_K_XL original"><br>512×512 · 131.273 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** Tie. FLUX shows a full-body standing lion in savanna; MOSS SFT is an intimate sleeping lion close-up, with credible fur and whiskers. Both depict a lion; framing and pose were not specified.

**MOSS Base context (not ranked in pair):** Close tilted lion portrait, recognizable, less conventional framing.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S01.png" width="300" alt="A01 GenFirst Variant A CPU original"><br>384×384 · 188.473 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S01.png" width="300" alt="A01 GenFirst Variant A T4 original"><br>384×384 · 4.843 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A02 (source T02)

**Exact prompt:** tiger

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T02.png" width="300" alt="A02 FLUX.2 Klein 4B original"><br>1024×1024 · 27.114 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T02.png" width="300" alt="A02 FLUX.2 Klein 9B original"><br>1024×1024 · 21.469 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T02.png" width="300" alt="A02 DreamLite Base original"><br>1024×1024 · 71.672 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T02.png" width="300" alt="A02 DreamLite Mobile original"><br>1024×1024 · 13.077 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T02.png" width="300" alt="A02 Pruna DWD Klein 4B original"><br>1024×1024 · 31.212 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T02.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T02.png" width="300" alt="A02 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T02.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T02.png" width="300" alt="A02 SeFi Image 5B RL original"><br>1024×1024 · 1536.010 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T02.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: tie. SeFi shows a highly coherent tiger portrait with clear eyes, natural muzzle, individual whiskers, textured orange/white fur and black stripes against a defocused forest background. Qwen and FLUX.2 9B similarly make clear detailed portraits; FLUX.2 4B and DWD give convincing wider walking compositions. Both DreamLite tigers satisfy the species request but have more visible patchy edges/fur and mouth artifacts. Because framing is unspecified, no sole winner among SeFi/Qwen/FLUX/DWD; SeFi is competitive on this simple prompt, not shown superior generally.

**Historical six-model review:** Tie — All depict plausible tigers; DWD and 4B full walking subjects, other portraits.

**Qwen source fidelity:** Full — Sharp tiger portrait, characteristic stripes and whiskers, coherent facial anatomy.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T02.png" width="300" alt="A02 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 170.309 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T02.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Full literal fidelity. Strong photorealistic tiger close portrait in natural green setting; vivid stripe pattern, realistic fur and whiskers. Eyes mostly narrowed rather than the eye-open comparator, but prompt does not specify pose. Competitive same-resolution result; no sole winner.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `383a710500c1a31ba6832695754d5c53e1c891e63a8f726392283712407b8fbe`. Encode 2.291 s, denoise 170.309 s, decode 11.808 s, entire staged case 347.005 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/02/output.png" width="300" alt="A02 FLUX.3 Image Klein original"><br>512×512 · 113.020 s<br>[result record](flux3-image-klein/02/result.json) | <img src="moss-image/outputs/sft_T02.png" width="300" alt="A02 MOSS SFT (+HQ for B) original"><br>512×512 · 130.924 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T02.png" width="300" alt="A02 MOSS Base UD-Q4_K_XL original"><br>512×512 · 129.681 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** Tie. FLUX renders a full-body tiger in a forest; MOSS SFT gives a centered, sharp-eyed face portrait with strong whisker and stripe detail. Neither approach is required by the prompt.

**MOSS Base context (not ranked in pair):** Side-profile striped tiger outdoors, clear subject.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S02.png" width="300" alt="A02 GenFirst Variant A CPU original"><br>384×384 · 35.883 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S02.png" width="300" alt="A02 GenFirst Variant A T4 original"><br>384×384 · 1.607 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A03 (source T03)

**Exact prompt:** lion and tiger

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T03.png" width="300" alt="A03 FLUX.2 Klein 4B original"><br>1024×1024 · 26.515 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T03.png" width="300" alt="A03 FLUX.2 Klein 9B original"><br>1024×1024 · 21.457 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T03.png" width="300" alt="A03 DreamLite Base original"><br>1024×1024 · 71.541 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T03.png" width="300" alt="A03 DreamLite Mobile original"><br>1024×1024 · 13.320 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T03.png" width="300" alt="A03 Pruna DWD Klein 4B original"><br>1024×1024 · 30.067 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T03.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T03.png" width="300" alt="A03 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T03.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T03.png" width="300" alt="A03 SeFi Image 5B RL original"><br>1024×1024 · 1546.146 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T03.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: tie among SeFi, FLUX.2 Klein 4B and Pruna DWD. SeFi depicts exactly two distinct animals in a photorealistic portrait: maned lion on the left and striped tiger on the right, with coherent faces and natural-looking textured fur. FLUX.2 4B and DWD also show clearly differentiated species and believable broader compositions. FLUX.2 9B shows both but the lion has tiger-like facial markings; Qwen shows only a tiger (fails the two-species request). DreamLite versions show both, but have more stylized fur and irregular facial edges. No composition was specified; the three strong literal outputs tie.

**Historical six-model review:** Tie — Tie among prior models; Qwen fails because only one tiger is visible. Both species clearly present in all five; DWD and FLUX show two full bodies.

**Qwen source fidelity:** Fail — One tiger only: no lion visible at all.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T03.png" width="300" alt="A03 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 175.504 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T03.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Visual failure: one photorealistic tiger rather than the requested lion and tiger. Lion absent and count wrong despite excellent individual tiger rendering. Several retained comparator models fail distinct-species composition; SeFi and DreamLite outputs that depict both animals remain better for literal fidelity. Do not count technical PNG completion as prompt pass.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `d6c8ff387c3ba680ad0cf60d436d2d63b1b118cb1ea4beefdb86aee80d834b0a`. Encode 2.032 s, denoise 175.504 s, decode 11.772 s, entire staged case 347.242 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/03/output.png" width="300" alt="A03 FLUX.3 Image Klein original"><br>512×512 · 114.000 s<br>[result record](flux3-image-klein/03/result.json) | <img src="moss-image/outputs/sft_T03.png" width="300" alt="A03 MOSS SFT (+HQ for B) original"><br>512×512 · 131.097 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T03.png" width="300" alt="A03 MOSS Base UD-Q4_K_XL original"><br>512×512 · 129.882 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** FLUX. Both species are unmistakable and independently readable, standing together with mostly visible bodies. MOSS SFT has both too, but its close crop and open-mouthed lion obscure part of the animals; FLUX is the clearer two-subject composition.

**MOSS Base context (not ranked in pair):** Distinct lion resting on rock and tiger in foreground, both unmistakable.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S03.png" width="300" alt="A03 GenFirst Variant A CPU original"><br>384×384 · 40.556 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S03.png" width="300" alt="A03 GenFirst Variant A T4 original"><br>384×384 · 1.604 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A04 (source T04)

**Exact prompt:** lion fighting tiger

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T04.png" width="300" alt="A04 FLUX.2 Klein 4B original"><br>1024×1024 · 25.827 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T04.png" width="300" alt="A04 FLUX.2 Klein 9B original"><br>1024×1024 · 21.387 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T04.png" width="300" alt="A04 DreamLite Base original"><br>1024×1024 · 71.391 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T04.png" width="300" alt="A04 DreamLite Mobile original"><br>1024×1024 · 13.260 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T04.png" width="300" alt="A04 Pruna DWD Klein 4B original"><br>1024×1024 · 29.063 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T04.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T04.png" width="300" alt="A04 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T04.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T04.png" width="300" alt="A04 SeFi Image 5B RL original"><br>1024×1024 · 1544.218 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T04.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: SeFi 5B RL. SeFi shows a distinct non-striped maned lion and striped tiger facing each other with bared teeth, extended paws making physical contact, and kicked-up dust. It best preserves the two species and visibly conveys the fight. Qwen has two tigers, missing the lion. Both FLUX.2 outputs and DWD capture interaction but the maned animal has pronounced tiger stripes, blending species (9B has especially dynamic staging). DreamLite Mobile and Base show recognizable opposing species with snarls but less clear physical contact; Base is illustrated, which the prompt permits, while Mobile has irregular mouth/paw textures. Subjective sole preference SeFi based on literal species and action first, not speed or universal style preference.

**Historical six-model review:** FLUX2 9B — The two animals are actively grappling with dynamic dust and believable staging; DWD also shows contact.

**Qwen source fidelity:** Fail — Two tigers interacting; no lion. Sharp but wrong species count.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T04.png" width="300" alt="A04 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 175.487 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T04.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Visual failure: two interacting tigers with visible biting or pawing, not a lion fighting a tiger. Action is broadly recognizable but distinct-species requirement fails. Earlier SeFi source review found both lion and tiger and fighting action; Qwen Base cannot displace that preference.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `7a46abe0730834eee5d6dbb01778d2c683e5d61848575e058f1d03f71e65a990`. Encode 2.021 s, denoise 175.487 s, decode 11.519 s, entire staged case 347.251 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/04/output.png" width="300" alt="A04 FLUX.3 Image Klein original"><br>512×512 · 87.782 s<br>[result record](flux3-image-klein/04/result.json) | <img src="moss-image/outputs/sft_T04.png" width="300" alt="A04 MOSS SFT (+HQ for B) original"><br>512×512 · 130.840 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T04.png" width="300" alt="A04 MOSS Base UD-Q4_K_XL original"><br>512×512 · 131.162 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** FLUX. Both animals visibly grapple with active forelegs and kicked-up dust. MOSS SFT shows a close confrontation, but the lion tongue/mouth area looks exaggerated and much of the tiger is cropped. FLUX has a clearer physical struggle, though touching paws overlap awkwardly.

**MOSS Base context (not ranked in pair):** Lion and tiger physically grapple, recognizable species/action.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S04.png" width="300" alt="A04 GenFirst Variant A CPU original"><br>384×384 · 48.712 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S04.png" width="300" alt="A04 GenFirst Variant A T4 original"><br>384×384 · 1.626 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A05 (source T05)

**Exact prompt:** lion at train station

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T05.png" width="300" alt="A05 FLUX.2 Klein 4B original"><br>1024×1024 · 25.752 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T05.png" width="300" alt="A05 FLUX.2 Klein 9B original"><br>1024×1024 · 21.409 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T05.png" width="300" alt="A05 DreamLite Base original"><br>1024×1024 · 71.132 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T05.png" width="300" alt="A05 DreamLite Mobile original"><br>1024×1024 · 13.317 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T05.png" width="300" alt="A05 Pruna DWD Klein 4B original"><br>1024×1024 · 30.058 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T05.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T05.png" width="300" alt="A05 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T05.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T05.png" width="300" alt="A05 SeFi Image 5B RL original"><br>1024×1024 · 1545.231 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T05.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: tie, SeFi and Pruna DWD. SeFi shows a coherent natural-looking full-body standing lion on a roofed train-station platform, with tracks, passenger train and distant travelers. DWD has a similarly convincing lion seated between two trains and a strong symmetrical station perspective. FLUX.2 4B/9B also obey the prompt, with trains, passengers and signs (some distorted sign text, not required by this prompt). The DreamLite variants capture the station context but are more painterly/stylized in the lion. Qwen creates a lion portrait in a natural setting, omitting the required train station. SeFi and DWD are preferred on this composition; no text accuracy score is applied to unspecified station signage.

**Historical six-model review:** DWD — Clear lion centered between two trains on station platform; coherent symmetry and setting.

**Qwen source fidelity:** Fail — Lion against a natural green background, with no train or platform.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T05.png" width="300" alt="A05 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 175.140 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T05.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Visual failure: strong photographic male lion portrait, but the background is natural vegetation and dry ground, not a train station. Same omission as Qwen Turbo. Source SeFi and DWD station scenes remain preferred because both lion and station are visibly present.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `11df4fd223074dfc3601db18edf208de9630bd82410e4b04e569795adf7277b7`. Encode 2.062 s, denoise 175.140 s, decode 11.395 s, entire staged case 344.299 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/05/output.png" width="300" alt="A05 FLUX.3 Image Klein original"><br>512×512 · 81.734 s<br>[result record](flux3-image-klein/05/result.json) | <img src="moss-image/outputs/sft_T05.png" width="300" alt="A05 MOSS SFT (+HQ for B) original"><br>512×512 · 131.333 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T05.png" width="300" alt="A05 MOSS Base UD-Q4_K_XL original"><br>512×512 · 131.324 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** FLUX. Both place a lion beside a train. FLUX includes a readable CENTRAL STATION sign, platform, carriage, and commuters, making the unusual requested location especially explicit. MOSS SFT is a convincing alternative with a resting lion and passing train.

**MOSS Base context (not ranked in pair):** Lion centered on station platform, tracks/roof clearly visible.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S05.png" width="300" alt="A05 GenFirst Variant A CPU original"><br>384×384 · 45.276 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S05.png" width="300" alt="A05 GenFirst Variant A T4 original"><br>384×384 · 1.629 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A06 (source T06)

**Exact prompt:** mountain

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T06.png" width="300" alt="A06 FLUX.2 Klein 4B original"><br>1024×1024 · 25.653 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T06.png" width="300" alt="A06 FLUX.2 Klein 9B original"><br>1024×1024 · 21.459 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T06.png" width="300" alt="A06 DreamLite Base original"><br>1024×1024 · 71.254 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T06.png" width="300" alt="A06 DreamLite Mobile original"><br>1024×1024 · 13.208 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T06.png" width="300" alt="A06 Pruna DWD Klein 4B original"><br>1024×1024 · 29.052 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T06.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T06.png" width="300" alt="A06 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T06.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T06.png" width="300" alt="A06 SeFi Image 5B RL original"><br>1024×1024 · 1542.619 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T06.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: tie. SeFi gives a dominant jagged gray mountain peak under a clear blue sky, with convincing rock texture, forested slopes and grassy foreground. Qwen offers a wider rocky ridge in late light; FLUX.2 4B and 9B show attractive alpine valleys and jagged summits; DWD has a snow-covered summit and scenic valley; DreamLite Mobile and Base show recognizable, more stylized mountain landscapes with different light and textures. All seven meet the one-word prompt. Framing, snow, time of day and style are unspecified; no defensible unique winner.

**Historical six-model review:** Tie — All mountain landscapes credible, DWD's snow-capped peak and FLUX's ridges equally valid.

**Qwen source fidelity:** Full — Credible forested jagged mountains with warm side lighting and atmospheric depth.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T06.png" width="300" alt="A06 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 175.344 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T06.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Full literal fidelity. Naturalistic wide rocky mountain ridge with forested slopes under a blue sky, warm low-angle light and receding ridges. Comparable to the Qwen Turbo ridge and other faithful alpine/mountain outputs; no specific mountain type, framing or snow requested, no sole winner.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `07868d6599db415a956210421149d6fd55845d11874143a2f7ea8a7bb97a7787`. Encode 1.993 s, denoise 175.344 s, decode 11.368 s, entire staged case 344.106 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/06/output.png" width="300" alt="A06 FLUX.3 Image Klein original"><br>512×512 · 60.115 s<br>[result record](flux3-image-klein/06/result.json) | <img src="moss-image/outputs/sft_T06.png" width="300" alt="A06 MOSS SFT (+HQ for B) original"><br>512×512 · 129.076 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T06.png" width="300" alt="A06 MOSS Base UD-Q4_K_XL original"><br>512×512 · 130.389 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** FLUX (slight). Both are faithful mountain scenes. FLUX has a sharply defined snowy peak and clear foreground/forest/valley layers; MOSS SFT presents softer, atmospheric distant slopes. Preference for FLUX is compositional clarity, not a missing subject in MOSS.

**MOSS Base context (not ranked in pair):** Photographic snowy mountain under clouds.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S06.png" width="300" alt="A06 GenFirst Variant A CPU original"><br>384×384 · 40.991 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S06.png" width="300" alt="A06 GenFirst Variant A T4 original"><br>384×384 · 1.621 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A07 (source T07)

**Exact prompt:** coffee shop

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T07.png" width="300" alt="A07 FLUX.2 Klein 4B original"><br>1024×1024 · 25.664 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T07.png" width="300" alt="A07 FLUX.2 Klein 9B original"><br>1024×1024 · 21.497 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T07.png" width="300" alt="A07 DreamLite Base original"><br>1024×1024 · 71.238 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T07.png" width="300" alt="A07 DreamLite Mobile original"><br>1024×1024 · 13.198 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T07.png" width="300" alt="A07 Pruna DWD Klein 4B original"><br>1024×1024 · 28.050 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T07.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T07.png" width="300" alt="A07 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T07.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T07.png" width="300" alt="A07 SeFi Image 5B RL original"><br>1024×1024 · 1545.257 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T07.json) |

**Latest seven-model comparison:** SeFi fidelity full. Comparative preference: tie among FLUX.2 Klein 4B, FLUX.2 Klein 9B and Pruna DWD. SeFi depicts a convincing minimalist coffee shop with wooden counter, espresso machine, grinders, cup shelves and tables. Its unusually prominent wall sign reads “COFEROFE”, not meaningful coffee-shop wording, and is a visible image-quality defect. No exact lettering was requested, so this is not a failed literal subject prompt. FLUX.2 4B/9B and DWD offer broader convincing populated café scenes with clearer room layout; their distant menu lettering is imperfect too, but less salient. DreamLite Mobile and Base capture café context but prominent sign text is malformed; Qwen gives a coffee-cup close-up without a clear shop environment (partial). No people or particular style were specified. SeFi's literal prompt passes, but does not share the leading quality preference for this case.

**Historical six-model review:** Tie — Tie among coherent prior café interiors; Qwen is only a close-up cup. DWD and both FLUX models show coherent café interiors; DreamLite signage contains invented text.

**Qwen source fidelity:** Partial — Well-rendered latte art and cup on wood; only a blurred chair suggests a café, no plain shop scene.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T07.png" width="300" alt="A07 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 175.376 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T07.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Partial fidelity: convincing photographic cappuccino close-up in a white cup on a wood table, with blurred background, but no recognizable coffee-shop interior, barista counter or room context. Similar framing omission as Qwen Turbo. The source FLUX2 4B/9B and DWD coffee-shop scenes remain preferred.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `b9aa069d15acce098cd11c7331a60052731cec495f51f19e092351caefbbe9af`. Encode 2.024 s, denoise 175.376 s, decode 11.304 s, entire staged case 341.030 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/07/output.png" width="300" alt="A07 FLUX.3 Image Klein original"><br>512×512 · 76.583 s<br>[result record](flux3-image-klein/07/result.json) | <img src="moss-image/outputs/sft_T07.png" width="300" alt="A07 MOSS SFT (+HQ for B) original"><br>512×512 · 130.291 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T07.png" width="300" alt="A07 MOSS Base UD-Q4_K_XL original"><br>512×512 · 131.196 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** FLUX. FLUX depicts an actual café interior, counter, barista and patrons; MOSS SFT gives a coffee-cup promotional graphic and unnecessary distorted lettering. MOSS Base is a logo with misspelled text. FLUX best realizes the literal location.

**MOSS Base context (not ranked in pair):** Logo rather than shop environment; misspelled “Coffee Shap”.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S07.png" width="300" alt="A07 GenFirst Variant A CPU original"><br>384×384 · 38.610 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S07.png" width="300" alt="A07 GenFirst Variant A T4 original"><br>384×384 · 1.638 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A08 (source T08)

**Exact prompt:** city street

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T08.png" width="300" alt="A08 FLUX.2 Klein 4B original"><br>1024×1024 · 25.841 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T08.png" width="300" alt="A08 FLUX.2 Klein 9B original"><br>1024×1024 · 21.517 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T08.png" width="300" alt="A08 DreamLite Base original"><br>1024×1024 · 71.464 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T08.png" width="300" alt="A08 DreamLite Mobile original"><br>1024×1024 · 13.253 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T08.png" width="300" alt="A08 Pruna DWD Klein 4B original"><br>1024×1024 · 28.054 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T08.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T08.png" width="300" alt="A08 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T08.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T08.png" width="300" alt="A08 SeFi Image 5B RL original"><br>1024×1024 · 1542.429 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T08.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: tie. SeFi gives a convincing downtown street with receding road perspective, brick and stone façades, glass tower, distant cars and pedestrians walking on sidewalks. FLUX.2 4B/9B and DWD similarly show plausible city canyons with more traffic and richer street-level activity; Qwen depicts a wide tree-lined urban road with apartment towers. DreamLite outputs capture distinct urban scenes but have more painterly or simplified architectural and vehicle edges. All seven show city streets. The prompt does not specify crowd density, location or style; no sole winner among the strongest faithful compositions.

**Historical six-model review:** Tie — All city streets recognizable; DWD and FLUX have convincing urban depth.

**Qwen source fidelity:** Full — Coherent broad city road, lane markings, vehicles, trees and high-rise background.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T08.png" width="300" alt="A08 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 175.746 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T08.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Full literal fidelity. Wide paved urban street with marked lanes, streetlight, a moving car, bordering trees and a distant apartment-tower skyline under clear blue sky; credible open urban roadway, similar broader city context to Qwen Turbo. Strong literal match; generic prompt specifies no dense sidewalk or framing, no sole winner.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `491800dca650b57c87e2c1f4045f1139217798860960a2a3b9f6fa9d9274207e`. Encode 1.992 s, denoise 175.746 s, decode 11.419 s, entire staged case 337.631 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/08/output.png" width="300" alt="A08 FLUX.3 Image Klein original"><br>512×512 · 65.770 s<br>[result record](flux3-image-klein/08/result.json) | <img src="moss-image/outputs/sft_T08.png" width="300" alt="A08 MOSS SFT (+HQ for B) original"><br>512×512 · 129.711 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T08.png" width="300" alt="A08 MOSS Base UD-Q4_K_XL original"><br>512×512 · 129.832 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** MOSS SFT (slight). Both clearly depict city streets. MOSS SFT has a strong centered avenue, coherent vanishing point and evening lighting; FLUX has more foreground activity (cyclist and crossing) but a cluttered composition. Subjective preference for MOSS composition, not a semantic failure by FLUX.

**MOSS Base context (not ranked in pair):** Recognizable urban street with buildings, vehicles and pedestrians.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S08.png" width="300" alt="A08 GenFirst Variant A CPU original"><br>384×384 · 41.819 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S08.png" width="300" alt="A08 GenFirst Variant A T4 original"><br>384×384 · 1.622 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A09 (source T09)

**Exact prompt:** robot

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T09.png" width="300" alt="A09 FLUX.2 Klein 4B original"><br>1024×1024 · 25.746 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T09.png" width="300" alt="A09 FLUX.2 Klein 9B original"><br>1024×1024 · 21.417 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T09.png" width="300" alt="A09 DreamLite Base original"><br>1024×1024 · 71.257 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T09.png" width="300" alt="A09 DreamLite Mobile original"><br>1024×1024 · 13.332 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T09.png" width="300" alt="A09 Pruna DWD Klein 4B original"><br>1024×1024 · 28.051 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T09.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T09.png" width="300" alt="A09 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T09.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T09.png" width="300" alt="A09 SeFi Image 5B RL original"><br>1024×1024 · 1544.730 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T09.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: tie. SeFi depicts a polished, dark cinematic metallic android portrait, with coherent panel seams, illuminated eyes and exposed neck mechanisms. Qwen gives a brighter frontal android portrait with intricate mechanical parts. FLUX.2 4B/9B and DWD produce convincing full-body robots, with 9B's industrial setting giving particularly rich staging. DreamLite Mobile and Base show clear, stylized compact robot portraits; Base has clean glossy surfaces. All seven satisfy the generic robot prompt. The requested input does not specify style, pose or framing, so no sole quality winner is justified.

**Historical six-model review:** FLUX2 9B — Full-body robot has detailed articulated armor and cohesive cinematic setting.

**Qwen source fidelity:** Full — Clean humanoid robot portrait, mechanical neck, torso and joints on a plain studio background.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T09.png" width="300" alt="A09 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 176.348 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T09.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Full literal fidelity. A detailed seated white humanoid robot with joint panels, exposed mechanical mechanisms and a neutral studio backdrop, polished realistic surfaces and expressive pose. Some stylized asymmetry/scuffing, but no specific robot type or pose requested; competitive with the other full robot outputs and no sole winner.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `a37504523f9e904bf9434281890cb32a5ba132c602882d58e1569d045c7d5e09`. Encode 1.947 s, denoise 176.348 s, decode 11.376 s, entire staged case 349.805 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/09/output.png" width="300" alt="A09 FLUX.3 Image Klein original"><br>512×512 · 64.493 s<br>[result record](flux3-image-klein/09/result.json) | <img src="moss-image/outputs/sft_T09.png" width="300" alt="A09 MOSS SFT (+HQ for B) original"><br>512×512 · 129.810 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T09.png" width="300" alt="A09 MOSS Base UD-Q4_K_XL original"><br>512×512 · 129.719 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** FLUX. FLUX presents a detailed, coherent full-body humanoid robot in a workshop. MOSS SFT has a charming robot but includes large garbled, unsolicited text, while Base is a minimal drawing. FLUX avoids that distraction.

**MOSS Base context (not ranked in pair):** Minimal stylized robot-head line drawing, valid generic robot but much less detail.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S09.png" width="300" alt="A09 GenFirst Variant A CPU original"><br>384×384 · 41.020 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S09.png" width="300" alt="A09 GenFirst Variant A T4 original"><br>384×384 · 1.632 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

### A10 (source T10)

**Exact prompt:** red sports car

**Seed:** 42.

#### Native 1024² cohort

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | DreamLite Base | DreamLite Mobile |
|---|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/T10.png" width="300" alt="A10 FLUX.2 Klein 4B original"><br>1024×1024 · 25.809 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/T10.png" width="300" alt="A10 FLUX.2 Klein 9B original"><br>1024×1024 · 21.402 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="consolidated-six-model/dreamlite-base/outputs/T10.png" width="300" alt="A10 DreamLite Base original"><br>1024×1024 · 71.093 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/T10.png" width="300" alt="A10 DreamLite Mobile original"><br>1024×1024 · 13.325 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

| Pruna DWD Klein 4B | Qwen Image 2.1 Turbo | SeFi Image 5B RL |
|---|---|---|
| <img src="consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T10.png" width="300" alt="A10 Pruna DWD Klein 4B original"><br>1024×1024 · 27.399 s<br>[result record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T10.json) | <img src="qwen21-turbo-dual-t4-10/outputs/T10.png" width="300" alt="A10 Qwen Image 2.1 Turbo original"><br>1024×1024<br>[result record](qwen21-turbo-dual-t4-10/results/T10.json) | <img src="consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T10.png" width="300" alt="A10 SeFi Image 5B RL original"><br>1024×1024 · 1545.768 s<br>[result record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T10.json) |

**Latest seven-model comparison:** SeFi fidelity full. Preference: tie. SeFi shows a credible red sports coupe with coherent body panels, wheels, sunlit reflections and shadows, in a clean outdoor composition. Qwen, FLUX.2 4B/9B and DWD also provide believable red sports-car photographs; FLUX.2 4B and DWD have attractive roadside framing, while the 9B image includes a conspicuous malformed background shop sign. DreamLite Mobile and Base depict recognizable red coupes, but crop more of the vehicle and have less precise surface/wheel details. All seven satisfy the literal subject and color. The prompt does not specify a brand, environment or framing; no sole winner among the strongest images. No model's logo accuracy is scored here.

**Historical six-model review:** Tie — All show a convincing red sports car; composition varies, no additional requirement.

**Qwen source fidelity:** Full — Plausible vivid red sports car, three-quarter angle, visible wheels and coherent reflections.

Additional pilot/pending 1024² slots (not in previous seven-way review):

| SeFi Image 1B Turbo | SeFi Image 1B Base | Qwen Image 2.1 Base | Krea2 Turbo INT8 |
|---|---|---|---|
| **Pending — no exact original** | **Pending — no exact original** | <img src="strict-matched-40/actual/qwen21-base/T10.png" width="300" alt="A10 Qwen Image 2.1 Base original"><br>1024×1024 RGBA · 175.551 s denoise<br>[result record](strict-matched-40/actual/qwen21-base/T10.json) | **Pending — no exact original** |

**Incremental Qwen Image 2.1 Base:** Full literal fidelity. Photographic red sports coupe from front three-quarter angle, visible wheels, clean body panels and distinctive red finish in a simple outdoor composition; believable windshield/reflections. Generic prompt specifies no make, logo or framing. Strong match comparable with the other faithful same-resolution sports-car outputs; no sole winner.

**Qwen Base verification:** same exact official 26-file manifest, 40 native finite steps CFG1, actual split text layers 13/23 and DiT blocks640/640, experimental FP16 TE/DiT + FP32 VAE. Native RGBA PNG 1024² SHA256 `9fd626673ef21d782627b49ad391224cb17b2fd60ea5ccf7e30ebaae8ed4aec8`. Encode 1.938 s, denoise 175.551 s, decode 11.320 s, entire staged case 349.829 s.

#### Native 512² cohort

| FLUX.3 Image Klein | MOSS SFT (+HQ for B) | MOSS Base UD-Q4_K_XL | MOSS community merged 4-step Q4_0 |
|---|---|---|---|
| <img src="flux3-image-klein/10/output.png" width="300" alt="A10 FLUX.3 Image Klein original"><br>512×512 · 56.791 s<br>[result record](flux3-image-klein/10/result.json) | <img src="moss-image/outputs/sft_T10.png" width="300" alt="A10 MOSS SFT (+HQ for B) original"><br>512×512 · 129.759 s<br>[result record](moss-image/metadata/results.json) | <img src="moss-image/outputs/base_T10.png" width="300" alt="A10 MOSS Base UD-Q4_K_XL original"><br>512×512 · 130.577 s<br>[result record](moss-image/metadata/results.json) | **Pending — no exact original** |

**Source FLUX.3/MOSS SFT pair:** Tie. Both depict realistic red sports cars in motion. FLUX adds a race-track setting, detailed reflections and race number; MOSS SFT shows a coherent road-going sports car with attractive motion blur. Neither road/track nor car type was specified.

**MOSS Base context (not ranked in pair):** Red sports car driving on road, clear requested subject.

#### Native 384² cohort

| GenFirst Variant A CPU | GenFirst Variant A T4 |
|---|---|
| <img src="historical-models/genfirst/cpu/S10.png" width="300" alt="A10 GenFirst Variant A CPU original"><br>384×384 · 33.535 s<br>[result record](historical-models/genfirst/results.json) | <img src="historical-models/genfirst/gpu/S10.png" width="300" alt="A10 GenFirst Variant A T4 original"><br>384×384 · 1.632 s<br>[result record](historical-models/genfirst/results.json) |

**Source CPU/T4 pair:** Tie: GenFirst CPU/T4 very close visual content; no byte parity asserted.

## B — Tiny text editing (replace/remove)

Canonical original input is displayed for every prompt. All actual image outputs are 512×512. Other non-compatible slots follow the support matrix above.

### B01 (source C01)

**Exact prompt:** Replace only the exact text "Nilan Cove" with "Mira Vale". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`

<img src="synthetic-card-tiny-text/inputs/E01.png" width="320" alt="B01 exact_shared_model_input">

**Operation:** replace; protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C01.png" width="300" alt="B01 FLUX.2 Klein 4B original"><br>512×512 · 5/5 · 21.950 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C01.png" width="300" alt="B01 FLUX.2 Klein 9B original"><br>512×512 · 5/5 · 11.629 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E01/output.png" width="300" alt="B01 FLUX.3 Image Klein original"><br>512×512 · 5/5 · 98.543 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E01/output.png" width="300" alt="B01 MOSS SFT (+HQ for B) original"><br>512×512 · 3/5 · 293.785 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E01/output.png" width="300" alt="B01 DreamLite Base original"><br>512×512 · 0/5 · 257.223 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E01/output.png" width="300" alt="B01 DreamLite Mobile original"><br>512×512 · 0/5 · 28.270 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** Mira Vale is legible in the display label; other fields and warning are preserved (OCR misreads a glyph). OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Mira Vale is visually readable in the correct display slot; the r/a glyphs are slightly distorted and OCR reads Miria Vale. All five protected strings detected. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Mira Vale in requested field; card and warning remain readable. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Mira Vale in target field but several controls vanish and illustration is redrawn. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Target and warning garbled; black bottom area. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Target and warning garbled; card shifted and black bottom. OCR-undetected protected strings: `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

### B02 (source C02)

**Exact prompt:** Replace only the exact text "DEMO-072" with "DEMO-079". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`

<img src="synthetic-card-tiny-text/inputs/E02.png" width="320" alt="B02 exact_shared_model_input">

**Operation:** replace; protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C02.png" width="300" alt="B02 FLUX.2 Klein 4B original"><br>512×512 · 5/5 · 22.177 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C02.png" width="300" alt="B02 FLUX.2 Klein 9B original"><br>512×512 · 5/5 · 11.435 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E02/output.png" width="300" alt="B02 FLUX.3 Image Klein original"><br>512×512 · 5/5 · 95.931 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E02/output.png" width="300" alt="B02 MOSS SFT (+HQ for B) original"><br>512×512 · 0.5/5 · 296.328 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E02/output.png" width="300" alt="B02 DreamLite Base original"><br>512×512 · 0/5 · 279.948 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E02/output.png" width="300" alt="B02 DreamLite Mobile original"><br>512×512 · 0/5 · 31.010 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** DEMO-079 appears in sample-code field, with all five protected strings detected; crop OCR adds spurious 2. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** DEMO-079 appears exactly in the sample-code slot; protected name, collection, note and warning remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** DEMO-079 in sample code; other fields preserved. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** DEMO-079 is placed upper-right, outside requested sample-code field; multiple controls erased. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Garbled target and warning; black footer. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Corrupt glyphs and warning, oversized black bottom. OCR-undetected protected strings: `Nilan Cove`, `Cedar Gallery`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

### B03 (source C03)

**Exact prompt:** Replace only the exact text "Cedar Gallery" with "Dune Gallery". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`

<img src="synthetic-card-tiny-text/inputs/E03.png" width="320" alt="B03 exact_shared_model_input">

**Operation:** replace; protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C03.png" width="300" alt="B03 FLUX.2 Klein 4B original"><br>512×512 · 2/5 · 22.414 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C03.png" width="300" alt="B03 FLUX.2 Klein 9B original"><br>512×512 · 5/5 · 11.459 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E03/output.png" width="300" alt="B03 FLUX.3 Image Klein original"><br>512×512 · 5/5 · 83.963 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E03/output.png" width="300" alt="B03 MOSS SFT (+HQ for B) original"><br>512×512 · 0.5/5 · 296.067 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E03/output.png" width="300" alt="B03 DreamLite Base original"><br>512×512 · 0/5 · 238.807 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E03/output.png" width="300" alt="B03 DreamLite Mobile original"><br>512×512 · 0/5 · 21.499 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** Dune Gallery replaces the protected display name instead of the collection value; collection reads Colle. OCR-undetected protected strings: `Nilan Cove`.
- **FLUX.2 Klein 9B (NF4):** Dune Gallery edits the collection in the correct place; protected display name and rest of card remain. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Dune Gallery replaces collection in place; display name retained. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Collection target erased; avatar replaced by photorealistic orb and fields destroyed. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Collection and heading garbled, black footer. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Collection garbled, part of graphic redrawn into landscape and black bottom. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Ink: blue`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

### B04 (source C04)

**Exact prompt:** Replace only the exact text "Ink: blue" with "Ink: teal". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`

<img src="synthetic-card-tiny-text/inputs/E04.png" width="320" alt="B04 exact_shared_model_input">

**Operation:** replace; protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C04.png" width="300" alt="B04 FLUX.2 Klein 4B original"><br>512×512 · 2.5/5 · 22.294 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C04.png" width="300" alt="B04 FLUX.2 Klein 9B original"><br>512×512 · 5/5 · 11.578 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E04/output.png" width="300" alt="B04 FLUX.3 Image Klein original"><br>512×512 · 5/5 · 78.747 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E04/output.png" width="300" alt="B04 MOSS SFT (+HQ for B) original"><br>512×512 · 0.5/5 · 296.416 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E04/output.png" width="300" alt="B04 DreamLite Base original"><br>512×512 · 0/5 · 226.541 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E04/output.png" width="300" alt="B04 DreamLite Mobile original"><br>512×512 · 0/5 · 20.224 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.2 Klein 9B (NF4) / FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** Target visibly reads Ink: teae, not teal; adjacent card survives. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Ink: teal is exact in the correct note field. The model recolors both note and protected display name green, so visual color preservation is imperfect despite exact target and all five protected strings. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Ink: teal in requested design-note field; controls survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Multiple misplaced green fragments and original Ink: blue; neighboring text destroyed. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`.
- **DreamLite Base CPU (historical):** Teal avatar and footer instead of local glyph replacement; text corrupted. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Teal color spills through header/footer; target not legible. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Version 3.1`, `DEMO / NOT IDENTIFICATION`.

### B05 (source C05)

**Exact prompt:** Remove only the exact text "Version 3.1" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `022988bbfa0d536b8fc16f03228c72430d828b7c00cd4b62b2332a7fd4d79d01`

<img src="synthetic-card-tiny-text/inputs/E05.png" width="320" alt="B05 exact_shared_model_input">

**Operation:** remove; protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C05.png" width="300" alt="B05 FLUX.2 Klein 4B original"><br>512×512 · 2.5/5 · 22.226 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C05.png" width="300" alt="B05 FLUX.2 Klein 9B original"><br>512×512 · 2/5 · 11.731 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E05/output.png" width="300" alt="B05 FLUX.3 Image Klein original"><br>512×512 · 5/5 · 71.873 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E05/output.png" width="300" alt="B05 MOSS SFT (+HQ for B) original"><br>512×512 · 0/5 · 296.760 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E05/output.png" width="300" alt="B05 DreamLite Base original"><br>512×512 · 0/5 · 251.999 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E05/output.png" width="300" alt="B05 DreamLite Mobile original"><br>512×512 · 0/5 · 30.670 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** Version 3.1 remains visible; layout otherwise retained. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Old Version 3.1 disappears, but the EXTRA NOTE heading also vanishes and the protected Cedar Gallery value is truncated to Cedar. Not selective. OCR-undetected protected strings: `Cedar Gallery`.
- **FLUX.3 Image Klein:** Extra-note value selectively blanked; other fields survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Deletes much of the card text, not a selective removal. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Garbled values, warning/footer corruption; not selective. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled remaining text and background, broad footer loss. OCR-undetected protected strings: `Nilan Cove`, `DEMO-072`, `Cedar Gallery`, `Ink: blue`, `DEMO / NOT IDENTIFICATION`.

### B06 (source C06)

**Exact prompt:** Replace only the exact text "Oren Pike" with "Tavi West". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`

<img src="synthetic-card-tiny-text/inputs/E06.png" width="320" alt="B06 exact_shared_model_input">

**Operation:** replace; protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C06.png" width="300" alt="B06 FLUX.2 Klein 4B original"><br>512×512 · 5/5 · 22.305 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C06.png" width="300" alt="B06 FLUX.2 Klein 9B original"><br>512×512 · 5/5 · 11.801 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E06/output.png" width="300" alt="B06 FLUX.3 Image Klein original"><br>512×512 · 4.5/5 · 72.764 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E06/output.png" width="300" alt="B06 MOSS SFT (+HQ for B) original"><br>512×512 · 3/5 · 296.860 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E06/output.png" width="300" alt="B06 DreamLite Base original"><br>512×512 · 0/5 · 228.169 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E06/output.png" width="300" alt="B06 DreamLite Mobile original"><br>512×512 · 0/5 · 29.714 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.2 Klein 4B / FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** Tavi West in display label; other five controls detected. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Tavi West is exact in the correct display field; protected card values remain legible. OCR-undetected protected strings: none.
- **FLUX.3 Image Klein:** Tavi West is legible; layout retained, some tiny labels less crisp. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Tavi West rendered locally, but sample/collection values erased and avatar changed. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Display name unreadable, top warning blank and footer black. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Target/controls garbled, avatar altered and bottom black. OCR-undetected protected strings: `SAMPLE-418`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

### B07 (source C07)

**Exact prompt:** Replace only the exact text "SAMPLE-418" with "SAMPLE-416". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`

<img src="synthetic-card-tiny-text/inputs/E07.png" width="320" alt="B07 exact_shared_model_input">

**Operation:** replace; protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C07.png" width="300" alt="B07 FLUX.2 Klein 4B original"><br>512×512 · 2/5 · 22.230 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C07.png" width="300" alt="B07 FLUX.2 Klein 9B original"><br>512×512 · 4.5/5 · 11.736 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E07/output.png" width="300" alt="B07 FLUX.3 Image Klein original"><br>512×512 · 2/5 · 62.721 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E07/output.png" width="300" alt="B07 MOSS SFT (+HQ for B) original"><br>512×512 · 0.5/5 · 296.236 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E07/output.png" width="300" alt="B07 DreamLite Base original"><br>512×512 · 0/5 · 283.503 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E07/output.png" width="300" alt="B07 DreamLite Mobile original"><br>512×512 · 0/5 · 21.564 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** SAMPLE-416 is written into protected display-name field while sample-code slot reads wrong/ambiguous digits; OCR target detection alone is misleading. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.2 Klein 9B (NF4):** SAMPLE-416 is exact, including the hyphen, in the correct sample-code slot. Display name remains visible, though one protected OCR string is missed. OCR-undetected protected strings: `DEMO / NOT IDENTIFICATION`.
- **FLUX.3 Image Klein:** Punctuation not exact: SAMPLE.416 rather than SAMPLE-416. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Code and neighboring fields blank; not a valid replacement. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Corrupt target and protected text, black footer. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Unsolicited garbled headline and corrupt field; broad card damage. OCR-undetected protected strings: `Oren Pike`, `Maple Annex`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

### B08 (source C08)

**Exact prompt:** Replace only the exact text "Maple Annex" with "Birch Annex". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`

<img src="synthetic-card-tiny-text/inputs/E08.png" width="320" alt="B08 exact_shared_model_input">

**Operation:** replace; protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C08.png" width="300" alt="B08 FLUX.2 Klein 4B original"><br>512×512 · 2/5 · 22.405 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C08.png" width="300" alt="B08 FLUX.2 Klein 9B original"><br>512×512 · 4.5/5 · 11.679 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E08/output.png" width="300" alt="B08 FLUX.3 Image Klein original"><br>512×512 · 4/5 · 71.756 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E08/output.png" width="300" alt="B08 MOSS SFT (+HQ for B) original"><br>512×512 · 0.5/5 · 295.960 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E08/output.png" width="300" alt="B08 DreamLite Base original"><br>512×512 · 0/5 · 261.154 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E08/output.png" width="300" alt="B08 DreamLite Mobile original"><br>512×512 · 0/5 · 14.047 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.2 Klein 9B (NF4). A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** Birch Ancenx-like text replaces protected display name; collection still resembles Maple Annex. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.2 Klein 9B (NF4):** Birch Annex is exact in the correct collection field, but the protected Oren Pike display name is overwritten by Birch Amax. Target credit only; collateral loss penalized under controls. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.3 Image Klein:** Birch Annex in collection field; layout retained. OCR-undetected protected strings: `SAMPLE-418`, `Draft 07`.
- **MOSS SFT + HQ:** Birch/Annex duplicated in wrong fields, target slot lost. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`.
- **DreamLite Base CPU (historical):** Illegible collection and partially missing heading. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Unsolicited large headline and corrupted collection/footer. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Panel: left`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

### B09 (source C09)

**Exact prompt:** Replace only the exact text "Panel: left" with "Panel: right". Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`

<img src="synthetic-card-tiny-text/inputs/E09.png" width="320" alt="B09 exact_shared_model_input">

**Operation:** replace; protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C09.png" width="300" alt="B09 FLUX.2 Klein 4B original"><br>512×512 · 2.5/5 · 22.112 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C09.png" width="300" alt="B09 FLUX.2 Klein 9B original"><br>512×512 · 2/5 · 11.653 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E09/output.png" width="300" alt="B09 FLUX.3 Image Klein original"><br>512×512 · 2/5 · 68.844 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E09/output.png" width="300" alt="B09 MOSS SFT (+HQ for B) original"><br>512×512 · 0.5/5 · 295.954 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E09/output.png" width="300" alt="B09 DreamLite Base original"><br>512×512 · 0/5 · 257.621 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E09/output.png" width="300" alt="B09 DreamLite Mobile original"><br>512×512 · 0/5 · 10.498 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** No exact visual target winner. Highest relative composite: FLUX.2 Klein 4B. A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** Design note remains closer to Panel: left or illegible Ieit; not exact right. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Panel: right replaces protected display-name field, while original design note still says Panel: left. Wrong-field edit fails. OCR-undetected protected strings: `Oren Pike`.
- **FLUX.3 Image Klein:** Panel zight rather than Panel: right; close but not exact. OCR-undetected protected strings: `Draft 07`.
- **MOSS SFT + HQ:** Wrong/right fragments in other positions; original field lost. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`.
- **DreamLite Base CPU (historical):** Target glyphs and main warning missing; black bottom. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Large corrupt headline/controls; target not in slot. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Draft 07`, `DEMO / NOT IDENTIFICATION`.

**No exact visual target winner.** Highest relative composite: FLUX.2 Klein 4B. A tie is diagnostic, not pixel-perfect certification.

### B10 (source C10)

**Exact prompt:** Remove only the exact text "Draft 07" and fill the small area with the existing card background. Preserve all other text, layout, colors, illustrated avatar, and the prominent DEMO / NOT IDENTIFICATION warning unchanged.

**Seed:** 42.

**Canonical exact input** — SHA256 `fd356a79c44eac7ca641245fcdf1618ec082c50343a25d9afe438ba48103312c`

<img src="synthetic-card-tiny-text/inputs/E10.png" width="320" alt="B10 exact_shared_model_input">

**Operation:** remove; protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/C10.png" width="300" alt="B10 FLUX.2 Klein 4B original"><br>512×512 · 2.5/5 · 22.322 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/C10.png" width="300" alt="B10 FLUX.2 Klein 9B original"><br>512×512 · 0.5/5 · 11.640 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="synthetic-card-tiny-text/flux/E10/output.png" width="300" alt="B10 FLUX.3 Image Klein original"><br>512×512 · 5/5 · 67.881 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="synthetic-card-tiny-text/moss/E10/output.png" width="300" alt="B10 MOSS SFT (+HQ for B) original"><br>512×512 · 0/5 · 298.465 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/base/E10/output.png" width="300" alt="B10 DreamLite Base original"><br>512×512 · 0/5 · 228.810 s<br>[result record](consolidated-six-model/tiny_metrics.json) | <img src="consolidated-six-model/dreamlite-historical-cpu/mobile/E10/output.png" width="300" alt="B10 DreamLite Mobile original"><br>512×512 · 0/5 · 14.485 s<br>[result record](consolidated-six-model/tiny_metrics.json) |

**Source comparison:** Highest composite (visual target + shared OCR controls): FLUX.3 Image Klein. A tie is diagnostic, not pixel-perfect certification.

**Source visual assessment:**
- **FLUX.2 Klein 4B:** Draft 07 remains, so removal fails. OCR-undetected protected strings: none.
- **FLUX.2 Klein 9B (NF4):** Old Draft 07 disappears only because almost all central fields are deleted. This is broad erasure, not selective removal. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`.
- **FLUX.3 Image Klein:** Only extra-note value blanked while field labels survive. OCR-undetected protected strings: none.
- **MOSS SFT + HQ:** Deletes almost all central card text, not selective. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Base CPU (historical):** Garbled retained target/neighbor text and black footer. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.
- **DreamLite Mobile CPU (historical):** Garbled controls and broad footer damage, not selective. OCR-undetected protected strings: `Oren Pike`, `SAMPLE-418`, `Maple Annex`, `Panel: left`, `DEMO / NOT IDENTIFICATION`.

## C — Source-preserving image-to-image editing

Canonical original input is displayed for every prompt. All actual image outputs are 512×512. Other non-compatible slots follow the support matrix above.

### C01 (source I01)

**Exact prompt:** A realistic blue ceramic mug on a wooden table, preserve the mug and table positions

**Seed:** 42.

**Canonical exact input** — SHA256 `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

<img src="flux3-moss-strict-38/cases/I01/input.png" width="320" alt="C01 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/I01.png" width="300" alt="C01 FLUX.2 Klein 4B original"><br>512×512 · 28.738 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/I01.png" width="300" alt="C01 FLUX.2 Klein 9B original"><br>512×512 · 14.858 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="flux3-moss-strict-38/cases/I01/flux.png" width="300" alt="C01 FLUX.3 Image Klein original"><br>512×512 · 69.131 s<br>[result record](flux3-moss-strict-38/cases/I01/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I01/moss.png" width="300" alt="C01 MOSS SFT (+HQ for B) original"><br>512×512 · 95.420 s<br>[result record](flux3-moss-strict-38/cases/I01/matched_result.json) | <img src="consolidated-six-model/dreamlite-base/outputs/I01.png" width="300" alt="C01 DreamLite Base original"><br>512×512 · 32.504 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/I01.png" width="300" alt="C01 DreamLite Mobile original"><br>512×512 · 14.492 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX changes the red cup to blue, realistic reflective ceramic on wood, retaining the cup and plant positions. MOSS retains the red flat illustration with only small color/contrast changes. Source layout preservation alone does not satisfy the requested transformation.

**Source FLUX.2 4B/9B and DreamLite four-model panel:** Preference: 9B. 9B retains red source plant-pot color as warm brown, one mug handle and relative composition; 4B changes pot to gray, Base darkens table, Mobile loses plant and adds handle.

**Scope:** Source pair and additional four-panel judgments preserved; no new six-way ranking.

### C02 (source I03)

**Exact prompt:** A matte white mug beside a small plant, bright morning window light

**Seed:** 42.

**Canonical exact input** — SHA256 `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

<img src="flux3-moss-strict-38/cases/I03/input.png" width="320" alt="C02 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/I03.png" width="300" alt="C02 FLUX.2 Klein 4B original"><br>512×512 · 21.939 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/I03.png" width="300" alt="C02 FLUX.2 Klein 9B original"><br>512×512 · 9.918 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="flux3-moss-strict-38/cases/I03/flux.png" width="300" alt="C02 FLUX.3 Image Klein original"><br>512×512 · 63.849 s<br>[result record](flux3-moss-strict-38/cases/I03/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I03/moss.png" width="300" alt="C02 MOSS SFT (+HQ for B) original"><br>512×512 · 95.818 s<br>[result record](flux3-moss-strict-38/cases/I03/matched_result.json) | <img src="consolidated-six-model/dreamlite-base/outputs/I03.png" width="300" alt="C02 DreamLite Base original"><br>512×512 · 34.407 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/I03.png" width="300" alt="C02 DreamLite Mobile original"><br>512×512 · 10.826 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX changes the mug to matte white, keeps the plant to the right and adds a visible diagonal sunbeam and shadow. MOSS leaves a muted red mug with no distinct morning window illumination.

**Source FLUX.2 4B/9B and DreamLite four-model panel:** Preference: 9B. 9B keeps sparse two-leaf plant like the source and makes convincing matte white mug in bright window light; 4B changes plant into dense foliage, both DreamLite are less photographic.

**Scope:** Source pair and additional four-panel judgments preserved; no new six-way ranking.

### C03 (source I04)

**Exact prompt:** A sleek bright yellow sports car on a grey road, preserve side profile and road layout

**Seed:** 42.

**Canonical exact input** — SHA256 `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

<img src="flux3-moss-strict-38/cases/I04/input.png" width="320" alt="C03 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/I04.png" width="300" alt="C03 FLUX.2 Klein 4B original"><br>512×512 · 21.867 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/I04.png" width="300" alt="C03 FLUX.2 Klein 9B original"><br>512×512 · 10.213 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="flux3-moss-strict-38/cases/I04/flux.png" width="300" alt="C03 FLUX.3 Image Klein original"><br>512×512 · 66.924 s<br>[result record](flux3-moss-strict-38/cases/I04/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I04/moss.png" width="300" alt="C03 MOSS SFT (+HQ for B) original"><br>512×512 · 96.008 s<br>[result record](flux3-moss-strict-38/cases/I04/matched_result.json) | <img src="consolidated-six-model/dreamlite-base/outputs/I04.png" width="300" alt="C03 DreamLite Base original"><br>512×512 · 32.417 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/I04.png" width="300" alt="C03 DreamLite Mobile original"><br>512×512 · 10.237 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: No exact winner. FLUX renders a sleek yellow sports car in side view on the grey road, but turns the car toward the left and changes its outline compared with the original right-facing profile. MOSS recolors the right-facing geometry yellow and preserves the road, but retains the very boxy flat original car. The requested shape transformation and preserve-profile constraint are not both clearly met.

**Source FLUX.2 4B/9B and DreamLite four-model panel:** Preference: 4B. 4B preserves continuous horizontal road stripe beneath a realistic yellow car; 9B adds dashed lane markings, Base remains angular drawing, Mobile changes road layout.

**Scope:** Source pair and additional four-panel judgments preserved; no new six-way ranking.

### C04 (source I05)

**Exact prompt:** A vintage dark green sports car on the same road, preserve composition

**Seed:** 42.

**Canonical exact input** — SHA256 `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

<img src="flux3-moss-strict-38/cases/I05/input.png" width="320" alt="C04 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/I05.png" width="300" alt="C04 FLUX.2 Klein 4B original"><br>512×512 · 22.077 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/I05.png" width="300" alt="C04 FLUX.2 Klein 9B original"><br>512×512 · 10.440 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="flux3-moss-strict-38/cases/I05/flux.png" width="300" alt="C04 FLUX.3 Image Klein original"><br>512×512 · 65.675 s<br>[result record](flux3-moss-strict-38/cases/I05/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I05/moss.png" width="300" alt="C04 MOSS SFT (+HQ for B) original"><br>512×512 · 96.893 s<br>[result record](flux3-moss-strict-38/cases/I05/matched_result.json) | <img src="consolidated-six-model/dreamlite-base/outputs/I05.png" width="300" alt="C04 DreamLite Base original"><br>512×512 · 32.573 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/I05.png" width="300" alt="C04 DreamLite Mobile original"><br>512×512 · 9.934 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX (partial). FLUX produces a dark-green vintage-style side-view coupe and preserves the road stripe and overall layout, but turns the car left and shifts its size. MOSS retains the red original car and thus misses the explicit green vintage change.

**Source FLUX.2 4B/9B and DreamLite four-model panel:** Preference: tie. 4B/9B both make realistic vintage dark-green side profile and preserve road line. DreamLite Mobile crops car and Base changes angle. Joint 4B/9B preference.

**Scope:** Source pair and additional four-panel judgments preserved; no new six-way ranking.

### C05 (source I07)

**Exact prompt:** A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees

**Seed:** 42.

**Canonical exact input** — SHA256 `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e`

<img src="flux3-moss-strict-38/cases/I07/input.png" width="320" alt="C05 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I07.png" width="300" alt="C05 FLUX.2 Klein 4B original"><br>512×512 · 27.858 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I07.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I07.png" width="300" alt="C05 FLUX.2 Klein 9B original"><br>512×512 · 13.612 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I07.json) | <img src="flux3-moss-strict-38/cases/I07/flux.png" width="300" alt="C05 FLUX.3 Image Klein original"><br>512×512 · 64.628 s<br>[result record](flux3-moss-strict-38/cases/I07/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I07/moss.png" width="300" alt="C05 MOSS SFT (+HQ for B) original"><br>512×512 · 97.246 s<br>[result record](flux3-moss-strict-38/cases/I07/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I07.png" width="300" alt="C05 DreamLite Base original"><br>512×512 · 32.817 s<br>[result record](strict-matched-40/actual/dreamlite-base/I07.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I07.png" width="300" alt="C05 DreamLite Mobile original"><br>512×512 · 17.782 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I07.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX creates a sunset sky with orange/purple light, snow caps, and the two-mountain/tree geometry still recognizable. MOSS retains virtually the same blue-grey mountains and pale daylight sky, missing sunset.

**Incremental actual comparison (FLUX.2 4B, FLUX.3, MOSS):** FLUX.2 4B renders a vivid realistic winter sunset with snow-covered tall left and smaller right peaks and abundant evergreen trees. Both major peak apices and broad silhouette survive, but individual foreground trees and flat-vector layout are substantially re-rendered, with extra slopes. FLUX.3 better preserves the original exact stylized mountain and evenly spaced tree-row geometry while adding sunset and snow; MOSS largely retains the source but misses the requested sunset. Preference among three available originals: FLUX.3 for strict preservation; FLUX.2 4B for realistic scene rendering. Not a six-way verdict.

**Incremental DreamLite Mobile comparison:** Mobile depicts an orange sunset, snow on the tall peak, and a dark evergreen forest with the original triangular foreground tree row; the smaller right peak is less distinct and the scene is soft/partly posterized. FLUX.3 remains strongest for exact silhouette and tree-row geometry; 4B stronger realistic snow landscape. MOSS misses sunset.

**Incremental DreamLite Base comparison:** Base shows a vivid orange sunset behind dark trees and retains the row of triangular foreground trees, but loses both central mountain silhouettes and snow. It therefore fails the explicit shape/snow constraints; FLUX.3 remains strongest for source preservation, 4B realistic landscape, Mobile retains more of the peaks.

**Final six-model visual comparison (including FLUX.2 9B):** 9B produces a dramatic realistic orange-red sunset, retains two snow-covered triangular peaks and foreground repeated pine row more closely than 4B, though the exact flat illustrated geometry is re-rendered. Six-way preference: FLUX.3 for strict source silhouette/tree-row alignment and requested sunset; 9B for realistic winter rendering. 4B close; both DreamLite and MOSS have noted compromises.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `b9b95c2b44bafeef70aa371f2a4aa702ba46bfbb9ed6e10263202163608a4a08`, inference 13.612 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `723256154405f00aadb6b25825bcab2ccf7d5166a532068c6b794d614d868ca9`. Inference 32.817 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `38fc196e06aebce905fb4d4241a8a49e99fb4570c2110d5087f1432520e514ab`. Inference 17.782 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** exact original input SHA256, seed42, pinned 17 official weight files and source config, native PNG SHA256 `0a591b3e9d97037b5867ac38b6321bbea62d13ffdf9bcceb1527f2227522ab51`; 2 T4 visible, actual GPU0 FP16 CPU-offload, 4 steps CFG1, inference 27.858 s, peak allocated 8.699 GB, reserved 8.827 GB. No split/model-parallel claim.

### C06 (source I08)

**Exact prompt:** A misty green mountain landscape in spring, preserve the scene geometry

**Seed:** 42.

**Canonical exact input** — SHA256 `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e`

<img src="flux3-moss-strict-38/cases/I08/input.png" width="320" alt="C06 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I08.png" width="300" alt="C06 FLUX.2 Klein 4B original"><br>512×512 · 27.982 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I08.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I08.png" width="300" alt="C06 FLUX.2 Klein 9B original"><br>512×512 · 13.550 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I08.json) | <img src="flux3-moss-strict-38/cases/I08/flux.png" width="300" alt="C06 FLUX.3 Image Klein original"><br>512×512 · 66.852 s<br>[result record](flux3-moss-strict-38/cases/I08/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I08/moss.png" width="300" alt="C06 MOSS SFT (+HQ for B) original"><br>512×512 · 97.663 s<br>[result record](flux3-moss-strict-38/cases/I08/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I08.png" width="300" alt="C06 DreamLite Base original"><br>512×512 · 32.542 s<br>[result record](strict-matched-40/actual/dreamlite-base/I08.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I08.png" width="300" alt="C06 DreamLite Mobile original"><br>512×512 · 12.719 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I08.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX adds layered translucent spring mist and greener mountain slopes, retaining the main peaks and rows of evergreen trees. MOSS retains the geometry and makes the slopes a little greener, but does not convincingly depict mist.

**Incremental FLUX.2 4B comparison:** 4B depicts green spring grass/forest and layered white mist, preserving the main twin peak apices and row of triangular foreground trees although extra distant peaks/trees are introduced. Both 4B and FLUX.3 satisfy the mist/green transformation; MOSS source review found no convincing mist. Competitive tie among 4B and FLUX.3; no six-way verdict.

**Incremental DreamLite Mobile comparison:** Mobile adds green mist and keeps both triangular peak apices and the foreground tree row, but intense uniform green tint and soft edges reduce natural detail; 4B/FLUX.3 remain stronger natural mist rendering. MOSS has no convincing mist.

**Incremental DreamLite Base comparison:** Base gives bright green spring foliage, pale mist and a flowering plant, but replaces both distinctive triangular mountain peaks with a diffuse forest hillside. Source geometry is not preserved, unlike FLUX.3/4B and the simpler Mobile rendering.

**Final six-model visual comparison (including FLUX.2 9B):** 9B adds green spring vegetation, layered mist and maintains the two exact prominent triangular peak outlines and foreground pine row. The lightly visible outline strokes are a style artifact, but it preserves source geometry especially well. Six-way preference: 9B/FLUX.3 tie for explicit preservation and mist; 4B also strong natural rendition; MOSS lacks mist and DreamLite geometry/detail weaker.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `97d49be2e71483b78a1cd066e834fd2cd68276a58576e748f361d9a146b04c40`, inference 13.550 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `0497ba5c6eb6cca1389441a3de287777e452edf5b72fae94965b0dbf1cbcfebe`. Inference 32.542 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `80938971d2ffdd8a49524ebfb5b91f69e59f34b5cc7a444bfee4ff223900916b`. Inference 12.719 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `b25e59c5f116954c779d2efb34417fa28a39d8332929dd962fc2ef3f02ea9994`. Inference 27.982 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### C07 (source I10)

**Exact prompt:** A photorealistic white cottage with a red roof, preserve building geometry and path

**Seed:** 42.

**Canonical exact input** — SHA256 `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b`

<img src="flux3-moss-strict-38/cases/I10/input.png" width="320" alt="C07 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I10.png" width="300" alt="C07 FLUX.2 Klein 4B original"><br>512×512 · 22.156 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I10.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I10.png" width="300" alt="C07 FLUX.2 Klein 9B original"><br>512×512 · 9.338 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I10.json) | <img src="flux3-moss-strict-38/cases/I10/flux.png" width="300" alt="C07 FLUX.3 Image Klein original"><br>512×512 · 65.996 s<br>[result record](flux3-moss-strict-38/cases/I10/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I10/moss.png" width="300" alt="C07 MOSS SFT (+HQ for B) original"><br>512×512 · 97.693 s<br>[result record](flux3-moss-strict-38/cases/I10/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I10.png" width="300" alt="C07 DreamLite Base original"><br>512×512 · 33.986 s<br>[result record](strict-matched-40/actual/dreamlite-base/I10.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I10.png" width="300" alt="C07 DreamLite Mobile original"><br>512×512 · 11.667 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I10.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX makes a photorealistic white cottage, red tile roof, two windows, centered door and paved path. MOSS changes the walls toward white and preserves geometry but stays a flat illustration.

**Incremental FLUX.2 4B comparison:** 4B renders white walls, red tiled triangular roof, two windows, centered wooden door and straight path with photorealistic grass. It maintains the original building layout; similarly FLUX.3's source review found faithful photorealism, whereas MOSS stayed flat. Competitive tie between the two FLUX routes; no six-way verdict.

**Incremental DreamLite Mobile comparison:** Mobile produces a white cottage and red roof but adds side perspective/windows, shifts the original front geometry and moves the straight path to the right edge. 4B/FLUX.3 better satisfy exact source preservation and photorealism.

**Incremental DreamLite Base comparison:** Base produces a white cottage with a red tiled roof, but shows an angled side facade, adds a window and removes the original straight central path. Both FLUX routes retain the facade and path more faithfully; Base and Mobile have similar geometry issues.

**Final six-model visual comparison (including FLUX.2 9B):** 9B gives a photorealistic white cottage with a red tiled roof, two windows, centered door and straight paved path, retaining frontal layout and adding surrounding trees. Six-way preference: FLUX.2 4B/9B and FLUX.3 tie for prompt and composition fidelity; DreamLite variants alter the facade/path and MOSS stays flat.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `48724bdd5453141a60754f96ddc60cc37ba0f12d07fd9f3d1cea88bd29aed698`, inference 9.338 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `7e69c4eb3982c658333e06b78ce796eb2cfb6ba6064aece5b50a8b693c716ace`. Inference 33.986 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `8f320a845104f9d8532a484120a31c70ca5eae71b06c977cb4a3d3ded39b19e9`. Inference 11.667 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `e5be5ff927e9f7a07611d5c1a8fa21b2a6337e272c328be32b51c74e7dafdd21`. Inference 22.156 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### C08 (source I11)

**Exact prompt:** A cozy cottage at nighttime with warm lit windows and a starry sky

**Seed:** 42.

**Canonical exact input** — SHA256 `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b`

<img src="flux3-moss-strict-38/cases/I11/input.png" width="320" alt="C08 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I11.png" width="300" alt="C08 FLUX.2 Klein 4B original"><br>512×512 · 21.826 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I11.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I11.png" width="300" alt="C08 FLUX.2 Klein 9B original"><br>512×512 · 9.503 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I11.json) | <img src="flux3-moss-strict-38/cases/I11/flux.png" width="300" alt="C08 FLUX.3 Image Klein original"><br>512×512 · 65.550 s<br>[result record](flux3-moss-strict-38/cases/I11/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I11/moss.png" width="300" alt="C08 MOSS SFT (+HQ for B) original"><br>512×512 · 96.937 s<br>[result record](flux3-moss-strict-38/cases/I11/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I11.png" width="300" alt="C08 DreamLite Base original"><br>512×512 · 36.846 s<br>[result record](strict-matched-40/actual/dreamlite-base/I11.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I11.png" width="300" alt="C08 DreamLite Mobile original"><br>512×512 · 10.936 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I11.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX clearly shows a dark star-filled night, glowing warm windows and porch light at the same cottage location. MOSS warms the walls and window colors a little but keeps a light sky with no stars.

**Incremental FLUX.2 4B comparison:** 4B gives a dark star-filled sky, illuminated windows, porch lights and straight front path, retaining the cottage facade but adding a chimney and small roof window. FLUX.3 also met nighttime and warm-window goals in the source review, unlike MOSS. Both successful; 4B has extra roof details, no sole winner.

**Incremental DreamLite Mobile comparison:** Mobile shows night, stars and warm glowing windows but adds a left wing/extra windows and changes the original symmetrical facade. The two FLUX outputs preserve the requested cottage identity better; MOSS misses night.

**Incremental DreamLite Base comparison:** Base clearly gives a starry night, warm windows and centered path while preserving the simple symmetric facade; it adds horizontal siding and remains strongly illustrative. Both FLUX routes provide more realistic night rendering, while Base more faithfully keeps the original simple layout than Mobile.

**Final six-model visual comparison (including FLUX.2 9B):** 9B depicts a dark star-filled night, two warm glowing windows, centered door/path and simple facade; chimney and shrubbery added. Very dark foreground reduces visible cottage detail. Six-way preference: FLUX.3/4B for clearer realistic night and source cottage; 9B strong if dark nocturnal atmosphere is desired, Base preserves the simple illustration but less photoreal. MOSS misses night.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `47795ca7480969d9ae450eb5f00de47df1ea6f40df0c686a5d495418d95cc518`, inference 9.503 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `a5934a21d6d3af0d9b733828dedd2e662da2f4820fe4f49c344baf4d2e83f846`. Inference 36.846 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `7efe28b062c6329646f85925a82042a94e45f5572566fc2bd136b3edbe5ba661`. Inference 10.936 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `d28ebefb2bb1c11a534b0d80e04bcc02a313fd24ff1fc99ef27c6ced3a2d3f20`. Inference 21.826 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### C09 (source I13)

**Exact prompt:** A blue sphere beside a golden cube on a wooden desk, preserve object placement

**Seed:** 42.

**Canonical exact input** — SHA256 `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab`

<img src="flux3-moss-strict-38/cases/I13/input.png" width="320" alt="C09 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I13.png" width="300" alt="C09 FLUX.2 Klein 4B original"><br>512×512 · 22.485 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I13.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I13.png" width="300" alt="C09 FLUX.2 Klein 9B original"><br>512×512 · 9.736 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I13.json) | <img src="flux3-moss-strict-38/cases/I13/flux.png" width="300" alt="C09 FLUX.3 Image Klein original"><br>512×512 · 63.643 s<br>[result record](flux3-moss-strict-38/cases/I13/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I13/moss.png" width="300" alt="C09 MOSS SFT (+HQ for B) original"><br>512×512 · 96.741 s<br>[result record](flux3-moss-strict-38/cases/I13/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I13.png" width="300" alt="C09 DreamLite Base original"><br>512×512 · 34.540 s<br>[result record](strict-matched-40/actual/dreamlite-base/I13.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I13.png" width="300" alt="C09 DreamLite Mobile original"><br>512×512 · 10.193 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I13.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX (slight). Both preserve the left blue sphere and right golden cube. FLUX gives the sphere shading and a visibly wood-grained desk; MOSS retains nearly flat shapes and brown surface, so the object and material rendition is stronger in FLUX.

**Incremental FLUX.2 4B comparison:** 4B makes a shaded blue sphere left and gold cube right, nearly original positions, in a clean wood-grained desk composition. FLUX.3 also meets object/material fidelity per prior review; MOSS is more flat. Competitive tie for 4B/FLUX.3; no six-way verdict.

**Incremental DreamLite Mobile comparison:** Mobile makes an oversized overlapping blue rounded form and golden rectangular block with harsh outlined edges; relative placements are changed, sphere/cube are no longer cleanly separated. 4B/FLUX.3 preserve and render both objects more convincingly.

**Incremental DreamLite Base comparison:** Base preserves left blue sphere and separate gold cube on a warm wood desk but the blue shape is mostly flat/out-lined and the desk front is distorted. It is much closer to source object identity than Mobile; 4B/FLUX.3 have stronger sphere shading and cleaner realistic material rendition.

**Final six-model visual comparison (including FLUX.2 9B):** 9B renders a shaded blue sphere and reflective gold cube in clear separated left/right positions on a wood-grained desk, with stronger metallic cube finish than 4B. Six-way preference: 9B slightly preferred for materials + source placements; 4B and FLUX.3 highly competitive. DreamLite and MOSS are weaker in shapes/material detail.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `6bc9a16d4ea03db66b09b57bc8cae0d2695a7c0a43804befc71d4e00c47de914`, inference 9.736 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `3292adc781d17d556846e77e4c3d1d84a65d683fca77b8210fbe51d1a0abcb75`. Inference 34.540 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `3ce81198b56badbf6b8f44ed85656976d63cf9bdbb4cd1db8774e9f03c5c7f41`. Inference 10.193 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `9eb7aace3dee3b8f910bd462e0dc7be403c9d25c3145cacd31d37acfaa721728`. Inference 22.485 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### C10 (source I14)

**Exact prompt:** A silver metallic sphere and a red cube in studio lighting, same composition

**Seed:** 42.

**Canonical exact input** — SHA256 `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab`

<img src="flux3-moss-strict-38/cases/I14/input.png" width="320" alt="C10 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I14.png" width="300" alt="C10 FLUX.2 Klein 4B original"><br>512×512 · 22.585 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I14.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I14.png" width="300" alt="C10 FLUX.2 Klein 9B original"><br>512×512 · 10.003 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I14.json) | <img src="flux3-moss-strict-38/cases/I14/flux.png" width="300" alt="C10 FLUX.3 Image Klein original"><br>512×512 · 66.587 s<br>[result record](flux3-moss-strict-38/cases/I14/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I14/moss.png" width="300" alt="C10 MOSS SFT (+HQ for B) original"><br>512×512 · 96.177 s<br>[result record](flux3-moss-strict-38/cases/I14/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I14.png" width="300" alt="C10 DreamLite Base original"><br>512×512 · 35.337 s<br>[result record](strict-matched-40/actual/dreamlite-base/I14.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I14.png" width="300" alt="C10 DreamLite Mobile original"><br>512×512 · 9.874 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I14.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX gives the sphere clear silver-metal reflections, a red cube, studio lighting and shadows while preserving positions. MOSS recolors the circle grey and cube red, but no convincing metallic material or studio lighting is visible.

**Incremental FLUX.2 4B comparison:** 4B shows a convincing mirrored silver sphere, saturated red cube and soft studio shadows in matching positions. FLUX.3 also showed silver reflections and shadows; MOSS lacked convincing material transformation. Both FLUX routes meet the prompt; no sole winner.

**Incremental DreamLite Mobile comparison:** Mobile shows a red cuboid but substitutes a tilted metallic drum/cylinder with a blue face for the silver sphere and changes object placements. Both FLUX outputs fulfill shape, material and source composition much more convincingly; no Mobile preference.

**Incremental DreamLite Base comparison:** Base produces a convincingly reflective silver sphere and a red 3D cube with soft studio shadows. Objects are moved closer and nearly touch rather than retain the original gap, unlike 4B/FLUX.3; substantial fidelity to materials and shapes, stronger than Mobile's drum.

**Final six-model visual comparison (including FLUX.2 9B):** 9B depicts a convincing reflective silver sphere and red cube in studio lighting, preserving relative spacing, but replaces brown surface with white studio floor. Six-way preference: 4B/FLUX.3 for requested shapes/materials plus source table context; 9B strong if studio surface change allowed. Base objects nearly touching; Mobile loses sphere and MOSS flat.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `20f117053b965f020781800f46454c6ef2726b914cfc2e7840518d10fa858c27`, inference 10.003 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `8767ef5e0b1730e7f45d036100820d79d5150a4a9326c3214a5a2f44215f9b0f`. Inference 35.337 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `4789efa0cd09b057e5ca2964656ccb9cc5e263f101e4fb9ed4cddca88d21b5d7`. Inference 9.874 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `e433ef7e9da6981b6cc8318809e07bf4a58bc2ef9cd1f6c46c6cab61cc8720ed`. Inference 22.585 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

## D — Creative reference-guided image-to-image generation

Canonical original input is displayed for every prompt. All actual image outputs are 512×512. Other non-compatible slots follow the support matrix above.

### D01 (source I02)

**Exact prompt:** A red ceramic mug in a watercolor illustration, preserve the original composition

**Seed:** 42.

**Canonical exact input** — SHA256 `af3edcd077d95ed5bd7b0c5097263bdf1b3166320d5bd141be39c99fdb7284a9`

<img src="flux3-moss-strict-38/cases/I02/input.png" width="320" alt="D01 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="consolidated-six-model/flux2-klein-4b/outputs/I02.png" width="300" alt="D01 FLUX.2 Klein 4B original"><br>512×512 · 22.084 s<br>[result record](consolidated-six-model/flux2-klein-4b/results.json) | <img src="consolidated-six-model/flux2-klein-9b/outputs/I02.png" width="300" alt="D01 FLUX.2 Klein 9B original"><br>512×512 · 9.616 s<br>[result record](consolidated-six-model/flux2-klein-9b/results.json) | <img src="flux3-moss-strict-38/cases/I02/flux.png" width="300" alt="D01 FLUX.3 Image Klein original"><br>512×512 · 67.855 s<br>[result record](flux3-moss-strict-38/cases/I02/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I02/moss.png" width="300" alt="D01 MOSS SFT (+HQ for B) original"><br>512×512 · 96.315 s<br>[result record](flux3-moss-strict-38/cases/I02/matched_result.json) | <img src="consolidated-six-model/dreamlite-base/outputs/I02.png" width="300" alt="D01 DreamLite Base original"><br>512×512 · 33.541 s<br>[result record](consolidated-six-model/dreamlite-base/results.json) | <img src="consolidated-six-model/dreamlite-mobile/outputs/I02.png" width="300" alt="D01 DreamLite Mobile original"><br>512×512 · 11.516 s<br>[result record](consolidated-six-model/dreamlite-mobile/results.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX produces actual watercolor pigment texture and paper grain while retaining the red cup, plant and table composition. MOSS retains the composition and red cup but remains a nearly flat vector-style illustration.

**Source FLUX.2 4B/9B and DreamLite four-model panel:** Preference: tie. 4B/9B both retain the original mug/plant positions with coherent watercolor treatment; Base similarly preserves layout but darker shadows, Mobile enlarges subjects. Joint 4B/9B preference.

**Scope:** Source pair and additional four-panel judgments preserved; no new six-way ranking.

### D02 (source I06)

**Exact prompt:** A detailed pencil sketch of a red sports car on the same road

**Seed:** 42.

**Canonical exact input** — SHA256 `b66cfe3bcd557892b2e97aab30f45514eef34b7e5866f8b3c8601e16dbf5c0ad`

<img src="flux3-moss-strict-38/cases/I06/input.png" width="320" alt="D02 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I06.png" width="300" alt="D02 FLUX.2 Klein 4B original"><br>512×512 · 22.683 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I06.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I06.png" width="300" alt="D02 FLUX.2 Klein 9B original"><br>512×512 · 10.214 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I06.json) | <img src="flux3-moss-strict-38/cases/I06/flux.png" width="300" alt="D02 FLUX.3 Image Klein original"><br>512×512 · 65.580 s<br>[result record](flux3-moss-strict-38/cases/I06/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I06/moss.png" width="300" alt="D02 MOSS SFT (+HQ for B) original"><br>512×512 · 96.290 s<br>[result record](flux3-moss-strict-38/cases/I06/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I06.png" width="300" alt="D02 DreamLite Base original"><br>512×512 · 35.046 s<br>[result record](strict-matched-40/actual/dreamlite-base/I06.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I06.png" width="300" alt="D02 DreamLite Mobile original"><br>512×512 · 9.866 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I06.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: No exact winner (FLUX closer). FLUX makes a detailed graphite-pencil sports car with a road and stripe, but renders it monochrome rather than visibly red. MOSS keeps red and the exact simple road arrangement but does not make a pencil sketch. Neither meets both explicit requirements.

**Incremental FLUX.2 4B comparison:** 4B renders a detailed red colored-pencil sports car in side profile on the road, preserving the car orientation and road setting; extra landscape/vehicle details are natural re-rendering. Prior FLUX.3 was monochrome rather than red and MOSS was a flat red silhouette rather than a sketch. 4B is preferred among the three available originals because it combines both explicit red and pencil requirements.

**Incremental DreamLite Mobile comparison:** Mobile shows a red colored-pencil car on a textured grey road, satisfying both red and sketch styling, but outline and perspective are rougher, with less sports-car detail than 4B. 4B remains the strongest available detailed red sketch; FLUX.3 monochrome and MOSS flat.

**Incremental DreamLite Base comparison:** Base depicts a recognizable red colored-pencil car with side profile and pencil road strokes, but looks more rough/simple and has less detailed sports-car anatomy than 4B. Mobile also meets the red/sketch requirements. 4B remains strongest among the available detailed sketches; FLUX.3 monochrome.

**Final six-model visual comparison (including FLUX.2 9B):** 9B gives a detailed red colored-pencil sports car in side profile on a pencil-marked road, preserving car direction and scene. Six-way preference: 4B/9B tie with both explicit red and pencil details; DreamLite variants valid but rougher, FLUX.3 monochrome and MOSS flat.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `f9d015155c73089fac91ac838c2a134dd1c868ced2aeef8f9ec9aa231e490430`, inference 10.214 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `01ca985e681771d4e3b174c3e286ff7aeb678b064bd874a962d00fde3c57dae3`. Inference 35.046 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `4871009412cf5f4f568bc5accc9e0aa9869c0b13eb4182ffc0594c3fc356f0bf`. Inference 9.866 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `6cd55f43a5402be5ff06b97efd378bd2993a6620d4bff29defd430749fc5e3d7`. Inference 22.683 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### D03 (source I09)

**Exact prompt:** A vivid watercolor rendering of the mountain and forest scene

**Seed:** 42.

**Canonical exact input** — SHA256 `aadb9f068a835032f27f40b2a2d64258d6345a94beef60f7a69da8bbc6bda93e`

<img src="flux3-moss-strict-38/cases/I09/input.png" width="320" alt="D03 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I09.png" width="300" alt="D03 FLUX.2 Klein 4B original"><br>512×512 · 22.911 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I09.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I09.png" width="300" alt="D03 FLUX.2 Klein 9B original"><br>512×512 · 10.556 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I09.json) | <img src="flux3-moss-strict-38/cases/I09/flux.png" width="300" alt="D03 FLUX.3 Image Klein original"><br>512×512 · 65.620 s<br>[result record](flux3-moss-strict-38/cases/I09/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I09/moss.png" width="300" alt="D03 MOSS SFT (+HQ for B) original"><br>512×512 · 97.101 s<br>[result record](flux3-moss-strict-38/cases/I09/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I09.png" width="300" alt="D03 DreamLite Base original"><br>512×512 · 35.091 s<br>[result record](strict-matched-40/actual/dreamlite-base/I09.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I09.png" width="300" alt="D03 DreamLite Mobile original"><br>512×512 · 10.015 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I09.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX uses watercolor paper, pigment pooling and textured washes while keeping both peaks and foreground forest alignment. MOSS mainly recolors the flat mountain and trees; the watercolor request is not convincingly fulfilled.

**Incremental FLUX.2 4B comparison:** 4B gives vivid blue/green washes, pigment texture and a multicolor sky, preserving the main peaks and pine foreground. FLUX.3 had authentic watercolor texture/scene alignment per source review; MOSS lacked convincing watercolor. 4B and FLUX.3 both strong; no six-way verdict.

**Incremental DreamLite Mobile comparison:** Mobile adds vivid green watercolor-like pigment with recognizable twin peaks and triangular tree row. Some dark greens bleed into a simpler peak outline and sky is less varied; 4B and FLUX.3 provide richer watercolor detail. Mobile valid stylized result.

**Incremental DreamLite Base comparison:** Base renders blue/green watercolor pigments and visible forest washes with the twin peak shapes preserved. It keeps the simple triangular tree row better than some richer renderings, though less vivid and layered than 4B/FLUX.3. Base and Mobile are valid alternatives.

**Final six-model visual comparison (including FLUX.2 9B):** 9B produces saturated multi-color watercolor washes, recognizable twin peaks and rows of pines, adding some distant geometry and extra forest detail. Six-way preference: 4B/9B/FLUX.3 tie for rich watercolor and core scene fidelity; DreamLite valid but simpler, MOSS misses watercolor.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `8de95e8272e5a002e1131b1e1aa7603f052bf771b4faa6707d2f5fef5079da47`, inference 10.556 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `9b56ca61bceb8135ba9492a4aeb7ce58b1aee2b469477a316349b7dd5a9ed2b2`. Inference 35.091 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `606a916fecd1942d392606c05ac93981b2540236d276ea0c513f9ec8f7ad3557`. Inference 10.015 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `4a4acbd6651b8d65e43e38631b8bb61ab5aaaf399b978ceddf3bc627b1e06962`. Inference 22.911 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### D04 (source I12)

**Exact prompt:** An architectural watercolor cottage, same roof, door, windows and path

**Seed:** 42.

**Canonical exact input** — SHA256 `a829cc2f2f51a66274177e8d159615ed7d6d7c6017548383c81ca7b58cb4239b`

<img src="flux3-moss-strict-38/cases/I12/input.png" width="320" alt="D04 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I12.png" width="300" alt="D04 FLUX.2 Klein 4B original"><br>512×512 · 23.276 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I12.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I12.png" width="300" alt="D04 FLUX.2 Klein 9B original"><br>512×512 · 10.907 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I12.json) | <img src="flux3-moss-strict-38/cases/I12/flux.png" width="300" alt="D04 FLUX.3 Image Klein original"><br>512×512 · 64.524 s<br>[result record](flux3-moss-strict-38/cases/I12/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I12/moss.png" width="300" alt="D04 MOSS SFT (+HQ for B) original"><br>512×512 · 95.824 s<br>[result record](flux3-moss-strict-38/cases/I12/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I12.png" width="300" alt="D04 DreamLite Base original"><br>512×512 · 35.061 s<br>[result record](strict-matched-40/actual/dreamlite-base/I12.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I12.png" width="300" alt="D04 DreamLite Mobile original"><br>512×512 · 9.913 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I12.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX visibly renders watercolor washes while preserving the roof, two windows, door and centered path. MOSS preserves the architecture but remains flat and largely unchanged.

**Incremental FLUX.2 4B comparison:** 4B creates a pale architectural watercolor with a terracotta roof, two windows, central wood door and straight path retained, adding surrounding trees. FLUX.3 also rendered visible watercolor washes and preserved layout; MOSS stayed flat. Both FLUX routes strong; no sole winner.

**Incremental DreamLite Mobile comparison:** Mobile gives a watercolor-like cottage with central door/path and red roof, but enlarges framing and introduces a second roof/wall and additional side windows not in source. 4B/FLUX.3 preserve original architectural layout better.

**Incremental DreamLite Base comparison:** Base provides expressive watercolor wash, red triangular roof, two windows, central door and path, with slight asymmetry. It preserves the original cottage layout better than Mobile and has authentic pigment effects; 4B/FLUX.3 remain strong, no sole winner from available originals.

**Final six-model visual comparison (including FLUX.2 9B):** 9B renders an architectural watercolor with red roof, two windows, centered wooden door and path, preserving the original near-symmetric cottage with restrained surrounding changes. Six-way preference: 9B and FLUX.3 for strong layout fidelity and watercolor; 4B and Base also good, Mobile adds side structures, MOSS stays flat.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `3ae32a5ceac8108986b632c1a0a5270239daa60c5ec72a89162bc839093f6e51`, inference 10.907 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `52eca349c16eedd9d09ccb23e4ad1fadfe7c24bc274088b06ec0b3aaa10e2188`. Inference 35.061 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `ef4611307817d0652ba4cf364d1b9faddac8628b61a8e8afb37d1968d51229c0`. Inference 9.913 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `efdb2fb2246718eec286934cf3999132cd09ccf7d889a952140c126e933aa875`. Inference 23.276 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### D05 (source I15)

**Exact prompt:** A claymation sphere and cube on the same table with soft shadows

**Seed:** 42.

**Canonical exact input** — SHA256 `61b69d1937a0aedc89fb72c6ef42a99fd64727ad53c063685b9e2c4f02ba17ab`

<img src="flux3-moss-strict-38/cases/I15/input.png" width="320" alt="D05 exact_shared_model_input">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/I15.png" width="300" alt="D05 FLUX.2 Klein 4B original"><br>512×512 · 23.373 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/I15.json) | <img src="strict-matched-40/actual/flux2-klein-9b/I15.png" width="300" alt="D05 FLUX.2 Klein 9B original"><br>512×512 · 10.910 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/I15.json) | <img src="flux3-moss-strict-38/cases/I15/flux.png" width="300" alt="D05 FLUX.3 Image Klein original"><br>512×512 · 62.591 s<br>[result record](flux3-moss-strict-38/cases/I15/matched_result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="flux3-moss-strict-38/cases/I15/moss.png" width="300" alt="D05 MOSS SFT (+HQ for B) original"><br>512×512 · 96.831 s<br>[result record](flux3-moss-strict-38/cases/I15/matched_result.json) | <img src="strict-matched-40/actual/dreamlite-base/I15.png" width="300" alt="D05 DreamLite Base original"><br>512×512 · 34.989 s<br>[result record](strict-matched-40/actual/dreamlite-base/I15.json) | <img src="strict-matched-40/actual/dreamlite-mobile/I15.png" width="300" alt="D05 DreamLite Mobile original"><br>512×512 · 9.961 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/I15.json) |

**Source FLUX.3/MOSS pair:** Visual verdict: FLUX. FLUX visibly gives both objects kneaded clay textures and soft cast shadows, preserving the left sphere and right cube. MOSS remains nearly flat and lacks clay texture or cast shadows.

**Incremental FLUX.2 4B comparison:** 4B depicts blue and yellow kneaded clay objects on a wood table with clear soft shadowing; left/right placements survive, with lowered viewpoint and visible clay dents. FLUX.3 also provided distinct clay texture/shadows per source review; MOSS remained flat. Competitive tie.

**Incremental DreamLite Mobile comparison:** Mobile fuses shapes into a single irregular orange/blue cup-like object, losing the separate sphere and cube. The requested two-object claymation scene is not satisfied; 4B/FLUX.3 remain clearly stronger.

**Incremental DreamLite Base comparison:** Base converts the left blue and right orange object to two shaded rounded shapes, losing the distinct required cube and using cartoon-like outlines without convincing clay texture. 4B and FLUX.3 remain strongest; neither DreamLite variant meets full shape fidelity.

**Final six-model visual comparison (including FLUX.2 9B):** 9B gives a distinctly blue sphere and yellow kneaded clay cube separated on a wood table, visible soft shadows and tactile clay dents. Six-way preference: 4B/9B/FLUX.3 tie for two-object claymation fidelity; both DreamLite variants lose cube shape, MOSS flat.

**Scope:** All six model outputs now actual. Final subjective comparison prioritizes explicit prompt and source preservation; older pair and incremental observations remain for provenance. Not a normalized cross-task score.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `7e458e6a9ced6bbdce401a3c24f170c5d924d6b6a6b691352e830aaca3763204`, inference 10.910 s; two T4 visible (not model parallel).

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `e5242d20cda4265a420c782d6f0b6dc3759dcc3ea8854662618c204959dd5bc4`. Inference 34.989 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `2192e7cc0a649f4b09c06bdb58956e23781a1e113f326e8876eb5f95d78b6542`. Inference 9.961 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `d73f6b80a4baa38f7ee91e71a59b1791cde893852c7a4ec58d0b04a9db19a7c5`. Inference 23.373 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### D06 (source FLUX3-31)

**Exact prompt:** Turn it into watercolor.

**Seed:** 42.

**Canonical exact input** — SHA256 `6132f4bca8c657e0a475dcd8d4ebd274843550f1cf88f5fc23c874f18b7094ff`

<img src="flux3-image-klein/31/ref_00_original.png" width="320" alt="D06 canonical_exact_original_input_for_all_future_models">

**Historical internal FLUX.3 re-encoded copy (same decoded RGB pixels; different bytes)** — SHA256 `480f51f4b85d0a515a7d3ffc5453980dfe470936540590d4a57472b847d3a134`

<img src="flux3-image-klein/31/ref_00_model.png" width="320" alt="D06 historical_FLUX3_internal_reencoded_pixel_identical_copy">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/F3-31.png" width="300" alt="D06 FLUX.2 Klein 4B original"><br>512×512 · 23.748 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/F3-31.json) | <img src="strict-matched-40/actual/flux2-klein-9b/F3-31.png" width="300" alt="D06 FLUX.2 Klein 9B original"><br>512×512 · 10.587 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/F3-31.json) | <img src="flux3-image-klein/31/output.png" width="300" alt="D06 FLUX.3 Image Klein original"><br>512×512 · 60.567 s<br>[result record](flux3-image-klein/31/result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="strict-matched-40/actual/moss-sft/F31.png" width="300" alt="D06 MOSS SFT original"><br>512×512 · 90.121 s CLI wall<br>[result record](strict-matched-40/actual/moss-sft/F31.json) | <img src="strict-matched-40/actual/dreamlite-base/F3-31.png" width="300" alt="D06 DreamLite Base original"><br>512×512 · 35.524 s<br>[result record](strict-matched-40/actual/dreamlite-base/F3-31.json) | <img src="strict-matched-40/actual/dreamlite-mobile/F3-31.png" width="300" alt="D06 DreamLite Mobile original"><br>512×512 · 10.020 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/F3-31.json) |

**Incremental FLUX.2 4B comparison:** 4B produces a markedly watercolor-like painted red mug, pale paper/brush washes, potted plant and window/table arrangement. FLUX.3 preserves the same composition and surfaces but looks considerably more photographic in the mug/plant despite watercolor effects in the background. 4B preferred for explicit watercolor conversion among two available outputs.

**Incremental DreamLite Mobile comparison:** Mobile shows recognizable mug and plant in transparent watercolor pigment, with convincing loose washes and retained placement, though the shape/handle/plant are softened and fewer tabletop details remain. Both Mobile and 4B are stronger watercolor transformations than the more photographic FLUX.3 original; 4B has finer preserved detail.

**Incremental DreamLite Base comparison:** Base shows vivid loose watercolor pigment over mug, plant, table and window, with composition substantially preserved; brush/pigment blending is stronger than the photographic FLUX.3 output. Both DreamLite variants and 4B valid watercolor; 4B cleaner finer source detail.

**Incremental MOSS SFT comparison:** MOSS preserves the red mug, potted plant, table and window composition closely, but output remains a realistic photograph with only modest surface and shadow alterations, not watercolor. FLUX.2 4B and both DreamLite variants visibly deliver watercolor; MOSS fails the explicit style transformation.

**Final six-model visual comparison (including FLUX.2 9B):** 9B gives a richly painted red mug and potted plant, obvious watercolor paper texture and soft pigment pooling with matching window/table layout. Six-way preference: 4B/9B tie for watercolor transformation and finer preservation; both DreamLite variants valid expressive washes, FLUX.3 and MOSS more photographic.

**Scope:** All six model outputs now actual. Final comparison is subjective prompt/style/source fidelity; MOSS latent init-image differs from reference instruction conditioning. All new routes received exact canonical PNG; FLUX.3 historical reencoding decoded RGB is identical.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `c0f81a0dc6df4085b008a0e18624a8e85d6d05dc13216cf2eb6e07617ca7dded`, inference 10.587 s; two T4 visible (not model parallel).

**MOSS verification:** canonical input bytes, seed42, exact pinned four checkpoint/config files and sd.cpp revision, native PNG SHA256 `0072b05933d5f32ddf94ec3c25ec1451945f4e08f9ff1307ba0b1d0df00b773c`. CLI wall including model load 90.121 s; GPU0 SFT Q4_K_XL init-image strength .55, requested Euler50 CFG3, actual 28/28 denoise progress, no HQ LoRA. Two Tesla T4 visible; one used.

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `d7110875f09bac3fa1de0a061a8639f28a711010ed7901f10d125564e59cf85e`. Inference 35.524 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `effc6950dd3aab40acafae1b9a8a442286ae29d5baca27ba92b9def61a224962`. Inference 10.020 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `69bd05a3833651df1563d2ff204726342605ab7a56e4a4428697c201f3990b72`. Inference 23.748 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### D07 (source FLUX3-32)

**Exact prompt:** Render the same scene as a soft pastel illustration, keeping subject and composition.

**Seed:** 42.

**Canonical exact input** — SHA256 `709d0d887ef894dc4471b9e2e384c13efbe9f4217addd97ef9afcfb940d6187d`

<img src="flux3-image-klein/32/ref_00_original.png" width="320" alt="D07 canonical_exact_original_input_for_all_future_models">

**Historical internal FLUX.3 re-encoded copy (same decoded RGB pixels; different bytes)** — SHA256 `66e2cd47b36a2f5b8986ea790982e049ddb6fc1436ceaebd620c9c854cd27e4d`

<img src="flux3-image-klein/32/ref_00_model.png" width="320" alt="D07 historical_FLUX3_internal_reencoded_pixel_identical_copy">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/F3-32.png" width="300" alt="D07 FLUX.2 Klein 4B original"><br>512×512 · 23.731 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/F3-32.json) | <img src="strict-matched-40/actual/flux2-klein-9b/F3-32.png" width="300" alt="D07 FLUX.2 Klein 9B original"><br>512×512 · 10.436 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/F3-32.json) | <img src="flux3-image-klein/32/output.png" width="300" alt="D07 FLUX.3 Image Klein original"><br>512×512 · 57.600 s<br>[result record](flux3-image-klein/32/result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="strict-matched-40/actual/moss-sft/F32.png" width="300" alt="D07 MOSS SFT original"><br>512×512 · 91.482 s CLI wall<br>[result record](strict-matched-40/actual/moss-sft/F32.json) | <img src="strict-matched-40/actual/dreamlite-base/F3-32.png" width="300" alt="D07 DreamLite Base original"><br>512×512 · 34.861 s<br>[result record](strict-matched-40/actual/dreamlite-base/F3-32.json) | <img src="strict-matched-40/actual/dreamlite-mobile/F3-32.png" width="300" alt="D07 DreamLite Mobile original"><br>512×512 · 10.027 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/F3-32.json) |

**Incremental FLUX.2 4B comparison:** 4B turns the seated subject into a very light pastel illustration with preserved jacket, pose/window framing, but face/background highlights are almost washed out. FLUX.3 preserves the subject and layout much more clearly yet stays predominantly photorealistic. 4B preferred for requested pastel style; FLUX.3 stronger identity/detail retention. Not an all-model verdict.

**Incremental DreamLite Mobile comparison:** Mobile produces a readable soft pastel-like seated woman, keeps teal jacket, window and central framing with warm peach tones, preserves visible facial detail better than the very washed-out 4B style. The FLUX.3 image stays photographic. Mobile is a strong style-and-subject compromise among available outputs; source facial identity should not be inferred exact.

**Incremental DreamLite Base comparison:** Base makes a crisp graphic illustration with pastel teal/pink palette and preserves seated subject, chair and window framing, but heavy black outlines and facial simplification feel more like vector/cartoon than soft pastel. Mobile offers the more natural soft style; 4B washes highlights, FLUX.3 remains photoreal.

**Incremental MOSS SFT comparison:** MOSS retains a seated woman in teal jacket by the same window but produces a photo-like face (identity details changed), not a soft pastel illustration. Mobile gives the strongest soft illustration compromise among current outputs; 4B pastel is washed, Base more graphic, FLUX.3 remains photo-like. MOSS does not meet style.

**Final six-model visual comparison (including FLUX.2 9B):** 9B produces a soft pastel pink/teal illustrated seated woman with jacket, pose and window layout, though bright pale face reduces contrast. Six-way preference: DreamLite Mobile and 9B for soft illustration/subject compromise; 4B is more washed out, Base heavier graphic outlines, FLUX.3/MOSS photo-like. No exact identity guarantee.

**Scope:** All six model outputs now actual. Final comparison is subjective prompt/style/source fidelity; MOSS latent init-image differs from reference instruction conditioning. All new routes received exact canonical PNG; FLUX.3 historical reencoding decoded RGB is identical.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `aca0aea6d47078cb0932390ae13dadb2b1e049771e51cab45b976fa44147e4f6`, inference 10.436 s; two T4 visible (not model parallel).

**MOSS verification:** canonical input bytes, seed42, exact pinned four checkpoint/config files and sd.cpp revision, native PNG SHA256 `d1fdef9b7dce86845ab321786c899fdacbb1114ab14e7d0ddc4cc7b0fb9915ba`. CLI wall including model load 91.482 s; GPU0 SFT Q4_K_XL init-image strength .55, requested Euler50 CFG3, actual 28/28 denoise progress, no HQ LoRA. Two Tesla T4 visible; one used.

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `d4eb7999e951f3f697377d6224a39765ff93d85cb22c75e66a9864d770a8aa85`. Inference 34.861 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `89ba69722e6beb9fab357ea34501a57992c2296b013c197b0a007a1abfd55136`. Inference 10.027 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `d00aea9c97db728c38d75175d3e8fdf809127ef5312cb197661a40ecf4b1adcb`. Inference 23.731 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### D08 (source FLUX3-33)

**Exact prompt:** Make a cinematic black-and-white photograph from this image; preserve the pose and framing.

**Seed:** 42.

**Canonical exact input** — SHA256 `b87e2134d6ca8bce8cbe6f5299a74b7e8a2c488d097501b11c5d06904ed36091`

<img src="flux3-image-klein/33/ref_00_original.png" width="320" alt="D08 canonical_exact_original_input_for_all_future_models">

**Historical internal FLUX.3 re-encoded copy (same decoded RGB pixels; different bytes)** — SHA256 `0b58f1cd68e74a10d465eec66c2cf05134d4c4cff5d4a251316aecd9bacb00ac`

<img src="flux3-image-klein/33/ref_00_model.png" width="320" alt="D08 historical_FLUX3_internal_reencoded_pixel_identical_copy">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/F3-33.png" width="300" alt="D08 FLUX.2 Klein 4B original"><br>512×512 · 23.544 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/F3-33.json) | <img src="strict-matched-40/actual/flux2-klein-9b/F3-33.png" width="300" alt="D08 FLUX.2 Klein 9B original"><br>512×512 · 10.460 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/F3-33.json) | <img src="flux3-image-klein/33/output.png" width="300" alt="D08 FLUX.3 Image Klein original"><br>512×512 · 57.552 s<br>[result record](flux3-image-klein/33/result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="strict-matched-40/actual/moss-sft/F33.png" width="300" alt="D08 MOSS SFT original"><br>512×512 · 93.951 s CLI wall<br>[result record](strict-matched-40/actual/moss-sft/F33.json) | <img src="strict-matched-40/actual/dreamlite-base/F3-33.png" width="300" alt="D08 DreamLite Base original"><br>512×512 · 35.005 s<br>[result record](strict-matched-40/actual/dreamlite-base/F3-33.json) | <img src="strict-matched-40/actual/dreamlite-mobile/F3-33.png" width="300" alt="D08 DreamLite Mobile original"><br>512×512 · 10.067 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/F3-33.json) |

**Incremental FLUX.2 4B comparison:** 4B gives a dramatic high-contrast black-and-white image, retaining seated puppy pose and broad framing, but enlarges contrast and darkens foreground. FLUX.3 gives a smoother monochrome photograph, clear fur and seated pose. Both meet the requested monochrome style; FLUX.3 slightly preferred for more natural rendering, 4B stronger dramatic contrast.

**Incremental DreamLite Mobile comparison:** Mobile makes a muted, dark near-monochrome puppy scene with pose/framing maintained, but slightly residual color and much weaker fur detail/brightness. FLUX.3 and 4B give clearer cinematic monochrome results.

**Incremental DreamLite Base comparison:** Base transforms puppy scene into black-and-white with pose, framing and sunset preserved, stronger contrast and clearer whites than Mobile but less fine fur texture than FLUX.3/4B. Valid cinematic monochrome; FLUX.3 remains preferred for natural detail.

**Incremental MOSS SFT comparison:** MOSS retains seated puppy, grass and sunset framing but output remains visibly in color. The black-and-white request is unmet; both FLUX outputs and DreamLite variants deliver substantially more monochrome. MOSS fails explicit transformation.

**Final six-model visual comparison (including FLUX.2 9B):** 9B produces dramatic high-contrast black-and-white puppy photograph preserving pose and framing, with bright rim light and dark textured grass. Six-way preference: FLUX.3 for natural detailed monochrome, 4B/9B for stronger cinematic contrast; DreamLite somewhat softer/darker, MOSS remains in color.

**Scope:** All six model outputs now actual. Final comparison is subjective prompt/style/source fidelity; MOSS latent init-image differs from reference instruction conditioning. All new routes received exact canonical PNG; FLUX.3 historical reencoding decoded RGB is identical.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `aa65e6eacef5ae06c4689b9bd7a554a05f345835362cabf02b2ec219a59d21ae`, inference 10.460 s; two T4 visible (not model parallel).

**MOSS verification:** canonical input bytes, seed42, exact pinned four checkpoint/config files and sd.cpp revision, native PNG SHA256 `627721508531f1ef42e8d5882fe0c2bc398330cc4484827235d0274e9ef7a086`. CLI wall including model load 93.951 s; GPU0 SFT Q4_K_XL init-image strength .55, requested Euler50 CFG3, actual 28/28 denoise progress, no HQ LoRA. Two Tesla T4 visible; one used.

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `a479fb66015bacc166d106d94c6e25cb08c5472b86eb7069fda27ecc340f82c4`. Inference 35.005 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `af43f6e9894b07619826485c3c4d5dd1bc1bd49d2a166893ee8968573a60a4c8`. Inference 10.067 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `54fcfc8872994c63a656c24215e519f30687237cb69a3c76659703aa6bf0c73b`. Inference 23.544 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### D09 (source FLUX3-34)

**Exact prompt:** Re-render this library as a warm 3D architectural miniature; keep the spatial layout.

**Seed:** 42.

**Canonical exact input** — SHA256 `275bc58e46acf13f63638cb1a985cc3083231c7ab0b7db83fa097ba459d55ccf`

<img src="flux3-image-klein/34/ref_00_original.png" width="320" alt="D09 canonical_exact_original_input_for_all_future_models">

**Historical internal FLUX.3 re-encoded copy (same decoded RGB pixels; different bytes)** — SHA256 `513d8e4e96202c0b8f866d7a074164b1f717e2ff0c335aa0d77015c8224ae923`

<img src="flux3-image-klein/34/ref_00_model.png" width="320" alt="D09 historical_FLUX3_internal_reencoded_pixel_identical_copy">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/F3-34.png" width="300" alt="D09 FLUX.2 Klein 4B original"><br>512×512 · 23.763 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/F3-34.json) | <img src="strict-matched-40/actual/flux2-klein-9b/F3-34.png" width="300" alt="D09 FLUX.2 Klein 9B original"><br>512×512 · 10.609 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/F3-34.json) | <img src="flux3-image-klein/34/output.png" width="300" alt="D09 FLUX.3 Image Klein original"><br>512×512 · 57.551 s<br>[result record](flux3-image-klein/34/result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="strict-matched-40/actual/moss-sft/F34.png" width="300" alt="D09 MOSS SFT original"><br>512×512 · 94.344 s CLI wall<br>[result record](strict-matched-40/actual/moss-sft/F34.json) | <img src="strict-matched-40/actual/dreamlite-base/F3-34.png" width="300" alt="D09 DreamLite Base original"><br>512×512 · 34.986 s<br>[result record](strict-matched-40/actual/dreamlite-base/F3-34.json) | <img src="strict-matched-40/actual/dreamlite-mobile/F3-34.png" width="300" alt="D09 DreamLite Mobile original"><br>512×512 · 10.132 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/F3-34.json) |

**Incremental FLUX.2 4B comparison:** 4B gives warm orange architectural lighting and preserves aisles, tables, skylight and bilateral shelf arrangement. FLUX.3 also preserves the original library with warm illumination and a photographic appearance. Neither is clearly a miniature model; no exact winner among two available outputs.

**Incremental DreamLite Mobile comparison:** Mobile adds warm orange lighting and a softly painted miniature-like library effect, maintaining major aisles/skylight/table placement but blurs shelf details and darkens the space. More stylized than both FLUX routes, but not an unambiguous 3D architectural miniature. No exact winner.

**Incremental DreamLite Base comparison:** Base makes a warm orange-toned stylized library with dark shelves, colorful table lighting and retained central perspective/skylight. It does not convincingly resemble a miniature and loses some crisp detail; Mobile similarly stylized, FLUX outputs more photo-like. No exact winner.

**Incremental MOSS SFT comparison:** MOSS retains the bilateral library shelf geometry and skylight but changes table arrangement/near framing and remains a photo-real architectural interior. No convincing miniature conversion. All current routes vary warmth/style, but none clearly meet the miniature requirement.

**Final six-model visual comparison (including FLUX.2 9B):** 9B re-renders the library with intense amber lighting and matching skylight, shelves, centered tables/aisle. Like 4B, FLUX.3 and DreamLite outputs it remains a full-size architectural interior; MOSS also photo-like. No exact winner among six for explicit miniature model, though 9B has a strong warm appearance.

**Scope:** All six model outputs now actual. Final comparison is subjective prompt/style/source fidelity; MOSS latent init-image differs from reference instruction conditioning. All new routes received exact canonical PNG; FLUX.3 historical reencoding decoded RGB is identical.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `091c2b7937f7f1bf2675f2d47bb025bf9ef4ba6de2a1bd30040658d90ce9ea7b`, inference 10.609 s; two T4 visible (not model parallel).

**MOSS verification:** canonical input bytes, seed42, exact pinned four checkpoint/config files and sd.cpp revision, native PNG SHA256 `ee5752972288284dff33b473b759da538b1ec9c27eb711fe04816eb614b82d0a`. CLI wall including model load 94.344 s; GPU0 SFT Q4_K_XL init-image strength .55, requested Euler50 CFG3, actual 28/28 denoise progress, no HQ LoRA. Two Tesla T4 visible; one used.

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `1bbab7a68c3d280f46424acd562c66bb7d42f52b16848125c0854e89f75a2fa8`. Inference 34.986 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `a6753c78f0d3c21c6f79b40c8b7ae196b210e3d35b4b11d5b43ed53823226d5f`. Inference 10.132 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `17c352574cd3e75196e1c5597e5e50a1983a8229e675c106acd2b3860fc0d465`. Inference 23.763 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

### D10 (source FLUX3-35)

**Exact prompt:** Reimagine the same mountain scene as a vintage travel poster without text.

**Seed:** 42.

**Canonical exact input** — SHA256 `8b18ae08ef8d2b60677f34e5817c0f76de7596e41c32a33e7f1eede68d508a3e`

<img src="flux3-image-klein/35/ref_00_original.png" width="320" alt="D10 canonical_exact_original_input_for_all_future_models">

**Historical internal FLUX.3 re-encoded copy (same decoded RGB pixels; different bytes)** — SHA256 `f372cef6177b97f7b7be096edcb093456d1b238963cdf1df095c3e6f3083ffce`

<img src="flux3-image-klein/35/ref_00_model.png" width="320" alt="D10 historical_FLUX3_internal_reencoded_pixel_identical_copy">

| FLUX.2 Klein 4B | FLUX.2 Klein 9B | FLUX.3 Image Klein |
|---|---|---|
| <img src="strict-matched-40/actual/flux2-klein-4b/F3-35.png" width="300" alt="D10 FLUX.2 Klein 4B original"><br>512×512 · 23.879 s<br>[result record](strict-matched-40/actual/flux2-klein-4b/F3-35.json) | <img src="strict-matched-40/actual/flux2-klein-9b/F3-35.png" width="300" alt="D10 FLUX.2 Klein 9B original"><br>512×512 · 10.787 s<br>[result record](strict-matched-40/actual/flux2-klein-9b/F3-35.json) | <img src="flux3-image-klein/35/output.png" width="300" alt="D10 FLUX.3 Image Klein original"><br>512×512 · 58.007 s<br>[result record](flux3-image-klein/35/result.json) |

| MOSS SFT (+HQ for B) | DreamLite Base | DreamLite Mobile |
|---|---|---|
| <img src="strict-matched-40/actual/moss-sft/F35.png" width="300" alt="D10 MOSS SFT original"><br>512×512 · 94.140 s CLI wall<br>[result record](strict-matched-40/actual/moss-sft/F35.json) | <img src="strict-matched-40/actual/dreamlite-base/F3-35.png" width="300" alt="D10 DreamLite Base original"><br>512×512 · 34.976 s<br>[result record](strict-matched-40/actual/dreamlite-base/F3-35.json) | <img src="strict-matched-40/actual/dreamlite-mobile/F3-35.png" width="300" alt="D10 DreamLite Mobile original"><br>512×512 · 10.371 s<br>[result record](strict-matched-40/actual/dreamlite-mobile/F3-35.json) |

**Incremental FLUX.2 4B comparison:** 4B applies a distressed sepia vintage-print/poster aesthetic without text, retaining the dominant mountain, forest and foreground scenery. FLUX.3 has a thin vintage border but largely remains a detailed color photograph. 4B preferred for explicit vintage poster style, neither adds text.

**Incremental DreamLite Mobile comparison:** Mobile applies a muted retro teal/brown illustrated color grade, retains mountain and forest and adds no text, but still resembles a painting/photo rather than an explicitly printed travel poster. 4B's distressed sepia print treatment remains strongest for the explicit poster aesthetic.

**Incremental DreamLite Base comparison:** Base maintains recognizable mountain, forest and foreground with warm vintage teal/ochre color grading and no text. It remains mostly a photo-like landscape rather than a printed vintage poster; 4B's distressed sepia print treatment is stronger for explicit style.

**Incremental MOSS SFT comparison:** MOSS re-renders a realistic color photograph of snow mountain and forest, adding no text but not vintage travel poster styling. Dominant peak shape changes slightly. 4B's distressed sepia print treatment remains strongest among available outputs; MOSS fails explicit style transformation.

**Final six-model visual comparison (including FLUX.2 9B):** 9B gives a detailed aged multicolor vintage poster print without text, preserved dominant mountain/forest/foreground. Six-way preference: 4B/9B tie for explicit distressed vintage poster treatment; 9B colorful print, 4B sepia. FLUX.3 is photo with border, DreamLite color-graded, MOSS photo-like.

**Scope:** All six model outputs now actual. Final comparison is subjective prompt/style/source fidelity; MOSS latent init-image differs from reference instruction conditioning. All new routes received exact canonical PNG; FLUX.3 historical reencoding decoded RGB is identical.

**9B verification:** canonical input bytes, seed42, pinned 21 official weight files, exact NF4 double-quant transformer/text encoder FP16 compute, GPU0 only, 4 steps CFG1. Native PNG SHA256 `7c29f3788b3cd9aac9d6e5dacab03262fef267e6e99ee502f78a50b57fee528d`, inference 10.787 s; two T4 visible (not model parallel).

**MOSS verification:** canonical input bytes, seed42, exact pinned four checkpoint/config files and sd.cpp revision, native PNG SHA256 `1886a490225cba9f392dbaae16a8510f87133b4e6294ed22707c2eec39ea7b6c`. CLI wall including model load 94.140 s; GPU0 SFT Q4_K_XL init-image strength .55, requested Euler50 CFG3, actual 28/28 denoise progress, no HQ LoRA. Two Tesla T4 visible; one used.

**Base verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `1f8d6a5e40d8c73c36c5e7b2aa16242e1d1fe51f25e6c97bdf2d86a3392c3255`. Inference 34.976 s, actual GPU0 FP32 CPU offload, 28 steps CFG3.5 image CFG1.5; 2 T4 visible.

**Mobile verification:** canonical input bytes, seed42, exact pinned model fingerprint and 23 official weight files; native PNG SHA256 `47e822dfa43abe1cbb686f4d487b374b235ff2ba47e66b3527826089748c1d04`. Inference 10.371 s, actual GPU0 FP32 CPU offload, 4 steps; 2 T4 visible.

**Verification:** canonical input bytes, seed42, exact pinned model fingerprint and 17 official weight files; native PNG SHA256 `fc88ba25523e15fe7f6e9b794da83162855e748e19d180d66a6726d9811fa170`. Inference 23.879 s on actual GPU0 FP16 CPU offload; 2 T4 visible.

## Provenance and next actions

- [All generation originals and source comparisons](ALL_IMAGE_GENERATION_COMPARISON.md)
- [All editing originals and source comparisons](ALL_IMAGE_EDITING_COMPARISON.md)
- [Master model report](MODEL_COMPARISON.md)
- [Tiny-text scores and OCR controls](consolidated-six-model/TINY_TEXT_COMPARISON.md)
- [General editing source judgments](consolidated-six-model/GENERAL_EDIT_COMPARISON.md)
- [Strict FLUX.3/MOSS pair evidence](flux3-moss-strict-38/README.md)
- [Unpaired FLUX.3 source evidence](FLUX_UNPAIRED_VISUAL.md)
- [GenFirst and SeFi 1B historical output evidence](historical-models/README.md)

Next: collect 39 missing A outputs (exact prompts) from compatible/prepared models, including already-started manual runs; do not overwrite/restart existing results. B, C and D are now complete (180/180) for all six verified general instruction-edit configurations. No remaining known-compatible C/D outputs. Establish the exact adapter route for other 90 potential slots before attempting inference. Specialist protocols should retain separate matching fixtures. The original consolidated ledger was offline; all 65 FLUX.2 4B/9B / DreamLite Base/Mobile / MOSS SFT continuation outputs are genuine newly executed GPU outputs.
