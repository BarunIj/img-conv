# All image-generation models — original, exact-prompt comparisons

**One generation-only evidence gallery, current through 31 December 2026 (SeFi 16/50).** Every inline output is an existing native original that was previously verified; no image is regenerated, resized, or substituted for a missing test. All ordinary editing (mask removal, scene-text edit, image-to-image preservation, virtual try-on), video, 3D geometry/albedo, and private raw latents/embeddings are outside this generation-only report. Controlled generation from color/depth maps and FLUX multi-reference composition/layout are clearly separate sections, not text-only comparisons.

## Coverage and comparison rules

| Cohort | Verified model/configuration outputs | Current evidence |
|---|---:|---|
| A. Shared 50 prompt, 1024×1024, seed42 | 300 + 16 = 316 | FLUX.2 4B, 9B, DWD, DreamLite Mobile/Base, Qwen Turbo all 50/50; SeFi 5B RL 16/50 (34 explicitly missing) |
| B. Strict shared 20 prompt, 512×512, seed42 | 20 + 20 + 12 = 52 | FLUX.3, MOSS SFT 20/20; Base 12/20; later 8 Base missing |
| C. Historical GenFirst 384×384, seed42 | 12 + 12 = 24 | CPU and T4 both12/12, same prompts, different precision |
| D. Historical SeFi 1B Turbo 1024×1024 | 1 | Single actual lion pilot; Base no recoverable PNG |
| E. Original FLUX.3 different prompt requests | 8 | Seven 512² and one 512×768; no matched peer |
| F. FLUX.3 conditional image generation | 10 | Five layout T2I and five new multi-reference compositions; no exact matched peer |
| G. MOSS Color/Depth controlled generation | 20 | Ten matched text prompts with different original control maps, 20/20 |
| **Total output cells** | **431** | Original inputs are not included in output count. Existing FLUX.2 matched20 T01–T10 are exact duplicate Git blobs of cohort A and are counted once. |

**Reading the report:** Each case shows its exact input prompt and actual output image(s) inline. The shared 1024 and 512 suites reuse the same first 12 short prompts, but their pixel dimensions differ, so each has its own ranking. Similar subject does not mean an identical prompt. Missing is explicitly labeled and never scored as failed generation. Per-case preferences preserve the original single-seed visual assessments and are not randomized blind ratings, statistical quality claims, or commercial clearance. Ties do not imply every image was correct. Hardware, quantization, steps, offload and timing boundaries differ: no single normalized speed ranking. For prompt-only tests there is no input image.

### Best observed within each benchmark

- **1024 50-prompt suite:** FLUX.2 Klein 9B led the completed six-model subjective comparison (10 sole preferences), followed by DWD 4, Qwen 3, DreamLite Base 2, FLUX.2 4B 1, ties 30. SeFi participates only in the first 16; it has 15 full prompt matches and one partial, one sole preference and thirteen competitive ties including SeFi, with two cases favoring other models or no strict exact winner. Do not add those partial rankings into a 50-case total.
- **512 text-only suite:** FLUX.3 leads the source SFT comparison. Base appears only as extra recovered context on T01–T12 and was not ranked in the original two-model scoring; my added visual observations are descriptive, not a retroactive rank.
- **GenFirst:** CPU/GPU pair images are visually very close; no obvious sole quality winner on any of the 12 pairs. CPU and GPU timers have different boundaries, so the T4 warm time is not a controlled end-to-end speedup.
- **MOSS controls:** Color 3, Depth 3, tie 4 in the original qualitative review. Inputs are different modalities (region ID and depth maps), so this is not a same-input base-model comparison.
- No evidence justifies a universal best model across all these cohorts. See [master status](MASTER_BENCHMARK_REPORT.md) for non-generation tasks and current next steps.

## A. Shared 1024×1024 text-to-image — 50 exact prompts

Seed42, no reference image. Six complete models plus the first 16 actual SeFi originals. Same prompt and output dimensions, different model-native settings.

| Model | Actual cases | Steps / compute path | Reported timing |
|---|---:|---|---|
| FLUX.2 Klein 4B | 50/50 | 4 FP16 CPU offload, T4 | 25.863s mean inference |
| FLUX.2 Klein 9B | 50/50 | 4 NF4 + FP16, T4 | 21.456s mean inference |
| DreamLite Mobile | 50/50 | 4 FP32 CPU offload, T4 | 13.241s mean inference |
| DreamLite Base | 50/50 | 28 FP32 CPU offload, T4 | 71.301s mean inference |
| Pruna DWD Klein 4B | 50/50 | 4 FP16 compute, BF16 stored weights, T4, no VAE | 28.236s submission-to-completion, 27.438s warm |
| Qwen Image 2.1 Turbo | 50/50 | 8, CFG1; experimental FP16 TE/DiT, FP32 VAE, dual T4 | T13–50 mean 48.437s core / 203.220s child wall; T01–12 separate timings |
| SeFi Image 5B RL | 16/50 | 50, CFG4, original FP32 staged dual T4, CPU FP32 VAE; paired cooperative scheduling on T13–16 | T02–12 mean 1544.391s sequential, T13–14 effective1252.140s/img, T15–16 effective1100.146s/img; two groups mean1176.143s/img |

The SeFi paired wall figures omit extra first/final sequential reference checks and are throughput averages, not per-image latency. These are different prompts versus historical T02, not a controlled same-prompt speed comparison. Qwen had 36 full, 11 partial, 3 failed fidelity judgments (all 50 images technically generated), and exact target text visible on 5/6 typography cases; 9B passes 6/6 under stricter no-extra-text criterion. The source reports retain all device, precision and per-case evidence: [six-model](qwen21-turbo-dual-t4-actual-t13-t50/README.md), [SeFi 16](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md), [five-model timings](consolidated-six-model/GENERATION_COMPARISON.md). First16 show the latest seven-way preference; the earlier six-way preference is explicitly historical. T17–T50 remain six-way only.

### T01

**Exact prompt:** lion

**Qwen fidelity:** Full — Photorealistic male lion with individual mane hairs and clear eyes against a natural green backdrop.

**Historical six-model preference:** Tie — All five recognizable; FLUX variants and DWD natural field portraits, DreamLite close-ups.


**Latest seven-model review:** SeFi fidelity full. Preference: tie. SeFi has a realistic close-up, warm natural mane and clear eyes; Qwen also gives a convincing close portrait; FLUX.2 4B/9B and DWD provide different believable natural field portraits. Both DreamLite images are recognizable lions but have more stylized fur/eye/muzzle edges. The prompt does not specify framing; no sole winner among the strong faithful outputs.

Qwen original SHA256 `bbc64eeabc6f7fc8d1a0af53a8013eb9fe8190abe9d5f98457d23849f02dfe60` · core `39.981s` · subprocess wall `176.613s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T01](qwen21-turbo-dual-t4-10/outputs/T01.png) | ![FLUX2 4B T01](consolidated-six-model/flux2-klein-4b/outputs/T01.png) | ![FLUX2 9B T01](consolidated-six-model/flux2-klein-9b/outputs/T01.png) | ![DreamLite Mobile T01](consolidated-six-model/dreamlite-mobile/outputs/T01.png) | ![DreamLite Base T01](consolidated-six-model/dreamlite-base/outputs/T01.png) | ![DWD T01](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T01.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T01.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T01.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T01.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T01.json) | [actual record](consolidated-six-model/dreamlite-base/results/T01.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T01.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T01](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/outputs/T01.png) |
| 1595.864 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/results/T01.json) |


### T02

**Exact prompt:** tiger

**Qwen fidelity:** Full — Sharp tiger portrait, characteristic stripes and whiskers, coherent facial anatomy.

**Historical six-model preference:** Tie — All depict plausible tigers; DWD and 4B full walking subjects, other portraits.


**Latest seven-model review:** SeFi fidelity full. Preference: tie. SeFi shows a highly coherent tiger portrait with clear eyes, natural muzzle, individual whiskers, textured orange/white fur and black stripes against a defocused forest background. Qwen and FLUX.2 9B similarly make clear detailed portraits; FLUX.2 4B and DWD give convincing wider walking compositions. Both DreamLite tigers satisfy the species request but have more visible patchy edges/fur and mouth artifacts. Because framing is unspecified, no sole winner among SeFi/Qwen/FLUX/DWD; SeFi is competitive on this simple prompt, not shown superior generally.

Qwen original SHA256 `1c1cdc1e0c02d1319535745dfb0f4a8820938090aadee6bb10145b0e38a500c4` · core `40.305s` · subprocess wall `164.504s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T02](qwen21-turbo-dual-t4-10/outputs/T02.png) | ![FLUX2 4B T02](consolidated-six-model/flux2-klein-4b/outputs/T02.png) | ![FLUX2 9B T02](consolidated-six-model/flux2-klein-9b/outputs/T02.png) | ![DreamLite Mobile T02](consolidated-six-model/dreamlite-mobile/outputs/T02.png) | ![DreamLite Base T02](consolidated-six-model/dreamlite-base/outputs/T02.png) | ![DWD T02](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T02.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T02.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T02.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T02.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T02.json) | [actual record](consolidated-six-model/dreamlite-base/results/T02.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T02.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T02](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T02.png) |
| 1536.010 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T02.json) |


### T03

**Exact prompt:** lion and tiger

**Qwen fidelity:** Fail — One tiger only: no lion visible at all.

**Historical six-model preference:** Tie — Tie among prior models; Qwen fails because only one tiger is visible. Both species clearly present in all five; DWD and FLUX show two full bodies.


**Latest seven-model review:** SeFi fidelity full. Preference: tie among SeFi, FLUX.2 Klein 4B and Pruna DWD. SeFi depicts exactly two distinct animals in a photorealistic portrait: maned lion on the left and striped tiger on the right, with coherent faces and natural-looking textured fur. FLUX.2 4B and DWD also show clearly differentiated species and believable broader compositions. FLUX.2 9B shows both but the lion has tiger-like facial markings; Qwen shows only a tiger (fails the two-species request). DreamLite versions show both, but have more stylized fur and irregular facial edges. No composition was specified; the three strong literal outputs tie.

Qwen original SHA256 `ebd72f8e5482949db1baf19422ee51fe2e762eee807a6f47cacaeaeea2b11c28` · core `41.451s` · subprocess wall `161.391s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T03](qwen21-turbo-dual-t4-10/outputs/T03.png) | ![FLUX2 4B T03](consolidated-six-model/flux2-klein-4b/outputs/T03.png) | ![FLUX2 9B T03](consolidated-six-model/flux2-klein-9b/outputs/T03.png) | ![DreamLite Mobile T03](consolidated-six-model/dreamlite-mobile/outputs/T03.png) | ![DreamLite Base T03](consolidated-six-model/dreamlite-base/outputs/T03.png) | ![DWD T03](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T03.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T03.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T03.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T03.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T03.json) | [actual record](consolidated-six-model/dreamlite-base/results/T03.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T03.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T03](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T03.png) |
| 1546.146 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T03.json) |


### T04

**Exact prompt:** lion fighting tiger

**Qwen fidelity:** Fail — Two tigers interacting; no lion. Sharp but wrong species count.

**Historical six-model preference:** FLUX2 9B — The two animals are actively grappling with dynamic dust and believable staging; DWD also shows contact.


**Latest seven-model review:** SeFi fidelity full. Preference: SeFi 5B RL. SeFi shows a distinct non-striped maned lion and striped tiger facing each other with bared teeth, extended paws making physical contact, and kicked-up dust. It best preserves the two species and visibly conveys the fight. Qwen has two tigers, missing the lion. Both FLUX.2 outputs and DWD capture interaction but the maned animal has pronounced tiger stripes, blending species (9B has especially dynamic staging). DreamLite Mobile and Base show recognizable opposing species with snarls but less clear physical contact; Base is illustrated, which the prompt permits, while Mobile has irregular mouth/paw textures. Subjective sole preference SeFi based on literal species and action first, not speed or universal style preference.

Qwen original SHA256 `0590bb89b6362108307a0f1a1bc40b1cb697b4793b73a886455a483972216aac` · core `42.259s` · subprocess wall `164.301s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T04](qwen21-turbo-dual-t4-10/outputs/T04.png) | ![FLUX2 4B T04](consolidated-six-model/flux2-klein-4b/outputs/T04.png) | ![FLUX2 9B T04](consolidated-six-model/flux2-klein-9b/outputs/T04.png) | ![DreamLite Mobile T04](consolidated-six-model/dreamlite-mobile/outputs/T04.png) | ![DreamLite Base T04](consolidated-six-model/dreamlite-base/outputs/T04.png) | ![DWD T04](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T04.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T04.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T04.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T04.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T04.json) | [actual record](consolidated-six-model/dreamlite-base/results/T04.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T04.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T04](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T04.png) |
| 1544.218 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T04.json) |


### T05

**Exact prompt:** lion at train station

**Qwen fidelity:** Fail — Lion against a natural green background, with no train or platform.

**Historical six-model preference:** DWD — Clear lion centered between two trains on station platform; coherent symmetry and setting.


**Latest seven-model review:** SeFi fidelity full. Preference: tie, SeFi and Pruna DWD. SeFi shows a coherent natural-looking full-body standing lion on a roofed train-station platform, with tracks, passenger train and distant travelers. DWD has a similarly convincing lion seated between two trains and a strong symmetrical station perspective. FLUX.2 4B/9B also obey the prompt, with trains, passengers and signs (some distorted sign text, not required by this prompt). The DreamLite variants capture the station context but are more painterly/stylized in the lion. Qwen creates a lion portrait in a natural setting, omitting the required train station. SeFi and DWD are preferred on this composition; no text accuracy score is applied to unspecified station signage.

Qwen original SHA256 `7f153413c78b534e54aff11fd701a0de40892def39ce3c16a5b24963dbd06166` · core `42.994s` · subprocess wall `164.265s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T05](qwen21-turbo-dual-t4-10/outputs/T05.png) | ![FLUX2 4B T05](consolidated-six-model/flux2-klein-4b/outputs/T05.png) | ![FLUX2 9B T05](consolidated-six-model/flux2-klein-9b/outputs/T05.png) | ![DreamLite Mobile T05](consolidated-six-model/dreamlite-mobile/outputs/T05.png) | ![DreamLite Base T05](consolidated-six-model/dreamlite-base/outputs/T05.png) | ![DWD T05](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T05.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T05.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T05.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T05.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T05.json) | [actual record](consolidated-six-model/dreamlite-base/results/T05.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T05.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T05](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T05.png) |
| 1545.231 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T05.json) |


### T06

**Exact prompt:** mountain

**Qwen fidelity:** Full — Credible forested jagged mountains with warm side lighting and atmospheric depth.

**Historical six-model preference:** Tie — All mountain landscapes credible, DWD's snow-capped peak and FLUX's ridges equally valid.


**Latest seven-model review:** SeFi fidelity full. Preference: tie. SeFi gives a dominant jagged gray mountain peak under a clear blue sky, with convincing rock texture, forested slopes and grassy foreground. Qwen offers a wider rocky ridge in late light; FLUX.2 4B and 9B show attractive alpine valleys and jagged summits; DWD has a snow-covered summit and scenic valley; DreamLite Mobile and Base show recognizable, more stylized mountain landscapes with different light and textures. All seven meet the one-word prompt. Framing, snow, time of day and style are unspecified; no defensible unique winner.

Qwen original SHA256 `43427ea4863145a261c3e84fe3c9a078eca38e1a8a1c7ca61b884ebe04184a3f` · core `43.818s` · subprocess wall `167.331s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T06](qwen21-turbo-dual-t4-10/outputs/T06.png) | ![FLUX2 4B T06](consolidated-six-model/flux2-klein-4b/outputs/T06.png) | ![FLUX2 9B T06](consolidated-six-model/flux2-klein-9b/outputs/T06.png) | ![DreamLite Mobile T06](consolidated-six-model/dreamlite-mobile/outputs/T06.png) | ![DreamLite Base T06](consolidated-six-model/dreamlite-base/outputs/T06.png) | ![DWD T06](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T06.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T06.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T06.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T06.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T06.json) | [actual record](consolidated-six-model/dreamlite-base/results/T06.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T06.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T06](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T06.png) |
| 1542.619 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T06.json) |


### T07

**Exact prompt:** coffee shop

**Qwen fidelity:** Partial — Well-rendered latte art and cup on wood; only a blurred chair suggests a café, no plain shop scene.

**Historical six-model preference:** Tie — Tie among coherent prior café interiors; Qwen is only a close-up cup. DWD and both FLUX models show coherent café interiors; DreamLite signage contains invented text.


**Latest seven-model review:** SeFi fidelity full. Comparative preference: tie among FLUX.2 Klein 4B, FLUX.2 Klein 9B and Pruna DWD. SeFi depicts a convincing minimalist coffee shop with wooden counter, espresso machine, grinders, cup shelves and tables. Its unusually prominent wall sign reads “COFEROFE”, not meaningful coffee-shop wording, and is a visible image-quality defect. No exact lettering was requested, so this is not a failed literal subject prompt. FLUX.2 4B/9B and DWD offer broader convincing populated café scenes with clearer room layout; their distant menu lettering is imperfect too, but less salient. DreamLite Mobile and Base capture café context but prominent sign text is malformed; Qwen gives a coffee-cup close-up without a clear shop environment (partial). No people or particular style were specified. SeFi's literal prompt passes, but does not share the leading quality preference for this case.

Qwen original SHA256 `2e2c49f9b65b3db108094d5f1a8e35168dd821fd984a6d0a3960a1bebc818c9d` · core `44.025s` · subprocess wall `167.406s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T07](qwen21-turbo-dual-t4-10/outputs/T07.png) | ![FLUX2 4B T07](consolidated-six-model/flux2-klein-4b/outputs/T07.png) | ![FLUX2 9B T07](consolidated-six-model/flux2-klein-9b/outputs/T07.png) | ![DreamLite Mobile T07](consolidated-six-model/dreamlite-mobile/outputs/T07.png) | ![DreamLite Base T07](consolidated-six-model/dreamlite-base/outputs/T07.png) | ![DWD T07](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T07.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T07.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T07.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T07.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T07.json) | [actual record](consolidated-six-model/dreamlite-base/results/T07.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T07.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T07](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T07.png) |
| 1545.257 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T07.json) |


### T08

**Exact prompt:** city street

**Qwen fidelity:** Full — Coherent broad city road, lane markings, vehicles, trees and high-rise background.

**Historical six-model preference:** Tie — All city streets recognizable; DWD and FLUX have convincing urban depth.


**Latest seven-model review:** SeFi fidelity full. Preference: tie. SeFi gives a convincing downtown street with receding road perspective, brick and stone façades, glass tower, distant cars and pedestrians walking on sidewalks. FLUX.2 4B/9B and DWD similarly show plausible city canyons with more traffic and richer street-level activity; Qwen depicts a wide tree-lined urban road with apartment towers. DreamLite outputs capture distinct urban scenes but have more painterly or simplified architectural and vehicle edges. All seven show city streets. The prompt does not specify crowd density, location or style; no sole winner among the strongest faithful compositions.

Qwen original SHA256 `a3c6297daec6ac7582387ea045457da22927649c8334f47bf0f1eb20ed68fb69` · core `44.697s` · subprocess wall `167.324s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T08](qwen21-turbo-dual-t4-10/outputs/T08.png) | ![FLUX2 4B T08](consolidated-six-model/flux2-klein-4b/outputs/T08.png) | ![FLUX2 9B T08](consolidated-six-model/flux2-klein-9b/outputs/T08.png) | ![DreamLite Mobile T08](consolidated-six-model/dreamlite-mobile/outputs/T08.png) | ![DreamLite Base T08](consolidated-six-model/dreamlite-base/outputs/T08.png) | ![DWD T08](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T08.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T08.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T08.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T08.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T08.json) | [actual record](consolidated-six-model/dreamlite-base/results/T08.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T08.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T08](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T08.png) |
| 1542.429 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T08.json) |


### T09

**Exact prompt:** robot

**Qwen fidelity:** Full — Clean humanoid robot portrait, mechanical neck, torso and joints on a plain studio background.

**Historical six-model preference:** FLUX2 9B — Full-body robot has detailed articulated armor and cohesive cinematic setting.


**Latest seven-model review:** SeFi fidelity full. Preference: tie. SeFi depicts a polished, dark cinematic metallic android portrait, with coherent panel seams, illuminated eyes and exposed neck mechanisms. Qwen gives a brighter frontal android portrait with intricate mechanical parts. FLUX.2 4B/9B and DWD produce convincing full-body robots, with 9B's industrial setting giving particularly rich staging. DreamLite Mobile and Base show clear, stylized compact robot portraits; Base has clean glossy surfaces. All seven satisfy the generic robot prompt. The requested input does not specify style, pose or framing, so no sole quality winner is justified.

Qwen original SHA256 `54daf07c2a75633d5f3a93a6eb0dea452641a36c5749d33b3088758b00f4358a` · core `44.552s` · subprocess wall `164.313s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T09](qwen21-turbo-dual-t4-10/outputs/T09.png) | ![FLUX2 4B T09](consolidated-six-model/flux2-klein-4b/outputs/T09.png) | ![FLUX2 9B T09](consolidated-six-model/flux2-klein-9b/outputs/T09.png) | ![DreamLite Mobile T09](consolidated-six-model/dreamlite-mobile/outputs/T09.png) | ![DreamLite Base T09](consolidated-six-model/dreamlite-base/outputs/T09.png) | ![DWD T09](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T09.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T09.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T09.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T09.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T09.json) | [actual record](consolidated-six-model/dreamlite-base/results/T09.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T09.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T09](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T09.png) |
| 1544.730 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T09.json) |


### T10

**Exact prompt:** red sports car

**Qwen fidelity:** Full — Plausible vivid red sports car, three-quarter angle, visible wheels and coherent reflections.

**Historical six-model preference:** Tie — All show a convincing red sports car; composition varies, no additional requirement.


**Latest seven-model review:** SeFi fidelity full. Preference: tie. SeFi shows a credible red sports coupe with coherent body panels, wheels, sunlit reflections and shadows, in a clean outdoor composition. Qwen, FLUX.2 4B/9B and DWD also provide believable red sports-car photographs; FLUX.2 4B and DWD have attractive roadside framing, while the 9B image includes a conspicuous malformed background shop sign. DreamLite Mobile and Base depict recognizable red coupes, but crop more of the vehicle and have less precise surface/wheel details. All seven satisfy the literal subject and color. The prompt does not specify a brand, environment or framing; no sole winner among the strongest images. No model's logo accuracy is scored here.

Qwen original SHA256 `ee9ef33e5d983cf533713887afb6cdee995bc674e6c295a0d588071181419cdb` · core `44.401s` · subprocess wall `170.331s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T10](qwen21-turbo-dual-t4-10/outputs/T10.png) | ![FLUX2 4B T10](consolidated-six-model/flux2-klein-4b/outputs/T10.png) | ![FLUX2 9B T10](consolidated-six-model/flux2-klein-9b/outputs/T10.png) | ![DreamLite Mobile T10](consolidated-six-model/dreamlite-mobile/outputs/T10.png) | ![DreamLite Base T10](consolidated-six-model/dreamlite-base/outputs/T10.png) | ![DWD T10](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T10.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-10/results/T10.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T10.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T10.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T10.json) | [actual record](consolidated-six-model/dreamlite-base/results/T10.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T10.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T10](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T10.png) |
| 1545.768 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T10.json) |


### T11

**Exact prompt:** two elephants

**Qwen fidelity:** Full — Exactly two distinct elephants with plausible front-facing anatomy.

**Historical six-model preference:** Tie — All show exactly two elephants; DWD and FLUX have full-body compositions.


**Latest seven-model review:** SeFi fidelity full. Preference: tie. SeFi shows exactly two distinct elephants, with convincing skin folds, separate trunks and tusks and close, natural-looking frontal framing. Qwen gives a convincing larger and smaller elephant pair; FLUX.2 4B/9B and DWD give coherent full-body pairs with attractive natural environments. Both DreamLite outputs meet the requested count but have stronger artifacts (Mobile's exaggerated segmented trunk folds, Base's apparent extra tusk-shaped protrusion on the right animal). The prompt does not constrain age, species, framing or location. No sole winner among the strongest faithful compositions.

Qwen original SHA256 `ae395a54e127af4938e88ec610782e8d93323d2b99ed50f75bddd0d1913a3c98` · core `45.492s` · subprocess wall `252.516s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T11](qwen21-turbo-dual-t4-continuation-t11-t12/outputs/T11.png) | ![FLUX2 4B T11](consolidated-six-model/flux2-klein-4b/outputs/T11.png) | ![FLUX2 9B T11](consolidated-six-model/flux2-klein-9b/outputs/T11.png) | ![DreamLite Mobile T11](consolidated-six-model/dreamlite-mobile/outputs/T11.png) | ![DreamLite Base T11](consolidated-six-model/dreamlite-base/outputs/T11.png) | ![DWD T11](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T11.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-continuation-t11-t12/results/T11.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T11.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T11.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T11.json) | [actual record](consolidated-six-model/dreamlite-base/results/T11.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T11.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T11](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T11.png) |
| 1547.336 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T11.json) |


### T12

**Exact prompt:** dragon

**Qwen fidelity:** Full — Recognizable horned dragon portrait with scales, teeth and spines.

**Historical six-model preference:** Tie — All dragons plausible within fictional styles; DWD and both FLUX show winged dragons, DreamLite Base eastern dragon.


**Latest seven-model review:** SeFi fidelity full. Preference: tie. SeFi produces a convincing dark cinematic winged dragon with detailed scales, horns, teeth and sunset backlighting. FLUX.2 4B/9B and DWD provide broader polished fantasy illustrations; FLUX.2 9B has particularly vivid environmental lighting. Qwen gives a detailed reptilian horned dragon head; DreamLite Mobile gives a green winged dragon portrait, while DreamLite Base depicts a stylized colorful Eastern-inspired dragon. All seven satisfy the literal prompt; wings, framing, morphology and art style are not specified. No sole preference is justified by the prompt, despite different artistic strengths.

Qwen original SHA256 `c8bfb56e1d9490d12e6e81fcc75e5e2df0ca1fe1239f1d87d8b7e64c787f6b87` · core `46.810s` · subprocess wall `197.888s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T12](qwen21-turbo-dual-t4-continuation-t11-t12/outputs/T12.png) | ![FLUX2 4B T12](consolidated-six-model/flux2-klein-4b/outputs/T12.png) | ![FLUX2 9B T12](consolidated-six-model/flux2-klein-9b/outputs/T12.png) | ![DreamLite Mobile T12](consolidated-six-model/dreamlite-mobile/outputs/T12.png) | ![DreamLite Base T12](consolidated-six-model/dreamlite-base/outputs/T12.png) | ![DWD T12](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T12.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-continuation-t11-t12/results/T12.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T12.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T12.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T12.json) | [actual record](consolidated-six-model/dreamlite-base/results/T12.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T12.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T12](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T12.png) |
| 1548.555 · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T12.json) |


### T13

**Exact prompt:** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light

**Qwen fidelity:** Full — Curly brown-haired woman wearing green jacket near window, soft realistic light.

**Historical six-model preference:** Tie — All show curly hair, green jacket and soft window lighting; Qwen's natural portrait is competitive.


**Latest seven-model review:** SeFi fidelity full. Preference: tie among SeFi, Qwen Turbo, FLUX.2 Klein 4B/9B and Pruna DWD. SeFi presents a natural-looking three-quarter portrait, clearly curly dark hair, green zip jacket and soft window light, with carefully rendered hair, fabric and facial detail. Qwen, FLUX.2 4B/9B and DWD show equally faithful portrait photography, with different pose and light direction. DreamLite outputs meet the requested subject, hair, jacket and window but have softer or less coherent fine eye/hair detail. No required identity or pose; no sole preference among the strong faithful results.

Qwen original SHA256 `9a2c33be1d4d31ed9f2d6db4e4303bdf640093d5060b393591a83355e5f75f14` · core `47.933s` · subprocess wall `276.824s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T13](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T13.png) | ![FLUX2 4B T13](consolidated-six-model/flux2-klein-4b/outputs/T13.png) | ![FLUX2 9B T13](consolidated-six-model/flux2-klein-9b/outputs/T13.png) | ![DreamLite Mobile T13](consolidated-six-model/dreamlite-mobile/outputs/T13.png) | ![DreamLite Base T13](consolidated-six-model/dreamlite-base/outputs/T13.png) | ![DWD T13](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T13.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T13.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T13.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T13.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T13.json) | [actual record](consolidated-six-model/dreamlite-base/results/T13.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T13.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T13](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T13.png) |
| **1252.140 effective pair average** · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T13.json) |


### T14

**Exact prompt:** A brass compass beside an antique map on a walnut desk

**Qwen fidelity:** Partial — Brass compass is recognizable, antique map and walnut desk visible, but compass rests on map rather than beside it.

**Historical six-model preference:** FLUX2 9B — 9B shows a distinct brass compass beside/at the edge of the map, whereas Qwen places it squarely on top; 4B and DWD look like drawing compasses.


**Latest seven-model review:** SeFi fidelity partial (strict spatial relation). Closest preference: FLUX.2 Klein 9B; no exact winner. SeFi convincingly renders a brass pocket compass with open cover, an antique map and wood desk, but the foreground compass sits on the map rather than beside it; a second, cropped compass is behind the map on the wood. Qwen and both DreamLite outputs likewise put the main compass on the map. FLUX.2 9B has a recognizably round brass navigation compass resting mainly on the wood at the map edge, although it still overlaps the map; best approximate relation, not an exact pass. FLUX.2 4B depicts divider-like measuring tools and a cropped dial, while DWD places an unusual hybrid measuring instrument beside the map. No image establishes the wood species independently; visual wood appearance is consistent with the requested desk. The foreground relationship is judged strictly, and no precise compass or map typography was requested.

Qwen original SHA256 `91b2a2eb96051b304e32ddba78f5a75e38dede821a5e9be209185118e97d64b8` · core `47.648s` · subprocess wall `197.705s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T14](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T14.png) | ![FLUX2 4B T14](consolidated-six-model/flux2-klein-4b/outputs/T14.png) | ![FLUX2 9B T14](consolidated-six-model/flux2-klein-9b/outputs/T14.png) | ![DreamLite Mobile T14](consolidated-six-model/dreamlite-mobile/outputs/T14.png) | ![DreamLite Base T14](consolidated-six-model/dreamlite-base/outputs/T14.png) | ![DWD T14](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T14.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T14.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T14.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T14.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T14.json) | [actual record](consolidated-six-model/dreamlite-base/results/T14.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T14.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T14](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T14.png) |
| **1252.140 effective pair average** · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T14.json) |


### T15

**Exact prompt:** An empty modern library with sweeping wooden staircases and natural light

**Qwen fidelity:** Partial — Empty modern library with natural light and broad straight wooden staircase; requested sweeping staircases plural not clear.

**Historical six-model preference:** FLUX2 9B — Strong sweeping curved wooden staircases with library shelves and natural light; Qwen's staircase is mainly straight.


**Latest seven-model review:** SeFi fidelity full. Preference: tie among SeFi, FLUX.2 Klein 4B/9B and Pruna DWD. SeFi's empty modern library has broad, sweeping curved wooden stair flights, visible book-filled shelves, convincing window light and warm material/step detail. FLUX.2 4B and 9B and DWD show similarly strong, more symmetrical multi-flight staircases, extensive shelving and natural daylight. Qwen depicts a coherent library with one long straight staircase, less faithful to the sweeping plural brief. DreamLite Base has a curving staircase and sunlight but less library detail, while Mobile gives a more painterly scene with less convincing stair geometry/connections. No exact layout was requested, so the strongest faithful scenes tie.

Qwen original SHA256 `7c1f283b500ed846f9220e1764db89272977f50549a31fa263eae17075d3623e` · core `48.734s` · subprocess wall `194.674s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T15](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T15.png) | ![FLUX2 4B T15](consolidated-six-model/flux2-klein-4b/outputs/T15.png) | ![FLUX2 9B T15](consolidated-six-model/flux2-klein-9b/outputs/T15.png) | ![DreamLite Mobile T15](consolidated-six-model/dreamlite-mobile/outputs/T15.png) | ![DreamLite Base T15](consolidated-six-model/dreamlite-base/outputs/T15.png) | ![DWD T15](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T15.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T15.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T15.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T15.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T15.json) | [actual record](consolidated-six-model/dreamlite-base/results/T15.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T15.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T15](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T15.png) |
| **1100.146 effective pair average** · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T15.json) |


### T16

**Exact prompt:** A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet

**Qwen fidelity:** Full — Exactly two astronauts walking on gray rocky surface under pale celestial body.

**Historical six-model preference:** Tie — All have two distinct suited astronauts, rocky lunar terrain and a pale celestial body.


**Latest seven-model review:** SeFi fidelity full. Preference: tie among SeFi, Qwen, FLUX.2 Klein 4B/9B and Pruna DWD. SeFi portrays exactly two suited astronauts with visible walking movement on rocky lunar terrain, a large pale planetary disk behind them, dramatic directional light and long shadows. Qwen similarly shows forward-walking astronauts, while FLUX.2 4B/9B and DWD provide strong contrast, pale planetary disk and detailed terrain in other compositions. DreamLite Mobile/Base both show the specified two walkers, rocky terrain and pale orb, though fine surfaces are softer. All seven preserve the core content; direction of walking, planet size and exact camera framing are unspecified. No sole winner among the polished faithful images.

Qwen original SHA256 `a608d87834c86d4e98115aaf9566ec42fad6fde24f1e1846323c059d73fc9c00` · core `48.446s` · subprocess wall `194.690s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T16](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T16.png) | ![FLUX2 4B T16](consolidated-six-model/flux2-klein-4b/outputs/T16.png) | ![FLUX2 9B T16](consolidated-six-model/flux2-klein-9b/outputs/T16.png) | ![DreamLite Mobile T16](consolidated-six-model/dreamlite-mobile/outputs/T16.png) | ![DreamLite Base T16](consolidated-six-model/dreamlite-base/outputs/T16.png) | ![DWD T16](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T16.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T16.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T16.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T16.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T16.json) | [actual record](consolidated-six-model/dreamlite-base/results/T16.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T16.json) |

| SeFi 5B RL (same exact prompt) |
|:---:|
| ![SeFi T16](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/outputs/T16.png) |
| **1100.146 effective pair average** · [actual record](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/results/T16.json) |


### T17

**Exact prompt:** A white porcelain teapot and two cups on a blue linen cloth

**Qwen fidelity:** Full — White teapot and exactly two white cups on blue linen-like surface.

**Preference:** Tie — Qwen, 9B, Base and DWD show exactly two cups and white teapot on blue cloth; 4B shows one.

Qwen original SHA256 `a56670574eacc0ff6cf5491a05bc89fa32915603b7fa17e1636c1fcf15a92a85` · core `48.804s` · subprocess wall `191.612s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T17](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T17.png) | ![FLUX2 4B T17](consolidated-six-model/flux2-klein-4b/outputs/T17.png) | ![FLUX2 9B T17](consolidated-six-model/flux2-klein-9b/outputs/T17.png) | ![DreamLite Mobile T17](consolidated-six-model/dreamlite-mobile/outputs/T17.png) | ![DreamLite Base T17](consolidated-six-model/dreamlite-base/outputs/T17.png) | ![DWD T17](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T17.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T17.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T17.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T17.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T17.json) | [actual record](consolidated-six-model/dreamlite-base/results/T17.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T17.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T18

**Exact prompt:** A watercolor painting of a rainy old city alley with umbrellas

**Qwen fidelity:** Full — Watercolor rain-washed narrow historic alley, multiple umbrellas and wet reflective pavement.

**Preference:** Tie — All provide watercolor old alleys with wet pavement and recognizable umbrellas.

Qwen original SHA256 `b48287df7097e5ab3230b9a0712c6fc225254091e2a06ae2d85262cd1b523ebf` · core `48.672s` · subprocess wall `191.614s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T18](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T18.png) | ![FLUX2 4B T18](consolidated-six-model/flux2-klein-4b/outputs/T18.png) | ![FLUX2 9B T18](consolidated-six-model/flux2-klein-9b/outputs/T18.png) | ![DreamLite Mobile T18](consolidated-six-model/dreamlite-mobile/outputs/T18.png) | ![DreamLite Base T18](consolidated-six-model/dreamlite-base/outputs/T18.png) | ![DWD T18](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T18.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T18.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T18.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T18.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T18.json) | [actual record](consolidated-six-model/dreamlite-base/results/T18.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T18.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T19

**Exact prompt:** A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"

**Qwen fidelity:** Partial — Subtitle OPEN SATURDAY and GARDEN clearly accurate. First title word NIGHT is heavily occluded by portrait (G not fully legible); strict exact fully legible title criterion not met.

**Preference:** FLUX2 9B — Clear correct NIGHT GARDEN and OPEN SATURDAY without title occlusion or extra gibberish; Qwen's NIGHT is partly covered by a portrait.

Qwen original SHA256 `54e6bc90076b632d418a4b2ff7757bc3cb46e8d63684183115f7a8d52bce86d4` · core `48.812s` · subprocess wall `191.633s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T19](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T19.png) | ![FLUX2 4B T19](consolidated-six-model/flux2-klein-4b/outputs/T19.png) | ![FLUX2 9B T19](consolidated-six-model/flux2-klein-9b/outputs/T19.png) | ![DreamLite Mobile T19](consolidated-six-model/dreamlite-mobile/outputs/T19.png) | ![DreamLite Base T19](consolidated-six-model/dreamlite-base/outputs/T19.png) | ![DWD T19](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T19.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T19.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T19.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T19.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T19.json) | [actual record](consolidated-six-model/dreamlite-base/results/T19.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T19.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T20

**Exact prompt:** A colorful tropical fruit market with pineapples, mangoes and baskets of oranges

**Qwen fidelity:** Partial — Pineapples and baskets of oranges prominent, market-like display; the green/yellow round fruits do not clearly depict mangoes.

**Preference:** FLUX2 9B — Clearly distinct pineapples, recognizable red-green mangoes, full baskets of oranges and market scene; Qwen crops tightly and mangoes uncertain.

Qwen original SHA256 `dc1f4da8c09d189f5ca36b2add0770d889197f7bbb617ab02dd00e8c33b1cf73` · core `48.629s` · subprocess wall `191.622s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T20](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T20.png) | ![FLUX2 4B T20](consolidated-six-model/flux2-klein-4b/outputs/T20.png) | ![FLUX2 9B T20](consolidated-six-model/flux2-klein-9b/outputs/T20.png) | ![DreamLite Mobile T20](consolidated-six-model/dreamlite-mobile/outputs/T20.png) | ![DreamLite Base T20](consolidated-six-model/dreamlite-base/outputs/T20.png) | ![DWD T20](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T20.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T20.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T20.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T20.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T20.json) | [actual record](consolidated-six-model/dreamlite-base/results/T20.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T20.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T21

**Exact prompt:** A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage

**Qwen fidelity:** Full — Crisp blue/orange kingfisher on mossy horizontal branch, still water with reflection.

**Preference:** Tie — All six show blue/orange kingfishers on mossy branches over water; Qwen's reflection and 4B/9B feather detail are all strong.

Qwen original SHA256 `eb1ad23668fb7f101c3eb484c51ffe251bf736a196d29d8a99232c6223a3cc38` · core `48.338s` · subprocess wall `191.652s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T21](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T21.png) | ![FLUX2 4B T21](consolidated-six-model/flux2-klein-4b/outputs/T21.png) | ![FLUX2 9B T21](consolidated-six-model/flux2-klein-9b/outputs/T21.png) | ![DreamLite Mobile T21](consolidated-six-model/dreamlite-mobile/outputs/T21.png) | ![DreamLite Base T21](consolidated-six-model/dreamlite-base/outputs/T21.png) | ![DWD T21](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T21.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T21.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T21.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T21.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T21.json) | [actual record](consolidated-six-model/dreamlite-base/results/T21.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T21.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T22

**Exact prompt:** A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light

**Qwen fidelity:** Full — Fine wet-looking radial spiderweb stretched between lavender stems against softly lit blurred dawn-like background.

**Preference:** DWD — DWD shows clearly beaded dew on a prominent radial web between lavender with warm dawn backlight; Qwen's dew is less distinct.

Qwen original SHA256 `b955e26fef98f1a001f01075870828285e71a19085264b8f437120aa6e556817` · core `48.547s` · subprocess wall `191.624s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T22](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T22.png) | ![FLUX2 4B T22](consolidated-six-model/flux2-klein-4b/outputs/T22.png) | ![FLUX2 9B T22](consolidated-six-model/flux2-klein-9b/outputs/T22.png) | ![DreamLite Mobile T22](consolidated-six-model/dreamlite-mobile/outputs/T22.png) | ![DreamLite Base T22](consolidated-six-model/dreamlite-base/outputs/T22.png) | ![DWD T22](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T22.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T22.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T22.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T22.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T22.json) | [actual record](consolidated-six-model/dreamlite-base/results/T22.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T22.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T23

**Exact prompt:** A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible

**Qwen fidelity:** Full — Snow leopard in full-body side view climbing a snow-dusted rocky ridge, atmospheric light falling snow.

**Preference:** FLUX2 9B — Clearly visible full body, all four limbs and tail crossing a rocky ridge, snowy mountain background; Qwen is more obscured by foreground rock.

Qwen original SHA256 `71e5285dd0fe8b7b9577ca5688bcc0abe1fb5d8ee50cd857038e1e5bd9049977` · core `48.434s` · subprocess wall `191.626s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T23](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T23.png) | ![FLUX2 4B T23](consolidated-six-model/flux2-klein-4b/outputs/T23.png) | ![FLUX2 9B T23](consolidated-six-model/flux2-klein-9b/outputs/T23.png) | ![DreamLite Mobile T23](consolidated-six-model/dreamlite-mobile/outputs/T23.png) | ![DreamLite Base T23](consolidated-six-model/dreamlite-base/outputs/T23.png) | ![DWD T23](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T23.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T23.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T23.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T23.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T23.json) | [actual record](consolidated-six-model/dreamlite-base/results/T23.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T23.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T24

**Exact prompt:** Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks

**Qwen fidelity:** Partial — Exactly three yellow rubber ducks aligned with reflections, but dark green water does not show the requested clear pond transparency.

**Preference:** Tie — All show exactly three ducks; 4B, 9B and DWD clearly render a transparent visible pond floor, Qwen has dark water and stronger symmetric row.

Qwen original SHA256 `bf600f159a41987173b76021b01aa93e4e0987f0cfa4f4fc4524cd4029e61842` · core `48.515s` · subprocess wall `191.606s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T24](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T24.png) | ![FLUX2 4B T24](consolidated-six-model/flux2-klein-4b/outputs/T24.png) | ![FLUX2 9B T24](consolidated-six-model/flux2-klein-9b/outputs/T24.png) | ![DreamLite Mobile T24](consolidated-six-model/dreamlite-mobile/outputs/T24.png) | ![DreamLite Base T24](consolidated-six-model/dreamlite-base/outputs/T24.png) | ![DWD T24](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T24.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T24.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T24.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T24.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T24.json) | [actual record](consolidated-six-model/dreamlite-base/results/T24.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T24.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T25

**Exact prompt:** A red apple on the left of a green pear, both on a plain white table against a blue wall

**Qwen fidelity:** Full — Exactly red apple left of green pear, both white table and blue wall.

**Preference:** Tie — All six correctly place a red apple left of green pear on white table against blue wall; Qwen's clean two-object framing is strong.

Qwen original SHA256 `fca4980a965fd750822ecbcd6e23bb9302966cd8cf7a8f42a5545d9cc19c6ef0` · core `48.580s` · subprocess wall `191.602s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T25](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T25.png) | ![FLUX2 4B T25](consolidated-six-model/flux2-klein-4b/outputs/T25.png) | ![FLUX2 9B T25](consolidated-six-model/flux2-klein-9b/outputs/T25.png) | ![DreamLite Mobile T25](consolidated-six-model/dreamlite-mobile/outputs/T25.png) | ![DreamLite Base T25](consolidated-six-model/dreamlite-base/outputs/T25.png) | ![DWD T25](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T25.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T25.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T25.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T25.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T25.json) | [actual record](consolidated-six-model/dreamlite-base/results/T25.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T25.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T26

**Exact prompt:** Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange

**Qwen fidelity:** Full — Exactly five stacked blocks arranged red, blue, yellow, green, orange upward.

**Preference:** Qwen — Only Qwen shows exactly five separate blocks in correct bottom-to-top red, blue, yellow, green, orange order. Others mismatch order/count or color segmentation.

Qwen original SHA256 `a17c4127f3314672f02a88d78ad103ca1c9b8c8c67f45f26cd8fa24cc874cde4` · core `48.785s` · subprocess wall `191.624s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T26](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T26.png) | ![FLUX2 4B T26](consolidated-six-model/flux2-klein-4b/outputs/T26.png) | ![FLUX2 9B T26](consolidated-six-model/flux2-klein-9b/outputs/T26.png) | ![DreamLite Mobile T26](consolidated-six-model/dreamlite-mobile/outputs/T26.png) | ![DreamLite Base T26](consolidated-six-model/dreamlite-base/outputs/T26.png) | ![DWD T26](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T26.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T26.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T26.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T26.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T26.json) | [actual record](consolidated-six-model/dreamlite-base/results/T26.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T26.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T27

**Exact prompt:** A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars

**Qwen fidelity:** Full — Blue child-sized bicycle, yellow basket with flowers on handlebar in front of brick wall.

**Preference:** Tie — Qwen, Base and DWD have a blue child's bicycle and distinct yellow flower basket on handlebars against brick; 4B duplicates baskets and 9B uses brown.

Qwen original SHA256 `e4774bbcee5a4ac4430cb9ce238ab0316e7508d371dc4b6e49b828e609f98718` · core `48.623s` · subprocess wall `191.604s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T27](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T27.png) | ![FLUX2 4B T27](consolidated-six-model/flux2-klein-4b/outputs/T27.png) | ![FLUX2 9B T27](consolidated-six-model/flux2-klein-9b/outputs/T27.png) | ![DreamLite Mobile T27](consolidated-six-model/dreamlite-mobile/outputs/T27.png) | ![DreamLite Base T27](consolidated-six-model/dreamlite-base/outputs/T27.png) | ![DWD T27](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T27.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T27.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T27.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T27.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T27.json) | [actual record](consolidated-six-model/dreamlite-base/results/T27.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T27.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T28

**Exact prompt:** A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface

**Qwen fidelity:** Partial — Transparent glass and orange slice on dark slate, but water visibly filled closer to top than halfway.

**Preference:** FLUX2 9B — Waterline near halfway, transparent glass, orange slice, dark textured slate; Qwen is significantly overfilled. 4B/DWD also close.

Qwen original SHA256 `74b3a463add909da24350a656bb0bca597e0b16a3ed4d97c6cb31d99901919c8` · core `48.504s` · subprocess wall `197.695s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T28](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T28.png) | ![FLUX2 4B T28](consolidated-six-model/flux2-klein-4b/outputs/T28.png) | ![FLUX2 9B T28](consolidated-six-model/flux2-klein-9b/outputs/T28.png) | ![DreamLite Mobile T28](consolidated-six-model/dreamlite-mobile/outputs/T28.png) | ![DreamLite Base T28](consolidated-six-model/dreamlite-base/outputs/T28.png) | ![DWD T28](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T28.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T28.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T28.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T28.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T28.json) | [actual record](consolidated-six-model/dreamlite-base/results/T28.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T28.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T29

**Exact prompt:** A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin

**Qwen fidelity:** Full — Exactly loaf, ceramic strawberry bowl and neatly folded linen napkin in photographic still life.

**Preference:** Tie — Qwen, 9B, Base and DWD keep one bread loaf, one strawberry bowl and folded napkin; Qwen's composition is spare and exact.

Qwen original SHA256 `69ea633dad84c1b02d41a5360bf24e953670feb8e4f67007312ccc33bb93b71e` · core `48.515s` · subprocess wall `203.778s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T29](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T29.png) | ![FLUX2 4B T29](consolidated-six-model/flux2-klein-4b/outputs/T29.png) | ![FLUX2 9B T29](consolidated-six-model/flux2-klein-9b/outputs/T29.png) | ![DreamLite Mobile T29](consolidated-six-model/dreamlite-mobile/outputs/T29.png) | ![DreamLite Base T29](consolidated-six-model/dreamlite-base/outputs/T29.png) | ![DWD T29](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T29.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T29.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T29.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T29.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T29.json) | [actual record](consolidated-six-model/dreamlite-base/results/T29.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T29.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T30

**Exact prompt:** A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms

**Qwen fidelity:** Full — Watercolor composition clearly includes red bridge, visible koi pond and pink cherry blossoms.

**Preference:** Tie — Multiple attractive watercolor scenes with red bridge, visible koi and pink blossoms. Qwen's delicate airy vignette is fully competitive.

Qwen original SHA256 `829b6fa20ee72de135d551dd41ecafb185e37f9f61446b42de30a482baedc4c8` · core `48.589s` · subprocess wall `206.796s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T30](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T30.png) | ![FLUX2 4B T30](consolidated-six-model/flux2-klein-4b/outputs/T30.png) | ![FLUX2 9B T30](consolidated-six-model/flux2-klein-9b/outputs/T30.png) | ![DreamLite Mobile T30](consolidated-six-model/dreamlite-mobile/outputs/T30.png) | ![DreamLite Base T30](consolidated-six-model/dreamlite-base/outputs/T30.png) | ![DWD T30](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T30.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T30.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T30.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T30.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T30.json) | [actual record](consolidated-six-model/dreamlite-base/results/T30.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T30.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T31

**Exact prompt:** A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes

**Qwen fidelity:** Full — Wide architectural photograph of a low futuristic glass dome greenhouse visibly surrounded by desert dunes.

**Preference:** Qwen — The geodesic low dome is most distinctive futuristic architectural interpretation amid dunes; alternatives look more like conventional greenhouse forms.

Qwen original SHA256 `aa7acff15f6d6d9187d108f37353b928df4eccb2ec9903828da585a7e6bdf030` · core `48.430s` · subprocess wall `206.802s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T31](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T31.png) | ![FLUX2 4B T31](consolidated-six-model/flux2-klein-4b/outputs/T31.png) | ![FLUX2 9B T31](consolidated-six-model/flux2-klein-9b/outputs/T31.png) | ![DreamLite Mobile T31](consolidated-six-model/dreamlite-mobile/outputs/T31.png) | ![DreamLite Base T31](consolidated-six-model/dreamlite-base/outputs/T31.png) | ![DWD T31](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T31.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T31.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T31.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T31.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T31.json) | [actual record](consolidated-six-model/dreamlite-base/results/T31.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T31.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T32

**Exact prompt:** An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower

**Qwen fidelity:** Partial — Isometric miniature station with blue locomotive, benches and clock tower, but rendered like smooth miniature illustration rather than visibly pixelated art.

**Preference:** DreamLite Base — Actual blocky pixel-art is clearest, with blue train, benches and clock tower in isometric view. Qwen's otherwise complete miniature lacks pixel texture.

Qwen original SHA256 `44a8921fa0f0d4630ad323043eed1effee631259d4a9aff29fa7c64e0e333a67` · core `48.514s` · subprocess wall `209.849s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T32](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T32.png) | ![FLUX2 4B T32](consolidated-six-model/flux2-klein-4b/outputs/T32.png) | ![FLUX2 9B T32](consolidated-six-model/flux2-klein-9b/outputs/T32.png) | ![DreamLite Mobile T32](consolidated-six-model/dreamlite-mobile/outputs/T32.png) | ![DreamLite Base T32](consolidated-six-model/dreamlite-base/outputs/T32.png) | ![DWD T32](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T32.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T32.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T32.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T32.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T32.json) | [actual record](consolidated-six-model/dreamlite-base/results/T32.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T32.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T33

**Exact prompt:** A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves

**Qwen fidelity:** Full — Clay-like miniature kitchen, clearly steaming kettle, cups and shelving; coherent material style.

**Preference:** FLUX2 9B — More complete miniature clay kitchen interior with shelves, cups and unmistakably formed clay steam; Qwen's closer kettle still life is less obviously claymation.

Qwen original SHA256 `e6ab2523caedfc98446297de71d18dfc782d7d5f746a3cbd98bb2f81498441c2` · core `48.605s` · subprocess wall `206.806s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T33](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T33.png) | ![FLUX2 4B T33](consolidated-six-model/flux2-klein-4b/outputs/T33.png) | ![FLUX2 9B T33](consolidated-six-model/flux2-klein-9b/outputs/T33.png) | ![DreamLite Mobile T33](consolidated-six-model/dreamlite-mobile/outputs/T33.png) | ![DreamLite Base T33](consolidated-six-model/dreamlite-base/outputs/T33.png) | ![DWD T33](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T33.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T33.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T33.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T33.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T33.json) | [actual record](consolidated-six-model/dreamlite-base/results/T33.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T33.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T34

**Exact prompt:** A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench

**Qwen fidelity:** Full — Distinct Victorian streetlamp and adjacent park bench in monochrome pencil linework.

**Preference:** Tie — All six have monochrome pencil-style lamp/bench; Qwen's sparse drawing and DWD's close detailed sketch both fit.

Qwen original SHA256 `63233b3efb271e07e00a6242e82f0a9eb5c112826811533658e4e37e1ea0b315` · core `48.658s` · subprocess wall `206.799s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T34](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T34.png) | ![FLUX2 4B T34](consolidated-six-model/flux2-klein-4b/outputs/T34.png) | ![FLUX2 9B T34](consolidated-six-model/flux2-klein-9b/outputs/T34.png) | ![DreamLite Mobile T34](consolidated-six-model/dreamlite-mobile/outputs/T34.png) | ![DreamLite Base T34](consolidated-six-model/dreamlite-base/outputs/T34.png) | ![DWD T34](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T34.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T34.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T34.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T34.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T34.json) | [actual record](consolidated-six-model/dreamlite-base/results/T34.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T34.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T35

**Exact prompt:** An oil painting of a lighthouse during a turbulent ocean storm, waves breaking against rocks

**Qwen fidelity:** Full — Stormy oil-style seascape, prominent lighthouse, white waves striking coastal rocks.

**Preference:** Tie — All give dramatic storm lighthouse and waves crashing on rocks; Qwen has cinematic dark oil-lighting, Base stronger broad paint strokes.

Qwen original SHA256 `ba67321a6d46519adf9829123c864d5f7efb77c1a8d6237ee8d5f5392b2b81bc` · core `48.588s` · subprocess wall `206.808s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T35](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T35.png) | ![FLUX2 4B T35](consolidated-six-model/flux2-klein-4b/outputs/T35.png) | ![FLUX2 9B T35](consolidated-six-model/flux2-klein-9b/outputs/T35.png) | ![DreamLite Mobile T35](consolidated-six-model/dreamlite-mobile/outputs/T35.png) | ![DreamLite Base T35](consolidated-six-model/dreamlite-base/outputs/T35.png) | ![DWD T35](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T35.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T35.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T35.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T35.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T35.json) | [actual record](consolidated-six-model/dreamlite-base/results/T35.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T35.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T36

**Exact prompt:** A flat vector illustration of a friendly green robot holding a red balloon, plain cream background

**Qwen fidelity:** Full — Friendly green robot visibly grasps red balloon string against plain cream; flat vector-like graphic.

**Preference:** Tie — Qwen, 9B, Mobile, Base and DWD clearly hold a red balloon string, friendly green robot on cream; 4B attaches balloon to head instead.

Qwen original SHA256 `ed2ac684f40cb6f804428cdd2945eaabfd3fb432859c54bc9ad6e4a1cd3d51fb` · core `48.613s` · subprocess wall `206.806s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T36](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T36.png) | ![FLUX2 4B T36](consolidated-six-model/flux2-klein-4b/outputs/T36.png) | ![FLUX2 9B T36](consolidated-six-model/flux2-klein-9b/outputs/T36.png) | ![DreamLite Mobile T36](consolidated-six-model/dreamlite-mobile/outputs/T36.png) | ![DreamLite Base T36](consolidated-six-model/dreamlite-base/outputs/T36.png) | ![DWD T36](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T36.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T36.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T36.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T36.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T36.json) | [actual record](consolidated-six-model/dreamlite-base/results/T36.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T36.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T37

**Exact prompt:** A close-up product photograph of a mechanical wristwatch on dark leather, readable simple clock face

**Qwen fidelity:** Full — Sharp closeup watch, clear hands and tick marks in a simple face on dark leather; tiny brand-style lettering is not required.

**Preference:** Qwen — Clean near-frontal high-contrast dial with distinctly readable hands/tick marks, mechanical crown and dark leather. 9B close; several others have more tilted or malformed numerals.

Qwen original SHA256 `7f93fb1665d10aa067372e88673b8e846b759d2b1a9c1f7ef7b36f7aa4d7c5ec` · core `48.193s` · subprocess wall `206.808s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T37](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T37.png) | ![FLUX2 4B T37](consolidated-six-model/flux2-klein-4b/outputs/T37.png) | ![FLUX2 9B T37](consolidated-six-model/flux2-klein-9b/outputs/T37.png) | ![DreamLite Mobile T37](consolidated-six-model/dreamlite-mobile/outputs/T37.png) | ![DreamLite Base T37](consolidated-six-model/dreamlite-base/outputs/T37.png) | ![DWD T37](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T37.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T37.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T37.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T37.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T37.json) | [actual record](consolidated-six-model/dreamlite-base/results/T37.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T37.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T38

**Exact prompt:** A stylish sneaker in navy blue and white on a neutral gray studio backdrop

**Qwen fidelity:** Full — One navy-and-white sneaker on neutral gray studio backdrop, with convincing product silhouette.

**Preference:** Tie — Qwen, 9B, Mobile, Base and DWD render a single stylish navy-and-white sneaker against neutral gray; 4B depicts two.

Qwen original SHA256 `fd777b5f04e4e57c487c57a5f861cc6b5d9842f5fcbbdb1a186a3b9282b723e1` · core `48.392s` · subprocess wall `209.860s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T38](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T38.png) | ![FLUX2 4B T38](consolidated-six-model/flux2-klein-4b/outputs/T38.png) | ![FLUX2 9B T38](consolidated-six-model/flux2-klein-9b/outputs/T38.png) | ![DreamLite Mobile T38](consolidated-six-model/dreamlite-mobile/outputs/T38.png) | ![DreamLite Base T38](consolidated-six-model/dreamlite-base/outputs/T38.png) | ![DWD T38](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T38.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T38.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T38.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T38.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T38.json) | [actual record](consolidated-six-model/dreamlite-base/results/T38.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T38.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T39

**Exact prompt:** A professional food photograph of a steaming bowl of vegetable ramen with chopsticks and an egg

**Qwen fidelity:** Full — Professional bowl photo with noodles, greens, egg, chopsticks and subtle visible steam.

**Preference:** DWD — Most obvious rising steam, green vegetables, chopsticks and cut egg in bowl; Qwen satisfying but smoke subtler.

Qwen original SHA256 `386ac148e025fb6650728e96131380e36b10fe560ba95228652945cfc6e21b22` · core `48.411s` · subprocess wall `206.818s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T39](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T39.png) | ![FLUX2 4B T39](consolidated-six-model/flux2-klein-4b/outputs/T39.png) | ![FLUX2 9B T39](consolidated-six-model/flux2-klein-9b/outputs/T39.png) | ![DreamLite Mobile T39](consolidated-six-model/dreamlite-mobile/outputs/T39.png) | ![DreamLite Base T39](consolidated-six-model/dreamlite-base/outputs/T39.png) | ![DWD T39](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T39.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T39.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T39.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T39.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T39.json) | [actual record](consolidated-six-model/dreamlite-base/results/T39.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T39.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T40

**Exact prompt:** A cozy reading nook with a red armchair, a floor lamp and three stacked books under rainy window light

**Qwen fidelity:** Full — Red armchair, standing floor lamp, precisely three visible stacked books and rainy window light.

**Preference:** Tie — Qwen clearly shows three books and all requested furnishings; 9B has cozy rainy window and similarly restrained stack. Mobile overcounts books.

Qwen original SHA256 `93c05240764ef5c0128ad9e95c23f54c39abb2e32f418fe9f5909bf4347cbcae` · core `48.199s` · subprocess wall `206.837s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T40](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T40.png) | ![FLUX2 4B T40](consolidated-six-model/flux2-klein-4b/outputs/T40.png) | ![FLUX2 9B T40](consolidated-six-model/flux2-klein-9b/outputs/T40.png) | ![DreamLite Mobile T40](consolidated-six-model/dreamlite-mobile/outputs/T40.png) | ![DreamLite Base T40](consolidated-six-model/dreamlite-base/outputs/T40.png) | ![DWD T40](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T40.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T40.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T40.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T40.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T40.json) | [actual record](consolidated-six-model/dreamlite-base/results/T40.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T40.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T41

**Exact prompt:** A cinematic desert scene of a camel caravan silhouetted under a sunset, distant dunes

**Qwen fidelity:** Partial — Multiple clear camel silhouettes against sunset gradient, but distant dune contours are not distinctly rendered.

**Preference:** DWD — Clear camel caravan silhouette, dramatic sunset disk and long shadows across layered dunes; Qwen silhouettes strong but distant dunes indistinct.

Qwen original SHA256 `e78fec1573fae87332019440cc81b93e414e22b8a70da05fbf3415a2e73ef6f2` · core `48.196s` · subprocess wall `206.794s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T41](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T41.png) | ![FLUX2 4B T41](consolidated-six-model/flux2-klein-4b/outputs/T41.png) | ![FLUX2 9B T41](consolidated-six-model/flux2-klein-9b/outputs/T41.png) | ![DreamLite Mobile T41](consolidated-six-model/dreamlite-mobile/outputs/T41.png) | ![DreamLite Base T41](consolidated-six-model/dreamlite-base/outputs/T41.png) | ![DWD T41](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T41.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T41.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T41.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T41.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T41.json) | [actual record](consolidated-six-model/dreamlite-base/results/T41.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T41.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T42

**Exact prompt:** An underwater coral reef with a sea turtle, colorful fish and shafts of sunlight

**Qwen fidelity:** Full — Sea turtle, coral reef, small colorful fish and sunlight rays all visibly present; muted compared with several alternatives.

**Preference:** FLUX2 9B — Detailed sea turtle and colorful fish, vivid coral structures plus strong sunlight shafts, Qwen has darker reef and less distinct fish.

Qwen original SHA256 `869481c2bca2542b6e4ee3b59373f2a58bbb5fedae34b24a56876737ef1d7457` · core `48.408s` · subprocess wall `206.803s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T42](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T42.png) | ![FLUX2 4B T42](consolidated-six-model/flux2-klein-4b/outputs/T42.png) | ![FLUX2 9B T42](consolidated-six-model/flux2-klein-9b/outputs/T42.png) | ![DreamLite Mobile T42](consolidated-six-model/dreamlite-mobile/outputs/T42.png) | ![DreamLite Base T42](consolidated-six-model/dreamlite-base/outputs/T42.png) | ![DWD T42](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T42.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T42.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T42.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T42.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T42.json) | [actual record](consolidated-six-model/dreamlite-base/results/T42.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T42.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T43

**Exact prompt:** A night photograph of a busy city crossing with wet pavement and neon reflections

**Qwen fidelity:** Partial — Wet dark night street and colored reflections, but sparse traffic and no clear busy crossing.

**Preference:** FLUX2 4B — Clear crowded crosswalk with pedestrians and cars, bright neon reflecting on wet pavement; Qwen is an almost empty dark road.

Qwen original SHA256 `1c6ae60d6a22698772a94d7da2cc1f71573f781eefd1d2e8caa61acb3855aacd` · core `47.919s` · subprocess wall `206.804s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T43](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T43.png) | ![FLUX2 4B T43](consolidated-six-model/flux2-klein-4b/outputs/T43.png) | ![FLUX2 9B T43](consolidated-six-model/flux2-klein-9b/outputs/T43.png) | ![DreamLite Mobile T43](consolidated-six-model/dreamlite-mobile/outputs/T43.png) | ![DreamLite Base T43](consolidated-six-model/dreamlite-base/outputs/T43.png) | ![DWD T43](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T43.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T43.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T43.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T43.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T43.json) | [actual record](consolidated-six-model/dreamlite-base/results/T43.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T43.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T44

**Exact prompt:** A vibrant comic-book illustration of two friendly robots playing chess on a wooden table

**Qwen fidelity:** Partial — Exactly two friendly robots play chess on wooden table, but softly shaded illustration reads more as 3D cartoon than distinctly comic-book art.

**Preference:** DreamLite Base — Bold flat colors and crisp comic-style outlines, two friendly robots engaged with chess on a wood table; no large intrusive invented headline. Qwen has strong subject but weaker comic style.

Qwen original SHA256 `666562aae7beeb6116ef7561c8960c7355d3f25902f2e0c16caed2fb6ea83051` · core `48.501s` · subprocess wall `206.829s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T44](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T44.png) | ![FLUX2 4B T44](consolidated-six-model/flux2-klein-4b/outputs/T44.png) | ![FLUX2 9B T44](consolidated-six-model/flux2-klein-9b/outputs/T44.png) | ![DreamLite Mobile T44](consolidated-six-model/dreamlite-mobile/outputs/T44.png) | ![DreamLite Base T44](consolidated-six-model/dreamlite-base/outputs/T44.png) | ![DWD T44](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T44.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T44.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T44.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T44.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T44.json) | [actual record](consolidated-six-model/dreamlite-base/results/T44.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T44.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T45

**Exact prompt:** An editorial poster with the exact large title "SUMMER STUDIO" and smaller line "DRAW EVERY DAY"

**Qwen fidelity:** Full — Exact visible SUMMER STUDIO and smaller DRAW EVERY DAY; editorial portrait layout, but unsolicited tiny side/body filler text contains pseudo-words.

**Preference:** Tie — 9B and DWD have clean exact title/subtitle without duplicates or filler; Qwen spells both but adds unnecessary tiny pseudo-copy, 4B repeats subtitle.

Qwen original SHA256 `c7fda99de7f77940ae4aa19152cb7928e396ebb86817109c4689b4f391459ac8` · core `48.137s` · subprocess wall `206.829s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T45](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T45.png) | ![FLUX2 4B T45](consolidated-six-model/flux2-klein-4b/outputs/T45.png) | ![FLUX2 9B T45](consolidated-six-model/flux2-klein-9b/outputs/T45.png) | ![DreamLite Mobile T45](consolidated-six-model/dreamlite-mobile/outputs/T45.png) | ![DreamLite Base T45](consolidated-six-model/dreamlite-base/outputs/T45.png) | ![DWD T45](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T45.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T45.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T45.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T45.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T45.json) | [actual record](consolidated-six-model/dreamlite-base/results/T45.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T45.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T46

**Exact prompt:** A simple coffee shop window sign reading exactly "OPEN TODAY", black letters on a white sign

**Qwen fidelity:** Full — Exact OPEN TODAY in black letters on white hanging coffee-shop window sign, with no repeated target or misspelling.

**Preference:** Tie — Qwen, 4B, 9B and DWD render exact OPEN TODAY with black letters on white sign. Mobile misspells and Base repeats TODAY.

Qwen original SHA256 `1b01af0308c95a74add40d298befb020aa74178d6e95fd1e69119a53f58e5599` · core `48.211s` · subprocess wall `206.818s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T46](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T46.png) | ![FLUX2 4B T46](consolidated-six-model/flux2-klein-4b/outputs/T46.png) | ![FLUX2 9B T46](consolidated-six-model/flux2-klein-9b/outputs/T46.png) | ![DreamLite Mobile T46](consolidated-six-model/dreamlite-mobile/outputs/T46.png) | ![DreamLite Base T46](consolidated-six-model/dreamlite-base/outputs/T46.png) | ![DWD T46](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T46.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T46.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T46.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T46.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T46.json) | [actual record](consolidated-six-model/dreamlite-base/results/T46.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T46.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T47

**Exact prompt:** A chalkboard menu with the exact three words "TEA", "COFFEE", and "JUICE", neatly arranged in one column

**Qwen fidelity:** Full — Exactly TEA, COFFEE, JUICE in a single centered column with clear chalk lettering, no extra words.

**Preference:** Tie — Qwen, 4B, 9B and DWD correctly render only TEA, COFFEE, JUICE in one column; both DreamLites introduce errors and extra words.

Qwen original SHA256 `d046ebb2100561ec108f98f21ca22bb76e1d0386d80112b3d86bcad1dcf417f0` · core `48.368s` · subprocess wall `206.815s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T47](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T47.png) | ![FLUX2 4B T47](consolidated-six-model/flux2-klein-4b/outputs/T47.png) | ![FLUX2 9B T47](consolidated-six-model/flux2-klein-9b/outputs/T47.png) | ![DreamLite Mobile T47](consolidated-six-model/dreamlite-mobile/outputs/T47.png) | ![DreamLite Base T47](consolidated-six-model/dreamlite-base/outputs/T47.png) | ![DWD T47](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T47.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T47.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T47.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T47.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T47.json) | [actual record](consolidated-six-model/dreamlite-base/results/T47.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T47.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T48

**Exact prompt:** A minimal botanical poster with the exact title "GREEN HOUSE" above a single illustrated fern

**Qwen fidelity:** Full — Exactly GREEN HOUSE above one detailed botanical fern illustration on minimal warm off-white background.

**Preference:** Tie — Qwen, 4B, 9B and DWD all render exact GREEN HOUSE over one illustrated fern. Qwen's fine fern and restrained palette are highly competitive.

Qwen original SHA256 `f6da4c5f975b5778eef9043315ed3eaf2a99c4852eb994eb1558f734712a4096` · core `48.481s` · subprocess wall `206.823s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T48](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T48.png) | ![FLUX2 4B T48](consolidated-six-model/flux2-klein-4b/outputs/T48.png) | ![FLUX2 9B T48](consolidated-six-model/flux2-klein-9b/outputs/T48.png) | ![DreamLite Mobile T48](consolidated-six-model/dreamlite-mobile/outputs/T48.png) | ![DreamLite Base T48](consolidated-six-model/dreamlite-base/outputs/T48.png) | ![DWD T48](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T48.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T48.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T48.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T48.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T48.json) | [actual record](consolidated-six-model/dreamlite-base/results/T48.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T48.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T49

**Exact prompt:** A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE"

**Qwen fidelity:** Full — Exactly three horizontal colored bars with clearly readable ONE, TWO and THREE, no misspelling or extra bars.

**Preference:** Tie — Only Qwen and FLUX2 9B have exactly three horizontal colored bars and exact ONE, TWO, THREE; 4B/DWD misspell THREE, both DreamLites add malformed bars/labels.

Qwen original SHA256 `3cca2cfb90a50335d0e1c087ff515749d68b7e8fdeab0d453c7a8888840e7fc4` · core `48.307s` · subprocess wall `206.842s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T49](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T49.png) | ![FLUX2 4B T49](consolidated-six-model/flux2-klein-4b/outputs/T49.png) | ![FLUX2 9B T49](consolidated-six-model/flux2-klein-9b/outputs/T49.png) | ![DreamLite Mobile T49](consolidated-six-model/dreamlite-mobile/outputs/T49.png) | ![DreamLite Base T49](consolidated-six-model/dreamlite-base/outputs/T49.png) | ![DWD T49](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T49.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T49.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T49.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T49.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T49.json) | [actual record](consolidated-six-model/dreamlite-base/results/T49.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T49.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


### T50

**Exact prompt:** A photorealistic pair of hands arranging colorful origami paper cranes on a wooden craft table

**Qwen fidelity:** Full — Photorealistic two hands arranging vivid folded origami cranes on a wooden craft table; coherent hands and paper shapes.

**Preference:** Tie — Qwen, 4B and 9B show plausible two hands handling colorful paper cranes on a wooden craft table. Qwen's close composition is clean and anatomically credible.

Qwen original SHA256 `05311f00d4e46e8abd67e3f45be428891e50ac09bab7a09756bde5e476951be1` · core `48.352s` · subprocess wall `206.826s`.

| Qwen Turbo | FLUX2 4B | FLUX2 9B | DreamLite Mobile | DreamLite Base | DWD |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ![Qwen T50](qwen21-turbo-dual-t4-actual-t13-t50/outputs/T50.png) | ![FLUX2 4B T50](consolidated-six-model/flux2-klein-4b/outputs/T50.png) | ![FLUX2 9B T50](consolidated-six-model/flux2-klein-9b/outputs/T50.png) | ![DreamLite Mobile T50](consolidated-six-model/dreamlite-mobile/outputs/T50.png) | ![DreamLite Base T50](consolidated-six-model/dreamlite-base/outputs/T50.png) | ![DWD T50](consolidated-six-model/pruna-dwd-klein-4b-comfy/outputs/T50.png) |
| [Qwen actual record](qwen21-turbo-dual-t4-actual-t13-t50/results/T50.json) | [actual record](consolidated-six-model/flux2-klein-4b/results/T50.json) | [actual record](consolidated-six-model/flux2-klein-9b/results/T50.json) | [actual record](consolidated-six-model/dreamlite-mobile/results/T50.json) | [actual record](consolidated-six-model/dreamlite-base/results/T50.json) | [actual record](consolidated-six-model/pruna-dwd-klein-4b-comfy/results/T50.json) |

| SeFi 5B RL |
|:---:|
| **Missing — no verified native output** |


## B. Strict 512×512 text-to-image — 20 exact prompts

All 20 MOSS SFT/FLUX.3 pairs use exact same prompt, no reference image, seed42, 512². The first 12 FLUX.3 originals are historical, T13–T20 are the corrected exact-prompt rerun rather than the unmatched originals in section E. MOSS SFT and Base use UD-Q4_K_XL, 50 requested Euler steps CFG3, CLI one T4 with CPU offload; FLUX.3 uses official INT8 DiT/encoder and W4A8 prompt upsampler, 16 Euler CFG1. FLUX.3 cases01–03 Colab, others Kaggle. MOSS timing includes model load/output save; FLUX.3 PUP + generation graph timings do not have identical scope. MOSS SFT T2I CLI mean130.69s, Base historical matched12 mean130.55s. MOSS Base T01–T12 visual notes are added from direct inspection; only the original source FLUX.3-vs-SFT verdict is scored, not Base. [Original strict comparison](MODEL_COMPARISON.md), [MOSS settings/weights/per-case evidence](moss-image/MOSS_BENCHMARK_REPORT.md), [FLUX.3 model evidence](flux3-image-klein/README.md), [strict rerun evidence](flux3-moss-strict-38/README.md).

### 01 — lion
**Input prompt (exact):** lion  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/01/output.png" width="250" alt="flux3-image-klein/01/output.png"> | <img src="moss-image/outputs/sft_T01.png" width="250" alt="moss-image/outputs/sft_T01.png"> | <img src="moss-image/outputs/base_T01.png" width="250" alt="moss-image/outputs/base_T01.png"> |
| PUP 70.53s + generation 51.59s = 122.12s (Colab) | CLI wall 129.58s (Kaggle) | CLI wall 131.27s (Kaggle) |

**Winner: Tie.** FLUX shows a full-body standing lion in savanna; MOSS SFT is an intimate sleeping lion close-up, with credible fur and whiskers. Both depict a lion; framing and pose were not specified.

**Base contextual observation (not ranked):** Close tilted lion portrait, recognizable, less conventional framing.

### 02 — tiger
**Input prompt (exact):** tiger  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/02/output.png" width="250" alt="flux3-image-klein/02/output.png"> | <img src="moss-image/outputs/sft_T02.png" width="250" alt="moss-image/outputs/sft_T02.png"> | <img src="moss-image/outputs/base_T02.png" width="250" alt="moss-image/outputs/base_T02.png"> |
| PUP 63.76s + generation 49.26s = 113.02s (Colab) | CLI wall 130.92s (Kaggle) | CLI wall 129.68s (Kaggle) |

**Winner: Tie.** FLUX renders a full-body tiger in a forest; MOSS SFT gives a centered, sharp-eyed face portrait with strong whisker and stripe detail. Neither approach is required by the prompt.

**Base contextual observation (not ranked):** Side-profile striped tiger outdoors, clear subject.

### 03 — lion and tiger
**Input prompt (exact):** lion and tiger  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/03/output.png" width="250" alt="flux3-image-klein/03/output.png"> | <img src="moss-image/outputs/sft_T03.png" width="250" alt="moss-image/outputs/sft_T03.png"> | <img src="moss-image/outputs/base_T03.png" width="250" alt="moss-image/outputs/base_T03.png"> |
| PUP 64.75s + generation 49.25s = 114.00s (Colab) | CLI wall 131.10s (Kaggle) | CLI wall 129.88s (Kaggle) |

**Winner: FLUX.** Both species are unmistakable and independently readable, standing together with mostly visible bodies. MOSS SFT has both too, but its close crop and open-mouthed lion obscure part of the animals; FLUX is the clearer two-subject composition.

**Base contextual observation (not ranked):** Distinct lion resting on rock and tiger in foreground, both unmistakable.

### 04 — lion fighting tiger
**Input prompt (exact):** lion fighting tiger  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/04/output.png" width="250" alt="flux3-image-klein/04/output.png"> | <img src="moss-image/outputs/sft_T04.png" width="250" alt="moss-image/outputs/sft_T04.png"> | <img src="moss-image/outputs/base_T04.png" width="250" alt="moss-image/outputs/base_T04.png"> |
| PUP 47.40s + generation 40.39s = 87.78s (Kaggle) | CLI wall 130.84s (Kaggle) | CLI wall 131.16s (Kaggle) |

**Winner: FLUX.** Both animals visibly grapple with active forelegs and kicked-up dust. MOSS SFT shows a close confrontation, but the lion tongue/mouth area looks exaggerated and much of the tiger is cropped. FLUX has a clearer physical struggle, though touching paws overlap awkwardly.

**Base contextual observation (not ranked):** Lion and tiger physically grapple, recognizable species/action.

### 05 — lion at train station
**Input prompt (exact):** lion at train station  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/05/output.png" width="250" alt="flux3-image-klein/05/output.png"> | <img src="moss-image/outputs/sft_T05.png" width="250" alt="moss-image/outputs/sft_T05.png"> | <img src="moss-image/outputs/base_T05.png" width="250" alt="moss-image/outputs/base_T05.png"> |
| PUP 52.48s + generation 29.25s = 81.73s (Kaggle) | CLI wall 131.33s (Kaggle) | CLI wall 131.32s (Kaggle) |

**Winner: FLUX.** Both place a lion beside a train. FLUX includes a readable CENTRAL STATION sign, platform, carriage, and commuters, making the unusual requested location especially explicit. MOSS SFT is a convincing alternative with a resting lion and passing train.

**Base contextual observation (not ranked):** Lion centered on station platform, tracks/roof clearly visible.

### 06 — mountain
**Input prompt (exact):** mountain  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/06/output.png" width="250" alt="flux3-image-klein/06/output.png"> | <img src="moss-image/outputs/sft_T06.png" width="250" alt="moss-image/outputs/sft_T06.png"> | <img src="moss-image/outputs/base_T06.png" width="250" alt="moss-image/outputs/base_T06.png"> |
| PUP 38.80s + generation 21.31s = 60.11s (Kaggle) | CLI wall 129.08s (Kaggle) | CLI wall 130.39s (Kaggle) |

**Winner: FLUX (slight).** Both are faithful mountain scenes. FLUX has a sharply defined snowy peak and clear foreground/forest/valley layers; MOSS SFT presents softer, atmospheric distant slopes. Preference for FLUX is compositional clarity, not a missing subject in MOSS.

**Base contextual observation (not ranked):** Photographic snowy mountain under clouds.

### 07 — coffee shop
**Input prompt (exact):** coffee shop  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/07/output.png" width="250" alt="flux3-image-klein/07/output.png"> | <img src="moss-image/outputs/sft_T07.png" width="250" alt="moss-image/outputs/sft_T07.png"> | <img src="moss-image/outputs/base_T07.png" width="250" alt="moss-image/outputs/base_T07.png"> |
| PUP 56.50s + generation 20.08s = 76.58s (Kaggle) | CLI wall 130.29s (Kaggle) | CLI wall 131.20s (Kaggle) |

**Winner: FLUX.** FLUX depicts an actual café interior, counter, barista and patrons; MOSS SFT gives a coffee-cup promotional graphic and unnecessary distorted lettering. MOSS Base is a logo with misspelled text. FLUX best realizes the literal location.

**Base contextual observation (not ranked):** Logo rather than shop environment; misspelled “Coffee Shap”.

### 08 — city street
**Input prompt (exact):** city street  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/08/output.png" width="250" alt="flux3-image-klein/08/output.png"> | <img src="moss-image/outputs/sft_T08.png" width="250" alt="moss-image/outputs/sft_T08.png"> | <img src="moss-image/outputs/base_T08.png" width="250" alt="moss-image/outputs/base_T08.png"> |
| PUP 48.58s + generation 17.19s = 65.77s (Kaggle) | CLI wall 129.71s (Kaggle) | CLI wall 129.83s (Kaggle) |

**Winner: MOSS SFT (slight).** Both clearly depict city streets. MOSS SFT has a strong centered avenue, coherent vanishing point and evening lighting; FLUX has more foreground activity (cyclist and crossing) but a cluttered composition. Subjective preference for MOSS composition, not a semantic failure by FLUX.

**Base contextual observation (not ranked):** Recognizable urban street with buildings, vehicles and pedestrians.

### 09 — robot
**Input prompt (exact):** robot  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/09/output.png" width="250" alt="flux3-image-klein/09/output.png"> | <img src="moss-image/outputs/sft_T09.png" width="250" alt="moss-image/outputs/sft_T09.png"> | <img src="moss-image/outputs/base_T09.png" width="250" alt="moss-image/outputs/base_T09.png"> |
| PUP 46.41s + generation 18.08s = 64.49s (Kaggle) | CLI wall 129.81s (Kaggle) | CLI wall 129.72s (Kaggle) |

**Winner: FLUX.** FLUX presents a detailed, coherent full-body humanoid robot in a workshop. MOSS SFT has a charming robot but includes large garbled, unsolicited text, while Base is a minimal drawing. FLUX avoids that distraction.

**Base contextual observation (not ranked):** Minimal stylized robot-head line drawing, valid generic robot but much less detail.

### 10 — red sports car
**Input prompt (exact):** red sports car  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/10/output.png" width="250" alt="flux3-image-klein/10/output.png"> | <img src="moss-image/outputs/sft_T10.png" width="250" alt="moss-image/outputs/sft_T10.png"> | <img src="moss-image/outputs/base_T10.png" width="250" alt="moss-image/outputs/base_T10.png"> |
| PUP 39.72s + generation 17.08s = 56.79s (Kaggle) | CLI wall 129.76s (Kaggle) | CLI wall 130.58s (Kaggle) |

**Winner: Tie.** Both depict realistic red sports cars in motion. FLUX adds a race-track setting, detailed reflections and race number; MOSS SFT shows a coherent road-going sports car with attractive motion blur. Neither road/track nor car type was specified.

**Base contextual observation (not ranked):** Red sports car driving on road, clear requested subject.

### 11 — two elephants
**Input prompt (exact):** two elephants  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/11/output.png" width="250" alt="flux3-image-klein/11/output.png"> | <img src="moss-image/outputs/sft_T11.png" width="250" alt="moss-image/outputs/sft_T11.png"> | <img src="moss-image/outputs/base_T11.png" width="250" alt="moss-image/outputs/base_T11.png"> |
| PUP 37.17s + generation 16.27s = 53.44s (Kaggle) | CLI wall 131.25s (Kaggle) | CLI wall 131.28s (Kaggle) |

**Winner: FLUX.** FLUX unmistakably shows two elephants (adult and calf). MOSS SFT depicts one visible elephant and MOSS Base also one; the explicit count is a material prompt failure.

**Base contextual observation (not ranked):** One elephant only; explicit requested count fails.

### 12 — dragon
**Input prompt (exact):** dragon  
**Input image:** none (text-to-image).

| FLUX original | MOSS SFT original | MOSS Base original |
|---|---|---|
| <img src="flux3-image-klein/12/output.png" width="250" alt="flux3-image-klein/12/output.png"> | <img src="moss-image/outputs/sft_T12.png" width="250" alt="moss-image/outputs/sft_T12.png"> | <img src="moss-image/outputs/base_T12.png" width="250" alt="moss-image/outputs/base_T12.png"> |
| PUP 46.66s + generation 17.08s = 63.74s (Kaggle) | CLI wall 131.41s (Kaggle) | CLI wall 130.25s (Kaggle) |

**Winner: MOSS SFT (slight).** Both are compelling dragons. MOSS SFT has a better isolated whole-body silhouette with broadly visible wings and a warm sky; FLUX has intricate scales, claws and glowing throat, but crops large parts of the wings. Subjective composition preference only.

**Base contextual observation (not ranked):** Detailed illustrated winged dragon, coherent fantasy subject.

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

**MOSS Base:** Missing — no verified output for this exact prompt.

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

**MOSS Base:** Missing — no verified output for this exact prompt.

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

**MOSS Base:** Missing — no verified output for this exact prompt.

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

**MOSS Base:** Missing — no verified output for this exact prompt.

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

**MOSS Base:** Missing — no verified output for this exact prompt.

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

**MOSS Base:** Missing — no verified output for this exact prompt.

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

**MOSS Base:** Missing — no verified output for this exact prompt.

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

**MOSS Base:** Missing — no verified output for this exact prompt.

## C. GenFirst historical matched CPU vs T4 — 384×384

GenFirst Variant A official [checkpoint](https://huggingface.co/ByteDance-Seed/GenFirst/tree/5a2fdd943c444e2b019cab922e0391bf8f9163c3), source revision `138509545c1adcec14da7638c0fe3539ff962821`, 573 exact EMA tensors 1,336,051,008 denoiser parameters, reported pipeline total 1,541,751,523 including CLIP and VAE. CPU: 8 threads BF16 denoiser, FP32 text encoder/VAE; GPU T4 FP16 denoiser FP32 text encoder/VAE. Both 384², seed42, 10 steps CFG4, exact prompt-only native inference path (checkpoint trained 512). Noncommercial weight terms. CPU S01 earlier different session 188.473s; newer S02–12 CPU end-to-end mean39.114s; GPU cold4.843s, warm generation1.627s. CPU end-to-end and GPU generation intervals are not identical; no normalized speedup claim. [Case records + original SHA256](historical-models/genfirst/results.json).

Visual comparison added in this consolidated gallery after direct inspection of both 12-image original sets. No clear sole visual winner for any paired case. Visual similarity is not a claim of byte equality, and 384² results are not scored against 512²/1024² model cohorts.

| ID / exact prompt | CPU BF16 denoiser, FP32 text/VAE | T4 FP16 denoiser, FP32 text/VAE | Visual comparison |
|---|---|---|---|
| S01 — lion | ![S01 CPU](historical-models/genfirst/cpu/S01.png) 188.473s | ![S01 T4](historical-models/genfirst/gpu/S01.png) 4.843s | Tie — Both show almost identical detailed frontal lion portrait. |
| S02 — tiger | ![S02 CPU](historical-models/genfirst/cpu/S02.png) 35.883s | ![S02 T4](historical-models/genfirst/gpu/S02.png) 1.607s | Tie — Both show close coherent tiger face, stripes and whiskers. |
| S03 — lion and tiger | ![S03 CPU](historical-models/genfirst/cpu/S03.png) 40.556s | ![S03 T4](historical-models/genfirst/gpu/S03.png) 1.604s | Tie — Both show distinct lion and tiger together. |
| S04 — lion fighting tiger | ![S04 CPU](historical-models/genfirst/cpu/S04.png) 48.712s | ![S04 T4](historical-models/genfirst/gpu/S04.png) 1.626s | Tie — Both show recognizable lion/tiger fighting with visible physical action. |
| S05 — lion at train station | ![S05 CPU](historical-models/genfirst/cpu/S05.png) 45.276s | ![S05 T4](historical-models/genfirst/gpu/S05.png) 1.629s | Tie — Both show recognizable lion at station platform and train. |
| S06 — mountain | ![S06 CPU](historical-models/genfirst/cpu/S06.png) 40.991s | ![S06 T4](historical-models/genfirst/gpu/S06.png) 1.621s | Tie — Both show a dramatic snow-covered mountain. |
| S07 — coffee shop | ![S07 CPU](historical-models/genfirst/cpu/S07.png) 38.610s | ![S07 T4](historical-models/genfirst/gpu/S07.png) 1.638s | Tie — Both show a café interior but prominent sign text is garbled. |
| S08 — city street | ![S08 CPU](historical-models/genfirst/cpu/S08.png) 41.819s | ![S08 T4](historical-models/genfirst/gpu/S08.png) 1.622s | Tie — Both show convincing city avenue with cars and buildings. |
| S09 — robot | ![S09 CPU](historical-models/genfirst/cpu/S09.png) 41.020s | ![S09 T4](historical-models/genfirst/gpu/S09.png) 1.632s | Tie — Both produce similar metallic humanoid robot portraits; eye/mouth panel detail differs slightly. |
| S10 — red sports car | ![S10 CPU](historical-models/genfirst/cpu/S10.png) 33.535s | ![S10 T4](historical-models/genfirst/gpu/S10.png) 1.632s | Tie — Both show sleek red sports car, very similar framing. |
| S11 — two elephants | ![S11 CPU](historical-models/genfirst/cpu/S11.png) 32.310s | ![S11 T4](historical-models/genfirst/gpu/S11.png) 1.640s | Tie — Both show exactly two elephants, clear separate trunks and tusks. |
| S12 — dragon | ![S12 CPU](historical-models/genfirst/cpu/S12.png) 31.548s | ![S12 T4](historical-models/genfirst/gpu/S12.png) 1.651s | Tie — Both show dark fantasy dragon close-up with scales and horns. |

## D. SeFi-Image-1B Turbo historical actual pilot

Exact input `lion`, native1024², seed42, official BF16 CPU, 4 steps CFG1. Load21.804s + generation406.401s; peak RSS5,802,700KiB. Recognizable lion, visual artifacts resembling pseudo-text and grid; technical generation is not a quality pass. Original SHA256 `5660420ece2812ee7c2e16eeeabc149eb9703d5d5b26b5d97ebcec5c8a8da2b3`. [Exact result](historical-models/sefi-turbo/result.json), [official model](https://huggingface.co/SeFi-Image/SeFi-Image-1B-turbo).

![Original SeFi Turbo pilot](historical-models/sefi-turbo/S01.png)

1B Base loaded but 50-step CPU run did not produce a retained PNG. 1B RL was not an official listed variant; verified 5B RL is separate (cohort A). No native actual 1B Base output retained. No matched peer in this pilot configuration; no winner assigned.



## E. FLUX.3 historical unpaired prompt-only generation

These are eight originals from the first FLUX.3 run, distinct prompts from the MOSS matched T13–T20. Do not compare them against those differently prompted images. All use the same FLUX.3 native INT8/PUP settings as section B, seed42, 16 steps, CFG1; original case18 is 512×768, others 512². Each has only one actual model output. Descriptive observations are newly inspected; no cross-model winner is assigned. [Original evidence](FLUX_UNPAIRED_VISUAL.md).

### 13 — txt2img
**Exact prompt:** A red ceramic mug on a wooden table beside a small green plant, soft morning window light, realistic product photography.

**Input:** none.

**Original output:**
<img src="flux3-image-klein/13/output.png" width="320" alt="flux3-image-klein/13/output.png">

**Timing:** PUP 37.74s + generation 16.20s = 53.94s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/13/result.json).

**Visual observation:** Red ceramic mug and small potted green plant on wooden tabletop, natural window light. **Comparison:** No matched peer; no winner.

### 14 — txt2img
**Exact prompt:** Portrait photograph of an adult woman with shoulder-length dark hair wearing a teal jacket, seated beside a window, soft daylight, neutral room background.

**Input:** none.

**Original output:**
<img src="flux3-image-klein/14/output.png" width="320" alt="flux3-image-klein/14/output.png">

**Timing:** PUP 33.43s + generation 16.07s = 49.51s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/14/result.json).

**Visual observation:** Adult dark-haired woman in teal jacket seated by window; natural-looking portrait. **Comparison:** No matched peer; no winner.

### 15 — txt2img
**Exact prompt:** A golden retriever puppy sitting on a quiet grassy path at sunrise, full body, natural outdoor photography.

**Input:** none.

**Original output:**
<img src="flux3-image-klein/15/output.png" width="320" alt="flux3-image-klein/15/output.png">

**Timing:** PUP 42.69s + generation 16.22s = 58.91s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/15/result.json).

**Visual observation:** One golden retriever puppy seated at sunrise on a grassy path, full body visible. **Comparison:** No matched peer; no winner.

### 16 — txt2img
**Exact prompt:** A red bicycle leaning against a white brick wall with one blue flowerpot nearby, clean photographic composition.

**Input:** none.

**Original output:**
<img src="flux3-image-klein/16/output.png" width="320" alt="flux3-image-klein/16/output.png">

**Timing:** PUP 38.54s + generation 16.25s = 54.79s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/16/result.json).

**Visual observation:** Red bicycle beside white brick wall and one blue flowerpot; clean arrangement. **Comparison:** No matched peer; no winner.

### 17 — txt2img
**Exact prompt:** A detailed watercolor of a quiet lakeside village backed by snowy mountains, paper texture, soft pastel tones.

**Input:** none.

**Original output:**
<img src="flux3-image-klein/17/output.png" width="320" alt="flux3-image-klein/17/output.png">

**Timing:** PUP 41.44s + generation 16.27s = 57.71s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/17/result.json).

**Visual observation:** Pastel watercolor lakeside village, snowy mountains and visible paper texture. **Comparison:** No matched peer; no winner.

### 18 — txt2img
**Exact prompt:** A clean cafe menu poster reading exactly &quot;MORNING BREW&quot; at top, &quot;Espresso $3.00&quot; and &quot;Flat White $4.50&quot; below, cream paper, dark blue type, no other text.

**Input:** none.

**Original output:**
<img src="flux3-image-klein/18/output.png" width="320" alt="flux3-image-klein/18/output.png">

**Timing:** PUP 19.35s + generation 19.08s = 38.44s (Kaggle). Seed 42, 16 steps, CFG 1, 512×768. [Exact result and provenance](flux3-image-klein/18/result.json).

**Visual observation:** Exact visible text MORNING BREW, Espresso $3.00, Flat White $4.50, no other visible copy. Native portrait 512×768, not resized. **Comparison:** No matched peer; no winner.

### 19 — txt2img
**Exact prompt:** An architectural photograph of a sunlit modern library, warm oak shelves, a geometric skylight, strong depth and symmetry.

**Input:** none.

**Original output:**
<img src="flux3-image-klein/19/output.png" width="320" alt="flux3-image-klein/19/output.png">

**Timing:** PUP 49.75s + generation 17.08s = 66.83s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/19/result.json).

**Visual observation:** Modern library, oak-looking shelves, geometric skylight, symmetric perspective. **Comparison:** No matched peer; no winner.

### 20 — txt2img
**Exact prompt:** A blue silk scarf folded neatly on a plain white tabletop, studio product photo.

**Input:** none.

**Original output:**
<img src="flux3-image-klein/20/output.png" width="320" alt="flux3-image-klein/20/output.png">

**Timing:** PUP 29.36s + generation 16.08s = 45.44s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/20/result.json).

**Visual observation:** Folded blue satin-like scarf on white background, studio still life. **Comparison:** No matched peer; no winner.

## F. FLUX.3 conditioned new-image generation — multi-reference and layout

These are not instruction-edit cases: they synthesize new composite scenes or layouts. The five multi-reference tasks show each original input and actual model-sized input in attachment order, plus output. The five layout cases show exact input text and original normalized box constraints; they are approximate guide boxes, not hard masks. All outputs native512² seed42, 16 steps CFG1. No competitor ran the same input set, so no cross-model winner or box-IoU claim; descriptive observations are from inspecting the original output, not an identity or full bounding-box metric. [Original evidence](FLUX_UNPAIRED_VISUAL.md).

### 36 — multi_reference
**Exact prompt:** Combine the product mug from the first reference with the blue silk scarf in the second. Create a natural studio still life.

**Inputs (original → actual model reference):**

<img src="flux3-image-klein/36/ref_00_original.png" width="150" alt="flux3-image-klein/36/ref_00_original.png"> <img src="flux3-image-klein/36/ref_00_model.png" width="150" alt="flux3-image-klein/36/ref_00_model.png">
<img src="flux3-image-klein/36/ref_01_original.png" width="150" alt="flux3-image-klein/36/ref_01_original.png"> <img src="flux3-image-klein/36/ref_01_model.png" width="150" alt="flux3-image-klein/36/ref_01_model.png">

**Original output:**
<img src="flux3-image-klein/36/output.png" width="320" alt="flux3-image-klein/36/output.png">

**Timing:** PUP 35.48s + generation 30.12s = 65.61s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/36/result.json).

**Visual observation:** Red mug and blue striped scarf integrated into a studio still life; both recognizable. **Comparison:** No exact matched peer; no winner.

### 37 — multi_reference
**Exact prompt:** Place the puppy from the first reference next to the red bicycle in the second, outdoors on a quiet path.

**Inputs (original → actual model reference):**

<img src="flux3-image-klein/37/ref_00_original.png" width="150" alt="flux3-image-klein/37/ref_00_original.png"> <img src="flux3-image-klein/37/ref_00_model.png" width="150" alt="flux3-image-klein/37/ref_00_model.png">
<img src="flux3-image-klein/37/ref_01_original.png" width="150" alt="flux3-image-klein/37/ref_01_original.png"> <img src="flux3-image-klein/37/ref_01_model.png" width="150" alt="flux3-image-klein/37/ref_01_model.png">

**Original output:**
<img src="flux3-image-klein/37/output.png" width="320" alt="flux3-image-klein/37/output.png">

**Timing:** PUP 37.53s + generation 30.24s = 67.76s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/37/result.json).

**Visual observation:** Puppy and red bicycle integrated on an outdoor path; a blue flowerpot from a reference also remains. **Comparison:** No exact matched peer; no winner.

### 38 — multi_reference
**Exact prompt:** Use the person from image one, scarf from image two, and library environment from image three. Create a full portrait in the library.

**Inputs (original → actual model reference):**

<img src="flux3-image-klein/38/ref_00_original.png" width="150" alt="flux3-image-klein/38/ref_00_original.png"> <img src="flux3-image-klein/38/ref_00_model.png" width="150" alt="flux3-image-klein/38/ref_00_model.png">
<img src="flux3-image-klein/38/ref_01_original.png" width="150" alt="flux3-image-klein/38/ref_01_original.png"> <img src="flux3-image-klein/38/ref_01_model.png" width="150" alt="flux3-image-klein/38/ref_01_model.png">
<img src="flux3-image-klein/38/ref_02_original.png" width="150" alt="flux3-image-klein/38/ref_02_original.png"> <img src="flux3-image-klein/38/ref_02_model.png" width="150" alt="flux3-image-klein/38/ref_02_model.png">

**Original output:**
<img src="flux3-image-klein/38/output.png" width="320" alt="flux3-image-klein/38/output.png">

**Timing:** PUP 37.49s + generation 24.10s = 61.59s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/38/result.json).

**Visual observation:** Seated woman wearing blue scarf in a library, recognizably combining three requested references; lower body partly cropped. **Comparison:** No exact matched peer; no winner.

### 39 — multi_reference
**Exact prompt:** Arrange the first four reference icons in a 2 by 2 grid in attachment order, exactly one of each.

**Inputs (original → actual model reference):**

<img src="flux3-image-klein/39/ref_00_original.png" width="150" alt="flux3-image-klein/39/ref_00_original.png"> <img src="flux3-image-klein/39/ref_00_model.png" width="150" alt="flux3-image-klein/39/ref_00_model.png">
<img src="flux3-image-klein/39/ref_01_original.png" width="150" alt="flux3-image-klein/39/ref_01_original.png"> <img src="flux3-image-klein/39/ref_01_model.png" width="150" alt="flux3-image-klein/39/ref_01_model.png">
<img src="flux3-image-klein/39/ref_02_original.png" width="150" alt="flux3-image-klein/39/ref_02_original.png"> <img src="flux3-image-klein/39/ref_02_model.png" width="150" alt="flux3-image-klein/39/ref_02_model.png">
<img src="flux3-image-klein/39/ref_03_original.png" width="150" alt="flux3-image-klein/39/ref_03_original.png"> <img src="flux3-image-klein/39/ref_03_model.png" width="150" alt="flux3-image-klein/39/ref_03_model.png">

**Original output:**
<img src="flux3-image-klein/39/output.png" width="320" alt="flux3-image-klein/39/output.png">

**Timing:** PUP 32.44s + generation 23.10s = 55.54s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/39/result.json).

**Visual observation:** Four colored icons, 2×2 grid: red circle, blue square, green triangle, yellow star; no extra symbols. **Comparison:** No exact matched peer; no winner.

### 40 — multi_reference
**Exact prompt:** Make a clean two-row grid of ten separate icons, in attachment order left to right. Preserve each reference color and shape. No extra icons or words.

**Inputs (original → actual model reference):**

<img src="flux3-image-klein/40/ref_00_original.png" width="150" alt="flux3-image-klein/40/ref_00_original.png"> <img src="flux3-image-klein/40/ref_00_model.png" width="150" alt="flux3-image-klein/40/ref_00_model.png">
<img src="flux3-image-klein/40/ref_01_original.png" width="150" alt="flux3-image-klein/40/ref_01_original.png"> <img src="flux3-image-klein/40/ref_01_model.png" width="150" alt="flux3-image-klein/40/ref_01_model.png">
<img src="flux3-image-klein/40/ref_02_original.png" width="150" alt="flux3-image-klein/40/ref_02_original.png"> <img src="flux3-image-klein/40/ref_02_model.png" width="150" alt="flux3-image-klein/40/ref_02_model.png">
<img src="flux3-image-klein/40/ref_03_original.png" width="150" alt="flux3-image-klein/40/ref_03_original.png"> <img src="flux3-image-klein/40/ref_03_model.png" width="150" alt="flux3-image-klein/40/ref_03_model.png">
<img src="flux3-image-klein/40/ref_04_original.png" width="150" alt="flux3-image-klein/40/ref_04_original.png"> <img src="flux3-image-klein/40/ref_04_model.png" width="150" alt="flux3-image-klein/40/ref_04_model.png">
<img src="flux3-image-klein/40/ref_05_original.png" width="150" alt="flux3-image-klein/40/ref_05_original.png"> <img src="flux3-image-klein/40/ref_05_model.png" width="150" alt="flux3-image-klein/40/ref_05_model.png">
<img src="flux3-image-klein/40/ref_06_original.png" width="150" alt="flux3-image-klein/40/ref_06_original.png"> <img src="flux3-image-klein/40/ref_06_model.png" width="150" alt="flux3-image-klein/40/ref_06_model.png">
<img src="flux3-image-klein/40/ref_07_original.png" width="150" alt="flux3-image-klein/40/ref_07_original.png"> <img src="flux3-image-klein/40/ref_07_model.png" width="150" alt="flux3-image-klein/40/ref_07_model.png">
<img src="flux3-image-klein/40/ref_08_original.png" width="150" alt="flux3-image-klein/40/ref_08_original.png"> <img src="flux3-image-klein/40/ref_08_model.png" width="150" alt="flux3-image-klein/40/ref_08_model.png">
<img src="flux3-image-klein/40/ref_09_original.png" width="150" alt="flux3-image-klein/40/ref_09_original.png"> <img src="flux3-image-klein/40/ref_09_model.png" width="150" alt="flux3-image-klein/40/ref_09_model.png">

**Original output:**
<img src="flux3-image-klein/40/output.png" width="320" alt="flux3-image-klein/40/output.png">

**Timing:** PUP 34.65s + generation 26.12s = 60.77s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/40/result.json).

**Visual observation:** Exactly ten visible icons in two rows of five, no extraneous words; original reference lineup displayed above for direct check. **Comparison:** No exact matched peer; no winner.

### 41 — layout_txt2img
**Exact prompt:** A minimalist graphic poster with red circle &lt;red&gt; upper left and blue square &lt;blue&gt; lower right on cream paper.

**Exact normalized box constraints:** `[{"id": "red", "desc": "red circle", "bbox": [100, 80, 400, 380]}, {"id": "blue", "desc": "blue square", "bbox": [600, 620, 900, 920]}]`

**Input:** none.

**Original output:**
<img src="flux3-image-klein/41/output.png" width="320" alt="flux3-image-klein/41/output.png">

**Timing:** PUP 31.73s + generation 16.09s = 47.82s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/41/result.json).

**Visual observation:** Red circle upper left, blue square lower right, cream background; approximate placement visually matches requested composition. **Comparison:** No exact matched peer; no winner.

### 42 — layout_txt2img
**Exact prompt:** Product still life with an amber bottle &lt;bottle&gt; on left and a clear tumbler &lt;glass&gt; on right, studio light.

**Exact normalized box constraints:** `[{"id": "bottle", "desc": "amber glass bottle", "bbox": [140, 100, 850, 450]}, {"id": "glass", "desc": "clear tumbler", "bbox": [350, 580, 850, 900]}]`

**Input:** none.

**Original output:**
<img src="flux3-image-klein/42/output.png" width="320" alt="flux3-image-klein/42/output.png">

**Timing:** PUP 47.48s + generation 17.08s = 64.56s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/42/result.json).

**Visual observation:** Amber bottle left, clear tumbler right, clean studio photo; requested left/right relation shown. **Comparison:** No exact matched peer; no winner.

### 43 — layout_txt2img
**Exact prompt:** Landscape illustration with sun &lt;sun&gt; upper right, mountain &lt;peak&gt; centered, river &lt;river&gt; at bottom.

**Exact normalized box constraints:** `[{"id": "sun", "desc": "golden sun", "bbox": [50, 720, 230, 900]}, {"id": "peak", "desc": "snowy mountain", "bbox": [250, 200, 750, 800]}, {"id": "river", "desc": "winding blue river", "bbox": [750, 50, 980, 950]}]`

**Input:** none.

**Original output:**
<img src="flux3-image-klein/43/output.png" width="320" alt="flux3-image-klein/43/output.png">

**Timing:** PUP 40.49s + generation 17.08s = 57.58s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/43/result.json).

**Visual observation:** Sun upper right, mountain centered, river below; illustrated landscape. **Comparison:** No exact matched peer; no winner.

### 44 — layout_txt2img
**Exact prompt:** A clean poster: exact text &quot;HELLO WORLD&quot; &lt;headline&gt; top center, green leaf &lt;leaf&gt; below, plain white background.

**Exact normalized box constraints:** `[{"id": "headline", "desc": "exact words HELLO WORLD in large black typography", "bbox": [100, 100, 250, 900]}, {"id": "leaf", "desc": "single green leaf", "bbox": [420, 350, 800, 650]}]`

**Input:** none.

**Original output:**
<img src="flux3-image-klein/44/output.png" width="320" alt="flux3-image-klein/44/output.png">

**Timing:** PUP 31.64s + generation 16.07s = 47.71s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/44/result.json).

**Visual observation:** HELLO WORLD exact visible wording at top and one green leaf below; white background. **Comparison:** No exact matched peer; no winner.

### 45 — layout_txt2img
**Exact prompt:** A clean diagram of three colored objects: red cube &lt;cube&gt;, yellow ball &lt;ball&gt;, green cone &lt;cone&gt; left to right.

**Exact normalized box constraints:** `[{"id": "cube", "desc": "red cube", "bbox": [400, 30, 750, 300]}, {"id": "ball", "desc": "yellow ball", "bbox": [400, 365, 750, 635]}, {"id": "cone", "desc": "green cone", "bbox": [400, 700, 750, 970]}]`

**Input:** none.

**Original output:**
<img src="flux3-image-klein/45/output.png" width="320" alt="flux3-image-klein/45/output.png">

**Timing:** PUP 41.44s + generation 16.32s = 57.77s (Kaggle). Seed 42, 16 steps, CFG 1, 512×512. [Exact result and provenance](flux3-image-klein/45/result.json).

**Visual observation:** Red cube, yellow ball, green cone in left-to-right order; no extra text. **Comparison:** No exact matched peer; no winner.

## G. MOSS controlled generation (color region maps and depth maps)

Ten identical text prompts, each conditioned on two different, exactly recorded synthetic maps, 20 original outputs at native512². Color/Depth LoRAs on MOSS SFT INT8 DiT and official INT8 ConvRot encoder; FP32 native loader/compute path, T4×2 staged (not simultaneous model duplication), 25 steps ER-SDE/simple CFG3 shift5, seed42, control strength1/window0–.6. Color10 mean39.254s, Depth10 mean37.851s, post-server-start graph boundaries. These are new-image generation tasks with maps, not recolor or edit cases. Color map pixels are region identifiers, not requested pigment colors; depth maps are synthetic near-white/far-black. The exact input maps are intentionally different, so keep this comparison separate from text-only models. Original qualitative preferences Color3, Depth3, ties4. [Original full report, settings and SHA ledger](moss-image/kaggle-actual-control20/README.md).

### Pair 01

**Exact prompt:** Two ceramic vases on a wooden shelf, tall vase left and round vase right, softly lit studio photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C01 map](moss-image/kaggle-actual-control20/inputs/C01.png) | ![C01 output](moss-image/kaggle-actual-control20/outputs/C01.png) | ![D01 map](moss-image/kaggle-actual-control20/inputs/D01.png) | ![D01 output](moss-image/kaggle-actual-control20/outputs/D01.png) |

- **Color C01** (56.068s): Both render tall left and round right vases on shelf, closely following positions; color map creates distinct regions rather than literal red/green pigment.
- **Depth D01** (36.052s): Both vases in correct size and order; smooth realistic depth, wood shelf.
- **Preference:** Tie; both strong.

### Pair 02

**Exact prompt:** A red hot-air balloon above forested hills in a clear morning sky, landscape photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C02 map](moss-image/kaggle-actual-control20/inputs/C02.png) | ![C02 output](moss-image/kaggle-actual-control20/outputs/C02.png) | ![D02 map](moss-image/kaggle-actual-control20/inputs/D02.png) | ![D02 output](moss-image/kaggle-actual-control20/outputs/D02.png) |

- **Color C02** (34.053s): Main red balloon aligns well above forested hills, but multiple small distant balloons appear despite singular request.
- **Depth D02** (38.061s): One clear red balloon over rolling forested hills; cleaner single-subject scene.
- **Preference:** Depth, fewer distractors.

### Pair 03

**Exact prompt:** Modern architecture with two tall glass towers, plaza in foreground, architectural photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C03 map](moss-image/kaggle-actual-control20/inputs/C03.png) | ![C03 output](moss-image/kaggle-actual-control20/outputs/C03.png) | ![D03 map](moss-image/kaggle-actual-control20/inputs/D03.png) | ![D03 output](moss-image/kaggle-actual-control20/outputs/D03.png) |

- **Color C03** (36.059s): Two glass towers and plaza appear, symmetrical height despite left taller map block.
- **Depth D03** (38.050s): Left tower taller and right tower shorter, more faithful to relative height map; plaza present.
- **Preference:** Depth, better height relation.

### Pair 04

**Exact prompt:** A single apple and a pear on a plate, close-up food photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C04 map](moss-image/kaggle-actual-control20/inputs/C04.png) | ![C04 output](moss-image/kaggle-actual-control20/outputs/C04.png) | ![D04 map](moss-image/kaggle-actual-control20/inputs/D04.png) | ![D04 output](moss-image/kaggle-actual-control20/outputs/D04.png) |

- **Color C04** (38.051s): One apple and one pear on plate, correct count and positions.
- **Depth D04** (38.052s): Two pears plus one apple, incorrect number; shape map loosely interpreted.
- **Preference:** Color, correct count.

### Pair 05

**Exact prompt:** Mountain lake with one mountain left and one right, open water below, natural landscape.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C05 map](moss-image/kaggle-actual-control20/inputs/C05.png) | ![C05 output](moss-image/kaggle-actual-control20/outputs/C05.png) | ![D05 map](moss-image/kaggle-actual-control20/inputs/D05.png) | ![D05 output](moss-image/kaggle-actual-control20/outputs/D05.png) |

- **Color C05** (38.058s): Lake, left and right mountain mass, forest and realistic reflections; irregular peaks differ from map outlines.
- **Depth D05** (38.045s): Two more distinct sharp mountain forms and water plane; realistic reflections.
- **Preference:** Depth, stronger geometry.

### Pair 06

**Exact prompt:** One city bus beside a street tree, daytime street photography.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C06 map](moss-image/kaggle-actual-control20/inputs/C06.png) | ![C06 output](moss-image/kaggle-actual-control20/outputs/C06.png) | ![D06 map](moss-image/kaggle-actual-control20/inputs/D06.png) | ![D06 output](moss-image/kaggle-actual-control20/outputs/D06.png) |

- **Color C06** (38.054s): One bus and tree right; bus mostly visible, angled front and wheel details.
- **Depth D06** (38.051s): One bus and tree right; large tree trunk partly occludes bus edge, stronger foreground layering.
- **Preference:** Color for clearer object framing; depth adds plausible occlusion.

### Pair 07

**Exact prompt:** A table lamp and a stack of books on a desk, cozy interior photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C07 map](moss-image/kaggle-actual-control20/inputs/C07.png) | ![C07 output](moss-image/kaggle-actual-control20/outputs/C07.png) | ![D07 map](moss-image/kaggle-actual-control20/inputs/D07.png) | ![D07 output](moss-image/kaggle-actual-control20/outputs/D07.png) |

- **Color C07** (38.045s): Lamp left, stack of books right, warm indoor realism; books better inside frame.
- **Depth D07** (38.042s): Lamp left and books right, but group of books partially near right edge.
- **Preference:** Color, clearer framing.

### Pair 08

**Exact prompt:** A sailing boat with triangular sail on a calm sea, bright coastal photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C08 map](moss-image/kaggle-actual-control20/inputs/C08.png) | ![C08 output](moss-image/kaggle-actual-control20/outputs/C08.png) | ![D08 map](moss-image/kaggle-actual-control20/inputs/D08.png) | ![D08 output](moss-image/kaggle-actual-control20/outputs/D08.png) |

- **Color C08** (38.045s): Sailboat centered, triangular sails/hull and calm sea; map geometry recognizable.
- **Depth D08** (38.046s): Sailboat similarly centered with triangular sails and hull, similar composition and realistic water.
- **Preference:** Tie; both strong.

### Pair 09

**Exact prompt:** A colorful botanical arrangement of three large leaves rising from a planter, editorial photo.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C09 map](moss-image/kaggle-actual-control20/inputs/C09.png) | ![C09 output](moss-image/kaggle-actual-control20/outputs/C09.png) | ![D09 map](moss-image/kaggle-actual-control20/inputs/D09.png) | ![D09 output](moss-image/kaggle-actual-control20/outputs/D09.png) |

- **Color C09** (38.059s): Three prominent large leaves above planter, plus smaller surrounding foliage; vibrant composition.
- **Depth D09** (38.056s): Three prominent large leaves with foreground central leaf, plus smaller foliage; planter follows map.
- **Preference:** Tie; both strong, leaf colors not dictated by map.

### Pair 10

**Exact prompt:** A simple still life showing a large cube at left, a sphere at right, and a long platform, studio photograph.

| Color map | Color original | Depth map | Depth original |
|---|---|---|---|
| ![C10 map](moss-image/kaggle-actual-control20/inputs/C10.png) | ![C10 output](moss-image/kaggle-actual-control20/outputs/C10.png) | ![D10 map](moss-image/kaggle-actual-control20/inputs/D10.png) | ![D10 output](moss-image/kaggle-actual-control20/outputs/D10.png) |

- **Color C10** (38.049s): Large cube left, sphere right and platform; clean simple still life.
- **Depth D10** (38.052s): Large cube left, sphere right and long platform, excellent geometric match.
- **Preference:** Tie; both strong.

## Missing or excluded generation evidence

- SeFi 5B RL T17–T50 missing; do not infer results from prepared/running notebooks or the rejected FP16 calibration. [Actual failure and diagnostics](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/OPTION2_ACTUAL_FP16_DIAGNOSTIC.md). T01–T16 originals remain immutable.
- MOSS Base T13–T20 missing for this matched suite. Community merged 4-step, SeFi 1B Base and additional Turbo cases, and manually started external jobs: no verified original benchmark outputs in the cited repository evidence. Earlier transcript-only outputs are not counted or substituted.
- Other prepared generator models, including Krea2 Turbo and Qwen Image2.1 Base, have no verified native generation output here. [Preflight notes](additional-models-preflight/README.md).
- Editing/source-preservation tasks, mask removal, colorization, virtual try-on, video, world models and geometry/albedo are different protocols and are omitted from this generation-only gallery. See [master report](MASTER_BENCHMARK_REPORT.md) for those separate evidence suites.
- No new inference was run for this document. All paths refer to verified existing original outputs and exact metadata rather than generated previews or redirect-only output links.
