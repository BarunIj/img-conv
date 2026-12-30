# GE-Sim G02 — remaining six native BF16 Colab notebook

**Prepared and CPU static/format tested; no native Colab inference attempted.** This notebook is a separate native BF16 track, not a rerun of the four completed experimental FP32 dual-T4 cases [G02-01/04/07/09](../g02-dual-t4-fp32-actual/README.md). The remaining eligible exact canonical cases are:

| Canonical ID | Official task | Episode |
|---|---|---|
| G02-02 | hangtowel | ep000019 |
| G02-03 | hangtowel | ep000020 |
| G02-05 | pickfruit | ep000028 |
| G02-06 | pickfruit | ep000040 |
| G02-08 | pourwater | ep000020 |
| G02-10 | pulldrawer | ep000032 |

The repeated episode name ep000020 is deliberately disambiguated by task and case ID. The notebook inherits the exact official [source revision](https://github.com/AgibotTech/GE-Sim-V2/tree/508c60f1a737a54ad2aaa974e63489c7f0c1b1a2), [checkpoint revision](https://huggingface.co/agibot-world/Genie-Envisioner-Sim-v2.0/tree/65bce46a20966507be85e4d33359e5cc3c7d7751) and [original input data revision](https://huggingface.co/datasets/WorldOracle/worldoracle-validation/tree/f1eb3cb313b6631c57b74dee22688b5380a4acea), using the same untouched official loader/rollout and exact source input checksums as [the original native ten-case Colab notebook](../GE_Sim_G02_Colab_Native_BF16_10_Cases.ipynb). Official 20-step native 25-frame bounded first chunk, original 512×384 × three cameras, seed42, packed FPS embeddings 30fps, CFG1, original action/state and camera calibration. No physical robot execution, full episodes, policy service, ground truth, substitute model, or claimed evaluation score.

## Manual Colab use

1. Open [the remaining-six notebook](GE_Sim_G02_Colab_Native_BF16_Remaining_Six.ipynb), choose an already available native-BF16 GPU (A100 preferred; L4 only if >=19 GiB free VRAM and >=10 GiB host RAM preflight passes; not T4/P100). No paid accelerator allocation is requested by notebook.
2. Keep CASE_LIMIT=1 and G02_MAX_CHUNKS=1 (fixed). Run All executes exact input/geometry validation, verifies existing case archives, then picks G02-02 if not yet verified.
3. After a verified actual smoke, explicitly change CASE_LIMIT=6 to run remaining pending eligible cases, or leave it at 1 to run the next pending case only. Resume preserves all verified prior cases, keyed by full canonical ID. A separate mounted Drive backup directory is optional, not mounted by notebook automatically.
4. Download the combined evidence ZIP after each actual case or final selected batch. It contains atomically saved individual case ZIPs, exact original input/action/state bytes, all genuine output JPEGs, silent tiled MP4, actual timing and peak memory, mapping/source settings, SHA manifest. On session reset restore only individual native-case ZIPs to the named evidence dir or set BACKUP_DIR to a verified already-mounted directory. The resume validator checks archive CRC, exact full case identity, native settings, each input SHA and each output SHA, 75 native 512×384 RGB JPEGs, 25-frame silent MP4 independent ffprobe, action and state arrays versus the exact original archived source trajectory. Failed or conflicting archives stop without being replaced. No complete result claimed before decode and verification.

## Prepared artifact and CPU validation

- Notebook SHA256 `45cd883070042e77de20b79122edb21dcd269f14966397daa5f4d63a1e067c4a`, 57,284 bytes.
- All nine Python code cells compile. Actual ledger selection test verified six exact task/IDs, excludes four historical FP32, defaults first G02-02, distinguishes duplicate ep000020. Temporary synthetic *unit test only* exercised verifier with one formatted positive and five negatives (wrong track/case, missing frame, wrong input bytes, wrong output hash); pending queue excludes verified fixture, returns first next G02-03; unverified previous archive excluded from backup. No synthetic outputs saved or reported as actual GPU results.
- Native BF16 model generation and Colab package compatibility are **unverified**. No GPU/browser session launched here; 0/6 new native outputs. Data/model licenses CC BY-NC-SA 4.0; private raw lab originals retained, use task-only crops when publicly reporting.
