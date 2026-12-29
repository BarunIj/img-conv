# Direct3D-V3 1.1 albedo benchmark: preflight blocked (0/10 model outputs)

## Release verification

- Official [DreamTechAI repository](https://github.com/DreamTechAI/Direct3D-V3/tree/9e5dbb7604f8e641735939c6b53a68f8d451c610), [model release](https://huggingface.co/wushuang98/Direct3D-V3-1.1/tree/f0054d67677fdc33b627d7420092ea44764421fa), paper DOI `10.1145/3842524`, albedo released December 24, 2026.
- All three geometry stages and optional albedo constitute 24.9 GB repository. Albedo-only actual checkpoint `texture_transformers_1024/model.safetensors` 6,291,460,884 bytes, SHA `eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493`.
- Required official gated [Meta DINOv3 ViT-H/16+](https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m) revision `c807c9eeea853df70aec4069e6f56b28ddc82acc`, model 3,362,432,800 bytes, SHA `3e1d4d18b9bfa9f28fad8e9de6a783f1313532d3460efa4cd0b12521d81d1a4d`. User must approve model access using the account associated with masked Kaggle secret `HF_Token`. No unofficial mirrored encoder used.
- Native official demo: Python 3.12, Torch 2.14.1, CUDA 13.0, C++20, FlashAttention2, native BF16. MIT source/weights, gated DINOv3 separate license, nvdiffrast separate NVIDIA license. Texture-only skips Qwen and VecShape.
- Official source accepts FP16 but calls `flash_attn.flash_attn_varlen_kvpacked_func`, `flash_attn.flash_attn_varlen_qkvpacked_func` and `flash_attn.flash_attn_qkvpacked_func` directly. No native Torch SDPA fallback. [Upstream FA2](https://github.com/Dao-AILab/flash-attention#nvidia-cuda-support) excludes Turing T4; its separately linked Turing implementation is not the pinned upstream dependency.

## Cases (original synthetic inputs, not model results)

All inputs are generated assets built from geometric Blender primitives, RGBA512 reference rendering of the same exact untextured OBJ geometry. Camera and SHA per case in fixture manifest. Each planned texture test uses native 1024³ voxel grid, 2048² UV albedo, 15 steps, CFG2, shift2, seed42. Raw GLB, original baseColorTexture PNG, front/back unlit display renders, mesh alignment checks and timing are recorded by the notebook after inference succeeds. The reference mesh is **not** model-generated geometry.

| Case | Category | Status |
|---|---|---|
| A01 | Ceramic mug | Fixture verified; not inferred |
| A02 | Sneaker | Fixture verified; not inferred |
| A03 | Wooden chair | Experimental runtime gate failed before model load |
| A04 | Potted plant | Fixture verified; not inferred |
| A05 | Toy robot | Fixture verified; not inferred |
| A06 | Toy vehicle | Fixture verified; not inferred |
| A07 | Fruit | Fixture verified; not inferred |
| A08 | Animal figurine | Fixture verified; not inferred |
| A09 | Travel bag | Fixture verified; not inferred |
| A10 | Stone sculpture | Fixture verified; not inferred |

## Experimental T4 FP16 route

A source-scoped adapter replaces only the three packed self/cross-attention FlashAttention calls with equivalent noncausal zero-dropout Torch SDPA using full-key softmax and bounded query chunking. This is not an upstream-official T4 path. CPU dense-reference tests verify actual head shape 16×96 and packed/varlen layouts: maximum absolute difference FP32 1.073e-6, FP16 0.001108. Explicit unsupported arguments are rejected. GPU adapter and CUDA texture extension are not yet tested because initialization stopped at gate. No hidden resolution reduction or fallback texture. The albedo path lacks the geometry-only max-tokens setting.

## Original fixture thumbnails

![Ten original synthetic input references, not model-generated outputs](original_fixture_contact_sheet.jpg)

Exact fixture hashes, camera positions, triangle counts, and category descriptions: [fixture manifest](fixtures/cases.json). The original mesh and color-reference files are in the user-owned [private Kaggle dataset](https://www.kaggle.com/datasets/rejoansardardd/direct3d-albedo-10-original-input-fixtures). For recreation, run Blender 4.3.2 CPU with `blender -b -t 4 --python make_fixtures.py -- /absolute/path/to/fixtures`; render bytes can vary with software/hardware, so use the mounted original dataset for exact comparisons.

## Reproduction sources

- [Official native BF16 10-case source](Direct3D_V3_1_1_Official_Albedo10_Native.ipynb). Requires a supported Ampere-or-newer GPU and exact documented toolchain.
- [Experimental T4 FP16 one-case source](Direct3D_V3_1_1_Experimental_T4_Albedo_Smoke.ipynb). Verified numerical adapter ([source](t4_sdpa_adapter.py), [tests](test_t4_sdpa_adapter.py)); model inference not yet verified.
- [Fixture generator](make_fixtures.py); [actual Kaggle gate failure evidence](Direct3D_Albedo_T4_Gate403_Actual_Evidence.zip).

After authorization, attach the private exact fixture dataset, enable Internet and the masked `HF_Token` secret, select a supported GPU for the chosen notebook and use interactive Run All. Do not substitute other weights or change the voxel grid; keep the two hardware paths separately labeled.

## Real Kaggle run evidence

[Experimental smoke notebook](https://www.kaggle.com/code/rejoansardardd/direct3d-v3-1-1-experimental-t4-albedo-smoke/edit) interactive Run All, actual Tesla T4 sm75 14.562 GiB VRAM, Torch2.11.0+cu130 Python3.13.16. Private 10-fixture input verified at runtime. Authenticated official DINOv3 gate returned `GatedRepoError` HTTP403. No installation/build, checkpoint download, inference, or image/GLB result. GPU released after failure evidence verification. Failure ZIP SHA `7668217a3c7ca118c7203baafbe6f92c8ca2aa142920a54745a51b84f3f7ad84`.

Native source backup SHA `4e1149627d5971e9d89583938afa423de252f300eb59eb2f1785ed7d1bdd5e04`; experimental source SHA `8b806d8088321bb532166ee913ae689a03f3bdb35885801c3ebad005121b95a6`; fixtures archive SHA `1db132bb8e5a409f7ed5d146ff720075b31ba544a7e1074dbac09c5418350e27`; fixture manifest SHA `51866927122f616a93a3d16a88452f83a4234e48158cf19b01794add7e9d41a5`.

The only appropriate next step is approval of official Meta checkpoint access, then one experimental smoke when Kaggle GPU becomes free. If compile or inference genuinely fails, retain diagnostic evidence. The full ten-case native benchmark remains unrun, not a completion claim.
