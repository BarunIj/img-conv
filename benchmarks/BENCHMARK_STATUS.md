# Benchmark status — 29 December 2026 (IST; updated 01:37)

This index records **actual generated outputs** separately from fixture preparation, smoke failures, and hardware/access gates. Original output images, matched input fixtures, prompts, timings, model revisions, and notebooks are stored in the linked reports. No generated frames from conditioning are counted as new results.

**[Complete master benchmark report, chronological ledger, original results, task winners and remaining models](MASTER_BENCHMARK_REPORT.md)** · [Recovered historical original gallery](historical-models/README.md)

## 10-scenario world/texture model suite

| Model | Actual distinct scenarios | Result / blocked reason | Report |
|---|---:|---|---|
| LingBot-World-V2 1.3B Causal-Fast | 10/10 | 21 frames per clip, 832×464; mean 81.50s, 0.258 generated FPS; not real-time | [Report](lingbot-world-v2-1.3b/README.md) |
| WorldCam 1.3B | 10/10 | 4 new generated tail frames per case; mean 306.14s, 4.94 GiB peak allocated; bounded short horizon only | [Report](world-models-preflight/worldcam/T4_SHORT10_SCENE_CONTROL_COMPARISON.md) |
| GE-Sim 2.0 | G01 3/3 available, G02 **10/10** | G01: 225 genuine camera PNGs. G02: ten distinct 25-frame, three-view FP32 replays (750 native camera images and ten combined videos); prior four mean 1502.037s, six continued mean 1626.286s. None remain for bounded benchmark. | [G01](ge-sim-v2/G01_All_Three_Actual_Distinct_Replays.md); [Four prior G02 scenarios](ge-sim-v2/g02-dual-t4-fp32-actual/README.md); [Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md) |
| Seoul World Model | 0/10 | Official H100/BF16 runtime and required gated Cosmos guardrail; no output | [Preflight](world-models-preflight/) |
| FlashWorld | 0/10 | T4 incompatible with native requirements; two hosted FP8 attempts failed CUDA allocator; checkpoint license noncommercial | [Report](flashworld/README.md) |
| Direct3D-V3 1.1 albedo | 10/10 actual originals | Seven original single-T4 textures; A01/A04/A07 recovered using exact dual-T4 denoise checkpoints and model-free native bake. Fresh A07 expandable allocator route passed prior OOM and original bake; all supplied geometry preserved. | [All original outputs](direct3d-v3-1.1-albedo/README.md), [Final tenth exact recovery](direct3d-v3-1.1-albedo/A07_Fresh_Expandable_Exact_Actual_Recovery_FINAL_10of10.md) |

## Specialist matched-input tests

| Model | Actual outputs | Finding | Report |
|---|---:|---|---|
| ColorMF Tiny/S/B/L | 80/80 | 20 per variant; L best color error, Tiny fastest CPU | [Report](colormf-20-matched/README.md) |
| Moebius | 20/20 | All 20 improved masked error and preserved exterior pixels | [Report](moebius-20/MOEBIUS_BENCHMARK_REPORT.md) |
| PixText MeanFlow/Teacher | 40/40 | 20 each; strict ROI OCR exact 8/20 vs 5/20; matched T4 mean 3.316s vs 23.778s | [Report](pixtext-20-matched/README.md) |
| FASHN VTON 1.5 | 20/20 | 7 CPU + 13 T4; 0/20 strict combined visual pass, tops better than bottoms/full body | [Report](fashn-vton-20/README.md) |

## Image generation and editing

- **MOSS Color / Depth controls:** [20/20 actual paired map and output report](moss-image/kaggle-actual-control20/README.md), ten per community adapter; original INT8 weights and native FP32 compute staged on T4×2. Color mean39.254s; Depth37.851s; paired qualitative preferences 3 Color/3 Depth/4 ties. Color maps are synthetic region IDs, not requested literal pigment. GE-Sim G02 completed four distinct official bounded replays with original weights and FP32 staged dual-T4 execution; previous FP16 failed nonfinite at step zero. [Four actual G02 scenarios](ge-sim-v2/g02-dual-t4-fp32-actual/README.md).

- **Qwen Image 2.1 Turbo:** [10 actual matched original T2I images and six-model inline comparison](qwen21-turbo-dual-t4-10/README.md), experimental FP16 TE/DiT and FP32 VAE on two T4s, official original BF16 storage, 1024² eight steps CFG1 seed42. 6/10 strict full prompt matches, one partial, three fails; mean core 42.848s and isolated process wall 166.778s. Two additional genuine cases T11/T12 completed; historical subtotal **12/50**, 8 full, one partial, three missed. New pair mean core46.151s, isolated process wall225.202s. [Two additional verified originals and matched comparison](qwen21-turbo-dual-t4-continuation-t11-t12/README.md). All 38 remaining completed on dual T4 after the quota increase. **50/50 actual**, 36 full/11 partial/3 fails; 5/6 exact target typography and 3 sole six-model preferences, with 30 ties. New38 mean core48.437s, isolated process203.220s. [Complete 50-case, six-model inline comparison](qwen21-turbo-dual-t4-actual-t13-t50/README.md). No editing claim.

- [MOSS and FLUX.3 matched reports](MODEL_COMPARISON.md)
- [Five-variant 50 matched generation comparison](consolidated-six-model/GENERATION_COMPARISON.md)
- [Four-variant 10 matched general edit comparison](consolidated-six-model/GENERAL_EDIT_COMPARISON.md)
- [Six-variant 20 matched tiny text edits](consolidated-six-model/TINY_TEXT_COMPARISON.md)
- Consolidated suite: 280 actual originals from FLUX.2 Klein 4B, 9B, DreamLite Mobile and Base. FLUX.3 Image Klein scored 85.5/100 on matched tiny-text edits; FLUX.2 Klein 9B 77.5, 4B 56, MOSS 18. DreamLite Base/Mobile 0. Pruna DWD official Comfy FP16 workflow completed all 50 exact matched T2I cases, bringing the suite to 330 original outputs and the generation comparison to 250 inline images. DWD had 4 outright preferences and 4/6 exact typography cases; warm submission-to-completion 27.438s (not pure inference). Reference editing N/A. SeFi 5B RL historical 1/50 (now 6/50): user confirmed official model access and existing masked HF_Token was enabled for its notebook; experimental split dual-T4 route prepared, official gate and weights verified, actual two-T4 FP16 original model and FP32 solver correction both failed at step 12 with nonfinite DiT output. [Actual failures and dual GPU evidence](consolidated-six-model/sefi-5b-rl-dualt4-preflight/); a distinct full-shape native FP32 efficient SDPA probe passed both T4s; pinned original weights verified, but cgroup-aware available host RAM fell to 3.632 GiB versus 26 GiB required, so inference was not started. [Actual guard evidence](consolidated-six-model/sefi-5b-rl-fp32-hostguard/); The distinct [two-process original FP32 dual-T4 route succeeded on T01](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/README.md), exact 1024² lion 50 steps CFG4 1595.864s, both GPUs 100 calls each, original PNG verified. Remaining49 need ~21.72h at actual measured throughput, beyond available quota; GPU released; Qwen Turbo subsequently completed 12 actual cases.

All successful results are preserved. Blocked runs are **not** scored or described as successful. Direct3D authenticated gate resolved; genuine remaining model runs are in progress or queued. Other hardware-blocked tests require a genuinely compatible environment. No paid resources or substitute models were used.
### No-repeat continuation handoff (prepared, unexecuted)
- Qwen Turbo: [T13–T50 verified future-only notebook](qwen21-turbo-dual-t4-future-t13-t50/README.md); 12 prior originals permanently excluded; this continuation completed all38, do not rerun; explicit quota authorization, ≥300s case admission plus ≥300s export reserve.
- GE-Sim G02: [Native BF16 remaining-six notebook](ge-sim-v2/g02-native-bf16-remaining-six/README.md); default G02-02, eligible 02/03/05/06/08/10 only; prior four FP32 results untouched; native BF16 cohort untested.
- SeFi 5B RL: [Native BF16 A100 remaining-49 notebook](colab-ready/sefi-5b-rl-native-bf16-continuation/README.md); default T02 smoke, dtype-specific verified cache; T01 FP32 never treated as BF16. [Existing FP32 dual-T4 T02–T50 continuation](consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/resume_T02_T50.ipynb) remains the same-precision alternative.
All three were statically validated without GPU launch; no new actual results. Check live available hardware/quota before execution.

### 30 Dec 2026 — increased Kaggle quota and same-precision protected continuation
The live account displayed a successful existing Colab entitlement link and increased weekly GPU limit to 45h, with 15h07 available at the check. No active GPU events were present before the next Qwen launch. Qwen T13–T50 future-only continuation subsequently completed all 38, bringing total actual50/50; GPU stopped and remaining quota verified12h43. These additional prepared routes require fresh quota/hardware and do not launch independently:
- [GE-Sim G02 exact FP32 dual-T4 six remaining](ge-sim-v2/g02-fp32-dual-t4-remaining-six/README.md): original successful phase scripts byte-identical; exclude 01/04/07/09, eligible 02/03/05/06/08/10 only; 35-minute admission guard, verified-ID per-case archive. Source/static tests passed, no new inference.
- [SeFi 5B RL FP32 dual-T4 quota-bounded T02–T50](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/README.md): same exact original FP32 route, skip T01, guard ≥35 minutes/case plus 20-minute setup and separate 20-minute export buffers. User-controlled remaining-time budget and maximum new cases, per-case original archives. Static tests passed; no new inference. Use only after Qwen and GE sessions explicitly stopped and fresh quota is verified.

### GE-Sim G02 first continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-02 hangtowel ep000019 adds 75 genuine 512×384 camera images and a native 25-frame silent 1536×384 combined video to four prior scenarios, total 5/10. Actual phase1 1559.985s, phase2 80.544s (1640.529s total); encode+denoise1498.005s, native view-sliced FP32 VAE decode63.543s. Original artifact manifest, raw/latent and exact action/state hashes, 20 finite callbacks and native dimensions verified. Report shows manually inspected task-only nonidentifying crops; unchanged originals remain private. No completed task/realtime claim. G02-03 active, five remaining; do not launch a competing session or repeat G02-02. Resume using the verified current continuation archive, not a fresh eligible-six run.

### GE-Sim G02 second continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-03 hangtowel ep000020 adds 75 genuine native 512×384 camera images and a 25-frame silent combined video, total **6/10** bounded scenarios (450 actual camera images/six silent clips). Phase1 1538.544s, phase2 80.421s, total1618.965s; encode+denoise1492.604s, FP32 native VAE decode63.578s. Exact original action/state first25 source rows, raw/source hashes and20 finite callbacks verified; prior G02-02 archive unchanged. Target motion approaches yellow towel, no completed grasp/hang. Public task-only nonidentifying preview; private unchanged original preserved. G02-05 active; remaining four 05/06/08/10. No rerun of 02/03 or prior four; no physical task, full-episode or realtime assertion.


### GE-Sim G02 third continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-05 pickfruit ep000028 adds 75 actual native 512×384 camera JPEGs and the 25-frame silent multiview clip, **7/10** overall (525 actual images, seven clips). Phase1 1543.844s, phase2 81.581s, total1625.424s; encode+denoise1497.381s, view-sliced native FP32 VAE decode63.651s. Exact recorded first25 actions and states, original hashes, 20 finite callbacks and prior case immutability verified. Basket/fruits/table layout remains recognizable; right gripper advances toward pink fruit, wrist views change; no demonstrated grasp or placement. Public task-only nonidentifying crop, unchanged originals privately preserved. G02-06 active; remaining 06/08/10. No repeat, full-episode/task completion or realtime claim.


### GE-Sim G02 fourth continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-06 pickfruit ep000040 adds 75 actual native 512×384 camera JPEGs and a 25-frame silent multiview clip, **8/10** overall (600 actual images, eight clips). Phase1 1546.993s, phase2 80.381s, total1627.374s; encode+denoise1498.370s, view-sliced native FP32 VAE decode63.470s. Exact recorded first25 actions and states, original hashes, 20 finite callbacks and prior case immutability verified. Basket, dish, bowl and fruits remain visually stable; right gripper approaches yellow fruit, wrist views pan; no clear grasp, lift or placement. Public task-only nonidentifying crop, unchanged originals privately preserved. G02-08 active; remaining 08/10. No repeat, full-episode/task completion or realtime claim.


### GE-Sim G02 fifth continued exact scenario (30 Dec 2026 IST)

[Actual FP32 continuation evidence](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): G02-08 pourwater ep000020 adds 75 actual native 512×384 camera JPEGs and a 25-frame silent multiview clip, **9/10** overall (675 actual images, nine clips). Phase1 1543.627s, phase2 80.916s, total1624.543s; encode+denoise1496.902s, view-sliced native FP32 VAE decode63.902s. Exact recorded first25 actions and states, original hashes, 20 finite callbacks and prior case immutability verified. Two cups and table remain coherent, right gripper approaches the dark-liquid cup; no lift or actual pour in this clip. Public task-only nonidentifying crop, unchanged originals privately preserved; action/state binary arrays retained privately, with exact hashes/shapes and verification in public report. G02-10 active, final case. No repeat, full-episode/task completion or realtime claim.


### GE-Sim G02 final verified completion (30 Dec 2026 IST)

[Final actual FP32 continuation report](ge-sim-v2/g02-fp32-dual-t4-continuation-actual/README.md): **10/10 canonical bounded first-chunk scenarios complete**. G02-10 pulldrawer ep000032 adds 75 actual native 512×384 camera JPEGs and the final 25-frame silent multiview clip. Total 750 camera frames, ten clips, 200 finite callbacks, all source action/state rows verified; previous four unrepeated and six continuation ZIPs exact. Final phase1 1540.870s, phase2 80.008s, total1620.878s; encode+denoise1494.088s, VAE63.513s. Six new case mean1626.286s (~27.105 min/case), prior four mean1502.037s; overall approximate1576.586s. Initial lower drawer already open; left gripper approaches knobs/lip but no completed pull. The ten short recorded-motion chunks are NOT full task success, full episodes, or real-time. Public reviewed task-only crop, exact original assets retained privately (including opaque action/state arrays for last two). GPU OFF verified after archive, global active events zero, 35:14/45h used and 9h46m remaining. SeFi 5B RL continuation authorized as sole next run, 576-minute conservative budget, 15 new cases maximum, actual T01 immutable and excluded; no new SeFi result claimed yet.


### SeFi 5B RL exact FP32 continuation T02 (30 Dec 2026 IST)

[Actual seven-model matched continuation report](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **2/50 verified** original SeFi images, T01 lion unchanged and T02 tiger newly completed. Native 1024², seed42, 50 steps CFG4, exact original FP32 separate encoder/DiT dual T4 and CPU FP32 VAE, no BF16 capability claim. T02 inference1536.010s (25m36s), 100/100 actual calls on both cards (534.408/931.592s), transfer0.740s, allocation peaks11.548/11.326 decimal GB. Original SHA256 256e25fc3580938632e988dda0ae79b6ca8cdce33e145898efb73a776228fd3a. Full original archive independently verified, 16 finite embeddings and immutable T01; latent guards recorded, raw latents not persisted. T02 tiger coherent realistic portrait, no sole preference on matched prompt across strong comparators. 14 actual inline originals across two prompts; two SeFi prompts fully matched, no claim for remaining48. T03 currently active, no competing GPU. Prior T01 preserved.


### SeFi 5B RL exact FP32 continuation T03 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **3/50** actual original images, T01/T02 preserved, T03 “lion and tiger” native RGB1024², seed42,50 steps CFG4. Exact FP32 staged dual T4 and CPU FP32 VAE. Actual1546.146s,100/100 calls, GPU0/1 539.077/937.125s, transfer0.738s, peak allocated11.548/11.326GB. Original SHA256 eb2a7b4bd9fefc060809364309139b30055990eaeb197a406dbabf2e2f1d6816. Full validator PASS prior originals immutable,16 finite embeddings private, no failures. New two mean1541.078s. Both animals distinct and photorealistic; tie SeFi/FLUX2-4B/DWD; Qwen misses lion, 9B lion tiger-like, DreamLite stylistic artifacts. 21 inline actual originals across three prompts, SeFi full3/3. User chose remain exact Kaggle FP32, no settings change. T04 active,47 remaining, no competing session.


### SeFi 5B RL exact FP32 continuation T04 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **4/50** original images, T01–T03 preserved, T04 “lion fighting tiger” RGB1024², seed42,50 steps CFG4, original FP32 two T4s/CPU FP32 VAE. Actual1544.218s, GPU0/1 540.321/934.290s,100/100 calls, transfer0.738s, peak allocated11.548/11.326GB; three new mean1542.124s. Native SHA256 57190a304ae2020c6932e1ed4fb3d27525c7c7bfe54b52be0ce09e882ed2b2dd. Exact full validator PASS previous originals,16 finite embeddings private; no errors. SeFi sole preference T04: distinct non-striped maned lion/tiger snarling touching paws and kicked dust; Qwen two tigers, FLUX4/9 and DWD lion has tiger stripes, DreamLite less clear physical contact. Four SeFi full matches, one sole preference and three ties; 28 inline originals. T05 active,46 remaining.

### SeFi 5B RL exact FP32 continuation T05 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **5/50** original images; prior T01–T04 unchanged. T05 “lion at train station” native RGB1024², seed42,50 steps CFG4, original FP32 staged dual T4 and CPU FP32 VAE. Actual1545.231s, GPU0/1 540.243/935.073s,100/100 calls, transfer0.738s, allocated peaks11.548/11.326GB. New four mean1542.901s. Original SHA256 3aa5b8cafe5e3d53db3a66bc2e547efe747f618bf2d214ce20a7a4f751f9eb1b. Full validator independently passed, prior originals immutable and 16 finite embeddings privately preserved; zero failed. Natural standing lion clearly on a train platform with tracks, train, roof and distant commuters. Tie SeFi/DWD; FLUX2 4B/9B also faithful, Qwen omitted station, DreamLite stylized. SeFi five full matches, one sole preference/four ties. 35 inline actual originals. T06 active;45 remaining. Report commit 8bf0443e4948165114d503818f3ce76ae5c152e6.

### SeFi 5B RL exact FP32 continuation T06 (30 Dec 2026 IST)

[Actual seven-model matched continuation](consolidated-six-model/sefi-5b-rl-fp32-quota-resume/actual/README.md): **6/50** exact originals, T01–T05 unchanged. T06 “mountain,” native RGB1024², seed42,50 steps CFG4, exact original staged FP32 dual T4 / CPU FP32 VAE. Actual1542.619s, GPU0/1 538.770/933.664s,100/100 calls, transfer0.738s, peak allocated11.548/11.326GB. Five new mean1542.845s. Native SHA256 16d73d000163ebd9e17bfd698524697becb413b64c9375b5f6c63af0b260a2a7. Independent validator PASS prior exact originals and 16 privately held finite embeddings, zero failures. Mountain is full prompt match: dominant jagged gray peak, forest and grass, natural rock detail. All seven models meet the simple prompt, no sole winner. SeFi 6/6 full, one sole preference and five ties. 42 inline originals; report commit 2ac0ba85062f2a9b9024b0b1473d2f4719f445cc. T07 active,44 remaining.
