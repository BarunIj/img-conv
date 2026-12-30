# SeFi-Image 5B RL — A100 native BF16 continuation (T02–T50)

**0/49 native BF16 continuation originals; prepared only.** This is a distinct precision cohort. The prior [verified FP32 dual-T4 T01 lion result](../../consolidated-six-model/sefi-5b-rl-fp32-two-process-actual/README.md) remains 1/50 in its own cohort; no T01 rerun, no T01 imported or counted as native BF16. The [original A100 T01 smoke notebook](../sefi-5b-rl/README.md) remains historical and unchanged; use this continuation instead for no-repeat work.

[Notebook](./SeFi_5B_RL_Colab_A100_NativeBF16_Continuation_T02_T50.ipynb) — SHA-256 `da8535a0e628f3adc53958e4f5f12be228f993c186de7bb5519f91488ec5eeda`.

## Run manually only after authorization
- A100 40/80GB, native BF16, free VRAM ≥28GiB and original cgroup-aware host guards; L4/T4 stop. Pinned official gated checkpoint, unchanged upstream source/stream loader, authorized masked Colab secret `HF_Token`, never raw token. No paid upgrade.
- Default `DRY_RUN=True`, `AUTHORIZE_NATIVE_BF16=False`, `SMOKE_ONLY=True`: offline exact case ledger only. When explicitly authorized, choose A100, enable notebook access to authorized masked secret; set `DRY_RUN=False`, `AUTHORIZE_NATIVE_BF16=True`. **Smoke only T02 tiger**, native 1024×1024, seed42, 50 steps CFG4.
- Visually review original T02 and verify its native precision result. Set `SMOKE_ONLY=False` and Run All in the same session; the notebook enforces a verified BF16 T02 before selecting remaining T03–T50, skips already-verified native BF16 case IDs. Do not use a different precision as a skip.
- Separate `/content/SeFi_5B_RL_A100_NativeBF16_T02_T50_Evidence.zip`, updated after each case; Drive backup off by default. No original overwritten on a mismatch, orphan pair, or SHA difference. Prior failed artifacts must be inspected before retry. Do not claim actual image without verified original.
- Same canonical 50 prompts, T01 excluded from native BF16 cohort. Timing/quality results must retain exact precision and hardware distinction; no A100 measured throughput estimate yet.

## Static checks performed (no GPU/model/network run)
All code cells compiled; the prompt ledger matched all 50 actual published canonical prompts; exact49 case IDs T02–T50; T02-only smoke selection; native BF16 fingerprint/unchanged hash test accepted; FP32 dtype, changed hash and T01 cache rejected. Separate precision cohort and original hashes enforced, T02 verification barrier before remaining cases. The new orchestration is not an actual A100 validation. Original checkpoint and inference source unchanged.