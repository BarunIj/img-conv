"""Exact FlashWorld model reproduction; requires compatible high-memory native BF16 CUDA GPU."""
import argparse, hashlib, json, os, pathlib, random, shutil, subprocess, sys, time, platform
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument('--root',required=True,type=Path)
parser.add_argument('--single',default='')
parser.add_argument('--preflight-only',action='store_true')
args=parser.parse_args()
root=args.root.resolve()
manifest=json.loads((root/'weights_manifest.json').read_text())
out=root/'native_outputs';out.mkdir(exist_ok=True)
def write_json(path,obj):
 p=path.with_suffix('.tmp'); p.write_text(json.dumps(obj,indent=2));p.replace(path)
def sha(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for block in iter(lambda:f.read(8<<20),b''):h.update(block)
 return h.hexdigest()
import torch
import psutil
gpu=torch.cuda.is_available()
vram=(torch.cuda.get_device_properties(0).total_memory if gpu else 0)
# conservative RAM/storage gates; upstream's temporary FP32 loads before model offload are large
inventory=dict(python=sys.version,torch=torch.__version__,cuda=torch.version.cuda,cuda_available=gpu,
  name=torch.cuda.get_device_name(0) if gpu else None,capability=torch.cuda.get_device_capability(0) if gpu else None,
  vram=vram,native_bf16=gpu and torch.cuda.get_device_capability(0)[0]>=8,
  available_host_ram=psutil.virtual_memory().available,total_host_ram=psutil.virtual_memory().total,
  free_disk=shutil.disk_usage(root).free,nvcc=shutil.which('nvcc'),ffmpeg=shutil.which('ffmpeg'))
write_json(out/'preflight.json',inventory);print(json.dumps(inventory,indent=2),flush=True)
assert inventory['native_bf16'], 'Official BF16 autocast requires native BF16; Tesla T4/P100 unsupported by this pinned route'
assert vram>=23*(2**30), 'Require nominal >=24GB GPU for documented T5 + transformer VAE offload route'
assert inventory['available_host_ram']>=75*(2**30), 'Conservative 75GiB available host RAM required for FP32 models+20.9GB checkpoint loading'
assert inventory['free_disk']>=85*(2**30), 'Conservative minimum 85GiB free storage for exact weights+export assets'
assert inventory['nvcc'] and inventory['ffmpeg'], 'CUDA toolkit and FFmpeg are required'
assert sys.version_info[:2] in [(3,10),(3,11),(3,12)], 'Pinned Torch 2.6 release requires compatible Python'
if args.preflight_only:sys.exit(0)
assert torch.__version__.startswith('2.6.0'), 'Install official pinned requirements first'
from huggingface_hub import hf_hub_download
src=root/'source'; modeldir=root/'weights'/'wan_base';ckpt=root/'weights'/'flashworld'
if not src.exists():
 subprocess.run(['git','clone','https://github.com/imlixinyang/FlashWorld.git',str(src)],check=True)
subprocess.run(['git','-C',str(src),'checkout','--detach',manifest['source_revision']],check=True)
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip()==manifest['source_revision']
def get(repo,rev,meta,dst):
 p=Path(hf_hub_download(repo_id=repo,revision=rev,filename=meta['name'],local_dir=dst,token=False))
 assert p.stat().st_size==meta['bytes'], p
 if meta['sha256']:assert sha(p)==meta['sha256'],p
 return p
for f in manifest['base_files']:get(manifest['base_repo'],manifest['base_revision'],f,modeldir)
c=manifest['checkpoint'];checkpoint=get(c['repo'],c['revision'],c,ckpt)
# Exact official source with two constrained changes: pin local base assets, avoid executable pickle.
app=src/'app.py'; code=subprocess.check_output(['git','-C',str(src),'show','HEAD:app.py'],text=True)
old='model_id = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"'
assert code.count(old)==1
code=code.replace(old,'model_id = '+repr(str(modeldir)))
assert code.count('weights_only=False')==1
code=code.replace('weights_only=False','weights_only=True')
app.write_text(code)
sys.path.insert(0,str(src));os.chdir(src)
os.environ['TORCH_CUDA_ARCH_LIST']='.'.join(map(str,inventory['capability']))
os.environ['MAX_JOBS']='2'
import numpy as np
from cli import process_generation_request
from app import GenerationSystem
# No optional SageAttention substitute; exact official FP8 processor handles hardware fallback.
torch.manual_seed(42);np.random.seed(42);random.seed(42)
torch.cuda.reset_peak_memory_stats()
t0=time.perf_counter()
system=GenerationSystem(ckpt_path=str(checkpoint),device=torch.device('cuda:0'),offload_t5=True,offload_transformer_during_vae=True,offload_vae=False)
torch.cuda.synchronize()
write_json(out/'run_metadata.json',dict(inventory=inventory,weights=manifest,source_patch=['pinned local base model path','weights_only=True restricted loading'],seed=42,mode='official_cli',offload_t5=True,offload_transformer_during_vae=True,offload_vae=False,load_seconds=time.perf_counter()-t0,load_peak_gpu_bytes=torch.cuda.max_memory_allocated()))
for casepath in sorted((root/'cases').glob('F*.json')):
 ID=casepath.stem
 if args.single and ID!=args.single:continue
 resultdir=out/ID;resultdir.mkdir(exist_ok=True)
 resultpath=resultdir/'result.json'
 if resultpath.exists():
  old=json.loads(resultpath.read_text())
  if old.get('success') and all((resultdir/k).exists() and sha(resultdir/k)==v for k,v in old['hashes'].items()):continue
 case=json.loads(casepath.read_text())
 image_path=(root/case['image_prompt']) if case['image_prompt'] else None
 if image_path:case['image_prompt']=str(image_path)
 torch.manual_seed(42);torch.cuda.manual_seed_all(42);np.random.seed(42);random.seed(42)
 torch.cuda.reset_peak_memory_stats()
 t0=time.perf_counter()
 try:
  with torch.no_grad():
   process_generation_request(case,system,str(resultdir),video=True,spz=True,ply=True,video_fps=15)
  torch.cuda.synchronize()
  elapsed=time.perf_counter()-t0
  files=['video.mp4','gaussians.ply','gaussians.spz']
  for name in files:assert (resultdir/name).stat().st_size>0,name
  probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(resultdir/'video.mp4')],text=True))
  streams=probe['streams'];assert len(streams)==1 and streams[0]['codec_type']=='video'
  duration=float(probe['format']['duration'])
  for j in range(5):
   subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,(duration-.1)*j/4)),'-i',str(resultdir/'video.mp4'),'-frames:v','1',str(resultdir/f'view{j+1}.png')],check=True)
  files += [f'view{j+1}.png' for j in range(5)]
  h={f:sha(resultdir/f) for f in files}
  write_json(resultpath,dict(success=True,id=ID,case=json.loads(casepath.read_text()),case_sha256=sha(casepath),input_sha256=sha(image_path) if image_path else None,seed=42,seconds_generation_render_export=elapsed,peak_gpu_bytes=torch.cuda.max_memory_allocated(),host_rss_bytes=psutil.Process().memory_info().rss,video_probe=probe,hashes=h,bytes={f:(resultdir/f).stat().st_size for f in files}))
  print(ID,elapsed,flush=True)
 except Exception as exc:
  write_json(resultpath,dict(success=False,id=ID,error=repr(exc),seconds_until_error=time.perf_counter()-t0))
  raise
