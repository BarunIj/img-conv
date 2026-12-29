import os,sys,time,json,hashlib,shutil,subprocess,urllib.request,zipfile,argparse,copy,uuid,statistics
from pathlib import Path
ROOT=Path(os.environ.get("DWD_ROOT","/kaggle/temp/dwd_benchmark"))
EVID=Path(os.environ.get("DWD_EVID","/kaggle/working/dwd_evidence"))
ROOT.mkdir(parents=True,exist_ok=True);EVID.mkdir(parents=True,exist_ok=True)
def sha(p):
    return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def save(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(obj,indent=2,ensure_ascii=False));tmp.replace(p)
m=json.loads((ROOT/'manifest.json').read_text());cases=json.loads((ROOT/'cases.json').read_text())
assert len(cases)==50 and [c['id'] for c in cases]==[f'T{i:02}' for i in range(1,51)]
assert all(c['width']==1024 and c['height']==1024 and c['seed']==42 for c in cases)
ap=argparse.ArgumentParser();ap.add_argument('--preflight-only',action='store_true');a=ap.parse_args()
os.environ["CUDA_VISIBLE_DEVICES"]="0"
import torch,psutil
assert torch.cuda.is_available();gpu=torch.cuda.get_device_properties(0)
assert "T4" in gpu.name and torch.cuda.get_device_capability(0)==(7,5),gpu.name
free,total=torch.cuda.mem_get_info(0)
assert free>=12*2**30,f"Need >=12 GiB free before load, have {free}"
assert psutil.virtual_memory().available>=22*2**30,"Need >=22 GiB available host RAM for unquantized weights"
remaining=sum(f['bytes'] for f in m['weights'] if not (ROOT/'ComfyUI'/f['local']).exists())
assert shutil.disk_usage(ROOT).free>remaining+5*2**30,"Insufficient temporary storage"
q=torch.randn(1,2,64,64,device='cuda:0',dtype=torch.float16)
with torch.no_grad():
    s=torch.nn.functional.scaled_dot_product_attention(q,q,q)
    assert torch.isfinite(s).all().item() and s.dtype==torch.float16
del q,s;torch.cuda.empty_cache()
preflight={"gpu":gpu.name,"gpu_total":total,"gpu_available":free,"torch":torch.__version__,"cuda":torch.version.cuda,"native_bf16":False,"fp16_sdpa_smoke":True,"host_ram_available":psutil.virtual_memory().available,"free_disk":shutil.disk_usage(ROOT).free,"exact_weights_bytes":m['exact_total_weight_bytes']}
save(EVID/'preflight.json',preflight);print(json.dumps(preflight),flush=True)
if a.preflight_only:sys.exit(0)
comfy=ROOT/'ComfyUI'
assert subprocess.check_output(['git','-C',str(comfy),'rev-parse','HEAD'],text=True).strip()==m['comfyui_revision']
for name,expected in m['official_node_code'].items():
    path=comfy/'custom_nodes'/name;assert sha(path)==expected,path
wfpath=ROOT/'official_workflow.json';assert sha(wfpath)==m['official_api_workflow_sha256']
graph=json.loads(wfpath.read_text())
assert graph['3']['class_type']=='PrunaLoadDWDHead' and graph['14']['class_type']=='PrunaDWDDecode'
assert graph['11']['inputs']['steps']==4 and graph['12']['inputs']['step']==3
assert graph['8']['class_type']=='BasicGuider' and 'vae' not in graph['14']['inputs']
for f in m['weights']:
    path=comfy/f['local'];path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():assert path.stat().st_size==f['bytes'] and sha(path)==f['sha256'],path;print("Verified cached",path.name,flush=True);continue
    url=f"https://huggingface.co/{f['repo']}/resolve/{f['revision']}/{f['filename']}"
    tmp=path.with_suffix('.part');t=time.monotonic()
    subprocess.run(['curl','-fsSL','--retry','2','--retry-delay','3','--max-time','1800','-C','-',url,'-o',str(tmp)],check=True)
    assert tmp.stat().st_size==f['bytes'] and sha(tmp)==f['sha256'],path
    tmp.replace(path);print('Verified official',path.name,path.stat().st_size,'seconds',time.monotonic()-t,flush=True)
graph['16']={"class_type":"BenchmarkDWDModelAudit","inputs":{"model":["3",0]}};graph['8']['inputs']['model']=['16',0]
graph['17']={"class_type":"BenchmarkDWDImageAudit","inputs":{"image":["14",0]}};graph['15']['inputs']['images']=['17',0]
assert not any('VAE' in node['class_type'] or 'Reference' in node['class_type'] for node in graph.values())
audit=EVID/'audit.jsonl';env=os.environ.copy();env.update(CUDA_VISIBLE_DEVICES='0',DWD_AUDIT_LOG=str(audit),PYTHONUNBUFFERED='1')
out=EVID/'outputs';out.mkdir(exist_ok=True)
workout=ROOT/'comfy_output';workout.mkdir(exist_ok=True)
flags=['--listen','127.0.0.1','--port','8188','--disable-auto-launch','--cuda-device','0','--fp16-unet','--fp16-text-enc','--use-pytorch-cross-attention','--disable-xformers','--disable-dynamic-vram','--disable-async-offload','--disable-cuda-graphs','--disable-comfy-compiler','--disable-smart-memory','--reserve-vram','2','--preview-method','none','--output-directory',str(workout),'--disable-all-custom-nodes','--whitelist-custom-nodes','pruna_dwd','benchmark_dwd_audit']
log=EVID/'comfy.log'
with log.open('w') as fh:
    server=subprocess.Popen([sys.executable,'-u','main.py',*flags],cwd=comfy,env=env,stdout=fh,stderr=subprocess.STDOUT)
def req(route,data=None,timeout=15):
    req=urllib.request.Request('http://127.0.0.1:8188'+route,data=(json.dumps(data).encode() if data is not None else None),headers={'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(req,timeout=timeout))
def checkpoint():
    tmp=EVID.parent/'DWD_50_checkpoint.tmp';dst=EVID.parent/'DWD_50_checkpoint.zip'
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
        for p in sorted(EVID.rglob('*')):
            if p.is_file() and not p.name.endswith('.tmp'):z.write(p,p.relative_to(EVID.parent))
        for name in ('manifest.json','cases.json','official_workflow.json','runner.py','benchmark_audit.py'):
            z.write(ROOT/name,'reproduction/'+name)
    tmp.replace(dst)
try:
    for _ in range(120):
        if server.poll() is not None:raise RuntimeError(f"Comfy process exited {server.returncode}; inspect {log}")
        try:stats=req('/system_stats');break
        except Exception:time.sleep(2)
    else:raise TimeoutError('Comfy server startup timed out')
    available=req('/object_info')
    assert all(node['class_type'] in available for node in graph.values()),[node['class_type'] for node in graph.values() if node['class_type'] not in available]
    save(EVID/'run_metadata.json',{"preflight":preflight,"manifest":m,"flags":flags,"comfy_system_stats":stats,"backend":"official Pruna Comfy DWD FP16 inference; exact BF16 checkpoint storage & manual cast; no VAE","steps":4,"cfg":1.0,"seed":42,"resolution":[1024,1024],"scope":"50 T2I only; 10 general editing and 20 tiny-text editing officially unsupported","timing":"loopback submit-to-completion; includes loading, encoding, denoising, head, save and audit; compare separately from diffusers inference-only"})
    save(EVID/'cases.json',cases)
    for c in cases:
        cid=c['id'];rpath=EVID/'results'/f'{cid}.json';final=out/f'{cid}.png'
        if rpath.exists():
            old=json.loads(rpath.read_text());assert old['status']=='generated' and sha(final)==old['output_sha256'];continue
        g=copy.deepcopy(graph);g['7']['inputs']['text']=c['prompt'];g['9']['inputs']['noise_seed']=42;g['4']['inputs']['value']=1024;g['5']['inputs']['value']=1024;g['15']['inputs']['filename_prefix']=cid
        before=audit.stat().st_size if audit.exists() else 0
        start=time.perf_counter();response=req('/prompt',{'prompt':g,'client_id':str(uuid.uuid4())});pid=response['prompt_id'];print("CASE",cid,c['prompt'],pid,flush=True)
        hist=None
        for _ in range(900):
            h=req('/history/'+pid)
            if pid in h:hist=h[pid];break
            if server.poll() is not None:raise RuntimeError(f"Server exited {server.returncode}")
            time.sleep(1)
        if hist is None:raise TimeoutError(cid)
        elapsed=time.perf_counter()-start;save(EVID/'history'/f'{cid}.json',hist)
        status=hist.get('status',{})
        assert status.get('status_str')=='success' and status.get('completed') is True,status
        imgs=hist['outputs']['15']['images'];assert len(imgs)==1
        src=workout/imgs[0]['subfolder']/imgs[0]['filename'];assert src.is_file();shutil.copyfile(src,final)
        from PIL import Image
        import numpy as np
        im=Image.open(final).convert('RGB');assert im.size==(1024,1024)
        rgb=np.asarray(im);assert rgb.min()<rgb.max() and float(rgb.std())>2.55
        with audit.open('r') as f:f.seek(before);events=[json.loads(line) for line in f if line.strip()]
        assert any(e['stage']=='head_input' and e['dtype']=='torch.float16' and e['finite'] for e in events),events
        assert any(e['stage']=='head_output' and e['dtype']=='torch.float16' and e['finite'] for e in events),events
        assert any(e['stage']=='image' and e['finite'] for e in events),events
        row={**c,"model":"PrunaAI/P-Flux-2-Klein-4B-DWD-Comfy","model_revision":m['comfy_revision'],"comfy_revision":m['comfyui_revision'],"status":"generated","steps":4,"cfg":1,"dtype":"FP16 model compute, BF16 tail storage, FP32 Oklab decode","output":"outputs/"+cid+".png","output_sha256":sha(final),"output_bytes":final.stat().st_size,"output_dimensions":list(im.size),"rgb_min":int(rgb.min()),"rgb_max":int(rgb.max()),"rgb_std":float(rgb.std()),"seconds_submit_to_completion":elapsed,"audit_events":events,"history_prompt_id":pid}
        save(rpath,row);checkpoint();print("DONE",cid,elapsed,row['output_sha256'],flush=True)
    rows=[json.loads((EVID/'results'/f"{c['id']}.json").read_text()) for c in cases]
    assert len(rows)==50
    save(EVID/'completion.json',{"actual_outputs":len(rows),"all_complete":True,"latency_mean_seconds":statistics.mean(r['seconds_submit_to_completion'] for r in rows),"scope":"text-to-image only","no_vae":True})
    checkpoint();print("COMPLETE",sha(EVID.parent/'DWD_50_checkpoint.zip'),flush=True)
except Exception as exc:
    save(EVID/'failure.json',{"error":repr(exc),"traceback":__import__('traceback').format_exc()});checkpoint();raise
finally:
    server.terminate()
    try:server.wait(timeout=30)
    except subprocess.TimeoutExpired:server.kill();server.wait()
