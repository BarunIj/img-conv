# FLUX.3 Image Klein — 50-case benchmark

Completed on 28 December 2026, 13:14 IST. 50/50 original PNGs SHA-256 verified; prior 28 byte-identical; 0 failed rows. 3 Colab cases (01–03), 47 Kaggle cases (04–50). This is execution coverage, not a visual-quality pass rate. Kaggle runtime had T4×2; the ComfyUI process used its default device. GPU session stopped after saving all evidence.

Official gated model black-forest-labs/flux-3-image-klein-comfy, revision 09192d1abae1e57e1a2fcbc5b701cd1d9e2abd51; ComfyUI 798b234e81e0ef4de497c88937c9bacc536d6986. Official INT8 DiT and Qwen3-VL, W4A8 Qwen3.5-9B prompt upsampler, FLUX.2 VAE, T4 compatibility patches. 16 Euler steps, CFG 1, seed 42.

## Measured Kaggle performance

| Mode | Cases (Kaggle) | Mean upsampler (s) | Mean generation (s) | Mean total graph (s) |
|---|---:|---:|---:|---:|
| txt2img | 17 | 41.53 | 19.41 | 60.94 |
| instruction_edit | 10 | 34.58 | 23.25 | 57.82 |
| img2img | 5 | 35.30 | 22.95 | 58.26 |
| multi_reference | 5 | 35.52 | 26.74 | 62.25 |
| layout_txt2img | 5 | 38.56 | 16.53 | 55.09 |
| layout_edit | 5 | 47.35 | 23.27 | 70.62 |

Times exclude initial download/setup; first three Colab timings listed separately by case below. Case 40 used 10 references. Layout boxes guide composition, not hard masks. No independent grading, 4K, or full-precision comparison performed.

## Exact case prompts, timings and originals

All case folders in the evidence ZIP contain original output PNG, exact prompt records, generated upsampler caption and graph where available, input references and timing information. SHA-256 verifies file integrity, not semantic accuracy.

| Case | Mode | Platform | Input prompt | Ref count | Output size | Upsampling s | Generation s | SHA256 |
|---|---|---|---|---:|---|---:|---:|---|
|01|txt2img|Colab|lion|0|512×512|70.530|51.590|1a3601ed7f6dcf0e03a97555c5bbfef7caae310834a71c317f5b7776b839a083|
|02|txt2img|Colab|tiger|0|512×512|63.760|49.260|26f2f1ab7ee008dbe2db92046130255544f393bac1b9a5eb5730a8d67a00b2a8|
|03|txt2img|Colab|lion and tiger|0|512×512|64.750|49.250|57b37b0a113c892bd8d34e1fa582bb4dc5365e7133a6795c74fa1610fcd78bac|
|04|txt2img|Kaggle|lion fighting tiger|0|512×512|47.395|40.386|5108ead1a759042cdf64f0371a0dc165262d166cee9938e3a46a1eeb6e8eb08d|
|05|txt2img|Kaggle|lion at train station|0|512×512|52.484|29.251|392b2ce7f2c29565499388aa35a35e08ea6619f085afa1eeb3d527394283c943|
|06|txt2img|Kaggle|mountain|0|512×512|38.800|21.315|8b18ae08ef8d2b60677f34e5817c0f76de7596e41c32a33e7f1eede68d508a3e|
|07|txt2img|Kaggle|coffee shop|0|512×512|56.499|20.083|1e621f1c55a51f49b61aac2509b41fdf4a3d97cdbced49365f56d5ddfbdb6bb5|
|08|txt2img|Kaggle|city street|0|512×512|48.576|17.194|9addf31eb3df2ec32c60e24a0439a6f5d21f092dd850a4bf7d80e04a9a8f9237|
|09|txt2img|Kaggle|robot|0|512×512|46.412|18.081|2375fbf6abef4ab982c0ae646a99b0f20dd55a54e8cffe8a13fe9ae7fa018492|
|10|txt2img|Kaggle|red sports car|0|512×512|39.716|17.075|948a979d8c4adca58e90976b09fedd214cb7d9da50abd77123f3fd041c9ddd34|
|11|txt2img|Kaggle|two elephants|0|512×512|37.169|16.267|1bb7c5f79788c433a21bce5f46ba948bbc3907bc274817aa4813ef037dfdc609|
|12|txt2img|Kaggle|dragon|0|512×512|46.661|17.075|4abdd4c67d3b14c699c49ae6aa6975816d1533af551f7159d649d2083eca7259|
|13|txt2img|Kaggle|A red ceramic mug on a wooden table beside a small green plant, soft morning window light, realistic product photography.|0|512×512|37.739|16.203|6132f4bca8c657e0a475dcd8d4ebd274843550f1cf88f5fc23c874f18b7094ff|
|14|txt2img|Kaggle|Portrait photograph of an adult woman with shoulder-length dark hair wearing a teal jacket, seated beside a window, soft daylight, neutral room background.|0|512×512|33.434|16.075|709d0d887ef894dc4471b9e2e384c13efbe9f4217addd97ef9afcfb940d6187d|
|15|txt2img|Kaggle|A golden retriever puppy sitting on a quiet grassy path at sunrise, full body, natural outdoor photography.|0|512×512|42.688|16.222|b87e2134d6ca8bce8cbe6f5299a74b7e8a2c488d097501b11c5d06904ed36091|
|16|txt2img|Kaggle|A red bicycle leaning against a white brick wall with one blue flowerpot nearby, clean photographic composition.|0|512×512|38.540|16.247|5de1166aa2820e75ae17dfcd499cbfb0b20fe4a8513023d129d87ca4e27876ed|
|17|txt2img|Kaggle|A detailed watercolor of a quiet lakeside village backed by snowy mountains, paper texture, soft pastel tones.|0|512×512|41.437|16.274|0af52a5db3820aa212ebd6591ab57ec2b7c01ba9c8829ce378de7f85cce5b295|
|18|txt2img|Kaggle|A clean cafe menu poster reading exactly "MORNING BREW" at top, "Espresso $3.00" and "Flat White $4.50" below, cream paper, dark blue type, no other text.|0|512×768|19.353|19.085|80c457d729fb39ac803d9f5055d2e2951afe9a27b0e946c6b0ee845b62a2549e|
|19|txt2img|Kaggle|An architectural photograph of a sunlit modern library, warm oak shelves, a geometric skylight, strong depth and symmetry.|0|512×512|49.748|17.079|275bc58e46acf13f63638cb1a985cc3083231c7ab0b7db83fa097ba459d55ccf|
|20|txt2img|Kaggle|A blue silk scarf folded neatly on a plain white tabletop, studio product photo.|0|512×512|29.364|16.075|2bfab8b8a4a895b9e221d98f46a454fd5f41a53bd3c524d35b9fdb94b1de8483|
|21|instruction_edit|Kaggle|Change only the red ceramic mug to cobalt blue. Preserve the wooden table, small green plant, composition and natural morning lighting.|1|512×512|32.551|25.094|44ed9d24265fc61c47f2d09f1c189fec7b280083747f2a44dd3b8003098543f4|
|22|instruction_edit|Kaggle|Make the tiger white.|1|512×512|37.437|24.090|fb6bbbaae98b681540af6ad2bc93fd7e7187c937b2658055d982ef07628a0484|
|23|instruction_edit|Kaggle|Remove the lion.|1|512×512|37.438|23.347|c9af1d87fd07b1685382df647041bd9868727189942d8fbade7eec99156504d4|
|24|instruction_edit|Kaggle|Add a small red balloon to the left side of the scene. Keep all existing subjects and background unchanged.|1|512×512|34.421|23.109|6d3855a24714c94455578d562d8137b563d4231c59d7dbe0568526fc30850d3d|
|25|instruction_edit|Kaggle|Make it nighttime.|1|512×512|37.421|23.273|33c738d24652c5253c2c781a24816053cc170cc1b56428e7634f474166a6fee3|
|26|instruction_edit|Kaggle|Change the teal jacket to warm mustard yellow, preserve the face, hair and background.|1|512×512|32.585|23.090|73f9067f06386e1c0d8efdf66001520b285af022e997c466b0e2aad8cfbcc739|
|27|instruction_edit|Kaggle|Put a red bandana around the puppy's neck. Keep its identity and pose.|1|512×512|35.413|23.103|5217afae5317845a7242a0c035f70cd99dd02c3e8d6d8b1072b931d94e8f1884|
|28|instruction_edit|Kaggle|Remove the blue flowerpot. Preserve the bicycle and wall.|1|512×512|33.465|23.126|f22ec8d6a659075ee4299b4f566dac79783e132d39cd6a88467f376514abc426|
|29|instruction_edit|Kaggle|Replace only the exact text "A7X-25" with "A7X-29" in the large upper ID. Leave the lower Reference A7X-25 unchanged.|1|512×512|34.499|21.089|cfe6315a773841bc1a83b94efabaf6345bbb6c5fb35ea238e49c763bf8e3cab2|
|30|instruction_edit|Kaggle|Replace only "19:30" with "19:45", leave every other word and position unchanged.|1|512×512|30.530|23.156|02237be3cd1a891a6691a4a0a85fe0f972fd2ef2036eca18f17ab53cb5105386|
|31|img2img|Kaggle|Turn it into watercolor.|1|512×512|37.471|23.096|3115eb148c0064a1aef461b8ff89dc2281b4ab0b9ecf937a5968528e58053b8d|
|32|img2img|Kaggle|Render the same scene as a soft pastel illustration, keeping subject and composition.|1|512×512|34.493|23.107|a15358537168539e1da869f6874b5f08763618b9a41f584e3775c828a4e64097|
|33|img2img|Kaggle|Make a cinematic black-and-white photograph from this image; preserve the pose and framing.|1|512×512|34.458|23.094|3231a8fbff01c95b2df1828e01895931ea1227e4daf27cc1e44bfb9f527e53ac|
|34|img2img|Kaggle|Re-render this library as a warm 3D architectural miniature; keep the spatial layout.|1|512×512|34.471|23.080|dee5c35669aa167db943c333a8b818efcf927832f40b5902400d37477c542b8a|
|35|img2img|Kaggle|Reimagine the same mountain scene as a vintage travel poster without text.|1|512×512|35.618|22.389|6d5fc7d9a400766c9a05fdd306815effcdaba2965bbfd09fad461922cbde8d0e|
|36|multi_reference|Kaggle|Combine the product mug from the first reference with the blue silk scarf in the second. Create a natural studio still life.|2|512×512|35.484|30.124|fd442bfbd563a334b37ff1f1d5bd60bcef974d716017d2b3269ad997eb2237f8|
|37|multi_reference|Kaggle|Place the puppy from the first reference next to the red bicycle in the second, outdoors on a quiet path.|2|512×512|37.526|30.237|c8afeb12fd77429d4a282a9a2f0f3267705999b6c07501bcb1ce1e1a1f3e219a|
|38|multi_reference|Kaggle|Use the person from image one, scarf from image two, and library environment from image three. Create a full portrait in the library.|3|512×512|37.495|24.099|8b69aedf63d3f0cad7ea415ef6cc83ce55706f5c1750f94b101d0d72faf7b697|
|39|multi_reference|Kaggle|Arrange the first four reference icons in a 2 by 2 grid in attachment order, exactly one of each.|4|512×512|32.440|23.098|f93bf2ac1043e70d9be3d5fa6a8d7c95ce541e1391968b70b99d942617c08700|
|40|multi_reference|Kaggle|Make a clean two-row grid of ten separate icons, in attachment order left to right. Preserve each reference color and shape. No extra icons or words.|10|512×512|34.652|26.118|b5faaa7183fe4229d1fbfa28c9be443f8f7d4319468e8a9e8ad471495741fffc|
|41|layout_txt2img|Kaggle|A minimalist graphic poster with red circle <red> upper left and blue square <blue> lower right on cream paper.|0|512×512|31.732|16.090|997d7a526de789a1a890bc4f797d3f30217d2f2f0da895c9c759f6815c84c315|
|42|layout_txt2img|Kaggle|Product still life with an amber bottle <bottle> on left and a clear tumbler <glass> on right, studio light.|0|512×512|47.476|17.081|5398c32ac44f8a2bde98d8698ba977c0e4b37840d8e47b4bab4ca4121239f8f1|
|43|layout_txt2img|Kaggle|Landscape illustration with sun <sun> upper right, mountain <peak> centered, river <river> at bottom.|0|512×512|40.492|17.084|76dd1bddca51a3db0dd71194b68b2ad9ade750f40381a55f7c8e1e0c85e5fe13|
|44|layout_txt2img|Kaggle|A clean poster: exact text "HELLO WORLD" <headline> top center, green leaf <leaf> below, plain white background.|0|512×512|31.642|16.069|edeca28c4ddf8fa5716c5837b83919408bc7cc953f616c7caa6fe630e7e885a9|
|45|layout_txt2img|Kaggle|A clean diagram of three colored objects: red cube <cube>, yellow ball <ball>, green cone <cone> left to right.|0|512×512|41.444|16.324|0ae9b2fb566eb3b23b1b8abd8fb5f89677ac1645d17c5e1a2b80480f911aa978|
|46|layout_edit|Kaggle|Move red circle <red> to upper right. Keep blue square and label in place.|1|512×512|53.539|23.356|ab04303a663e97b1b0401d7154dd23f1a5cc74a37d563412dc1d412b467f05ce|
|47|layout_edit|Kaggle|Recolor red circle <red> yellow without moving it. Keep other elements unchanged.|1|512×512|47.497|23.347|781a8976713e12c0e171ef11fe108fc6c166da8c8d00b8ad631d04a3bc0ff01e|
|48|layout_edit|Kaggle|Remove blue square <blue>; restore the plain cream background in that area.|1|512×512|33.716|22.398|696c9e96f62576641f5ce71454e28348f897de661a9ce69893a9f9c159847f7c|
|49|layout_edit|Kaggle|Add a green triangle <triangle> at bottom left, preserve red circle and blue square.|1|512×512|61.504|24.130|1b8ac372e3250d3c9a88c141e190d7723965f53dc3954a069eef9812fd093797|
|50|layout_edit|Kaggle|Move blue square <blue> to upper right, make it orange, keep label unchanged.|1|512×512|40.499|23.100|5a1c33c9b3399e16a0efe2542b8928d725e5be766a56bb8cd1515032b7d60c87|

## Durable artifacts

- Evidence ZIP: 395 files, 38,091,307 bytes; SHA256 133293fb23813a496647774813e020a0e466d26b4badf2a009e1a7dccd24115d. Library file: libfile_0134209bf83081918f1a48c2e8d8e20a.
- Notebook: 10 cells, SHA256 205b4df52b98aef28beaf523ac2c0d7b1c2b17be779406addf0e9b396e4b45c1, identical before and after final download. Library file: libfile_7760b3e136e08191aab48eeff2b56cd0.
- All results saved; runtime stopped.

## Original output preview index

| Case | Original output | References | Prompt and settings |
|---|---|---|---|
| 01 | [![01](01/output.png)](01/output.png) | None | [result.json](01/result.json) |
| 02 | [![02](02/output.png)](02/output.png) | None | [result.json](02/result.json) |
| 03 | [![03](03/output.png)](03/output.png) | None | [result.json](03/result.json) |
| 04 | [![04](04/output.png)](04/output.png) | None | [result.json](04/result.json) |
| 05 | [![05](05/output.png)](05/output.png) | None | [result.json](05/result.json) |
| 06 | [![06](06/output.png)](06/output.png) | None | [result.json](06/result.json) |
| 07 | [![07](07/output.png)](07/output.png) | None | [result.json](07/result.json) |
| 08 | [![08](08/output.png)](08/output.png) | None | [result.json](08/result.json) |
| 09 | [![09](09/output.png)](09/output.png) | None | [result.json](09/result.json) |
| 10 | [![10](10/output.png)](10/output.png) | None | [result.json](10/result.json) |
| 11 | [![11](11/output.png)](11/output.png) | None | [result.json](11/result.json) |
| 12 | [![12](12/output.png)](12/output.png) | None | [result.json](12/result.json) |
| 13 | [![13](13/output.png)](13/output.png) | None | [result.json](13/result.json) |
| 14 | [![14](14/output.png)](14/output.png) | None | [result.json](14/result.json) |
| 15 | [![15](15/output.png)](15/output.png) | None | [result.json](15/result.json) |
| 16 | [![16](16/output.png)](16/output.png) | None | [result.json](16/result.json) |
| 17 | [![17](17/output.png)](17/output.png) | None | [result.json](17/result.json) |
| 18 | [![18](18/output.png)](18/output.png) | None | [result.json](18/result.json) |
| 19 | [![19](19/output.png)](19/output.png) | None | [result.json](19/result.json) |
| 20 | [![20](20/output.png)](20/output.png) | None | [result.json](20/result.json) |
| 21 | [![21](21/output.png)](21/output.png) | [ref_00_original.png](21/ref_00_original.png) | [result.json](21/result.json) |
| 22 | [![22](22/output.png)](22/output.png) | [ref_00_original.png](22/ref_00_original.png) | [result.json](22/result.json) |
| 23 | [![23](23/output.png)](23/output.png) | [ref_00_original.png](23/ref_00_original.png) | [result.json](23/result.json) |
| 24 | [![24](24/output.png)](24/output.png) | [ref_00_original.png](24/ref_00_original.png) | [result.json](24/result.json) |
| 25 | [![25](25/output.png)](25/output.png) | [ref_00_original.png](25/ref_00_original.png) | [result.json](25/result.json) |
| 26 | [![26](26/output.png)](26/output.png) | [ref_00_original.png](26/ref_00_original.png) | [result.json](26/result.json) |
| 27 | [![27](27/output.png)](27/output.png) | [ref_00_original.png](27/ref_00_original.png) | [result.json](27/result.json) |
| 28 | [![28](28/output.png)](28/output.png) | [ref_00_original.png](28/ref_00_original.png) | [result.json](28/result.json) |
| 29 | [![29](29/output.png)](29/output.png) | [ref_00_original.png](29/ref_00_original.png) | [result.json](29/result.json) |
| 30 | [![30](30/output.png)](30/output.png) | [ref_00_original.png](30/ref_00_original.png) | [result.json](30/result.json) |
| 31 | [![31](31/output.png)](31/output.png) | [ref_00_original.png](31/ref_00_original.png) | [result.json](31/result.json) |
| 32 | [![32](32/output.png)](32/output.png) | [ref_00_original.png](32/ref_00_original.png) | [result.json](32/result.json) |
| 33 | [![33](33/output.png)](33/output.png) | [ref_00_original.png](33/ref_00_original.png) | [result.json](33/result.json) |
| 34 | [![34](34/output.png)](34/output.png) | [ref_00_original.png](34/ref_00_original.png) | [result.json](34/result.json) |
| 35 | [![35](35/output.png)](35/output.png) | [ref_00_original.png](35/ref_00_original.png) | [result.json](35/result.json) |
| 36 | [![36](36/output.png)](36/output.png) | [ref_00_original.png](36/ref_00_original.png), [ref_01_original.png](36/ref_01_original.png) | [result.json](36/result.json) |
| 37 | [![37](37/output.png)](37/output.png) | [ref_00_original.png](37/ref_00_original.png), [ref_01_original.png](37/ref_01_original.png) | [result.json](37/result.json) |
| 38 | [![38](38/output.png)](38/output.png) | [ref_00_original.png](38/ref_00_original.png), [ref_01_original.png](38/ref_01_original.png), [ref_02_original.png](38/ref_02_original.png) | [result.json](38/result.json) |
| 39 | [![39](39/output.png)](39/output.png) | [ref_00_original.png](39/ref_00_original.png), [ref_01_original.png](39/ref_01_original.png), [ref_02_original.png](39/ref_02_original.png), [ref_03_original.png](39/ref_03_original.png) | [result.json](39/result.json) |
| 40 | [![40](40/output.png)](40/output.png) | [ref_00_original.png](40/ref_00_original.png), [ref_01_original.png](40/ref_01_original.png), [ref_02_original.png](40/ref_02_original.png), [ref_03_original.png](40/ref_03_original.png), [ref_04_original.png](40/ref_04_original.png), [ref_05_original.png](40/ref_05_original.png), [ref_06_original.png](40/ref_06_original.png), [ref_07_original.png](40/ref_07_original.png), [ref_08_original.png](40/ref_08_original.png), [ref_09_original.png](40/ref_09_original.png) | [result.json](40/result.json) |
| 41 | [![41](41/output.png)](41/output.png) | None | [result.json](41/result.json) |
| 42 | [![42](42/output.png)](42/output.png) | None | [result.json](42/result.json) |
| 43 | [![43](43/output.png)](43/output.png) | None | [result.json](43/result.json) |
| 44 | [![44](44/output.png)](44/output.png) | None | [result.json](44/result.json) |
| 45 | [![45](45/output.png)](45/output.png) | None | [result.json](45/result.json) |
| 46 | [![46](46/output.png)](46/output.png) | [ref_00_original.png](46/ref_00_original.png) | [result.json](46/result.json) |
| 47 | [![47](47/output.png)](47/output.png) | [ref_00_original.png](47/ref_00_original.png) | [result.json](47/result.json) |
| 48 | [![48](48/output.png)](48/output.png) | [ref_00_original.png](48/ref_00_original.png) | [result.json](48/result.json) |
| 49 | [![49](49/output.png)](49/output.png) | [ref_00_original.png](49/ref_00_original.png) | [result.json](49/result.json) |
| 50 | [![50](50/output.png)](50/output.png) | [ref_00_original.png](50/ref_00_original.png) | [result.json](50/result.json) |
