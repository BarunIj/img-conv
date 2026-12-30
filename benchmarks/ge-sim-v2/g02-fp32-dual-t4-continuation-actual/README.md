# GE-Sim G02 — exact FP32 dual-T4 continuation actual results

**In progress: 1/6 new actual cases completed (5/10 canonical overall), 75 new original RGB images and one new silent clip.** Earlier four are separately verified, no reruns. Five remaining continuation cases are not yet counted.

[Earlier four actual cases](../g02-dual-t4-fp32-actual/README.md) G02-01/04/07/09 are excluded from this continuation and preserved byte-identically in their independent original archive. Prior four archive SHA-256 `903c0904de3886766005722f4df7f45aa6d0c0c4d92f370d870b76f45475381c`; prior model error FP16 step-0 nonfinite remains documented. Full scope: exact official recorded-action bounded 25-frame ×3 cameras, 512×384 per camera, 30fps, 20 native scheduler steps, seed42, CFG1, original packaged FPS prompt embedding, original source weights and cameras/actions/calibration, FP32 expansion of BF16 DiT on CUDA0 and exact FP32 VAE native whole-view slicing CUDA1. No native BF16 claim, no source model replacement, no robot control, full-episode success, or closed-loop score. 
- Pinned official [source](https://github.com/AgibotTech/GE-Sim-V2/tree/508c60f1a737a54ad2aaa974e63489c7f0c1b1a2), [model](https://huggingface.co/agibot-world/Genie-Envisioner-Sim-v2.0/tree/65bce46a20966507be85e4d33359e5cc3c7d7751), [dataset](https://huggingface.co/datasets/WorldOracle/worldoracle-validation/tree/f1eb3cb313b6631c57b74dee22688b5380a4acea). Exact prior successful scripts SHA-256 90ac81421b6d8bb26dbfae229936224f78b89af71ba3c9732b4716a1c281db86 and 9586a0fc0d1f5f5e31d8d58c00d25272f5ef128f85280c5948d953a93863e94a. 
- [Future-only continuation notebook](../g02-fp32-dual-t4-remaining-six/GE_Sim_G02_FP32_Dual_T4_Remaining_Six_Future.ipynb) locked prior raw fingerprints and exact six new IDs. 
- Individual raw arrays, original exact input files, scheduler latents, original 75 RGB JPEG outputs/case and original derived silent MP4s preserved privately; public previews are manually reviewed task-area crops only, not raw output. Source dataset/model CC BY-NC-SA 4.0. Crops derivative licensed under same stated terms with publisher attribution; no commercial use claim.
- Independently verify exact canonical ID (task + episode), nine original source SHA-256, every manifest payload, raw uint8 array shape [25,3,3,384,512], all 20 finite scheduler records, latent FP32 shape [3,16,7,48,64], 75 original RGB JPEGs decoded at 512×384 and corresponding low JPEG/raw deviation, actual independently probed 25-frame 1536×384 silent MP4 at 30fps, original recorded action/state arrays compared to exact source parquet. Do not count preflight or partial latents. 


## Actual continuation summary

| ID | Task / episode | Actual RGB frames | Encode+denoise (s) | VAE decode (s) | Both process phases (s) |
|---|---|---:|---:|---:|---:|
| G02-02 | hangtowel / ep000019 | 75 | 1498.005 | 63.543 | 1640.529 |

G02-02 is an actual bounded replay, not a full recorded episode (3,519 source frames). Other eligible IDs G02-03/05/06/08/10 still pending at this checkpoint. Prior four actual plus one new = 5/10 original canonical cases, 375 original RGB frames total.

### G02-02 — hang towel, ep000019

![Task-only crop of exact original conditioning and actual generated overhead frames 0 and 24](G02-02/task_only_diagnostic_preview.png)

Same overhead crop x100..415,y206..379 of normalized 512×384 output/conditioning; excludes incidental lab personnel. This is a diagnostic derivative, not raw output. Both towels and worktable remain visually coherent and stable. Right gripper advances toward pink towel; wrist view changes perspective; no completed lift or towel hang established in 0.833s. Accuracy against withheld ground truth not evaluated. This crop uses exact official WorldOracle source conditioning and actual predicted frames; CC BY-NC-SA 4.0 with dataset attribution.

- Independent archive CRC and SHA validation: exact original individual 39,690,266 bytes, SHA-256 `83566b00ae12bfbf272e0fbe29fef74bf91941dc504d88df35ec13859ac93b1d`; cumulative checkpoint SHA `519c0f7aad4350b4e1f891014e6590e1ef349537055654bb5bbe59ec567d4344`; individual ZIP byte-identical inside cumulative.
- 101 output manifest records; all 9 source input files exact SHA; 20 finite scheduler callbacks; 75 native RGB JPEGs and uncompressed raw uint8 array [25,3,3,384,512]. Raw SHA `5d32d03c8659984ec66cf90fd2ac71753022173be1095c8321dfb1ce1f85aabe`. Decoded JPEG-to-original raw mean MAE1.099/max1.260 (8-bit scales; lossy JPEG correspondence check, not prediction accuracy). Actual silent MP4 independently probed 25 frames 1536×384 at30fps. MP4 SHA `aff60625561c122c7b34102bb64030117ecf454a3d6a8632b4cdb79500094689`.
- Phase1 1559.985s, phase2 80.544s, 1640.529s (27.342 min) total; encode+denoise1498.005s, decode63.543s; peak CUDA0 11.111 GiB, CUDA1 VAE4.210 GiB.
- [Independent verification](G02-02/independent_verification.json), [original input checksums](G02-02/exact_case.json), [actual output manifest](G02-02/actual_output_manifest.json), [recorded action data](G02-02/exact_recorded_action_first25.npy), [recorded state data](G02-02/exact_recorded_state_first25.npy), [denoise finite records](G02-02/denoise_progress.json), [decode provenance](G02-02/decode_stage.json), [source/precision track](G02-02/track.json), [SDPA probe](G02-02/sdpa_probe.json), [actual result metadata](G02-02/result.json). Both original action and state arrays exact against archived source trajectory. Full private original ZIP/MP4 delivered elsewhere to owner.
