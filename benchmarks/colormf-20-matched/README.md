# ColorMF Tiny, S, B and L — 20 matched grayscale sources

All four official ColorMF variants ran locally on CPU, 20/20 each. Each case uses the same untouched grayscale PNG bytes across variants, seed 42, omega=2, one native 256² chroma forward, FP32, 4 CPU threads. Output restored to source dimensions. Color reference images are evaluation-only, never model inputs. No text prompts or text conditioning. Official code MIT and weights CC BY-NC 4.0 for noncommercial research.

Model: [official repository](https://huggingface.co/AdelZakirov/ColorMF/tree/26e1e6b96bc44fe7e691896b9d7d70005809c2fe), [pinned code](https://github.com/AdelZakirov/ColorMF/tree/015d782267e386d8004493c6d2ec12ba95446e98). Source provenance and license per image: [cases.json](cases.json). Chelsea is the exact archived source, re-inferred; the remaining references mix CC0/public-source images and explicitly synthetic prior/generated/procedural images.

| Model | Completed | Published active params | Actual loaded params incl training-only head | Mean CPU inference s | Mean ΔE00 ↓ | Mean ΔE76 ↓ | Mean L error ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| TINY | 20/20 | 4,000,000 | 6,101,120 | 0.771 | 13.451 | 20.104 | 0.1029 |
| S | 20/20 | 22,000,000 | 33,715,712 | 1.795 | 12.951 | 19.558 | 0.1041 |
| B | 20/20 | 116,000,000 | 174,996,224 | 2.149 | 13.146 | 19.365 | 0.1025 |
| L | 20/20 | 406,000,000 | 511,430,912 | 2.921 | 12.608 | 18.464 | 0.0868 |

Metrics: CIEDE2000 and ΔE76 compare each output to one RGB reference; lower is closer to that historical/synthetic source, not necessarily more aesthetically plausible. Colorfulness and chroma error are in [metrics.csv](metrics.csv). L error compares source grayscale lightness to output (quantization/gamut clipping may alter tiny values). Equal case weighting, separate model load timing, no timing claims across different equipment; CPU contention can vary. Model was trained on ImageNet photos; synthetic vector/scientific cases are diagnostic out-of-domain and not a representative ImageNet benchmark. Grayscale cannot disambiguate true color, so none of these generated colors should be treated as historical fact.

Visual preference is based on coherent subject-specific color, region consistency, and reasonable appearance relative to known reference, not speed alone or blind reliance on ΔE. Where the reference color is inherently arbitrary, the explanation labels this uncertainty.

## C01 — Chelsea cat (exact prior fixture)

Provenance: photograph; CC0.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C01](inputs/C01.png) | ![Reference C01](reference/C01.png) | ![tiny C01](tiny/C01.png) | ![s C01](s/C01.png) | ![b C01](b/C01.png) | ![l C01](l/C01.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.341 | 12.769 | 17.241 | 0.1112 |
| S | 2.449 | 12.545 | 17.109 | 0.1132 |
| B | 3.754 | 11.970 | 16.640 | 0.1122 |
| L | 3.490 | 9.876 | 15.173 | 0.1071 |

**Visual choice: L** — Warm fur, green eyes and warm background are most coherent; it is also closest to the reference.

## C02 — Astronaut Eileen Collins

Provenance: photograph/scientific image; Public domain.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C02](inputs/C02.png) | ![Reference C02](reference/C02.png) | ![tiny C02](tiny/C02.png) | ![s C02](s/C02.png) | ![b C02](b/C02.png) | ![l C02](l/C02.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.114 | 14.397 | 23.218 | 0.1070 |
| S | 2.453 | 17.688 | 28.421 | 0.1293 |
| B | 2.941 | 13.109 | 22.134 | 0.1016 |
| L | 2.373 | 14.789 | 23.886 | 0.0988 |

**Visual choice: B** — The red-and-blue flag is distinguished and clothing is relatively neutral. None recovered the distinctive orange suit, so this is a limited preference.

## C03 — Coffee cup on wood

Provenance: photograph/scientific image; CC0.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C03](inputs/C03.png) | ![Reference C03](reference/C03.png) | ![tiny C03](tiny/C03.png) | ![s C03](s/C03.png) | ![b C03](b/C03.png) | ![l C03](l/C03.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 1.415 | 19.985 | 39.901 | 0.1113 |
| S | 3.150 | 17.802 | 35.396 | 0.1059 |
| B | 3.831 | 20.833 | 37.384 | 0.1083 |
| L | 2.375 | 14.011 | 25.744 | 0.1046 |

**Visual choice: L** — Coffee and wood have the most coherent warm color. The cup remains olive instead of red in the reference; its true color cannot be determined from gray.

## C04 — SpaceX Falcon 9 launch

Provenance: photograph/scientific image; Public domain.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C04](inputs/C04.png) | ![Reference C04](reference/C04.png) | ![tiny C04](tiny/C04.png) | ![s C04](s/C04.png) | ![b C04](b/C04.png) | ![l C04](l/C04.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.195 | 17.097 | 21.863 | 0.1120 |
| S | 2.660 | 14.157 | 19.257 | 0.1097 |
| B | 2.816 | 13.348 | 18.760 | 0.1161 |
| L | 2.460 | 9.040 | 12.982 | 0.1091 |

**Visual choice: L** — A dark blue-toned sky and bright warm rocket preserve the night-launch atmosphere most closely.

## C05 — Hubble eXtreme Deep Field

Provenance: photograph/scientific image; Public domain.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C05](inputs/C05.png) | ![Reference C05](reference/C05.png) | ![tiny C05](tiny/C05.png) | ![s C05](s/C05.png) | ![b C05](b/C05.png) | ![l C05](l/C05.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 1.543 | 4.978 | 5.242 | 0.0900 |
| S | 3.897 | 6.247 | 6.164 | 0.0876 |
| B | 4.521 | 4.573 | 4.525 | 0.0863 |
| L | 3.174 | 7.488 | 6.827 | 0.0797 |

**Visual choice: B** — Cool blue star colors appear more plausible than the predominantly green or yellow predictions; no variant recovers the actual diverse star hues.

## C06 — Histology staining

Provenance: photograph/scientific image; No known copyright restrictions per scikit-image official data docs.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C06](inputs/C06.png) | ![Reference C06](reference/C06.png) | ![tiny C06](tiny/C06.png) | ![s C06](s/C06.png) | ![b C06](b/C06.png) | ![l C06](l/C06.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 1.534 | 9.592 | 13.567 | 0.1099 |
| S | 1.872 | 9.932 | 13.399 | 0.1095 |
| B | 1.262 | 10.906 | 14.497 | 0.1108 |
| L | 2.950 | 12.066 | 17.002 | 0.1109 |

**Visual choice: TINY** — Warm brown stain and pale tissue are closest to the supplied reference. This visual preference is not diagnostic or clinically valid.

## C07 — Lion portrait

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C07](inputs/C07.png) | ![Reference C07](reference/C07.png) | ![tiny C07](tiny/C07.png) | ![s C07](s/C07.png) | ![b C07](b/C07.png) | ![l C07](l/C07.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.998 | 10.131 | 20.027 | 0.0996 |
| S | 0.726 | 10.494 | 20.244 | 0.1001 |
| B | 2.403 | 10.048 | 19.241 | 0.0976 |
| L | 2.347 | 10.159 | 19.176 | 0.0996 |

**Visual choice: L** — Warm brown mane and realistic facial shading feel cohesive; all predictions are much less golden than the reference.

## C08 — Alpine mountain

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C08](inputs/C08.png) | ![Reference C08](reference/C08.png) | ![tiny C08](tiny/C08.png) | ![s C08](s/C08.png) | ![b C08](b/C08.png) | ![l C08](l/C08.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.405 | 26.350 | 39.477 | 0.1010 |
| S | 0.155 | 18.212 | 30.789 | 0.0943 |
| B | 2.997 | 17.294 | 26.947 | 0.0953 |
| L | 2.067 | 22.160 | 31.369 | 0.0966 |

**Visual choice: B** — Snow remains neutral white with a cool mountain and sky rather than the unnatural yellow-green Tiny cast.

## C09 — Cafe interior

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C09](inputs/C09.png) | ![Reference C09](reference/C09.png) | ![tiny C09](tiny/C09.png) | ![s C09](s/C09.png) | ![b C09](b/C09.png) | ![l C09](l/C09.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.833 | 14.601 | 23.917 | 0.0983 |
| S | 1.967 | 15.614 | 25.406 | 0.0975 |
| B | 1.677 | 14.984 | 24.550 | 0.0967 |
| L | 2.217 | 13.308 | 23.217 | 0.0944 |

**Visual choice: L** — Warm reddish brick and wood feel plausible for the cafe scene, although the very warm reference lighting is not recovered.

## C10 — City street

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C10](inputs/C10.png) | ![Reference C10](reference/C10.png) | ![tiny C10](tiny/C10.png) | ![s C10](s/C10.png) | ![b C10](b/C10.png) | ![l C10](l/C10.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.932 | 11.357 | 13.845 | 0.1174 |
| S | 1.064 | 10.513 | 12.425 | 0.1172 |
| B | 1.554 | 8.041 | 9.481 | 0.1068 |
| L | 1.801 | 7.474 | 8.770 | 0.1136 |

**Visual choice: L** — Cool street perspective with warmer cars provides clearer and coherent subject-specific separation.

## C11 — Robot portrait

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C11](inputs/C11.png) | ![Reference C11](reference/C11.png) | ![tiny C11](tiny/C11.png) | ![s C11](s/C11.png) | ![b C11](b/C11.png) | ![l C11](l/C11.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.880 | 8.957 | 9.901 | 0.0934 |
| S | 3.641 | 8.167 | 8.712 | 0.0989 |
| B | 1.601 | 10.350 | 11.749 | 0.1158 |
| L | 2.704 | 9.848 | 9.547 | 0.0954 |

**Visual choice: L** — Cool blue-metal shading on the robot with neutral facial/chest plates reads naturally; the true material colors are ambiguous.

## C12 — Sports car

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C12](inputs/C12.png) | ![Reference C12](reference/C12.png) | ![tiny C12](tiny/C12.png) | ![s C12](s/C12.png) | ![b C12](b/C12.png) | ![l C12](l/C12.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 1.049 | 13.042 | 25.245 | 0.0927 |
| S | 1.607 | 13.738 | 25.255 | 0.0759 |
| B | 1.457 | 13.933 | 27.244 | 0.0792 |
| L | 2.118 | 8.101 | 15.403 | 0.0784 |

**Visual choice: L** — Only L clearly predicts the characteristic red sports-car body while retaining the road and sky.

## C13 — Two elephants

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C13](inputs/C13.png) | ![Reference C13](reference/C13.png) | ![tiny C13](tiny/C13.png) | ![s C13](s/C13.png) | ![b C13](b/C13.png) | ![l C13](l/C13.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.262 | 11.327 | 15.892 | 0.1081 |
| S | 0.931 | 12.068 | 16.333 | 0.0991 |
| B | 1.124 | 9.055 | 12.789 | 0.0978 |
| L | 2.994 | 12.702 | 17.621 | 0.0930 |

**Visual choice: B** — Natural earth tones avoid strong pink skies and green casts; closest to the original warm elephants.

## C14 — Fantasy dragon

Provenance: prior model-generated synthetic reference; GenFirst CC BY-NC 4.0 model; research benchmark only.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C14](inputs/C14.png) | ![Reference C14](reference/C14.png) | ![tiny C14](tiny/C14.png) | ![s C14](s/C14.png) | ![b C14](b/C14.png) | ![l C14](l/C14.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.572 | 4.963 | 5.166 | 0.0855 |
| S | 0.610 | 5.659 | 5.725 | 0.0848 |
| B | 1.017 | 6.206 | 6.289 | 0.0847 |
| L | 2.922 | 7.005 | 6.558 | 0.0834 |

**Visual choice: TINY** — Dark muted scales preserve the low-color fantasy reference more effectively; the dragon's color is inherently arbitrary.

## C15 — Fruit Still Life

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C15](inputs/C15.png) | ![Reference C15](reference/C15.png) | ![tiny C15](tiny/C15.png) | ![s C15](s/C15.png) | ![b C15](b/C15.png) | ![l C15](l/C15.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.806 | 15.299 | 24.313 | 0.1058 |
| S | 0.821 | 15.821 | 26.368 | 0.1464 |
| B | 1.147 | 15.842 | 22.396 | 0.1597 |
| L | 2.313 | 12.792 | 20.570 | 0.0609 |

**Visual choice: L** — Warm colored fruit and table stand apart from the background, but the reference red, yellow and green fruit palette is not recovered.

## C16 — Cottage

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C16](inputs/C16.png) | ![Reference C16](reference/C16.png) | ![tiny C16](tiny/C16.png) | ![s C16](s/C16.png) | ![b C16](b/C16.png) | ![l C16](l/C16.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 2.282 | 13.896 | 21.093 | 0.1437 |
| S | 2.417 | 15.411 | 22.445 | 0.1236 |
| B | 0.575 | 13.072 | 18.408 | 0.1625 |
| L | 2.545 | 15.127 | 22.551 | 0.0619 |

**Visual choice: B** — Warm roof and doorway are separated from the walls; none restore the original red roof and green grass. Arbitrary synthetic palette.

## C17 — Alpine Landscape Illustration

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C17](inputs/C17.png) | ![Reference C17](reference/C17.png) | ![tiny C17](tiny/C17.png) | ![s C17](s/C17.png) | ![b C17](b/C17.png) | ![l C17](l/C17.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.278 | 15.579 | 20.454 | 0.1276 |
| S | 0.491 | 14.103 | 19.626 | 0.0857 |
| B | 0.995 | 19.020 | 24.797 | 0.1068 |
| L | 4.297 | 14.854 | 20.075 | 0.0445 |

**Visual choice: S** — Neutral mountain and water regions remain distinct and avoid an overall brown cast. None recover the synthetic blue sky/water palette.

## C18 — Sailboat

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C18](inputs/C18.png) | ![Reference C18](reference/C18.png) | ![tiny C18](tiny/C18.png) | ![s C18](s/C18.png) | ![b C18](b/C18.png) | ![l C18](l/C18.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.416 | 16.201 | 22.550 | 0.1105 |
| S | 2.093 | 16.135 | 23.568 | 0.1016 |
| B | 2.719 | 22.027 | 29.267 | 0.0760 |
| L | 2.974 | 21.112 | 30.454 | 0.0908 |

**Visual choice: TINY** — A pale blue-gray sky and clean white sails are coherent; all fail the red boat and blue ocean reference colors.

## C19 — Clothing Display

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C19](inputs/C19.png) | ![Reference C19](reference/C19.png) | ![tiny C19](tiny/C19.png) | ![s C19](s/C19.png) | ![b C19](b/C19.png) | ![l C19](l/C19.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.087 | 16.148 | 21.136 | 0.0598 |
| S | 2.453 | 11.761 | 15.284 | 0.1243 |
| B | 1.809 | 15.522 | 21.426 | 0.0594 |
| L | 5.769 | 15.813 | 21.404 | 0.0539 |

**Visual choice: S** — Coherent cloth and contrasting chest pocket without an excessive green cast. None predict the original blue clothing.

## C20 — Geometric Swatches

Provenance: original procedural illustration; Original benchmark illustration, user-authorized use.

| Grayscale input | Color reference | Tiny | S | B | L |
|---|---|---|---|---|---|
| ![Grayscale C20](inputs/C20.png) | ![Reference C20](reference/C20.png) | ![tiny C20](tiny/C20.png) | ![s C20](s/C20.png) | ![b C20](b/C20.png) | ![l C20](l/C20.png) |

| Model | Inference s | ΔE00 | ΔE76 | L error |
|---|---:|---:|---:|---:|
| TINY | 0.481 | 12.344 | 18.023 | 0.0739 |
| S | 0.448 | 12.957 | 19.243 | 0.0781 |
| B | 2.773 | 12.786 | 18.776 | 0.0755 |
| L | 4.536 | 14.428 | 20.941 | 0.0603 |

**Visual choice: L** — Clearer distinction between multiple swatches, including blue, yellow and green. No variant can recover the arbitrary original swatch mapping from grayscale.

## Preference totals

{'tiny': 3, 's': 2, 'b': 5, 'l': 10, 'tie': 0}

[Complete measured metrics CSV](metrics.csv) · [All raw metadata](results.json) · [Reproduction scripts](reproduction/README.md)
