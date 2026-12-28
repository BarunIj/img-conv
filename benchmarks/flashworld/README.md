# FlashWorld — 10-scene benchmark preparation and hosted failure evidence

**Status: 0/10 successful generations, 2/10 attempted via official public hosted demo.** No model-produced original SPZ, PLY, video, render or generation time was returned. The remaining eight were not submitted after the service returned the same backend failure twice. The native high-memory notebook is prepared, syntax-checked, and has not completed model inference.

## Exact model and execution routes

- [Official source](https://github.com/imlixinyang/FlashWorld/tree/424db4487de308a39e5137afbe85e7568a96193f) and [official model](https://huggingface.co/imlixinyang/FlashWorld/tree/6a8e88c6f88678ac098e4c82675f0aee555d6e5d): source Apache-2.0, checkpoint CC BY-NC-SA 4.0 (research use; not a commercial deployment authorization).
- Exact checkpoint 20,936,494,840 bytes; SHA256 610a09a11917ae112ea71f2f42291d5c8f11f54ae501ec14a8740f22da2540bd.
- Exact base [Wan2.2-TI2V-5B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers/tree/b8fff7315c768468a5333511427288870b2e9635) includes base transformer, UMT5 encoder, VAE, scheduler and tokenizer. Total required checkpoint+base files 55,137,912,741 bytes (55.138 GB decimal), excluding runtime and output assets. Per-file manifest pins SHA256 for LFS files.
- Native code loads models at FP32 and uses official quantized-linear processor plus BF16 CUDA autocast and BF16 reconstruction. The authors report A800 51GB/8.5s, 30GB/16.6s with T5 offload, 24GB/20s with T5 and transformer-during-VAE offload, and 9GB/~10min with T5+VAE offload. These are **vendor-reported A800 numbers**, not this benchmark.
- T4 (16GB, compute capability 7.5) lacks native BF16. CPU VAE offload alone does not solve precision compatibility or large host initialization and disk. Notebook gates require native BF16, nominal >=24GB VRAM, >=75GiB available host RAM and >=85GiB free disk; conservative resource estimates, not measured requirements.
- Dependencies are pinned to official requirements, including gsplat commit 32f2a54d21c7ecb135320bb02b136b7407ae5712, Diffusers commit 447e8322f76efea55d4769cd67c372edbf0715b8, SPZ commit a4fc69e7948c7152e807e6501d73ddc9c149ce37. Python 3.10–3.12, upstream PyTorch 2.6.0; compatible CUDA toolkit required. Exact checkpoint loading is restricted to weights_only=True, never falls back to executable pickle. Runtime compatibility of this safety change remains untested.
- [Official Spark](https://huggingface.co/spaces/imlixinyang/FlashWorld-Demo-Spark/tree/7db743f20bbbf9136c918267a0beedeff12a9911) public static frontend calls [official Gradio backend](https://huggingface.co/spaces/imlixinyang/FlashWorld-Demo/tree/a5459ccd7d1dcaf9b149119dc731cdd111983dba). Source shows same official checkpoint with FP8 linear processor and SPZ export, opacity threshold 0.00025. Public API accepts camera+prompt JSON and returns SPZ file ID on success. Hosted seed is **uncontrolled** (backend ignores seed), not comparable to native seed42.
- Normal unauthenticated supported generation API returned HTTP/SSE completed responses on F01 and F02 containing identical server-side NVML allocator assertion errors (preserved verbatim under hosted/). No paid access, authentication, alternate quota or GPU launch. No backend benchmark was completed.

## Fixtures and cases

All 10 distinct scenes use native 24 anchor camera poses at 704×480, scalar-first camera quaternions and gentle 12-degree yaw plus lateral/forward movement. Native runner seeds torch, numpy, random to42 each case; hosted backend does not expose seed. RGB images are original self-authored synthetic illustrations generated using PIL, not model outputs. Each case JSON records exact text and camera matrices. Native CLI passes the prompt to the actual model and exports real Gaussian PLY/SPZ, 15fps silent fly-through, 5 decoded views, hashes and timings. The source's interpolated video uses 346 frames; this is expected only, not measured.

| ID | Mode | Scene | Actual result |
|---|---|---|---|
| F01 | text | Tea room | Hosted NVML error |
| F02 | text | Coastal fishing village | Hosted NVML error |
| F03 | text | Mountain observatory | Not run |
| F04 | text | Botanical conservatory | Not run |
| F05 | text | Futuristic transit station | Not run |
| F06 | image+text | Modern sitting room | Not run |
| F07 | image+text | Desert courtyard | Not run |
| F08 | image+text | Forest lake lookout | Not run |
| F09 | image+text | Art gallery | Not run |
| F10 | image+text | Lighthouse waterfront | Not run |

No visual winner, consistency score, timing comparison, or performance claim is possible. The second request's wall time is only service/queue error latency, not model inference. The original input PNGs are preserved in inputs/. See the standalone notebook and fixtures archive for reproduction on suitable hardware.
