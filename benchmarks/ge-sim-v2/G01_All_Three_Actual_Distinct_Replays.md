# GE-Sim V2 G01 — all 3 available distinct official replay scenarios completed

**3/3 official G01 scenario smoke segments; 225 genuine decoded camera PNGs (25 time frames × 3 camera views × 3 distinct episodes).** Each is the original first 25 recorded actions, not a full episode. The publisher supplies three compatible G01 demo bundles, so these three are not relabeled as ten tests. Native G02 ten distinct WorldOracle validation inputs remain verified geometry-only; **0/10 G02 generated** (native BF16 hardware unavailable).

## Exact input and settings

Official G01+OmniPicker merged 2B checkpoint, source revision `508c60f1a737a54ad2aaa974e63489c7f0c1b1a2`, model revision `65bce46a20966507be85e4d33359e5cc3c7d7751`; checkpoint SHA256 `3c0518dae1d7723b8d79ea735a22dd4ff4ff8b956fb04ec95f683b6e99006d47`. All six exact official files verified and actual merged checkpoint load reported no mismatched/missing/unexpected keys. Exact official source and native VAE file integrity checked. Free T4, official explicit FP32, seed42, four video denoise and four pose stages, 384×512 per view, 30 FPS playback. Offload only after both phases, official full-temporal batch/view slicing, no spatial/temporal tiling or frame reduction, no precision change or math-attention fallback.

Original first-frame conditioning images for all three cases (official released inputs, not model outputs; resized only for this contact sheet):

![Exact original conditioning images for all three cases](G01_exact_initial_input_contact.jpg)

Provenance: [official source asset bundles](https://github.com/AgibotTech/GE-Sim-V2/tree/508c60f1a737a54ad2aaa974e63489c7f0c1b1a2/assets); [exact private input archive](https://chatgpt.com/api/library/files/libfile_7d4811deb0008191b7e822368e0daf1d/download); CC BY-NC-SA 4.0; input SHA ledger preserved.

## Actual results

| Case | Exact recorded task (first 25 actions) | Original actions in full episode | Native decoded outputs | Measured timing |
|---|---|---:|---:|---:|
| demo_000 | Pick up the kettle on the table with right arm and pour the water into the cup. | 456 | 75 PNG (25×3) | 356.794s API; 66.543s VAE; 6.347s transformer offload |
| demo_001 | Pick up the facial cleanser on the table. Place the held facial cleanser into the gray square plastic basket on the table. | 299 | 75 PNG (25×3) | V4 internal video denoise 4m31s; pose ~4s; offload 7.009s; separate exact-latent VAE recovery 70.704s |
| demo_002 | Left arm picks up the towel and wipe the stains on the mirror surface clean. | 625 | 75 PNG (25×3) | 354.505s API; 66.593s VAE; 6.198s transformer offload |

Each clip is 0.833s of 30 FPS playback (25 time frames, three views). Demo_000 and demo_002 used official 900s RPC timeout in the final continuous replay; average full bounded API time 355.650s, equivalent to ~0.07029 generated multiview time frames/s, **not real-time**. Demo_001 is separately recovered from exact saved latents after the original 300s timeout, so it is excluded from this timing average. No full-task success or physical/closed-loop score is asserted.

### Demo_000 — kettle and cup

![Actual demo000 three views at frames 0,12,24](demo000_actual_3view_contact.jpg)

[Actual original silent video](demo000_actual_multiview_silent.mp4). Coherent cup/kettle geometry and approaching gripper movement across the early replay; no completed pouring shown or claimed.

### Demo_001 — facial cleanser and basket

![Actual demo001 three views at frames 0,12,24](demo001_actual_3view_contact.jpg)

[Actual original silent video](demo001_actual_multiview_silent.mp4). Table objects and gripper movement remain coherent; no complete transfer claimed. [Exact recover-from-latents report](G01_V4_Actual_Decode_Recovery.md).

### Demo_002 — towel and mirror

![Actual demo002 three views at frames 0,12,24](demo002_actual_3view_contact.jpg)

[Actual original silent video](demo002_actual_multiview_silent.mp4). Sink, mirror, towel and robot gripper remain identifiable as viewpoint approaches towel. No full mirror wiping outcome is established by this 25-action segment.

## Original evidence and reproducibility

- **demo_000:** [47,634,744B full evidence](https://chatgpt.com/api/library/files/libfile_e84a3713ed248191a780626c3e0a7574/download), SHA256 `38d569372d1254d12f938232f6dc60ac4e3fce310b2cc915248e1381a103f3d6`; all 90 manifest entries verified, 75 original PNGs, actual raw API output, pose/latent, exact inputs, MP4 and timing. 
- **demo_001:** [506,909,861B full evidence](https://chatgpt.com/api/library/files/libfile_da51ab6fdd5c8191a6f764eebcfacb68/download), SHA256 `31b4bd54969266c03a22eaa8e8dee026b31cf1d55dd43ed5a5fd554c2d554946`; all 114 manifest entries verified. [Compact original 75 PNGs and silent video](https://chatgpt.com/api/library/files/libfile_1ba841973a788191bbea56bb82f93ea4/download), SHA256 `4fa984fb72ae04bc9177622b5a39814dce7c323ba9bbd13576fec620cec2b092`.
- **demo_002:** [57,475,393B full evidence](https://chatgpt.com/api/library/files/libfile_11aa2a4045388191aa70a3f8ed93838a/download), SHA256 `2263f748376440834d213dade6b49a9ddfcc4e17695a10fc88e0c77d1737c9f5`; all 90 manifest entries verified, 75 original PNGs, actual raw API output, pose/latent, exact inputs, MP4 and timing.

All original evidence is in the authorized ChatGPT Library linked above; repository contains original MP4s and resized inline previews. The [two remaining distinct scenario notebook](GE_Sim_G01_Two_Remaining_Distinct_Scenarios.ipynb) reproduces demo_000 and demo_002 without rerunning demo_001. [Exact latent-based decode-only notebook](https://chatgpt.com/api/library/files/libfile_86d002aec86081919053805c24550c0b/download) recovers demo_001 without repeating denoising.

The learned model outputs above are genuine decoded model evidence rather than procedural scene renders or official example-output clips. No alternative weights, synthetic frames, unverified future scenarios, or invented timings were used. The free GPU session was stopped after verification and durable evidence archive backup.
