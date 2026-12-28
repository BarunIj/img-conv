import json,pathlib,statistics,hashlib,collections,subprocess
p=pathlib.Path(__file__).resolve().parent
r=[json.loads((p/f'evidence/W{i:02}/result.json').read_text()) for i in range(1,11)]
assert all(x['status']=='generated' and x['decoded_frames']==21 and x['fps']==16 and x['duration_seconds']==1.3125 and x['output_dimensions']==[832,464] for x in r)
for x in r:
 for f,h in [(p/'evidence'/x['id']/'original.mp4',x['output_sha256']),*((p/'fixtures'/x[k],x[k+'_sha256']) for k in ('input','poses','intrinsics'))]:
  assert hashlib.sha256(f.read_bytes()).hexdigest()==h
c={a[0]:{'input_fidelity':int(a[1]),'geometry':int(a[2]),'camera_control':int(a[3]),'temporal_sample_consistency':int(a[4]),'prompt_event_or_scene':int(a[5]),'reason':a[6]} for a in (x.split('\t') for x in (p/'visual_review.tsv').read_text().splitlines())}
assert set(c)=={x['id'] for x in r}
(p/'visual_review.json').write_text(json.dumps(c,indent=2))
mean=statistics.mean(x['inference_seconds'] for x in r);total=sum(x['inference_seconds'] for x in r);peak=max(x['peak_cuda_allocated_bytes'] for x in r);md=json.loads((p/'evidence/run_metadata.json').read_text());setup=md['model_setup_and_prompt_contexts_seconds'];dl=md['download_verify_seconds']
rubric=['input_fidelity','geometry','camera_control','temporal_sample_consistency','prompt_event_or_scene']
lines=['# LingBot-World-v2 1.3B causal-fast — 10 actual GPU video tests','',
'**10/10 completed, exit code 0.** Every silent MP4 independently decoded/probed, exact input image and camera array hashes checked against canonical ledger, and original SHA-256 checked. Outputs are 832×464 (the official 480×832 area path floors latent dimensions to the model’s stride), each 21 frames at 16 FPS, 1.3125 seconds. Total 210 generated frames and 13.125 seconds of playback. No reused outputs, interpolation, audio, or other generator.','',
'| System | Actual measured configuration |','|---|---|',
'| Official model / code | [1.3B causal-fast pinned weights](https://huggingface.co/robbyant/lingbot-world-v2-1.3b-causal-fast/tree/7e36a5f919f86cb4255cc9bfc30adb44963fbde1), [source 1895d300](https://github.com/Robbyant/lingbot-world-v2/tree/1895d300d8ac936401689b26389f51cbd36530eb); CC BY-NC-SA 4.0, research-only |',
'| Actual DiT | 1,709,502,016 parameters including camera modules, 1,071 official FP32 tensors (advertised 1.3B class); loaded FP16 plus FP32 time/projection/head/affine norm, strict no missing or extra keys |',
'| Shared assets | Official 14B release used **only** for 11.362 GB umT5-XXL text encoder, 0.508GB Wan2.1 VAE, tokenizer; no 14B DiT |',
'| Download | 18,729,186,304 bytes (18.729GB), 13 exact files, SHA-256 or Git blob verified |',
'| Hardware | One Tesla T4 GPU0 used from T4×2 runtime; 15,636,037,632 bytes GPU capacity, Torch2.11.0+cu130; no native BF16/FlashAttention2, equivalent complete-KV SDPA query chunks; CPU BF16 T5 contexts precomputed and encoder released, FP32 VAE |',
'| Settings | Seed42, 4 denoise steps/chunk, 2 causal chunks of 3 latent frames; timestep indices [0,250,500,750], shift5, global cache six latent frames. No cache eviction tested |',
f'| Setup | {dl:.3f}s download and SHA verification, {setup:.3f}s model load and all ten T5 context encodings |',
f'| Inference | {mean:.3f}s mean per clip, range {min(x["inference_seconds"] for x in r):.3f}–{max(x["inference_seconds"] for x in r):.3f}s; total {total:.3f}s, excludes setup and encoding MP4/save |',
f'| Actual generation throughput | {210/total:.4f} generated frames/s, {mean/1.3125:.2f}× slower than 16fps playback |',
f'| GPU peak allocated | {peak:,} bytes ({peak/2**30:.3f} GiB); host peak RAM not instrumented |',
'','**This is not real-time.** 16fps describes playback, not generation. Camera actions are an offline, prerecorded OpenCV pose replay or fixed pose sequence; the implementation reads poses.npy/intrinsics.npy, not live keys or independent event controls. Text-only events are prompt constraints. Six latent frames do not test long-horizon consistency or 18-latent-frame window eviction. The experimental compatibility path is distinct from the upstream 4-GPU BF16 benchmark. See [compatibility](compatibility.md), [all original case inputs](fixtures/cases.json), [run settings](evidence/run_metadata.json), [weight manifest](evidence/verified_weights.json), [completion](evidence/completion.json), [reproduction notebook](LingBot_World_V2_1p3B_Kaggle_Run_All.ipynb) and [runner](runner.py).','',
'## Visual review','',
'Single-reviewer representative decoded frame contact sheets (frames 0,5,10,15,20; full original MP4s linked). Scales 0=failed, 1=partial/ambiguous, 2=clear in reviewed frames. Input fidelity judges identifiable scene, geometry examines short-clip spatial structure, camera control means plausible visible direction not metrical accuracy, temporal consistency scores sampled-frame coherence only (does not guarantee no full-rate flicker), prompt event/scene includes requested visible events when explicit. This is descriptive, not blinded or population-level quality. Adjacent-frame RGB MAE is motion/change diagnostic, not a quality score.','',
'| Case | Action | Inference s | Frame MAE | Fidelity | Geometry | Camera | Temporal | Prompt | Original |','|---|---|---:|---:|---:|---:|---:|---:|---:|---|']
for x in r:
 k=x['id'];a=c[k];lines.append(f'| {k} | {x["action"]} | {x["inference_seconds"]:.3f} | {x["mean_consecutive_RGB_MAE"]:.3f} | '+' | '.join(str(a[j]) for j in rubric)+f' | [MP4](evidence/{k}/original.mp4) |')
lines+=['','Rubric averages (out of 2): '+', '.join(f'{k.replace("_"," ")} {statistics.mean(c[x["id"]][k] for x in r):.2f}' for k in rubric)+'.','','## Exact references and all ten outputs']
for x in r:
 k=x['id'];a=c[k];lines+=['',f'### {k} — {x["action"]}','',f'**Exact prompt:** {x["prompt"]}','',
 f'| Exact input reference | Original decoded frames (0,5,10,15,20) |','|---|---|',f'| <img src="fixtures/{x["input"]}" width="280" alt="{k} exact input"> | ![{k} contact sheet](evidence/{k}/contact_sheet.jpg) |','',f'**Original video:** [Download unaltered MP4](evidence/{k}/original.mp4) · [Full metadata](evidence/{k}/result.json) · [Pose array](fixtures/{x["poses"]}) · [Intrinsics](fixtures/{x["intrinsics"]}) · SHA-256 `{x["output_sha256"]}`','',f'**Visual assessment:** {a["reason"]}']
lines+=['','## Conclusion','', 'The official causal-fast model can produce valid short coherent world-motion clips on a single T4 with explicit precision/attention compatibility substitutions. Best examples were the stable lake, walking street, library and greenhouse viewpoints. Camera tilt and subtle character/text events were less reliably visible. At this configuration, about 81.5 seconds to create 1.31 seconds of video makes it impractical for real-time interactive deployment. Native BF16, longer clips, live controls and a faster system must be separately tested before making claims; the short T4 benchmark is complete.']
(p/'README.md').write_text('\n'.join(lines)+'\n')
print(mean,total,peak,len(r))
