import pathlib,json,ast
P=pathlib.Path(__file__).parent
n=json.loads((P/"WorldCam_1p3B_10_Neutral_Trajectory_Benchmark.ipynb").read_text())
n["cells"][0]["source"]=["# Experimental WorldCam T4 precision/offload smoke (not validated inference)\n","**0 model outputs.** Original pinned weights, same native 832×480, 65-frame neutral input, 64-step progressive schedule, CFG4, seed42, one AR rollout. BF16→FP16 is NOT bit-equivalent. CPU offload + mathematically equivalent SDPA memory-efficient backend, no attention truncation. Stop on out-of-range weights, non-finite embeddings/latents, unavailable efficient kernel, OOM or failure. No full benchmark unless smoke succeeds and is separately authorized.\n"]
c="".join(n["cells"][1]["source"]).replace('MODE="preflight" # preflight | smoke | ten; do not change until authorized H100 available','MODE="preflight" # preflight | smoke ; wait for assigned T4 GPU').replace('"H100" in gpu.name and gpu.total_memory>=75*1024**3 and torch.cuda.is_bf16_supported()','"T4" in gpu.name and gpu.total_memory>=14*1024**3').replace('official_h100_bf16_preflight','experimental_t4_fp16_preflight').replace('Official H100 80 GB / native BF16 required for this reproducibility route. T4 is not validated; no fallback claimed.','Experimental T4 GPU not available; stop.')
c=c.replace('if MODE!="preflight" and not ok:', 'assert MODE in ("preflight","smoke")\nif MODE!="preflight" and not ok:')
n["cells"][1]["source"]=c.splitlines(True)
c="".join(n["cells"][2]["source"])
# avoid installing optional CUDA-only FlashAttention on Turing; explicitly log filtered pins and refuse unrecognized install errors
c=c.replace('run([sys.executable,"-m","pip","install","-r",SRC/"requirements.txt"])','''req=SRC/"requirements.txt"
 lines=req.read_text().splitlines()
 filtered=[l for l in lines if not any(k in l.lower() for k in ("flash-attn","flash_attn","sageattention"))]
 req2=ROOT/"t4_requirements.txt";req2.write_text("\\n".join(filtered)+"\\n")
 print("Optional CUDA attention packages omitted:",[l for l in lines if l not in filtered])
 run([sys.executable,"-m","pip","install","-r",req2])
 # Apply narrowly checked dtype substitution only in AR setting region; no schedule changes.
 patch=SRC/"diffsynth/pipelines/wan_video_new.py"
 original=patch.read_text()
 assert original.count("torch.bfloat16")==9
 pos=original.index("        # Inference Progressive Noise Scheduling")
 prefix,tail=original[:pos],original[pos:]
 assert tail.count("torch.bfloat16")==7
 patch.write_text(prefix+tail.replace("torch.bfloat16","self.torch_dtype"))
 (ROOT/"t4_patch_record.json").write_text(json.dumps({"path":str(patch.relative_to(SRC)),"before_sha256":hashlib.sha256(original.encode()).hexdigest(),"after_sha256":sha(patch),"exact_replacements":7},indent=2))''')
n["cells"][2]["source"]=c.splitlines(True)
c="".join(n["cells"][3]["source"])
c=c.replace('pipe=WanVideoPipeline(torch_dtype=torch.bfloat16,device="cuda")','''# A numerical parity check for the actual efficient CUDA backend; no forced math fallback.
 from torch.nn.attention import sdpa_kernel,SDPBackend
 import torch.nn.functional as F
 gen=torch.Generator(device="cuda").manual_seed(42)
 q,k,v=[torch.randn((1,4,128,64),generator=gen,device="cuda",dtype=torch.float16) for _ in range(3)]
 with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):y=F.scaled_dot_product_attention(q,k,v)
 with sdpa_kernel(SDPBackend.MATH):ref=F.scaled_dot_product_attention(q.float(),k.float(),v.float())
 assert torch.isfinite(y).all()
 err=(ref-y.float()).abs().max().item()
 assert err<0.01,err
 print("efficient SDPA FP16 small-probe max abs error",err)
 import diffsynth.models.wan_video_dit as ditmod
 ditmod.FLASH_ATTN_3_AVAILABLE=False;ditmod.FLASH_ATTN_2_AVAILABLE=False;ditmod.SAGE_ATTN_AVAILABLE=False
 pipe=WanVideoPipeline(torch_dtype=torch.float16,device="cuda")''')
c=c.replace('torch_dtype=pipe.torch_dtype)','torch_dtype=torch.bfloat16)')
c=c.replace('for m in (pipe.text_encoder,pipe.vae,pipe.dit):m.to(pipe.device,dtype=pipe.torch_dtype)','''# Retain original BF16 storage on CPU. Check full loaded weights in bounded chunks.
 for m in (pipe.text_encoder,pipe.vae,pipe.dit):
  for name,param in m.named_parameters():
   for chunk in param.detach().flatten().split(1048576):
    assert torch.isfinite(chunk).all(),f"Non-finite stored weight {name}"
    assert chunk.abs().max().item()<=65504,f"FP16 overflow risk {name}"
 # Use upstream offload mechanism; text encoder and denoiser computations are FP16,
 # original weights remain BF16. The smaller smoke is not a full benchmark.
 pipe.enable_vram_management(vram_limit=9.0)
 # Stop on nonfinite outputs from prompt embedder or denoiser (no replacement).
 encode=pipe.prompter.encode_prompt
 def finite_encode(*a,**kw):
  z=encode(*a,**kw);assert torch.isfinite(z).all(),"Non-finite text embeddings";return z
 pipe.prompter.encode_prompt=finite_encode
 orig_model_fn=pipe.model_fn
 def finite_model(*a,**kw):
  assert torch.isfinite(kw["latents"]).all(),"Nonfinite incoming latents"
  with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):z=orig_model_fn(*a,**kw)
  assert torch.isfinite(z).all(),"Nonfinite denoiser output";return z
 pipe.model_fn=finite_model''')
c=c.replace('manifest["cases"][:1 if MODE=="smoke" else 10]','manifest["cases"][:1]').replace('num_ar_steps=1 if MODE=="smoke" else 50','num_ar_steps=1').replace('row["mode"]=MODE','row["mode"]=MODE;row["precision"]="experimental_fp16_compute_bf16_cpu_storage";row["sdpa_probe_max_abs_error"]=err;row["ar_rollouts"]=1')
n["cells"][3]["source"]=c.splitlines(True)
for c in n["cells"]:
 if c["cell_type"]=="code": ast.parse("".join(c["source"]))
out=P/"WorldCam_Experimental_T4_OneAR_Smoke.ipynb";out.write_text(json.dumps(n,indent=1)+"\n")
print(out)
