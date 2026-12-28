# WorldCam 1.3B experimental T4 — ten distinct short-horizon scene/control scenarios

**Actual complete: 1/10 distinct scenarios, 4 newly generated tail frames, 1 original full previews.** The separate original smoke does not count toward these ten. Each full preview is 37 decoded frames, including 33 retained/reconstructed prior frames; only model-generated tail 33–36 counts. All ten scenes use a 65-frame aligned analytic source guide (not model output). New scene layouts and camera controls diverge immediately at target pose33. This tests progressive short-horizon generation within the 65-frame guide; it does NOT demonstrate continuation beyond all 65 supplied frames, native 50-AR long horizon, long-term memory, or real-time operation.

## Reproducibility

- Exact official WorldCam and Wan2.1 1.3B pinned original weights, tested T4 GPU0 and actual original BF16 CPU UMT5 mmap+strict assignment, both original full 512-token CFG embeddings. Experimental FP16 GPU compute and upstream CPU offload, no alternative model, no quantization, no attention truncation. See [actual smoke](T4_SHORT_HORIZON_SMOKE.md).
- Native output 832×480, seed42, CFG4, 30fps, internal 64-step progressive schedule, one AR rollout, silent. Four actual newly generated tail frames each. Shared exact text context reused because the prompt is identical; exact scenario camera transforms and neutral scene inputs vary.
- Complete [fixture metadata](short10/fixture_manifest.json), [original input renderer](short10/build_ten_short_horizon_neutral_scenes.py), [continuation runner](short10/run_short_horizon_ten.py). All 10 input video, poses, decoded guide PNGs and generated case evidence independently hash-verified as available; incomplete cases never have placeholders presented as outputs.

Exact common prompt:
> An empty peaceful stylized 3D architectural game environment, first-person camera exploring a clean indoor courtyard with geometric teal and ochre sculptures, softly lit walls and tiled floor. Keep architecture, geometry and object appearance stable as the viewpoint changes.

## Case overview

| ID | Scene | Camera control | Target translation 32→36 (x,y,z m) | Yaw° 32→36 | Actual elapsed (s) | New frames | State |
|--|--|--|--|--:|--:|--:|--|
| WC01 | Open gallery | straight forward | (0.0000, 0.0000, 0.3000) | 0.000 | 297.303 | 4 | Actual output |
| WC02 | Narrow sculpture hall | strafe left | (-0.1875, 0.0000, 0.0000) | 0.000 | — | — | Pending |
| WC03 | Wide exhibition aisle | strafe right | (0.1875, 0.0000, 0.0000) | 0.000 | — | — | Pending |
| WC04 | Staggered atrium | gentle left arc | (-0.1125, 0.0000, 0.2000) | -3.125 | — | — | Pending |
| WC05 | Central plinth room | gentle right arc | (0.1125, 0.0000, 0.2000) | 3.125 | — | — | Pending |
| WC06 | Tall pillars | stationary right turn | (0.0000, 0.0000, 0.0000) | 5.625 | — | — | Pending |
| WC07 | Low geometric seats | stationary left turn | (0.0000, 0.0000, 0.0000) | -5.625 | — | — | Pending |
| WC08 | Compact display corridor | rise slowly | (0.0000, -0.0437, 0.1500) | 0.000 | — | — | Pending |
| WC09 | Symmetric installation | lower slightly | (0.0000, 0.0375, 0.1500) | 0.000 | — | — | Pending |
| WC10 | Offset sculpture passage | forward and return | (0.0000, 0.0000, 0.2125) | 1.875 | — | — | Pending |

Mean per completed scenario inference: 297.303 s (excludes shared 264.09s CPU text load/encode and model download). Peak allocated GPU among completed cases: 4.939 GiB. This is decidedly not real-time.

## Actual input / generated output comparisons
The guide images and output PNGs are exact decoded frames from original respective video files. Color centroid offsets are approximate image-space diagnostics, not proof of exact camera trajectory. Guide-vs-output MAE and temporal MAE are illustrative pixel comparisons only, not model-quality scores.

### WC01 — Open gallery, straight forward

Target displacement (m): [0.0, 0.0, 0.3]; target yaw 0.0°. Inference 297.303s, peak 4.939GiB.

| Exact guide frame 33 | Actual generated frame 33 |
|--|--|
| ![guide 33](short10/WC01/guide_input_033.png) | ![generated 33](short10/WC01/new_generated_033.png) |
| **Exact guide frame 36** | **Actual generated frame 36** |
| ![guide 36](short10/WC01/guide_input_036.png) | ![generated 36](short10/WC01/new_generated_036.png) |

All four actual tail PNGs: [33](short10/WC01/new_generated_033.png), [34](short10/WC01/new_generated_034.png), [35](short10/WC01/new_generated_035.png), [36](short10/WC01/new_generated_036.png). [Original source MP4](short10/WC01/WC01_conditioning.mp4) · [full original 37-frame model preview](short10/WC01/output.mp4) · [four-frame generated-only preview](short10/WC01/generated_tail_4_frames_preview.mp4) · [exact metadata/pose hashes and metrics](short10/WC01/result.json).

Guide-vs-output MAE frames 33–36 (8-bit RGB) 2.76, 2.64, 2.67, 3.01; temporal 33→36 MAE generated 4.99, guide 4.05.
- Teal guide centroid motion (-5.4, +0.3) px; generated (-8.1, +0.2) px.
- Ochre guide centroid motion (+3.3, +0.9) px; generated (+3.6, +1.1) px.

Visual observation: The teal left block and ochre right block visibly grow apart under the forward target. Correct motion signs: teal centroid left (guide −5.35 px, generated −8.11 px); ochre right (guide +3.31 px, generated +3.60 px). Geometry and color are strongly preserved, with slight floor-grid softening and minor wall/column edge drift. New output is not byte-identical to guide; average guide MAE ~2.77/255.

## Caveats
Full 50-AR native H100 quality/long horizon remains untested. The four-frame output preview is only ~0.13s at 30fps; the 65-frame original guide contains those target poses. Original source imagery was authored from analytic neutral geometry and not extracted from WorldCam's upstream assets. Actual output frames undergo visual review before publication.
