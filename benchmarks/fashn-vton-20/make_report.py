"""Create GitHub-compatible inline three-image report for actual available VTON results."""
import json,pathlib,statistics,html
root=pathlib.Path(__file__).resolve().parent
cases=json.loads((root/'cases.json').read_text());reviews=json.loads((root/'reviews.json').read_text())
def esc(s):return html.escape(str(s))
results={c['id']:json.loads((root/'results'/c['id']/'result.json').read_text()) for c in cases if (root/'results'/c['id']/'result.json').exists()}
complete=[m for m in results.values() if m.get('status')=='generated']
fresh=[m for m in complete if not m.get('historical_prior_run')]
lines=['# FASHN VTON v1.5 — 20-case local CPU virtual try-on benchmark','',
 f'**Status: {"COMPLETE" if len(complete)==20 else "PARTIAL CHECKPOINT — benchmark in progress"}. Verified actual output images: {len(complete)}/20.** This is a maskless virtual try-on task (no text-prompt model input), not a generic image-editing benchmark. Each case received the exact target person and garment PNGs shown. Expected task descriptions below are human-readable criteria only. No image generator supplied any evaluation outputs.','',
 '## Model and methodology','',
 '- Official pinned [FASHN VTON v1.5](https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea), Apache-2.0 model; main 971,813,808 learned parameters. Official parser adds 64,006,866 parameters, and DWPose/YOLOX ONNX pose stack runs on CPU. The parser inherits NVIDIA SegFormer terms; research testing is not blanket commercial clearance.',
 '- Native 576×864, official fast Euler 20 steps, CFG1.5, seed42, skip CFG final step=1, segmentation_free=true. CPU BF16 checkpoint with strict meta load (unchanged model weights); parser FP32, Torch 2.8 CPU and ORT thread caps. No GPU or runtime external service.',
 '- Exactly 20 distinct pairs. Two official example photos (same archived original) and 14 new deterministic synthetic garment product illustrations. 15 tops, 3 bottoms and 2 one-pieces; one historical case retained with exact SHA and separately reported time. Other 19 cases are current CPU tests. This tests controlled fabric shape/pattern/style transfer and two target poses, not broad person diversity or photographic product performance. Synthetic garment illustrations are explicitly not garment photos.',
 '- Source photo [upstream examples](https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea/examples/data) included in Apache-licensed project. No additional person images or user personal data. Original synthetic fixtures and provenance/hashes in [cases.json](cases.json) and [fixture_provenance.json](fixture_provenance.json).',
 '- No paired ground truth exists. Human visual review grades garment match (0 wrong,1 partial,2 expected category/color/design visibly transferred) and subject preservation (0 large drift,1 notable local drift,2 broadly preserved). Strict pass requires both 2. Fixed-region RGB MAE compares resized source and output on manually chosen stable face/hat/hair/background/non-target-pants patches; lower is better only as a diagnostic, not validated face identity or segmentation metric. MAE can be affected by geometry and resizing.',
 '', '## Summary','',
 '| Status | Count |','|---|---:|',f'| Actual output images SHA verified | {len(complete)}/20 |',f'| Current local CPU results | {len(fresh)}/19 |',f'| Historical verified prior result | {sum(m.get("historical_prior_run",False) for m in complete)} |',f'| Failed attempts (not generated) | {sum(m.get("status")=="failed" for m in results.values())} |',f'| Not yet generated | {20-len(complete)} |',f'| Strict visual pass | {sum(r.get("garment_score")==2 and r.get("preservation_score")==2 for r in reviews.values())}/{len(reviews)} reviewed |',
 '', '| Timing | Seconds |','|---|---:|']
if fresh:
 for label,k in [('New inference mean','inference_seconds_including_pose_and_parsing'),('New load mean','model_load_seconds')]:
  lines.append(f'| {label} | {statistics.mean(m[k] for m in fresh):.3f} |')
 lines.append(f'| Total new inference | {sum(m["inference_seconds_including_pose_and_parsing"] for m in fresh):.3f} |')
 lines.append(f'| Peak new RSS (GiB) | {max(m["peak_RSS_KiB"] for m in fresh)/1024**2:.3f} |')
if results.get('V01',{}).get('status')=='generated':lines.append(f'| Historical V01 inference (separate) | {results["V01"]["inference_seconds_including_pose_and_parsing"]:.3f} |')
lines+=['','## Individual outputs','']
for c in cases:
 i=c['id'];m=results.get(i,{});r=reviews.get(i)
 lines += [f'### {i} — {c["category"]} / {c["garment_photo_type"]}','',f'**Task:** {c["task"]}','',
 '<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>',
 f'<td><img alt="{i} target person" src="fixtures/{c["person"]}" width="250"></td>',
 f'<td><img alt="{i} garment reference" src="fixtures/{c["garment"]}" width="250"></td>',
 f'<td><img alt="{i} original FASHN result" src="results/{i}/output.png" width="250"></td>' if m.get('status')=='generated' else '<td>Not generated yet</td>', '</tr></table>','']
 if m.get('status')=='generated':
  lines.append(f'**Time:** {m["inference_seconds_including_pose_and_parsing"]:.3f}s inference (pose + parsing included), {m["model_load_seconds"]:.3f}s model load; output {m["output_size"][0]}×{m["output_size"][1]}; peak RSS {m["peak_RSS_KiB"]/1024**2:.3f}GiB.')
  if m.get('historical_prior_run'):lines.append('**Historical original:** separately timed prior CPU session, not pooled with fresh performance.')
  if r:lines+=['',f'**Verdict:** {r["verdict"]} (garment {r["garment_score"]}/2; preservation {r["preservation_score"]}/2). {r["reason"]}']
  if m.get('preservation_diagnostic'):
   lines+=['','**Fixed-region RGB MAE (0–255):** '+', '.join(f'{k} {v["RGB_MAE_0_255"]:.2f}' for k,v in m['preservation_diagnostic'].items())+'.']
  lines += ['', f'**Output SHA256:** `{m["output_sha256"]}`', f'[Actual metrics and settings JSON](results/{i}/result.json)']
 elif m.get('status')=='failed':lines += ['**Failure:** '+str(m.get('error','Unknown failure'))]
 else:lines += ['**Status:** pending. No result has been claimed.']
 lines += ['',f'**Input SHA256:** person `{c["person_sha256"]}`; garment `{c["garment_sha256"]}`.','']
lines+=['## Reproduction','',
 '1. Materialize the immutable fixture files using this report directory. For source code and assets, use the revisions in each case JSON.',
 '2. Install Torch 2.8 CPU and matching torchvision, ONNX Runtime 1.23.2, transformers 4.57.6, einops, scipy, OpenCV, Pillow, pytorch dependencies, and pinned upstream source. Use [bootstrap.sh](bootstrap.sh) and [requirements_cpu.txt](requirements_cpu.txt) for CPU setup and [download.py](download.py) for verified checkpoint downloads; [model_manifest.json](model_manifest.json) lists exact pinned files and hashes.',
 '3. Run [run_single.py](run_single.py) with a case ID on CPU. Run [checkpoint.py](checkpoint.py) to validate each completed case and build a local recovery archive. The runner uses original checkpoint BF16 CPU and does not modify checkpoint tensors.',
 '4. [make_cases.py](make_cases.py) recreates synthetic fixture illustrations from the archived upstream sample photos; provided fixture PNG bytes are canonical. Review scores and observations are in [reviews.json](reviews.json).',
 '', 'Full original output PNGs, not screenshots or re-encoded previews, are embedded above.']
(root/'README.md').write_text('\n'.join(lines)+'\n')
