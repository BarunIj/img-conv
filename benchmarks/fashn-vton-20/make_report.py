"""Create inline three-image exact-pair report; separate CPU and GPU measured groups."""
import json,pathlib,statistics
root=pathlib.Path(__file__).resolve().parent
cases=json.loads((root/'cases.json').read_text());reviews=json.loads((root/'reviews.json').read_text())
results={c['id']:json.loads((root/'results'/c['id']/'result.json').read_text()) for c in cases if (root/'results'/c['id']/'result.json').exists()}
complete=[m for m in results.values() if m.get('status')=='generated']
gpu=[m for m in complete if m.get('inference_device','').startswith('cuda')]
history=[m for m in complete if m.get('historical_prior_run')]
fresh=[m for m in complete if m not in history and m not in gpu]
n=len(complete);codequote=chr(96)
lines=[
 '# FASHN VTON v1.5 — 20-case exact-pair '+('CPU and GPU fallback' if gpu else 'local CPU')+' virtual try-on benchmark','',
 f'**Status: {"COMPLETE" if n==20 else "PARTIAL CHECKPOINT — benchmark in progress"}. Verified actual output images: {n}/20.** This is maskless virtual try-on (not text-conditioned image editing). Each case received exact person and garment PNGs shown below. Human-readable task descriptions define assessment criteria only. No external image generator supplied any evaluation outputs.','',
 '## Model and methodology','',
 '- Official pinned [FASHN VTON v1.5](https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea), Apache-2.0 model; main 971,813,808 learned parameters. Official parser adds 64,006,866 parameters, and DWPose/YOLOX ONNX pose stack runs on CPU. The parser inherits NVIDIA SegFormer terms; research testing is not blanket commercial clearance.',
 '- Native 576×864, official fast Euler 20 steps, CFG1.5, seed42, skip CFG final step=1, segmentation_free=true. CPU runs use original BF16 checkpoint with strict meta state assignment, parser FP32, Torch 2.8 CPU and ORT thread caps.'+(' GPU fallback uses native BF16 on compatible hardware or official source FP32 on pre-Ampere T4 (not an unverified FP16 cast). Exact source/garment bytes and sampling settings remain unchanged; pinned CPU FP32 pose/parser preprocess. GPU and CPU timings are separate and stochastic tensors can differ across devices.' if gpu else ' No GPU result has been generated in the CPU group.'),
 '- Exactly 20 distinct pairs. Two official sample photos and 14 deterministic synthetic garment product illustrations: 15 tops, 3 bottoms, 2 one-pieces. One historical CPU case retained with exact raw image SHA and separately reported time.'+(f' {len(fresh)} fresh CPU cases and {len(gpu)} actual GPU fallback cases now available, with the seven prior CPU originals retained.' if gpu else f' {len(fresh)} additional local CPU results currently verified.')+' This is controlled garment style/shape transfer across two poses, not comprehensive person diversity or photographic product fidelity; synthetic illustrations are explicitly not real garment photos.',
 '- Source photo [upstream examples](https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea/examples/data) included in Apache-licensed project. No additional person images or user personal data. Original synthetic fixtures and provenance/hashes in [cases.json](cases.json) and [fixture_provenance.json](fixture_provenance.json).',
 '- No paired ground truth exists. Visual review grades garment match (0 wrong,1 partial,2 expected category/color/design visibly transferred) and subject preservation (0 large drift,1 notable local drift,2 broadly preserved). Strict pass requires both 2. Fixed-region RGB MAE compares resized source and output on manually chosen stable face/hat/hair/background/non-target-pants patches: lower is better only as a diagnostic, not a validated face identity or segmentation metric; MAE can be affected by geometry and resizing.',
 '', '## Summary','','| Status | Count |','|---|---:|',
 f'| Actual output images SHA verified | {n}/20 |',f'| Fresh local CPU results | {len(fresh)} |',f'| Historical verified CPU result | {len(history)} |',f'| Actual GPU fallback results | {len(gpu)} |',
 f'| Failed attempts (not generated) | {sum(m.get("status")=="failed" for m in results.values())} |',f'| Not yet generated | {20-n} |',
 f'| Strict visual pass | {sum(r.get("garment_score")==2 and r.get("preservation_score")==2 for r in reviews.values())}/{len(reviews)} reviewed |',
 '', '| Timing / resource metric | Value |','|---|---:|']
if fresh:
 for label,k in [('Fresh CPU inference mean (s)','inference_seconds_including_pose_and_parsing'),('Fresh CPU per-case model-load mean (s)','model_load_seconds')]:
  lines.append(f'| {label} | {statistics.mean(m[k] for m in fresh):.3f} |')
 lines.append(f'| Total fresh CPU inference (s) | {sum(m["inference_seconds_including_pose_and_parsing"] for m in fresh):.3f} |')
 lines.append(f'| Peak fresh CPU RSS (GiB) | {max(m["peak_RSS_KiB"] for m in fresh)/1024**2:.3f} |')
if history:
 lines.append(f'| Historical V01 inference (s, separate) | {history[0]["inference_seconds_including_pose_and_parsing"]:.3f} |')
if gpu:
 groups={}
 for m in gpu:groups.setdefault((m['hardware'],m['actual_model_dtype']),[]).append(m)
 for (hw,dtype),ms in groups.items():
  k=f'{hw} / {dtype}'
  lines.append(f'| {k}: actual outputs | {len(ms)} |')
  lines.append(f'| {k}: mean inference incl CPU preprocess (s) | {statistics.mean(m["inference_seconds_including_pose_and_parsing"] for m in ms):.3f} |')
  lines.append(f'| {k}: total inference (s) | {sum(m["inference_seconds_including_pose_and_parsing"] for m in ms):.3f} |')
  loads=sorted({round(m["model_load_seconds"],3) for m in ms})
  lines.append(f'| {k}: observed shared model loads (s, not per-case) | {", ".join(map(str,loads))} |')
  lines.append(f'| {k}: peak allocated GPU VRAM (MiB) | {max(m["peak_gpu_memory_allocated_mib"] for m in ms):.1f} |')
  lines.append(f'| {k}: peak reserved GPU VRAM (MiB) | {max(m["peak_gpu_memory_reserved_mib"] for m in ms):.1f} |')
 lines+=['','Do not pool CPU and GPU speeds: GPU model load is shared across cases and precision/hardware differ. Equal seed does not imply identical noise tensors across devices.']
lines+=['','## Visual assessment by garment category','',
 '| Category | Reviewed | Garment strong (2/2) | Partial (1/2) | Major garment failure (0/2) | Preservation strong (2/2) | Strict both strong |',
 '|---|---:|---:|---:|---:|---:|---:|']
for category in dict.fromkeys(c['category'] for c in cases):
 rs=[reviews[c['id']] for c in cases if c['category']==category and c['id'] in reviews and results.get(c['id'],{}).get('status')=='generated']
 if not rs:continue
 counts=[sum(r['garment_score']==score for r in rs) for score in (2,1,0)]
 pres=sum(r['preservation_score']==2 for r in rs)
 strict=sum(r['preservation_score']==2 and r['garment_score']==2 for r in rs)
 lines.append(f'| {category} | {len(rs)} | {counts[0]} | {counts[1]} | {counts[2]} | {pres} | {strict} |')
if n==20:
 lines+=['','**Interpretation:** All 20 cases generated valid original images, but zero satisfied this intentionally strict visual rubric. The strongest use case in these exact fixtures is tops (broad color, shape and neckline transfers); subjects/backgrounds often remain recognizable, but hems, fingers, waist and garment fine details frequently drift. All five bottoms/one-piece cases exhibit major or partial garment-length/layering errors. This is not evidence of reliable full-body virtual try-on or accurate product-detail reproduction. Recommend testing real photographed garment flat-lays and broader person poses before production, especially bottoms and one-piece garments. These scores describe these controlled synthetic and official sample cases only, not a general population or paired ground-truth benchmark.']
lines+=['','## Individual outputs','']
for c in cases:
 i=c['id'];m=results.get(i,{});r=reviews.get(i)
 lines += [f'### {i} — {c["category"]} / {c["garment_photo_type"]}','',f'**Task:** {c["task"]}','',
 '<table><tr><th>Exact person input</th><th>Exact garment input</th><th>Actual FASHN output</th></tr><tr>',
 f'<td><img alt="{i} target person" src="fixtures/{c["person"]}" width="250"></td>',
 f'<td><img alt="{i} garment reference" src="fixtures/{c["garment"]}" width="250"></td>',
 f'<td><img alt="{i} original FASHN result" src="results/{i}/output.png" width="250"></td>' if m.get('status')=='generated' else '<td>Not generated yet</td>', '</tr></table>','']
 if m.get('status')=='generated':
  if m in gpu:
   lines.append(f'**Runtime:** {m["hardware"]}, {m["actual_model_dtype"]} diffusion, pinned CPU FP32 pose/parser; {m["inference_seconds_including_pose_and_parsing"]:.3f}s inference (including CPU preprocessing), shared model load {m["model_load_seconds"]:.3f}s (not per-case), peak GPU allocated/reserved {m["peak_gpu_memory_allocated_mib"]:.1f}/{m["peak_gpu_memory_reserved_mib"]:.1f}MiB, peak CPU RSS {m["peak_CPU_RSS_KiB"]/1024**2:.3f}GiB, actual {m["output_size"][0]}×{m["output_size"][1]}.')
  else:
   lines.append(f'**Runtime:** local CPU BF16, {m["inference_seconds_including_pose_and_parsing"]:.3f}s inference (pose + parsing included), {m["model_load_seconds"]:.3f}s model load, peak RSS {m["peak_RSS_KiB"]/1024**2:.3f}GiB, output {m["output_size"][0]}×{m["output_size"][1]}.')
  if m.get('historical_prior_run'):lines.append('**Historical original:** separately timed prior CPU session, not pooled with fresh performance.')
  if r:lines+=['',f'**Verdict:** {r["verdict"]} (garment {r["garment_score"]}/2; preservation {r["preservation_score"]}/2). {r["reason"]}']
  if m.get('preservation_diagnostic'):
   lines+=['','**Fixed-region RGB MAE (0–255):** '+', '.join(f'{k} {v["RGB_MAE_0_255"]:.2f}' for k,v in m['preservation_diagnostic'].items())+'.']
  lines+=['',f'**Output SHA256:** {codequote}{m["output_sha256"]}{codequote}',f'[Actual metrics and settings JSON](results/{i}/result.json)']
 elif m.get('status')=='failed':lines+=['**Failure:** '+str(m.get('error','Unknown failure'))]
 else:lines+=['**Status:** pending. No result has been claimed.']
 lines+=['',f'**Input SHA256:** person {codequote}{c["person_sha256"]}{codequote}; garment {codequote}{c["garment_sha256"]}{codequote}.','']
if gpu:
 lines+=['## GPU fallback reproduction','',
 'The [exact remaining13 Kaggle/Colab notebook](FASHN_VTON_Exact_Remaining_13_GPU_Fallback.ipynb) uses unchanged source references and pinned model weights. Archive raw originals, verify every SHA-256 and retain the seven actual CPU outputs; the [GPU ingest script](ingest_gpu_checkpoint.py) validates evidence without replacing any different existing result.','']
lines+=['## CPU reproduction','',
 '1. Materialize the immutable fixture files using this report directory. For source code and assets, use the revisions in each case JSON.',
 '2. Install Torch 2.8 CPU and matching torchvision, ONNX Runtime 1.23.2, transformers 4.57.6, einops, scipy, OpenCV, Pillow and pinned upstream source. Use [bootstrap.sh](bootstrap.sh) and [requirements_cpu.txt](requirements_cpu.txt) for CPU setup and [download.py](download.py) for exact checkpoint downloads; [model_manifest.json](model_manifest.json) lists pinned files and hashes.',
 '3. Run [run_single.py](run_single.py) with a case ID on CPU. Run [checkpoint.py](checkpoint.py) to validate each completed case and build a local recovery archive. The runner uses original checkpoint BF16 CPU and does not modify checkpoint tensors.',
 '4. [make_cases.py](make_cases.py) recreates the synthetic garment illustrations from archived upstream sample photos; the provided fixture PNG bytes are canonical. Review scores and observations are in [reviews.json](reviews.json).',
 '', 'Full original output PNGs, not screenshots or re-encoded previews, are embedded above.']
(root/'README.md').write_text('\n'.join(lines)+'\n')
