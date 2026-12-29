# Pruna DWD FLUX.2 Klein 4B — official Comfy FP16 T4 benchmark

**50/50 actual original 1024×1024 PNGs**, exact same 50 canonical prompts, seed42, 4 steps, CFG1. [Five-way comparison with all originals](../GENERATION_COMPARISON.md). DWD text-to-image only, reference image editing/inpainting unsupported by official node; 30 editing tests N/A. The original Diffusers implementation requires BF16 and was not changed; this successful execution uses official alternate Comfy implementation. No VAE. Each of 50 distinct output hashes and history completion, all head FP16 CUDA input/output tensors and finite FP32 image audited. No substitute model.

- [Official DWD Comfy checkpoint](https://huggingface.co/PrunaAI/P-Flux-2-Klein-4B-DWD-Comfy/tree/60af9b031a3240049f3d9fc280db451893696ebd); [native Diffusers reference](https://huggingface.co/PrunaAI/P-Flux-2-Klein-4B-DWD/tree/422a06d2e52a4373ba459d4f430ce55fe1d48836).
- [ComfyUI pinned](https://github.com/comfyanonymous/ComfyUI/tree/a277b5bf213e8a44fa34817b7770b54f86ef4cea) v0.46.0; [checkpoint manifest](reproduction/manifest.json), [official workflow](reproduction/official_workflow.json), [audit instrumentation](reproduction/benchmark_audit.py), [runner](reproduction/runner.py), [notebook](DWD_Executed_Kaggle_Final.ipynb).
- Original BF16 stored files, SHA256 validated by preflight, 16,897,885,416 bytes total: transformer 7,751,105,712 B; Qwen3 4B encoder 8,044,982,048 B; DWD head 1,101,797,656 B. All exact upstream assets, Apache-2.0. Runtime FP16 UNet and encoder with manual_cast head, PyTorch SDPA, CPU offloading; output FP32 Oklab decode.
- Tesla T4 cuda:0 (T4x2 Kaggle session; second GPU unused), native BF16 false, PyTorch2.11.0+cu130, CUDA total 15.636GB, free15.526GB at preflight, host free31.49GB. Exact kernel peak not measured.
- Per-case audit head tensor [1,4096,3072] CUDA FP16 -> [1,4096,768] FP16, final [1,1024,1024,3] FP32 and finite. [Raw audit](audit.jsonl), [runtime](run_metadata.json), [preflight](preflight.json), [completion](completion.json), [Comfy log](comfy.log), [cases](cases.json), [history](history).
- Cold T01 67.335656s; all 50 mean28.235623s; warm mean27.437663s; observed range27.048915–67.335656s. Timing is API submission-to-completion, not pure denoising. Log confirms successful output from each case.
- [Kaggle source run](https://www.kaggle.com/code/rejoansardardd/pruna-dwd-klein-4b-official-comfy-t4-50/edit). UI disconnected then recovered intact 50-case checkpoint; no restart. Notebook download has stale displayed cell logs after reconnect; evidence JSON/history/log files are authoritative. GPU stopped after archive collection.
- Evidence ZIP SHA256 e15e5e244d938b7e1593152d0de0c6a67f8fb3b655c72ea7006fbdcc7dba1c40, 76,370,809 bytes; original archive backed up separately.

## Exact case table

| ID | Original | Measured seconds | SHA256 | Visual preference |
|---|---|---:|---|---|
| T01 | [PNG](outputs/T01.png) · [record](results/T01.json) | 67.336 | `e9b57de704c8974e6799eb0d5fb762cf26c1a4cd885077acd96f3342bb6deec4` | Tie |
| T02 | [PNG](outputs/T02.png) · [record](results/T02.json) | 31.212 | `51007292d4f76d6b17a48cbe02f81298befa52dd7a24b97ae83c3fe24d59ea7c` | Tie |
| T03 | [PNG](outputs/T03.png) · [record](results/T03.json) | 30.067 | `474a5da7fc83e29370ad73fa03252fc8ac602dd7bf3a75f024eb3b918b3ca1ef` | Tie |
| T04 | [PNG](outputs/T04.png) · [record](results/T04.json) | 29.063 | `6230e51bb6be040d67e471d08b4e9db44db9609e6c2a785f693d78e31ccbd8fb` | FLUX2 9B |
| T05 | [PNG](outputs/T05.png) · [record](results/T05.json) | 30.058 | `0cfc3d276717061e51c018192dce7c164c54a45e7a3d758e2320c87ee0963522` | DWD |
| T06 | [PNG](outputs/T06.png) · [record](results/T06.json) | 29.052 | `82e6180771f3f88835aee433d7ff26fd0f2f220e0bcac08d9a6b1be3dc165cb5` | Tie |
| T07 | [PNG](outputs/T07.png) · [record](results/T07.json) | 28.050 | `14cdb70147e2cddb761a9321129b1161eee7d2d026c88902aeeb0051a5b90fdc` | Tie |
| T08 | [PNG](outputs/T08.png) · [record](results/T08.json) | 28.054 | `c476736064980e26c2552bbd9b49266b68934e1f4d6e1a9179443f90110d2c9c` | Tie |
| T09 | [PNG](outputs/T09.png) · [record](results/T09.json) | 28.051 | `618f44b6f093aae57f50baac1a73b65ee6055d26bea80ef84cfdb20e0aa3a963` | FLUX2 9B |
| T10 | [PNG](outputs/T10.png) · [record](results/T10.json) | 27.399 | `fd06c36c40c984d41efd7c5e9574ef29169b1cb96fc70ceb583d119ddc7a956b` | Tie |
| T11 | [PNG](outputs/T11.png) · [record](results/T11.json) | 27.215 | `815964c19a114b1e2662ddb9af4078dee91db3901047350a63f7583c9e82b5ff` | Tie |
| T12 | [PNG](outputs/T12.png) · [record](results/T12.json) | 27.160 | `9e0126d1153fa4fe672cde6be5b99bc7c9d075567b989a7d3070ccb9fa23bc3e` | Tie |
| T13 | [PNG](outputs/T13.png) · [record](results/T13.json) | 27.350 | `35905d25d3e58042fbd239f11438808a8ec36ee986b7a87dafc4c6d57c41a2a5` | Tie |
| T14 | [PNG](outputs/T14.png) · [record](results/T14.json) | 27.051 | `40e85e85597be8337be949c79b1c9e803c5887a4032257756f4df09ab0027253` | FLUX2 9B |
| T15 | [PNG](outputs/T15.png) · [record](results/T15.json) | 27.116 | `873bf88508e1e8d0f93b13d1a2244730cb2c1c957594013447d610685095fe7b` | DWD |
| T16 | [PNG](outputs/T16.png) · [record](results/T16.json) | 27.051 | `6b6b702109ef3306560b5c8c663c8b5937418c5a0d8752c35ebb1983b5542c51` | Tie |
| T17 | [PNG](outputs/T17.png) · [record](results/T17.json) | 27.065 | `6cc4d3379bf59adbca93acac40f801528dd925908eb57a2d97c8c2a45c68b562` | FLUX2 9B |
| T18 | [PNG](outputs/T18.png) · [record](results/T18.json) | 27.050 | `c7f67b5e84b64e680ea6b0998ce6745d422746f52d9c421be05e87bea6bd6e76` | Tie |
| T19 | [PNG](outputs/T19.png) · [record](results/T19.json) | 27.060 | `66457b45276ed7a9b4b5d3f4965bc3f614b77698a83ba43ff578e52529370311` | FLUX2 9B |
| T20 | [PNG](outputs/T20.png) · [record](results/T20.json) | 27.056 | `e9d6fa65314dfa55b3441bff86d4339299b2db93224c32f22b30b4af2fbe6b3b` | Tie |
| T21 | [PNG](outputs/T21.png) · [record](results/T21.json) | 27.050 | `a01fb2ed54c4bbad76f6b6d7a91eaf6273d74084462905eed3896dd8edee927c` | Tie |
| T22 | [PNG](outputs/T22.png) · [record](results/T22.json) | 27.054 | `c4d0abb43d6fcbe46a7043d321ce17fc3c03536bcf4a500eaed3a4ef9dd57a26` | DWD |
| T23 | [PNG](outputs/T23.png) · [record](results/T23.json) | 27.056 | `8ef700a0c6942100b5a0459a6359f95aa2e08ab6530fa3b61eacb3706fe202f3` | FLUX2 9B |
| T24 | [PNG](outputs/T24.png) · [record](results/T24.json) | 27.050 | `e63aa68af79ff36fd18803f3e60ee843764667c963dc8f5d069256a66801808c` | Tie |
| T25 | [PNG](outputs/T25.png) · [record](results/T25.json) | 27.058 | `be928f3ef90ac9ea44dcf85030c0edaf07d8eebbdea4009332c34da58ee49717` | Tie |
| T26 | [PNG](outputs/T26.png) · [record](results/T26.json) | 27.061 | `f80312d3ab55d8714516fa0bc3fb14257ab5d48cf3b60a739526f51d4cafa5d9` | No exact winner |
| T27 | [PNG](outputs/T27.png) · [record](results/T27.json) | 27.049 | `fc8785ae768032e6cd77510bce8183f8b3d1d4a12fd34df3146de752c378b587` | DreamLite Base |
| T28 | [PNG](outputs/T28.png) · [record](results/T28.json) | 27.060 | `b8790077765578bbee5628c6089d3436afbec10af4f12965ea6c9259abb2db6d` | FLUX2 9B |
| T29 | [PNG](outputs/T29.png) · [record](results/T29.json) | 27.053 | `a1764bfcae3e5cc8cc1220bcec342b8fe5691ddcd3b5ad2b95273ec97fcb69fc` | Tie |
| T30 | [PNG](outputs/T30.png) · [record](results/T30.json) | 27.062 | `0a004c659376b46a9d4fce1ec3be060802bff8d4354a3698b62f686d775f47eb` | Tie |
| T31 | [PNG](outputs/T31.png) · [record](results/T31.json) | 27.055 | `581a2d97f4e1f32cf52269a911cec0e5637d270020a2cac3f38f7a914a35a860` | DreamLite Base |
| T32 | [PNG](outputs/T32.png) · [record](results/T32.json) | 27.065 | `bc64c2e31fa9f28a5b5ab7fb2cc5aa9a08ffa175276ec1f79ed966fe12e8c620` | FLUX2 9B |
| T33 | [PNG](outputs/T33.png) · [record](results/T33.json) | 27.051 | `45c66586147da4bd40e40bef871e967816c1b0e0303987ec0516d86004fb1ad0` | Tie |
| T34 | [PNG](outputs/T34.png) · [record](results/T34.json) | 27.051 | `c153650422c000a5450937f85a2d83ebdbfa27438596e5fa37e62ef43dc31add` | Tie |
| T35 | [PNG](outputs/T35.png) · [record](results/T35.json) | 27.062 | `e51486560ef1eba07814e82a3a225812ae3b37e2609d85fb10bc979e09a562ef` | DreamLite Base |
| T36 | [PNG](outputs/T36.png) · [record](results/T36.json) | 27.051 | `e7deb1db3e2c0ae9a8b0d90e1943498ad47b10daaade51ed3dd5e53125fe5b2d` | DWD |
| T37 | [PNG](outputs/T37.png) · [record](results/T37.json) | 27.052 | `fcef58fe18dea54549b5460a39a30a84ff2b919d3b6f326764cb5914f1f7cad2` | FLUX2 9B |
| T38 | [PNG](outputs/T38.png) · [record](results/T38.json) | 27.061 | `8dd389377ec84e61933ad0149ce427f79e54b1099be0819dde92121caad777dd` | Tie |
| T39 | [PNG](outputs/T39.png) · [record](results/T39.json) | 27.057 | `999fdca55234bb6d64f614acdf0ff457c8db4adbb20667ecdf3a93d32ad7363f` | Tie |
| T40 | [PNG](outputs/T40.png) · [record](results/T40.json) | 27.052 | `8467ef62588e3290223c506031e6869fb9094dfe40dd44e99394b4d127b5fe56` | Tie |
| T41 | [PNG](outputs/T41.png) · [record](results/T41.json) | 27.053 | `2239724efb06ca2c459ea3d964f8009500672e54f08b2ae51f4faf3b67912f57` | Tie |
| T42 | [PNG](outputs/T42.png) · [record](results/T42.json) | 27.102 | `8272add9354f2f5ad7dafa70306464f0f5ca8f0149258a2267ff24adf6564e26` | Tie |
| T43 | [PNG](outputs/T43.png) · [record](results/T43.json) | 27.186 | `1c710cb02bbcbc49cb13c86ef010824ff080e0f95806a414d146e6297806ea6b` | Tie |
| T44 | [PNG](outputs/T44.png) · [record](results/T44.json) | 27.053 | `4fb00e51b83e1565f00313205635e19fdaefa9b11b94d837f36322b5e7925a7e` | DreamLite Base |
| T45 | [PNG](outputs/T45.png) · [record](results/T45.json) | 27.053 | `d279b2040efb9b436743b7d5dc7f9b1c6229f093e1f4a3f3ac5ddedc94e5b64b` | FLUX2 9B |
| T46 | [PNG](outputs/T46.png) · [record](results/T46.json) | 27.129 | `30b72be9da582e5d90f320394882897f29918290f6be78a6d3d6b68f3f5d7c39` | Tie |
| T47 | [PNG](outputs/T47.png) · [record](results/T47.json) | 27.133 | `d4688335a5110fc1c6902a6a7ef9d4ca49e8d6a73dce4056c4b9749437a1e49b` | Tie |
| T48 | [PNG](outputs/T48.png) · [record](results/T48.json) | 27.053 | `8ad152322da0cc881f4df276cb01d0f0ef1b97c8c9d1a0832bf5efa81aa25494` | Tie |
| T49 | [PNG](outputs/T49.png) · [record](results/T49.json) | 27.071 | `aefd9245906f036946a77b230e9fb42d9a8e0295ff7a28a2c978a74f61c408c8` | FLUX2 9B |
| T50 | [PNG](outputs/T50.png) · [record](results/T50.json) | 27.321 | `82e08b7e3b74c2b2f9f529c7820765f8de0c2ef87674a18c222d3ff328d4898d` | Tie |
