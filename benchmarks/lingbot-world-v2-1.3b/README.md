# LingBot-World-v2 1.3B causal-fast — 10 actual GPU video tests

**10/10 completed, exit code 0.** Every silent MP4 independently decoded/probed, exact input image and camera array hashes checked against canonical ledger, and original SHA-256 checked. Outputs are 832×464 (the official 480×832 area path floors latent dimensions to the model’s stride), each 21 frames at 16 FPS, 1.3125 seconds. Total 210 generated frames and 13.125 seconds of playback. No reused outputs, interpolation, audio, or other generator.

| System | Actual measured configuration |
|---|---|
| Official model / code | [1.3B causal-fast pinned weights](https://huggingface.co/robbyant/lingbot-world-v2-1.3b-causal-fast/tree/7e36a5f919f86cb4255cc9bfc30adb44963fbde1), [source 1895d300](https://github.com/Robbyant/lingbot-world-v2/tree/1895d300d8ac936401689b26389f51cbd36530eb); CC BY-NC-SA 4.0, research-only |
| Actual DiT | 1,709,502,016 parameters including camera modules, 1,071 official FP32 tensors (advertised 1.3B class); loaded FP16 plus FP32 time/projection/head/affine norm, strict no missing or extra keys |
| Shared assets | Official 14B release used **only** for 11.362 GB umT5-XXL text encoder, 0.508GB Wan2.1 VAE, tokenizer; no 14B DiT |
| Download | 18,729,186,304 bytes (18.729GB), 13 exact files, SHA-256 or Git blob verified |
| Hardware | One Tesla T4 GPU0 used from T4×2 runtime; 15,636,037,632 bytes GPU capacity, Torch2.11.0+cu130; no native BF16/FlashAttention2, equivalent complete-KV SDPA query chunks; CPU BF16 T5 contexts precomputed and encoder released, FP32 VAE |
| Settings | Seed42, 4 denoise steps/chunk, 2 causal chunks of 3 latent frames; timestep indices [0,250,500,750], shift5, global cache six latent frames. No cache eviction tested |
| Setup | 264.941s download and SHA verification, 146.675s model load and all ten T5 context encodings |
| Inference | 81.496s mean per clip, range 81.185–82.276s; total 814.957s, excludes setup and encoding MP4/save |
| Actual generation throughput | 0.2577 generated frames/s, 62.09× slower than 16fps playback |
| GPU peak allocated | 9,546,758,144 bytes (8.891 GiB); host peak RAM not instrumented |

**This is not real-time.** 16fps describes playback, not generation. Camera actions are an offline, prerecorded OpenCV pose replay or fixed pose sequence; the implementation reads poses.npy/intrinsics.npy, not live keys or independent event controls. Text-only events are prompt constraints. Six latent frames do not test long-horizon consistency or 18-latent-frame window eviction. The experimental compatibility path is distinct from the upstream 4-GPU BF16 benchmark. See [compatibility](compatibility.md), [all original case inputs](fixtures/cases.json), [run settings](evidence/run_metadata.json), [weight manifest](evidence/verified_weights.json), [completion](evidence/completion.json), [reproduction notebook](LingBot_World_V2_1p3B_Kaggle_Run_All.ipynb) and [runner](runner.py).

## Visual review

Single-reviewer representative decoded frame contact sheets (frames 0,5,10,15,20; full original MP4s linked). Scales 0=failed, 1=partial/ambiguous, 2=clear in reviewed frames. Input fidelity judges identifiable scene, geometry examines short-clip spatial structure, camera control means plausible visible direction not metrical accuracy, temporal consistency scores sampled-frame coherence only (does not guarantee no full-rate flicker), prompt event/scene includes requested visible events when explicit. This is descriptive, not blinded or population-level quality. Adjacent-frame RGB MAE is motion/change diagnostic, not a quality score.

| Case | Action | Inference s | Frame MAE | Fidelity | Geometry | Camera | Temporal | Prompt | Original |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| W01 | official camera first 21 frames | 82.276 | 9.561 | 2 | 2 | 2 | 2 | 2 | [MP4](evidence/W01/original.mp4) |
| W02 | forward dolly | 82.083 | 13.223 | 2 | 2 | 2 | 1 | 2 | [MP4](evidence/W02/original.mp4) |
| W03 | tilt up | 81.471 | 2.175 | 2 | 2 | 1 | 2 | 1 | [MP4](evidence/W03/original.mp4) |
| W04 | pan left | 81.185 | 13.297 | 2 | 1 | 2 | 1 | 2 | [MP4](evidence/W04/original.mp4) |
| W05 | forward + yaw right | 81.211 | 11.790 | 2 | 2 | 2 | 2 | 2 | [MP4](evidence/W05/original.mp4) |
| W06 | pan right | 81.251 | 11.837 | 2 | 2 | 2 | 2 | 1 | [MP4](evidence/W06/original.mp4) |
| W07 | strafe right | 81.470 | 10.009 | 2 | 2 | 2 | 2 | 2 | [MP4](evidence/W07/original.mp4) |
| W08 | tilt down | 81.331 | 4.192 | 2 | 2 | 1 | 2 | 2 | [MP4](evidence/W08/original.mp4) |
| W09 | static camera + scene event | 81.340 | 1.729 | 2 | 2 | 2 | 2 | 1 | [MP4](evidence/W09/original.mp4) |
| W10 | forward-left dolly | 81.338 | 16.878 | 2 | 1 | 2 | 1 | 1 | [MP4](evidence/W10/original.mp4) |

Rubric averages (out of 2): input fidelity 2.00, geometry 1.80, camera control 1.80, temporal sample consistency 1.70, prompt event or scene 1.60.

## Exact references and all ten outputs

### W01 — official camera first 21 frames

**Exact prompt:** A serene lakeside scene with a lone tree standing in calm water, surrounded by distant snow-capped mountains under a bright blue sky with drifting white clouds — gentle ripples reflect the tree and sky, creating a tranquil, meditative atmosphere.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W01/input.jpg" width="280" alt="W01 exact input"> | ![W01 contact sheet](evidence/W01/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W01/original.mp4) · [Full metadata](evidence/W01/result.json) · [Pose array](fixtures/W01/poses.npy) · [Intrinsics](fixtures/W01/intrinsics.npy) · SHA-256 `89e12db67d2e85c78c23755a205945236d1554dc76119f4d3f398be4d6b1234e`

**Visual assessment:** Tree silhouette and mountain shoreline remain recognizable; slight view shift and rippled water reflection. Official pose replay looks plausible, not metrically assessed.

### W02 — forward dolly

**Exact prompt:** A realistic city street. The camera walks smoothly forward down the road, preserving the buildings and traffic layout.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W02/input.jpg" width="280" alt="W02 exact input"> | ![W02 contact sheet](evidence/W02/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W02/original.mp4) · [Full metadata](evidence/W02/result.json) · [Pose array](fixtures/W02/poses.npy) · [Intrinsics](fixtures/W02/intrinsics.npy) · SHA-256 `615bcf71ee87d232bd64a05f0897972f6ac57f312975554cfe23e856db818a4e`

**Visual assessment:** Street geometry and road vanishing point remain coherent; nearby parked car enlarges and side features move as camera advances. Some small changes to pedestrian and car details across frames.

### W03 — tilt up

**Exact prompt:** A clear alpine landscape. The camera gently tilts upward toward the rocky mountain peaks as clouds drift slowly.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W03/input.jpg" width="280" alt="W03 exact input"> | ![W03 contact sheet](evidence/W03/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W03/original.mp4) · [Full metadata](evidence/W03/result.json) · [Pose array](fixtures/W03/poses.npy) · [Intrinsics](fixtures/W03/intrinsics.npy) · SHA-256 `4b97b822683c311ac2f5bb97a8d57285d2fda4f2c2f7b93b7df04543a78d82f6`

**Visual assessment:** Mountains and cloud palette remain very stable, with subtle shift. Requested upward tilt and drifting clouds are too small to confidently confirm from representative frames.

### W04 — pan left

**Exact prompt:** A warm cozy coffee shop. The camera slowly pans to the left across tables and the counter; people remain naturally seated.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W04/input.jpg" width="280" alt="W04 exact input"> | ![W04 contact sheet](evidence/W04/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W04/original.mp4) · [Full metadata](evidence/W04/result.json) · [Pose array](fixtures/W04/poses.npy) · [Intrinsics](fixtures/W04/intrinsics.npy) · SHA-256 `5b91a573a36bfd02d2e436305a85ace5fc65cad61cc81f71e4ae91d874557b23`

**Visual assessment:** Seated subjects and counter stay recognizable with lateral view shift consistent with left pan, though faces and hands subtly change; no exact identity tracking.

### W05 — forward + yaw right

**Exact prompt:** An empty wooden library with sweeping staircases. The camera glides forward slightly while preserving the architectural geometry.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W05/input.jpg" width="280" alt="W05 exact input"> | ![W05 contact sheet](evidence/W05/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W05/original.mp4) · [Full metadata](evidence/W05/result.json) · [Pose array](fixtures/W05/poses.npy) · [Intrinsics](fixtures/W05/intrinsics.npy) · SHA-256 `85c2abb8563777a95c04e62c7dc26715b27735719b41a2805dbaff4a4f2b6733`

**Visual assessment:** Staircase and bookshelves stay coherent while central stair moves relative to frame and right side parallax emerges, consistent with forward/right-yaw request.

### W06 — pan right

**Exact prompt:** A watercolor Japanese garden with red bridge, koi pond and cherry blossoms. A few petals drift as the camera gently pans right.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W06/input.jpg" width="280" alt="W06 exact input"> | ![W06 contact sheet](evidence/W06/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W06/original.mp4) · [Full metadata](evidence/W06/result.json) · [Pose array](fixtures/W06/poses.npy) · [Intrinsics](fixtures/W06/intrinsics.npy) · SHA-256 `7854eeab1d6ae4c2921251860867d4d00d114e7952e8bf1ec2d1c6b6626218f2`

**Visual assessment:** Red bridge and watercolor style stable, background shifts laterally as requested. Individual drifting petals difficult to distinguish; event adherence partial.

### W07 — strafe right

**Exact prompt:** A futuristic glass greenhouse among desert dunes. The viewpoint slowly moves right sideways, revealing parallax in the greenhouse and dunes.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W07/input.jpg" width="280" alt="W07 exact input"> | ![W07 contact sheet](evidence/W07/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W07/original.mp4) · [Full metadata](evidence/W07/result.json) · [Pose array](fixtures/W07/poses.npy) · [Intrinsics](fixtures/W07/intrinsics.npy) · SHA-256 `849a80cdf231e3d4321dd49259758b689118f886c8e8d8239d37a8f97ecc414a`

**Visual assessment:** Greenhouse structure and dunes remain consistent with sidewise parallax; viewed panels shift relative to nearer dunes.

### W08 — tilt down

**Exact prompt:** An underwater coral reef with a sea turtle and colorful fish. The turtle swims slowly while the camera tilts down slightly.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W08/input.jpg" width="280" alt="W08 exact input"> | ![W08 contact sheet](evidence/W08/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W08/original.mp4) · [Full metadata](evidence/W08/result.json) · [Pose array](fixtures/W08/poses.npy) · [Intrinsics](fixtures/W08/intrinsics.npy) · SHA-256 `94fccee490d384dc9ffb40362a7d3c9562018b44a12dba8fa2eb9afb08907d54`

**Visual assessment:** Sea turtle and colorful reef persist, turtle shifts with slight apparent swimming; down tilt is not unambiguously visible independently of subject movement.

### W09 — static camera + scene event

**Exact prompt:** Two astronauts on a rocky moon beneath a pale planet. The camera stays still while the astronauts walk gently forward.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W09/input.jpg" width="280" alt="W09 exact input"> | ![W09 contact sheet](evidence/W09/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W09/original.mp4) · [Full metadata](evidence/W09/result.json) · [Pose array](fixtures/W09/poses.npy) · [Intrinsics](fixtures/W09/intrinsics.npy) · SHA-256 `8edd4e8f0cff71f9fbc14675595483f29c3dfbb8805ff3ec45b2f16c80cabd73`

**Visual assessment:** Camera and lunar horizon stay almost fixed, two astronauts persist and shift posture slightly. Clear forward walking is weak; nearly static clip.

### W10 — forward-left dolly

**Exact prompt:** A neon-lit city crossing at night with wet pavement. A light rain continues as the camera slowly tracks forward and left.

| Exact input reference | Original decoded frames (0,5,10,15,20) |
|---|---|
| <img src="fixtures/W10/input.jpg" width="280" alt="W10 exact input"> | ![W10 contact sheet](evidence/W10/contact_sheet.jpg) |

**Original video:** [Download unaltered MP4](evidence/W10/original.mp4) · [Full metadata](evidence/W10/result.json) · [Pose array](fixtures/W10/poses.npy) · [Intrinsics](fixtures/W10/intrinsics.npy) · SHA-256 `d50a12b43211aadf7710f251d648811b27c4bd3454c254f7e8f008ab03c9a36c`

**Visual assessment:** Neon crossing retains wet pavement and recognizable building positions, pedestrians and car positions shift with motion. Small crowd details and sign glyphs evolve; falling rain not clearly resolved.

## Conclusion

The official causal-fast model can produce valid short coherent world-motion clips on a single T4 with explicit precision/attention compatibility substitutions. Best examples were the stable lake, walking street, library and greenhouse viewpoints. Camera tilt and subtle character/text events were less reliably visible. At this configuration, about 81.5 seconds to create 1.31 seconds of video makes it impractical for real-time interactive deployment. Native BF16, longer clips, live controls and a faster system must be separately tested before making claims; the short T4 benchmark is complete.
