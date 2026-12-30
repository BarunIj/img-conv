# GE-Sim G02 remaining six — verified prior FP32 route, future-only notebook

**Prepared, CPU-static-tested; no new GPU launch or model result.** Prior four actual FP32 cases verified in [earlier report](../g02-dual-t4-fp32-actual/README.md): G02-01/04/07/09 are permanently excluded, with archive SHA and original per-case raw-array SHA locked in notebook. Only eligible exact original cases:

| ID | Task | Episode |
|---|---|---|
| G02-02 | hangtowel | ep000019 |
| G02-03 | hangtowel | ep000020 |
| G02-05 | pickfruit | ep000028 |
| G02-06 | pickfruit | ep000040 |
| G02-08 | pourwater | ep000020 |
| G02-10 | pulldrawer | ep000032 |

Same exact prior successful denoising and decoder child scripts: SHA256 `90ac81421b6d8bb26dbfae229936224f78b89af71ba3c9732b4716a1c281db86` and `9586a0fc0d1f5f5e31d8d58c00d25272f5ef128f85280c5948d953a93863e94a`. Verified byte-identical; no changes to upstream pipeline/model/cameras or numerical route. Original BF16 checkpoint expanded to experimental FP32 CUDA0; original FP32 VAE CUDA1 with official full-view slicing; finite efficient-only attention probes; native 20 denoise steps, 25 frames per each original 512×384 camera, CFG1, seed42, exact official packed FPS embedding and recorded actions/calibration. This is the previously successful bounded first-chunk route, not full episode, official native BF16, closed-loop, physical robot or quantitative official score.

## Operator instructions
- [Download notebook](GE_Sim_G02_FP32_Dual_T4_Remaining_Six_Future.ipynb). Default RUN_AUTHORIZED=False and QUOTA_AVAILABLE_MINUTES=0 stop before GPU import. Only set true and conservative verified quota after explicit exclusive GPU authorization. Two T4 devices required; no concurrent runtime or paid GPU. CASE_LIMIT=6, exact remaining IDs. At least 35 minutes at each admission including export, elapsed setup and previous cases deducted; do not start below threshold. Previous four mean ~25.03 min/case, remaining six estimated 2.5h of actual processing plus setup/export.
- Per-case exact original output arrays, latent, finite 20 callbacks, 75 native JPGs, silent 25-frame MP4, action/state arrays verified vs archived original trajectory, exact input+output SHA manifest, track and source fingerprints, measured times. Individual per-case ZIP atomically validated before marking done. Combined checkpoint after every verified case; optionally already-mounted backup directory or download each ZIP while active. Prior originals not altered or rerun. Restore only valid same-track per-case ZIPs, not partial; conflicting or incomplete evidence is preserved separately and fails, no silent rerun. Original private lab footage may show personnel; publish reviewed task-only derivatives only (CC BY-NC-SA 4.0).
- Exact source pinned 508c60f1a737a54ad2aaa974e63489c7f0c1b1a2, model 65bce46a20966507be85e4d33359e5cc3c7d7751, dataset f1eb3cb313b6631c57b74dee22688b5380a4acea.

## Validation
Notebook SHA256 `d0e330e8f51e47e9bda2b3765e97d020fcde62009acd0b74656b43b8b02d590d` (70,483 bytes). All nine code cells and both exact nested child scripts compile. CPU tested all six full-ID selection, prior four fingerprint lock, similarly named episode disambiguation, default unauthorized fail-closed, exact 35-minute threshold and elapsed deduction, invalid/nonfinite quota rejects, verified pending mocked selection and partial evidence guard. These are static/CPU control tests only; no new inference, no new outputs or accuracy claim.
