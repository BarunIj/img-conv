# GE-Sim G02 — exact FP32 dual-T4 continuation actual results

**In progress: 5/6 new actual cases completed (9/10 canonical overall), 375 new original RGB images and five new silent clips.** Earlier four are separately verified, no reruns. One remaining continuation case is not yet counted.

[Earlier four actual cases](../g02-dual-t4-fp32-actual/README.md) G02-01/04/07/09 are excluded from this continuation and preserved byte-identically in their independent original archive. Prior four archive SHA-256 `903c0904de3886766005722f4df7f45aa6d0c0c4d92f370d870b76f45475381c`; prior model error FP16 step-0 nonfinite remains documented. Full scope: exact official recorded-action bounded 25-frame ×3 cameras, 512×384 per camera, 30fps, 20 native scheduler steps, seed42, CFG1, original packaged FPS prompt embedding, original source weights and cameras/actions/calibration, FP32 expansion of BF16 DiT on CUDA0 and exact FP32 VAE native whole-view slicing CUDA1. No native BF16 claim, no source model replacement, no robot control, full-episode success, or closed-loop score. 
- Pinned official [source](https://github.com/AgibotTech/GE-Sim-V2/tree/508c60f1a737a54ad2aaa974e63489c7f0c1b1a2), [model](https://huggingface.co/agibot-world/Genie-Envisioner-Sim-v2.0/tree/65bce46a20966507be85e4d33359e5cc3c7d7751), [dataset](https://huggingface.co/datasets/WorldOracle/worldoracle-validation/tree/f1eb3cb313b6631c57b74dee22688b5380a4acea). Exact prior successful scripts SHA-256 90ac81421b6d8bb26dbfae229936224f78b89af71ba3c9732b4716a1c281db86 and 9586a0fc0d1f5f5e31d8d58c00d25272f5ef128f85280c5948d953a93863e94a. 
- [Future-only continuation notebook](../g02-fp32-dual-t4-remaining-six/GE_Sim_G02_FP32_Dual_T4_Remaining_Six_Future.ipynb) locked prior raw fingerprints and exact six new IDs. 
- Individual raw arrays, original exact input files, scheduler latents, original 75 RGB JPEG outputs/case and original derived silent MP4s preserved privately; public previews are manually reviewed task-area crops only, not raw output. Source dataset/model CC BY-NC-SA 4.0. Crops derivative licensed under same stated terms with publisher attribution; no commercial use claim.
- Independently verify exact canonical ID (task + episode), nine original source SHA-256, every manifest payload, raw uint8 array shape [25,3,3,384,512], all 20 finite scheduler records, latent FP32 shape [3,16,7,48,64], 75 original RGB JPEGs decoded at 512×384 and corresponding low JPEG/raw deviation, actual independently probed 25-frame 1536×384 silent MP4 at 30fps, original recorded action/state arrays compared to exact source parquet. Do not count preflight or partial latents. 


## Actual continuation summary

| ID | Task / episode | Actual RGB frames | Encode+denoise (s) | VAE decode (s) | Both process phases (s) |
|---|---|---:|---:|---:|---:|
| G02-02 | hangtowel / ep000019 | 75 | 1498.005 | 63.543 | 1640.529 |
| G02-03 | hangtowel / ep000020 | 75 | 1492.604 | 63.578 | 1618.965 |
| G02-05 | pickfruit / ep000028 | 75 | 1497.381 | 63.651 | 1625.424 |
| G02-06 | pickfruit / ep000040 | 75 | 1498.370 | 63.470 | 1627.374 |
| G02-08 | pourwater / ep000020 | 75 | 1496.902 | 63.902 | 1624.543 |

All five new are actual bounded replays, not full recorded episodes (3,519, 3,711, 3,529, 3,577, 3,826 source frames respectively). G02-10 pending at this checkpoint. Prior four actual plus five new = 9/10 canonical cases, 675 original RGB frames total. Mean new five-case total phase time 1627.367 s (27.123 min).

### G02-02 — hang towel, ep000019

![Task-only crop of exact original conditioning and actual generated overhead frames 0 and 24](G02-02/task_only_diagnostic_preview.png)

Same overhead crop x100..415,y206..379 of normalized 512×384 output/conditioning; excludes incidental lab personnel. This is a diagnostic derivative, not raw output. Both towels and worktable remain visually coherent and stable. Right gripper advances toward pink towel; wrist view changes perspective; no completed lift or towel hang established in 0.833s. Accuracy against withheld ground truth not evaluated. This crop uses exact official WorldOracle source conditioning and actual predicted frames; CC BY-NC-SA 4.0 with dataset attribution.

- Independent archive CRC and SHA validation: exact original individual 39,690,266 bytes, SHA-256 `83566b00ae12bfbf272e0fbe29fef74bf91941dc504d88df35ec13859ac93b1d`; cumulative checkpoint SHA `519c0f7aad4350b4e1f891014e6590e1ef349537055654bb5bbe59ec567d4344`; individual ZIP byte-identical inside cumulative.
- 101 output manifest records; all 9 source input files exact SHA; 20 finite scheduler callbacks; 75 native RGB JPEGs and uncompressed raw uint8 array [25,3,3,384,512]. Raw SHA `5d32d03c8659984ec66cf90fd2ac71753022173be1095c8321dfb1ce1f85aabe`. Decoded JPEG-to-original raw mean MAE1.099/max1.260 (8-bit scales; lossy JPEG correspondence check, not prediction accuracy). Actual silent MP4 independently probed 25 frames 1536×384 at30fps. MP4 SHA `aff60625561c122c7b34102bb64030117ecf454a3d6a8632b4cdb79500094689`.
- Phase1 1559.985s, phase2 80.544s, 1640.529s (27.342 min) total; encode+denoise1498.005s, decode63.543s; peak CUDA0 11.111 GiB, CUDA1 VAE4.210 GiB.
- [Independent verification](G02-02/independent_verification.json), [original input checksums](G02-02/exact_case.json), [actual output manifest](G02-02/actual_output_manifest.json), [recorded action data](G02-02/exact_recorded_action_first25.npy), [recorded state data](G02-02/exact_recorded_state_first25.npy), [denoise finite records](G02-02/denoise_progress.json), [decode provenance](G02-02/decode_stage.json), [source/precision track](G02-02/track.json), [SDPA probe](G02-02/sdpa_probe.json), [actual result metadata](G02-02/result.json). Both original action and state arrays exact against archived source trajectory. Full private original ZIP/MP4 delivered elsewhere to owner.

### G02-03 — hang towel, ep000020

![Task-only crop of exact original conditioning and actual generated overhead frames 0 and 24](G02-03/task_only_diagnostic_preview.png)

Same task-only overhead crop x74..425,y206..379 of normalized 512×384 frame/conditioning; excludes incidental lab personnel. Pink, blue and yellow towels remain recognizable on the table, relative positions visually stable. Right gripper advances toward yellow towel and wrist views pan; no completed grasp/lift or hanging demonstrated in the bounded 0.833s clip. No accuracy claim against withheld ground truth.

- Independent CRC and SHA: exact original individual ZIP 40,040,603 bytes, SHA-256 `eb8c3ea3e6a81ba062fa16689cecaf24153930684f431663b2b26825f31ba992`; cumulative checkpoint SHA `9c934175c8ab12af7646c8a8f10aee8b01e90cfad08b6c2ce286d47c73705817`; both case ZIPs are byte-identical in cumulative and earlier G02-02 preserved.
- 101 actual output manifest records, 9 exact original inputs SHA checked, all20 finite scheduler steps, 75 native RGB JPEGs. Original raw uint8 SHA `5c56035858c14d318a9980a4c559acace55f15665daeb6ce777a423c4266b71c`; actual silent MP4 SHA `0eaeac5ea0fefe64e7eaf233ba53157f8f52cfa27fdb5250d53f047dfaf84069`, independently verified 25 frames at30fps and native tiled size 1536×384. JPEG/raw MAE mean1.114, max1.363 (lossy JPEG correspondence check, not prediction accuracy).
- Phase1 1538.544s, phase2 80.421s, total 1618.965s (26.983 min); encode+denoise1492.604s, decode63.578s; peak CUDA0 11.111 GiB, CUDA1 VAE4.210 GiB.
- [Independent verification](G02-03/independent_verification.json), [exact input checksums](G02-03/exact_case.json), [actual output manifest](G02-03/actual_output_manifest.json), [recorded action](G02-03/exact_recorded_action_first25.npy), [recorded state](G02-03/exact_recorded_state_first25.npy), [finite scheduler records](G02-03/denoise_progress.json), [VAE decode](G02-03/decode_stage.json), [SDPA probe](G02-03/sdpa_probe.json), [actual result](G02-03/result.json). Original actions/states independently exact vs original source trajectory. Crop is derivative under same CC BY-NC-SA terms above; private raw originals retained separately.

### G02-05 — pick fruit, ep000028

![Task-only crop of exact original conditioning and actual generated overhead frames 0 and 24](G02-05/task_only_diagnostic_preview.png)

Original conditioning and model overhead frames cropped identically x125..437,y177..359 (normalized 512×384), excluding background and incidental lab personnel. Basket, yellow/green/pink fruit and table spatial layout remain recognizable; right gripper advances toward pink fruit, wrist views vary perspective. No demonstrated completed grasp or placement within the 0.833s bounded clip. Ground-truth accuracy not evaluated.

- Independent exact original individual archive CRC/SHA 39,706,684 bytes, SHA-256 `fff5f1afe17f4f90f178a507fe34e232c7c11140e627a091906d7c89c648d6a5`; cumulative checkpoint SHA `c99b0a000b71f943a83c97572f949f04175f562f0f334477a8bc06ea98ccfeb7`. All three individual ZIPs byte-identical in cumulative.
- 101 checked output manifest entries; 9 exact source inputs SHA; all20 finite scheduler steps; 75 native RGB JPEGs, original raw uint8 SHA `09a95667bac6b7c4a1b806625d768c8af91a202a3082c5217b4eb799314a3daa`; silent 25-frame 1536×384/30fps MP4 independently probed and SHA `3e969789a94c7c917fc6b51352cb273492c7d10fe17f8176ab42ff88fcec15a7`. JPEG/raw MAE1.118 mean,1.289 max (lossy correspondence check, not prediction accuracy).
- Phase1 1543.844s, phase2 81.581s, total1625.424s (~27.090 min); encode+denoise1497.381s and decode63.651s; peak CUDA0 11.111 GiB / CUDA1 VAE4.210 GiB.
- [Independent verification](G02-05/independent_verification.json), [original input checksums](G02-05/exact_case.json), [actual output manifest](G02-05/actual_output_manifest.json), [recorded actions](G02-05/exact_recorded_action_first25.npy), [recorded state](G02-05/exact_recorded_state_first25.npy), [finite denoise records](G02-05/denoise_progress.json), [VAE decode](G02-05/decode_stage.json), [SDPA probe](G02-05/sdpa_probe.json), [actual result](G02-05/result.json). Exact action and state arrays independently match original source trajectory. Crop derivative under CC BY-NC-SA same terms as above; original private raw images/video retained.

### G02-06 — pick fruit, ep000040

![Task-only crop of exact original conditioning and actual generated overhead frames 0 and 24](G02-06/task_only_diagnostic_preview.png)

Original conditioning and model overhead frames cropped identically x107..439,y147..360, normalized 512×384, excluding background and incidental personnel. Basket, yellow dish, green bowl and fruit remain recognizable with coherent spatial layout. Right gripper advances toward and visually overlaps the yellow fruit near frame24; wrist views pan. No visible lift/place or clearly established grasp in this bounded 0.833s clip. Ground truth not evaluated.

- Independent exact original individual archive CRC/SHA 41,049,262 bytes, SHA-256 `504778eb8846acf941ccd2960d946f5378964a17db643c56a872e6be9e13bf5c`; cumulative checkpoint SHA `1dd319dec528820abb5d2a2d6de592fc8a32b64afc9de351e7a3fb0ae918c502`. All four continuation individual ZIPs byte-identical in cumulative.
- 101 checked output manifest entries; 9 exact source input SHA; all20 finite scheduler steps; 75 native RGB JPEGs; raw uint8 SHA `652eb35323cb2f85d42575bd4315da781e635d8c11e30ca27d7517331904f12b`; actual silent 25-frame 1536×384/30fps MP4 independently probed, SHA `ca3b9928af80c7434510af095bb689ea7592134f7d4b64572a852e1f6739bb32`. JPEG/raw MAE1.219 mean,1.352 max (lossy correspondence check, not prediction accuracy).
- Phase1 1546.993s, phase2 80.381s, total1627.374s (~27.123 min); encode+denoise1498.370s, decode63.470s; peak CUDA0 11.111 GiB / CUDA1 VAE4.210 GiB.
- [Independent verification](G02-06/independent_verification.json), [original input checksums](G02-06/exact_case.json), [actual output manifest](G02-06/actual_output_manifest.json), [recorded actions](G02-06/exact_recorded_action_first25.npy), [recorded state](G02-06/exact_recorded_state_first25.npy), [finite denoise records](G02-06/denoise_progress.json), [VAE decode](G02-06/decode_stage.json), [SDPA probe](G02-06/sdpa_probe.json), [actual result](G02-06/result.json). Exact original action and state arrays independently matched official input trajectory. Task crop derivative under CC BY-NC-SA, source attribution above; original raw frames and video private.

### G02-08 — pour water, ep000020

![Task-only crop of exact original conditioning and actual generated overhead frames 0 and 24](G02-08/task_only_diagnostic_preview.png)

Original conditioning and actual generated overhead frames cropped identically x100..421,y176..332, normalized 512×384, excluding background and incidental lab personnel. Two upright cups retain their relative positions and the darker liquid foreground vessel remains recognizable. Right gripper advances toward that cup and wrist views pan. No lift or liquid pour demonstrated in bounded 0.833s clip. Ground truth not evaluated.

- Independent original ZIP CRC/SHA 36,766,411 bytes, SHA-256 `13dd2f85c20cb9bc29d3794252faffb17f51458d95a3d42dd715af5f36306ed9`; cumulative checkpoint SHA `73fe8e77f9a0c9388bf8914cc64ef50d51ad85f95bae32b572dd8f1a65175c50`; all five continuation individual ZIPs byte-identical in cumulative.
- 101 verified manifest records, 9 exact original inputs SHA, all20 finite scheduler steps, 75 native RGB JPEGs. Raw uint8 SHA `cab012c5a0ef193069643f0349add8eb3960e4320b7aed64aaa2cb6a6ef79798`; silent actual 25-frame 1536×384/30fps MP4 independently probed, SHA `81137a991cfee5bd89d1000a5d6c436351ec849f390fd825ca33257ad84b55da`. JPEG/raw MAE0.961 mean,1.083 max (lossy correspondence check, not prediction accuracy).
- Phase1 1543.627s, phase2 80.916s, total1624.543s (~27.076 min); encode+denoise1496.902s, decode63.902s; peak CUDA0 11.111 GiB / CUDA1 VAE4.210 GiB.
- [Independent verification](G02-08/independent_verification.json), [original input checksums](G02-08/exact_case.json), [output manifest](G02-08/actual_output_manifest.json), [finite denoise records](G02-08/denoise_progress.json), [VAE decode](G02-08/decode_stage.json), [SDPA probe](G02-08/sdpa_probe.json), [actual result](G02-08/result.json). Original action (25×52 FP32) and state (25×208 FP32) arrays independently matched the archived source trajectory; binary arrays retained privately (exact SHA/size in public manifest), not uploaded to GitHub. Crop derivative CC BY-NC-SA as attributed above; full actual originals private.
