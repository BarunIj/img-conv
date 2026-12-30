# SeFi 5B RL — quota-bounded exact FP32 dual-T4 continuation (prepared only)

Original [T01 measured result](../sefi-5b-rl-fp32-two-process-actual/README.md) verified 1595.864s (26m35.9s), native 1024×1024, 50 steps CFG4 seed42. 1/50 remains actual. This separate notebook never reruns T01. No new image or GPU run performed. Exact immutable model and source, same native FP32 math, two-stage Qwen then DiT split on two T4s, same original inference settings and strict config fingerprint. No BF16 emulation, no new precision, no reduced steps or substitutions.

[Quota-guarded notebook](./SeFi_5B_RL_FP32_DualT4_TwoSubprocess_QuotaGuarded_T02_T50.ipynb), SHA-256 `4e67bf2ae13268b428001e86324721b6aea53979fe8c4a13dbd6fe8ee5017922`.

## Usage after sole GPU-slot authorization

1. Attach the prior verified evidence ZIP including original T01; set exact mounted `RESUME_ARCHIVE`. Set START/END 2–50. No GPU/model subprocess launches by default (`AUTHORIZE_RESUME=False`, `BUDGET_MINUTES=0`).
2. When explicitly authorized, set `BUDGET_MINUTES` to actual remaining quota allocated to this sole run, minus any other queue reservations (never blindly copy the account maximum or old displayed value). Select `MAX_NEW_CASES` (default4). Case floor35 minutes, setup reserve20 minutes, export reserve20 minutes; they may be increased, never decreased. With the full historical 15h07 availability the theoretical admission cap is 24 new cases, excluding other scheduled workloads; actual post-queue budget controls this run. Set `AUTHORIZE_RESUME=True` and Run All.
3. The controller verifies original T01 and all previous output/result pairs (SHA, prompt, case ID, config fingerprint), skips completed IDs, freezes one explicit batch for both child phases and checks elapsed deadline after phase1 and before each new image. No duplicate model load for each image. Each original and result are checkpointed before next case, with full source and evidence ZIP. Guard spares export time but does not interrupt an in-progress image or guarantee billing if real speed exceeds estimate.
4. Export, verify and back up originals and the final evidence ZIP, then manually turn GPU accelerator OFF. Notebook completion does not itself stop quota billing. If a case fails or a previous pair differs, stop and inspect; never overwrite originals. Next session supply the latest verified archive.

## Static validation

All cells and both child scripts compiled, original source patches/model ledger/actual inference call unchanged, strict T01/ID selection and SHA guards checked using toy fixtures, 907min capacity=24 at max49, noncontiguous verified cases skipped, zero capacity below setup+export+35, deadline floor checked. No GPU execution, no claims of throughput beyond one already verified T01. Original manual range resume remains unchanged.