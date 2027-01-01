# FLUX.2 Klein and DreamLite — strict 40 missing-only continuation

**Offline validated only. No GPU/weights/inference executed; 0 new outputs.** Kaggle free quota was zero when prepared. Four model variants have 25 retained exact benchmark rows each; this notebook plans the 15 still pending rows for the selected model only (C6 + D9), 60 new originals across four models if all complete. Existing results stay separate and are not regenerated.

- [Safe OFF-by-default Kaggle notebook](Strict_Matched40_Flux2_DreamLite_Missing15_Kaggle_OFF.ipynb) · [Exact original fixture archive](Strict_Matched40_Missing15_Exact_Original_Inputs.zip) · [Strict master ledger](../strict-matched-40-cases.json) · [Continuation mapping and hashes](four_model_missing15_manifest.json).
- Notebook SHA256 `230568255db69962bb42b390aea0d7b66e5dd97e62da3f4dd1ab19c38530e4e7`; archive SHA256 `74807c7303dcab53a62354f8f402e401bec9fc36aa23470c2ab27c2a4f580a96`, 2,389,804 bytes. Source repository commit `d1edf9c2425a6aa34d961e8e27fa1a535281215b`, master report commit `10f3531e7539240947c30509020a0ebecb5d3945`. Fifteen exact canonical unmodified original PNGs, native 512×512 RGB, exact literal prompts and seed42 verified offline against master 15 pending entries for all four models. FLUX3 historical 31–35 model-ref re-encodings have pixel-identical decoded RGB to the canonical original PNG bytes used here.
- Exact original worker inference functions verified AST-identical; pinned official model revisions, historical weights SHA/size file maps and full precision/toolchain/hardware config fingerprints guard inference. 4B original FP16 CPU offload 4 steps CFG1; 9B original NF4 double-quant transformer+text encoder FP16 compute 4 steps CFG1; DreamLite Base unquantized FP32 CPU offload 28 steps CFG3.5/image1.5; Mobile same FP32 offload four steps. Existing original benchmark GPU0/T4 distinct from actual T4x2 visibility; no claim model parallel speedup.

## Exact pending mapping

| Strict master | Continuation ID | Task | Exact prompt |
|---|---|---|---|
| C05 | I07 | C | A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees |
| C06 | I08 | C | A misty green mountain landscape in spring, preserve the scene geometry |
| C07 | I10 | C | A photorealistic white cottage with a red roof, preserve building geometry and path |
| C08 | I11 | C | A cozy cottage at nighttime with warm lit windows and a starry sky |
| C09 | I13 | C | A blue sphere beside a golden cube on a wooden desk, preserve object placement |
| C10 | I14 | C | A silver metallic sphere and a red cube in studio lighting, same composition |
| D02 | I06 | D | A detailed pencil sketch of a red sports car on the same road |
| D03 | I09 | D | A vivid watercolor rendering of the mountain and forest scene |
| D04 | I12 | D | An architectural watercolor cottage, same roof, door, windows and path |
| D05 | I15 | D | A claymation sphere and cube on the same table with soft shadows |
| D06 | F3-31 | D | Turn it into watercolor. |
| D07 | F3-32 | D | Render the same scene as a soft pastel illustration, keeping subject and composition. |
| D08 | F3-33 | D | Make a cinematic black-and-white photograph from this image; preserve the pose and framing. |
| D09 | F3-34 | D | Re-render this library as a warm 3D architectural miniature; keep the spatial layout. |
| D10 | F3-35 | D | Reimagine the same mountain scene as a vintage travel poster without text. |

## How to run later, when free GPU quota is available

1. Import notebook to Kaggle, attach exact fixture ZIP or extracted dataset. Select T4×2, Internet on, only one active notebook/model. FLUX2 9B gated requires existing authorized masked HF_Token; no credentials embedded.
2. Check actual free quota UI and enter confirmed remaining minutes (0 default; no automated paid resources). Run All in OFF for source validation. Select one variant and SMOKE explicitly (minimum30min free confirmed); tests only first missing original. Once smoke output and integrity verified, select FULL_MISSING (minimum60min free confirmed) to continue. No automatic multi-model launch.
3. Worker checkpoints after each success/failure. Download Evidence ZIP from output folder and attach same archive to resume; exact matching source, prompt, seed, output SHA, revision and prior configuration validated before any model weights are loaded. Fully valid 15/15 prior archive skips model loading entirely. No blank substitute, resize, changed prompt or fallback precision allowed.

**Limits:** offline tests validated archive, all 15 decoded RGB PNG dimensions and exact hashes, source AST, unchanged original infer methods and OFF control path. Package/weight availability and actual inference remain unexecuted for these 60 missing row/variant pairs; no new quality/performance claims.
