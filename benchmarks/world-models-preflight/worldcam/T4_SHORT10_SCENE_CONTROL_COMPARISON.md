# WorldCam 1.3B experimental T4 — ten distinct short-horizon scene/control scenarios

**Actual complete: 6/10 distinct scenarios, 24 newly generated tail frames, 6 original full previews.** The separate original smoke does not count toward these ten. Each full preview is 37 decoded frames, including 33 retained/reconstructed prior frames; only model-generated tail 33–36 counts. All ten scenes use a 65-frame aligned analytic source guide (not model output). New scene layouts and camera controls diverge immediately at target pose33. This tests progressive short-horizon generation within the 65-frame guide; it does NOT demonstrate continuation beyond all 65 supplied frames, native 50-AR long horizon, long-term memory, or real-time operation.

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
| WC02 | Narrow sculpture hall | strafe left | (-0.1875, 0.0000, 0.0000) | 0.000 | 307.271 | 4 | Actual output |
| WC03 | Wide exhibition aisle | strafe right | (0.1875, 0.0000, 0.0000) | 0.000 | 307.744 | 4 | Actual output |
| WC04 | Staggered atrium | gentle left arc | (-0.1125, 0.0000, 0.2000) | -3.125 | 306.528 | 4 | Actual output |
| WC05 | Central plinth room | gentle right arc | (0.1125, 0.0000, 0.2000) | 3.125 | 308.564 | 4 | Actual output |
| WC06 | Tall pillars | stationary right turn | (0.0000, 0.0000, 0.0000) | 5.625 | 307.024 | 4 | Actual output |
| WC07 | Low geometric seats | stationary left turn | (0.0000, 0.0000, 0.0000) | -5.625 | — | — | Pending |
| WC08 | Compact display corridor | rise slowly | (0.0000, -0.0437, 0.1500) | 0.000 | — | — | Pending |
| WC09 | Symmetric installation | lower slightly | (0.0000, 0.0375, 0.1500) | 0.000 | — | — | Pending |
| WC10 | Offset sculpture passage | forward and return | (0.0000, 0.0000, 0.2125) | 1.875 | — | — | Pending |

Mean per completed scenario inference: 305.739 s (excludes shared 264.09s CPU text load/encode and model download). Peak allocated GPU among completed cases: 4.942 GiB. This is decidedly not real-time.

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

### WC02 — Narrow sculpture hall, strafe left

Target displacement (m): [-0.1875, 0.0, 0.0]; target yaw 0.0°. Inference 307.271s, peak 4.941GiB.

| Exact guide frame 33 | Actual generated frame 33 |
|--|--|
| ![guide 33](short10/WC02/guide_input_033.png) | ![generated 33](short10/WC02/new_generated_033.png) |
| **Exact guide frame 36** | **Actual generated frame 36** |
| ![guide 36](short10/WC02/guide_input_036.png) | ![generated 36](short10/WC02/new_generated_036.png) |

All four actual tail PNGs: [33](short10/WC02/new_generated_033.png), [34](short10/WC02/new_generated_034.png), [35](short10/WC02/new_generated_035.png), [36](short10/WC02/new_generated_036.png). [Original source MP4](short10/WC02/WC02_conditioning.mp4) · [full original 37-frame model preview](short10/WC02/output.mp4) · [four-frame generated-only preview](short10/WC02/generated_tail_4_frames_preview.mp4) · [exact metadata/pose hashes and metrics](short10/WC02/result.json).

Guide-vs-output MAE frames 33–36 (8-bit RGB) 2.94, 2.79, 2.77, 2.81; temporal 33→36 MAE generated 5.77, guide 4.98.
- Teal guide centroid motion (+11.1, -0.2) px; generated (+11.2, +0.2) px.
- Ochre guide centroid motion (+5.2, -0.0) px; generated (+4.5, +0.6) px.

Visual observation: Tan narrow hall and enlarged teal block are distinctly different from WC01. Left strafe shifts both foreground sculptures right as intended; teal guide +11.06 px vs generated +11.17 px, ochre guide +5.18 px vs generated +4.53 px. Large left teal sculpture geometry is retained; walls/floor seams are subtly softened, floor tile alignment mildly wobbly. No extra person/object. Actual output follows short guide control convincingly, not a long-horizon claim.

### WC03 — Wide exhibition aisle, strafe right

Target displacement (m): [0.1875, 0.0, 0.0]; target yaw 0.0°. Inference 307.744s, peak 4.940GiB.

| Exact guide frame 33 | Actual generated frame 33 |
|--|--|
| ![guide 33](short10/WC03/guide_input_033.png) | ![generated 33](short10/WC03/new_generated_033.png) |
| **Exact guide frame 36** | **Actual generated frame 36** |
| ![guide 36](short10/WC03/guide_input_036.png) | ![generated 36](short10/WC03/new_generated_036.png) |

All four actual tail PNGs: [33](short10/WC03/new_generated_033.png), [34](short10/WC03/new_generated_034.png), [35](short10/WC03/new_generated_035.png), [36](short10/WC03/new_generated_036.png). [Original source MP4](short10/WC03/WC03_conditioning.mp4) · [full original 37-frame model preview](short10/WC03/output.mp4) · [four-frame generated-only preview](short10/WC03/generated_tail_4_frames_preview.mp4) · [exact metadata/pose hashes and metrics](short10/WC03/result.json).

Guide-vs-output MAE frames 33–36 (8-bit RGB) 2.71, 2.54, 2.47, 2.64; temporal 33→36 MAE generated 5.10, guide 4.25.
- Teal guide centroid motion (-2.8, -0.1) px; generated (-6.6, +0.0) px.
- Ochre guide centroid motion (-6.0, -0.0) px; generated (-5.9, -0.1) px.

Visual observation: Cool blue wide aisle and smaller teal/fatter ochre sculptures clearly differ from WC02. Right strafe shifts both left as intended (teal detected motion guide −2.81px, generated −6.62px; ochre −6.01px, generated −5.89px). Teal cyan-band threshold includes some wall pixels, so its magnitude is approximate; visually both blocks and floor vanishing point move left. Strong shape/color preservation with mild jagged floor detail and seam smoothing.

### WC04 — Staggered atrium, gentle left arc

Target displacement (m): [-0.1125, 0.0, 0.2]; target yaw -3.125°. Inference 306.528s, peak 4.940GiB.

| Exact guide frame 33 | Actual generated frame 33 |
|--|--|
| ![guide 33](short10/WC04/guide_input_033.png) | ![generated 33](short10/WC04/new_generated_033.png) |
| **Exact guide frame 36** | **Actual generated frame 36** |
| ![guide 36](short10/WC04/guide_input_036.png) | ![generated 36](short10/WC04/new_generated_036.png) |

All four actual tail PNGs: [33](short10/WC04/new_generated_033.png), [34](short10/WC04/new_generated_034.png), [35](short10/WC04/new_generated_035.png), [36](short10/WC04/new_generated_036.png). [Original source MP4](short10/WC04/WC04_conditioning.mp4) · [full original 37-frame model preview](short10/WC04/output.mp4) · [four-frame generated-only preview](short10/WC04/generated_tail_4_frames_preview.mp4) · [exact metadata/pose hashes and metrics](short10/WC04/result.json).

Guide-vs-output MAE frames 33–36 (8-bit RGB) 3.50, 3.31, 3.20, 3.36; temporal 33→36 MAE generated 9.83, guide 9.42.
- Teal guide centroid motion (+10.8, +0.1) px; generated (+10.5, -0.3) px.
- Ochre guide centroid motion (+26.0, +2.4) px; generated (+26.5, +2.8) px.

Visual observation: Staggered pale-green/cream atrium with forward-left arc and yaw produces discernible rightward motion. Teal guide +10.84 px, generated +10.54 px; ochre guide +26.02 px, generated +26.50 px. Target perspective follows closely with correct rightward camera-relative motion, preserved staggered sculpture sizes, slight tile-grid texture drift and softened wall edges. No harmful or unwanted salient object.

### WC05 — Central plinth room, gentle right arc

Target displacement (m): [0.1125, 0.0, 0.2]; target yaw 3.125°. Inference 308.564s, peak 4.942GiB.

| Exact guide frame 33 | Actual generated frame 33 |
|--|--|
| ![guide 33](short10/WC05/guide_input_033.png) | ![generated 33](short10/WC05/new_generated_033.png) |
| **Exact guide frame 36** | **Actual generated frame 36** |
| ![guide 36](short10/WC05/guide_input_036.png) | ![generated 36](short10/WC05/new_generated_036.png) |

All four actual tail PNGs: [33](short10/WC05/new_generated_033.png), [34](short10/WC05/new_generated_034.png), [35](short10/WC05/new_generated_035.png), [36](short10/WC05/new_generated_036.png). [Original source MP4](short10/WC05/WC05_conditioning.mp4) · [full original 37-frame model preview](short10/WC05/output.mp4) · [four-frame generated-only preview](short10/WC05/generated_tail_4_frames_preview.mp4) · [exact metadata/pose hashes and metrics](short10/WC05/result.json).

Guide-vs-output MAE frames 33–36 (8-bit RGB) 3.32, 3.22, 3.02, 3.20; temporal 33→36 MAE generated 10.13, guide 9.68.
- Teal guide centroid motion (-44.9, +7.4) px; generated (-46.2, +7.6) px.
- Ochre guide centroid motion (-15.9, +0.8) px; generated (-16.1, +0.2) px.

Visual observation: Distinct green plinth room with close broad teal block and taller ochre statue. Right arc gives strong leftward shift and foreground parallax: teal guide −44.92px, generated −46.25px; ochre guide −15.93px, generated −16.08px. Block faces and relative placement remain coherent, floor seams slightly wavy/soft. Strong qualitative short control tracking; no extra salient subject.

### WC06 — Tall pillars, stationary right turn

Target displacement (m): [0.0, 0.0, 0.0]; target yaw 5.625°. Inference 307.024s, peak 4.938GiB.

| Exact guide frame 33 | Actual generated frame 33 |
|--|--|
| ![guide 33](short10/WC06/guide_input_033.png) | ![generated 33](short10/WC06/new_generated_033.png) |
| **Exact guide frame 36** | **Actual generated frame 36** |
| ![guide 36](short10/WC06/guide_input_036.png) | ![generated 36](short10/WC06/new_generated_036.png) |

All four actual tail PNGs: [33](short10/WC06/new_generated_033.png), [34](short10/WC06/new_generated_034.png), [35](short10/WC06/new_generated_035.png), [36](short10/WC06/new_generated_036.png). [Original source MP4](short10/WC06/WC06_conditioning.mp4) · [full original 37-frame model preview](short10/WC06/output.mp4) · [four-frame generated-only preview](short10/WC06/generated_tail_4_frames_preview.mp4) · [exact metadata/pose hashes and metrics](short10/WC06/result.json).

Guide-vs-output MAE frames 33–36 (8-bit RGB) 3.40, 3.49, 3.33, 3.62; temporal 33→36 MAE generated 14.14, guide 13.93.
- Teal guide centroid motion (-41.0, +0.1) px; generated (-42.3, -0.5) px.
- Ochre guide centroid motion (-26.0, -0.7) px; generated (-26.1, -0.9) px.

Visual observation: Lavender tall-pillared gallery, stationary right yaw (+5.625°) rather than translation; perspective/vanishing point and both sculptures shift left. Teal guide −41.02 px, generated −42.28px; ochre guide −25.96px, generated −26.07px. Very close short camera rotation, no displacement of static geometry beyond perspective; subtle floor grid artifacts and column softness. No extraneous objects.

## Caveats
Full 50-AR native H100 quality/long horizon remains untested. The four-frame output preview is only ~0.13s at 30fps; the 65-frame original guide contains those target poses. Original source imagery was authored from analytic neutral geometry and not extracted from WorldCam's upstream assets. Actual output frames undergo visual review before publication.
