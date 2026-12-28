from pathlib import Path
import json,statistics,html
from collections import Counter
r=Path('matched/evidence');cases=json.loads((r/'cases.json').read_text())
verdicts=[
('Teacher','Both visibly render A7X-29 with a white blemish in 9; Teacher OCR reads exact and 9 is slightly cleaner.'),
('Teacher','Both replace print with cursive-like damaged letters; Teacher strokes are a little more separated. Neither preserves the source style or reads exact.'),
('Tie / neither','Both show CLOSE-like fragments and debris, with no clearly readable final D. Neither meets CLOSED.'),
('MeanFlow','Both badly distort MINT; MeanFlow is less cluttered and has a stronger continuous silhouette. Neither is readable exact.'),
('MeanFlow','Both fail PEACH; MeanFlow retains a recognizable PEACH-like silhouette with fewer disconnected strokes.'),
('Teacher','Readable ROOM 4, less ghosting than visibly doubled, smeared MeanFlow text; font is still heavier than input.'),
('MeanFlow','Both visibly read LINE 8; MeanFlow keeps a cleaner final digit and receives exact OCR, though both modify letter texture.'),
('Tie','Both 08:45 are crisp, correctly aligned, legible, and visually close.'),
('Teacher','Both read $4.80; Teacher numerals have slightly cleaner strokes, though each leaves a noisy dollar sign.'),
('MeanFlow','Both stylize FOREST into outlined letters and debris. MeanFlow is slightly more readable and OCR exact, not faithful printed typography.'),
('Tie / neither','Both appear to omit N (GREE-like) and have warped strokes. Both fail exact GREEN.'),
('MeanFlow','R-019-like sequence remains discernible despite doubled blurry strokes; Teacher has intrusive geometry inside 0 and along 1. Both fail OCR.'),
('Tie / neither','Both read SUNRIS-like but distort final E; similar illegibility. Neither reliably meets SUNRISE.'),
('Teacher','OOLONG is visually more defined in Teacher; both add spurious miniature glyphs beneath, so neither is clean.'),
('MeanFlow','FRIDAY is readable with fewer dark fragmented outline marks; Teacher has added outline fragments. Both changed the font.'),
('MeanFlow','ROVER is readable with clean uniform glyphs; Teacher adds a stray E-like stroke before ROVER and faint extra mark after.'),
('Tie / neither','Both heavily warp the middle of SILENT, MeanFlow smears and Teacher fragments strokes. Neither reliably reads target.'),
('Tie / neither','Both ORION-like with outlined/twisted letters, unintended small artifacts and unreliable OCR.'),
('Tie / neither','Both SUGA-like with very pale disconnected R at right; neither reliable for SUGAR.'),
('MeanFlow','Both read MIX 07; MeanFlow has firmer strokes with fewer split letter fragments, though font is unlike the source.')
]
rows={v:[json.loads((r/v/c['id']/'result.json').read_text()) for c in cases] for v in ('meanflow','teacher')}
cnt=Counter(v[0] for v in verdicts)
head=f"""# PixText 20-case matched typography benchmark — COMPLETE

**40/40 genuine originals (MeanFlow 20/20, Teacher 20/20), including 11 immutable CPU outputs and 29 newly generated Kaggle T4 FP32 outputs.** Independently verified SHA-256 for every output, exact source and mask, seed and settings. All 87 files in the CPU seed archive and every earlier checkpoint byte remained identical. No uncollected Colab result counted.

## Protocol and provenance

20 ordinary synthetic signage/product-label cases; E01 is the exact recovered historical equipment-label pair. PixText receives a bbox and replacement string, not the human-readable instruction; masks are evaluation-only. Seed42, CFG3.3, MeanFlow4 / Teacher25 native Euler steps. Source [3ba8100](https://github.com/ATH-MaaS/PixText/tree/3ba8100171ab54ce26271590332ddb5481664d7b), exact model [f0630bd](https://huggingface.co/ATH-MaaS/PixText/tree/f0630bd03a83a0b3e9012e306359fbb09a8bc491), weights verified unchanged. MF 953,948,480 loaded parameters and Teacher 951,979,840. CPU FP32 and Kaggle T4 CUDA FP32 use upstream exact dense routing-mask SDPA with chunked eager math. T4 adapter widens exact source guard, not checkpoint or routing semantics. GPU PyTorch 2.8.0+cu126, single GPU0 in T4×2 allocation. No paid compute.

The immutable 11 CPU originals were retained rather than rerunning; matched E01–05 both CPU, E06 MF CPU / Teacher GPU, E07–20 both GPU. No pooled speed average across hardware scopes. GPU setup/download/load, OCR, file saving excluded from per-case inference. Initial model load ~8.03s Teacher E06 and 7.33s MF; exact per-case metadata links below.

## Timing and quality

| Metric | MeanFlow | Teacher |
|---|---:|---:|
| All actual originals | 20/20 | 20/20 |
| CPU scope | E01–06 (6) | E01–05 (5) |
| CPU mean inference | 100.197s | 696.691s |
| T4 GPU scope | E07–20 (14) | E06–20 (15) |
| T4 GPU mean inference | 3.316s | 23.632s |
| Matched T4 E07–20 mean | 3.316s | 23.778s |
| T4 range | 3.219–3.633s | 21.598–24.680s |
| Peak CUDA allocated | 3.953 GB | 3.945 GB |
| Stored OCR substring success | 8/20 | 6/20 |
| Strict complete ROI OCR equality | 8/20 | 5/20 |
| Strict ROI OCR equality, matched GPU E07–20 | 7/14 | 3/14 |
| Zero changed pixels outside actual expanded crop | 20/20 | 20/20 |
| Mean changed pixels outside requested bbox | 1197.15 | 1096.80 |
| Visual relative preferences (including imperfect) | {cnt['MeanFlow']} | {cnt['Teacher']} |

**Practical recommendation:** MeanFlow. On the same 14 GPU cases Teacher is {23.77770676242862/3.316393072285718:.2f}× slower and does not consistently improve quality. MeanFlow yields more strict OCR matches; subjective visual review favors MeanFlow {cnt['MeanFlow']}, Teacher {cnt['Teacher']}, ties/neither {cnt['Tie']+cnt['Tie / neither']}. Relative preference does not imply a successful edit. Both preserve every pixel outside the actual expanded crop but may modify pixels beyond the target rectangle and often distort typography; exact font-preservation and OCR verification should gate production. E01 is an OCR false-negative while E16 Teacher substring ROVER hides a malformed extra prefix; strict OCR equality is separately reported. Full-image control OCR did not read every control on any image, but an OCR failure is not proof of changed text. Pixel comparisons establish exterior preservation, not semantic correctness inside crop.

## Original output comparisons

All original PNGs are displayed with exact recorded instruction, settings, raw OCR and actual timing. Relative preferences derive from viewing the decoded originals and enlarged target crops. See [cases](cases.json), [recovery notebook](reproduction/PixText_29_Missing_Originals_Kaggle_Recovery.ipynb), [GPU runner](reproduction/run_gpu_kaggle.py), [download code](reproduction/download_kaggle.py).
"""
parts=[head]
for i,c in enumerate(cases):
 cid=c['id'];m,t=rows['meanflow'][i],rows['teacher'][i]
 def timing(x):return ('Kaggle T4 CUDA FP32' if x.get('platform')=='Kaggle T4 GPU' else 'CPU FP32')+f", {x['inference_seconds']:.3f}s, {x['steps']} steps"
 def desc(x):return 'ROI OCR: '+(html.escape(x['ocr']['target_roi_raw']).replace('|','&#124;').replace('\n','<br>') or '(empty)')+'<br>Strict exact: '+('yes' if x['ocr']['target_roi_raw'].strip()==c['new_text'] else 'no')+f"<br>Outside actual crop: {x['changed_pixels_outside_actual_crop']} changed pixels<br>Outside requested bbox: {x['changed_pixels_outside_target_bbox']}"
 parts.append(f"""### {cid} — {c['old_text']} → {c['new_text']}

**Exact instruction:** {c['prompt']}

Input bbox {c['bbox']}, seed42. Fixture: {c['fixture']}.

| Exact shared input | MeanFlow | Teacher |
|---|---|---|
| <img src="inputs/{cid}.png" width="360" alt="Original input {cid}"> | <img src="meanflow/{cid}/output.png" width="360" alt="MeanFlow original {cid}"> | <img src="teacher/{cid}/output.png" width="360" alt="Teacher original {cid}"> |
| {c['old_text']} → {c['new_text']} | {timing(m)} | {timing(t)} |
| Bbox {c['bbox']} | {desc(m)} | {desc(t)} |
| [Input](inputs/{cid}.png) / [mask](masks/{cid}.png) | [Original](meanflow/{cid}/output.png) · [result JSON](meanflow/{cid}/result.json) | [Original](teacher/{cid}/output.png) · [result JSON](teacher/{cid}/result.json) |

**Visual preference: {verdicts[i][0]}.** {verdicts[i][1]}
""")
parts.append("""## Evidence and reproduction

Complete unmodified downloaded Kaggle archive SHA-256: `127aec94876f6e991b8a509fae29ba729785695b43a466c25e9bdfde498b25ae`, 4,122,907 bytes; contains 40 original PNGs, all input/mask PNGs, per-case metadata and ROI derivatives, original runner and download code. Final notebook generated exactly 29 missing outputs and verified 40/40. GPU session stopped after external archival. The notebook requires the exact private immutable seed archive (SHA-256 `b6b77befeafb764b60342b34d31b9285d78c994ff91321bca8fd0fac746fbe4d`; mounted as .bin, bytes unchanged). No weights or credentials in Git. The original archive and complete ROI derivatives are backed up in Library.
""")
Path('FINAL_README.md').write_text('\n\n'.join(parts))
Path('visual_verdicts.json').write_text(json.dumps([{'id':c['id'],'preference':v[0],'reason':v[1]} for c,v in zip(cases,verdicts)],indent=2))
print(cnt,'report bytes',Path('FINAL_README.md').stat().st_size)
