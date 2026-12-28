"""Exact official LingBot v2 1.3B weights; experimental one-GPU FP16/SDPA adaptation."""
import os,sys,pathlib,json,time,hashlib,zipfile,subprocess,gc,traceback,math,shutil
import torch
from PIL import Image,ImageDraw
import numpy as np
from safetensors import safe_open
from accelerate import init_empty_weights
import imageio.v2 as imageio
import imageio_ffmpeg
import torch.nn.functional as F
from huggingface_hub import hf_hub_download
from types import SimpleNamespace
ROOT=pathlib.Path(os.environ.get('LINGBOT_ROOT','/kaggle/working/lingbot_world_v2'))
WORK=pathlib.Path(os.environ.get('LINGBOT_CACHE','/kaggle/temp/lingbot_world_v2'))
SOURCE=WORK/'source'
FIX=ROOT/'fixtures'
OUT=ROOT/'evidence'
OUT.mkdir(parents=True,exist_ok=True);WORK.mkdir(parents=True,exist_ok=True)
CASES=json.loads((FIX/'cases.json').read_text()); MANIFEST=json.loads((ROOT/'model_manifest.json').read_text())
REV='1895d300d8ac936401689b26389f51cbd36530eb'
torch.set_num_threads(min(8,os.cpu_count() or 4))
def hash_file(path,kind='sha256'):
 h=hashlib.new(kind)
 with path.open('rb') as f:
  if kind=='sha1':h.update(f'blob {path.stat().st_size}\0'.encode())
  for chunk in iter(lambda:f.read(8*1024*1024),b''):h.update(chunk)
 return h.hexdigest()
def atomic_json(path,obj):
 tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(json.dumps(obj,indent=2,default=str));tmp.replace(path)
def checkpoint():
 archive=ROOT/'LingBot_World_V2_1p3B_Evidence.zip';tmp=archive.with_suffix('.tmp')
 with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
  for d in (FIX,OUT):
   for p in d.rglob('*'):
    if p.is_file() and not p.name.endswith('.tmp'):z.write(p,p.relative_to(ROOT))
  for n in ('model_manifest.json','runner.py','case_plan.json','compatibility.md'):
   p=ROOT/n
   if p.exists():z.write(p,n)
 tmp.replace(archive)
 print('CHECKPOINT',archive,archive.stat().st_size,flush=True)
def validate_gpu():
 assert torch.cuda.is_available(),'CUDA required; no CPU heavy fallback'
 prop=torch.cuda.get_device_properties(0);cc=(prop.major,prop.minor)
 assert prop.total_memory>=14*1024**3,('GPU needs at least 14GiB usable VRAM',prop.total_memory)
 print('GPU',prop.name,'cc',cc,'VRAM',prop.total_memory,'native bf16',torch.cuda.is_bf16_supported(including_emulation=False),flush=True)
 return prop,cc
def download():
 # Avoid all 14B DiT weights. Limit the cache to exact files in the public manifest.
 ck=WORK/'dit'; assets=WORK/'shared';base={'robbyant/lingbot-world-v2-1.3b-causal-fast':ck,'robbyant/lingbot-world-v2-14b-causal-fast':assets}
 missing=sum(x['bytes'] for x in MANIFEST if not (base[x['repo']]/x['file']).is_file())
 assert shutil.disk_usage(WORK).free >= missing+2*1024**3,('disk insufficient for exact model assets',missing,shutil.disk_usage(WORK).free)
 observed=[]
 for x in MANIFEST:
  d=base[x['repo']];d.mkdir(exist_ok=True);p=d/x['file']
  def verified():
   return p.is_file() and p.stat().st_size==x['bytes'] and hash_file(p,'sha256' if x.get('sha256') else 'sha1')==(x.get('sha256') or x['blob_id'])
  if not verified():
   if p.exists():p.unlink()
   p=pathlib.Path(hf_hub_download(repo_id=x['repo'],revision=x['revision'],filename=x['file'],local_dir=d,token=False))
   assert verified(),('asset hash mismatch',x['file'])
  observed.append({**x,'actual_sha256':hash_file(p),'verified':True})
  print('VERIFIED',x['file'],x['bytes'],flush=True)
 atomic_json(OUT/'verified_weights.json',observed)
 return ck,assets
def setup_source():
 if not SOURCE.exists():subprocess.run(['git','clone','--depth','1','https://github.com/Robbyant/lingbot-world-v2.git',str(SOURCE)],check=True)
 rev=subprocess.check_output(['git','-C',str(SOURCE),'rev-parse','HEAD'],text=True).strip()
 if rev!=REV:
  subprocess.run(['git','-C',str(SOURCE),'fetch','--depth','1','origin',REV],check=True)
  subprocess.run(['git','-C',str(SOURCE),'checkout','--detach',REV],check=True)
 assert subprocess.check_output(['git','-C',str(SOURCE),'rev-parse','HEAD'],text=True).strip()==REV
 sys.path.insert(0,str(SOURCE))
def exact_sdpa(q,k,v,q_lens=None,k_lens=None,dropout_p=0.,softmax_scale=None,q_scale=None,causal=False,window_size=(-1,-1),deterministic=False,dtype=None,version=None,fa_version=None):
 """Same full dot-product attention; preserve valid lengths and Flash bottom-right causal alignment.
 Scope is batch1/non-distributed causal-fast; no sliding-window calls expected.
 Query chunking keeps math fallback allocation bounded; no K/V approximation.
 """
 assert window_size==(-1,-1) and dropout_p==0 and q.shape[0]==k.shape[0]==v.shape[0]==1,('unexpected attention flags',q.shape,k.shape,window_size,dropout_p)
 assert q.shape[2]==k.shape[2]==v.shape[2], 'GQA not expected for 1.3B'
 out_dtype=q.dtype
 use_dtype=torch.float16 if q.device.type=='cuda' and torch.cuda.get_device_capability(q.device)[0]<8 else (v.dtype if v.dtype in (torch.bfloat16,torch.float16) else torch.float32)
 qn=q.shape[1] if q_lens is None else int(q_lens[0])
 kn=k.shape[1] if k_lens is None else int(k_lens[0]); assert qn>0 and kn>0
 a=q[:,:qn].transpose(1,2).to(use_dtype);b=k[:,:kn].transpose(1,2).to(use_dtype);c=v[:,:kn].transpose(1,2).to(use_dtype)
 if q_scale is not None:a=a*q_scale
 parts=[]
 for i in range(0,qn,512):
  end=min(i+512,qn);mask=None
  if causal:mask=torch.arange(kn,device=a.device)[None,:] <= (torch.arange(i,end,device=a.device)[:,None]+kn-qn)
  parts.append(F.scaled_dot_product_attention(a[:,:,i:end],b,c,attn_mask=mask,is_causal=False,scale=softmax_scale))
 out=torch.cat(parts,dim=2).transpose(1,2).to(out_dtype)
 if qn<q.shape[1]:out=F.pad(out,(0,0,0,0,0,q.shape[1]-qn))
 return out.contiguous()
def attention_selftest():
 # Check exact (including length masking, scale and causal alignment) against manual fp32 math with reduced tensors.
 g=torch.Generator().manual_seed(42);q=torch.randn(1,5,3,8,generator=g);k=torch.randn(1,7,3,8,generator=g);v=torch.randn(1,7,3,8,generator=g)
 for causal in (False,True):
  o=exact_sdpa(q,k,v,q_lens=[4],k_lens=[6],softmax_scale=.25,q_scale=.7,causal=causal)
  s=(q[:,:4].transpose(1,2)*.7)@k[:,:6].transpose(1,2).transpose(-1,-2)*.25
  if causal:s=s.masked_fill(torch.arange(6)[None,:]>torch.arange(4)[:,None]+2,float('-inf'))
  e=(s.softmax(-1)@v[:,:6].transpose(1,2)).transpose(1,2)
  assert torch.allclose(o[:,:4],e,atol=2e-6) and torch.equal(o[:,4:],torch.zeros_like(o[:,4:])), 'SDPA equivalence self-test failed'
 print('SDPA mathematical self-test passed',flush=True)
def patch_and_load(ck,assets,cc):
 import wan.image2video as i2v
 import wan.modules.attention as aa
 import wan.modules.model_fast as mf
 import wan.modules.model as mod
 import wan.modules.model_causal as mc
 import wan.modules.t5 as t5
 from wan.configs.wan_i2v_1_3B import i2v_1_3B
 from wan.modules.tokenizers import HuggingfaceTokenizer
 from copy import deepcopy
 # The original WanCrossAttention invokes flash_attention directly. Rebind both names to exact SDPA.
 for module in (aa,mf,mod,mc):
  if hasattr(module,'flash_attention'):module.flash_attention=exact_sdpa
  if hasattr(module,'attention'):module.attention=exact_sdpa
 cfg=deepcopy(i2v_1_3B);dtype=torch.bfloat16 if cc[0]>=8 and torch.cuda.is_bf16_supported(including_emulation=False) else torch.float16
 cfg.param_dtype=dtype;cfg.t5_dtype=torch.bfloat16
 def t5_init(self,text_len,dtype=torch.bfloat16,device=torch.device('cpu'),checkpoint_path=None,tokenizer_path=None,shard_fn=None):
  assert shard_fn is None and torch.device(device).type=='cpu'
  self.text_len=text_len;self.dtype=dtype;self.device=device;self.checkpoint_path=checkpoint_path;self.tokenizer_path=tokenizer_path
  model=t5.umt5_xxl(encoder_only=True,return_tokenizer=False,dtype=dtype,device='meta').eval().requires_grad_(False)
  state=torch.load(checkpoint_path,map_location='cpu',weights_only=True,mmap=True)
  assert all(isinstance(x,torch.Tensor) for x in state.values())
  state={k:(x.to(dtype) if x.is_floating_point() and x.dtype!=dtype else x) for k,x in state.items()} # same cast as official model.load_state_dict into BF16 module
  model.load_state_dict(state,strict=True,assign=True);del state
  self.model=model;self.tokenizer=HuggingfaceTokenizer(name=tokenizer_path,seq_len=text_len,clean='whitespace')
  assert not any(x.is_meta for x in model.parameters())
 def t5_call(self,texts,device):
  # Remove padding-only tail for performance; valid tokens have exactly the same masks and relative positions.
  ids,mask=self.tokenizer(texts,return_mask=True,add_special_tokens=True);n=int(mask.sum(1).max())
  ids=ids[:,:n].to(device);mask=mask[:,:n].to(device)
  ctx=self.model(ids,mask);return [u[:int(v)] for u,v in zip(ctx,mask.sum(1))]
 t5.T5EncoderModel.__init__=t5_init;t5.T5EncoderModel.__call__=t5_call
 # Official 1.3B checkpoint stores raw FP32 shards at root. Stream from safetensors rather than load duplicates.
 def dit_load(model_cls,checkpoint_dir,subfolder,config,torch_dtype,extra=None):
  assert model_cls is mf.WanModelFast
  folder=pathlib.Path(i2v._resolve_dit_dir(checkpoint_dir,subfolder))
  index=json.loads((folder/'model.safetensors.index.json').read_text())['weight_map']
  with init_empty_weights(include_buffers=False):
   model=model_cls(**i2v._dit_kwargs_from_config(config,extra))
  expected=model.state_dict()
  assert set(index)==set(expected),('DiT key mismatch',sorted(set(expected)-set(index)),sorted(set(index)-set(expected)))
  state={};values=0
  for shard in sorted(set(index.values())):
   with safe_open(folder/shard,framework='pt',device='cpu') as f:
    for k in f.keys():
     assert index[k]==shard and k not in state
     v=f.get_tensor(k);assert v.shape==expected[k].shape and v.is_floating_point()
     # Official code explicitly computes timestep and output-head projections in FP32.
     selected=torch.float32 if k.startswith(('time_embedding.','time_projection.','head.')) or '.norm3.' in k else dtype
     v=v.to(selected)
     assert torch.isfinite(v).all(),('weight overflow',k,selected)
     state[k]=v;values+=v.numel()
  model.load_state_dict(state,strict=True,assign=True);del state,expected;gc.collect()
  assert not any(v.is_meta for v in model.parameters()) and not model.freqs.is_meta
  print('Loaded exact DiT tensor count/parameter count',len(index),values,'dtype',dtype,flush=True)
  atomic_json(OUT/'dit_load.json',{'weights':len(index),'parameters':values,'dtype':str(dtype),'fp32_modules':'time_embedding,time_projection,head,norm3','missing':[],'unexpected':[]})
  return model
 i2v.load_dit_model=dit_load
 # VAE original loader uses torch.load; explicitly harden it with weights_only.
 # Same official file and VAE class, no weight changes.
 import wan.modules.vae2_1 as va
 original_video_vae=va._video_vae
 def hardened_video_vae(pretrained_path=None,z_dim=None,device='cpu',**kwargs):
  config=dict(dim=96,z_dim=z_dim,dim_mult=[1,2,4,4],num_res_blocks=2,attn_scales=[],temperal_downsample=[False,True,True],dropout=0.0);config.update(kwargs)
  with torch.device('meta'):model=va.WanVAE_(**config)
  model.load_state_dict(torch.load(pretrained_path,map_location=device,weights_only=True),strict=True,assign=True);return model
 va._video_vae=hardened_video_vae
 pipe=i2v.WanI2VCausal(config=cfg,checkpoint_dir=str(ck),assets_dir=str(assets),device_id=0,t5_cpu=True,convert_model_dtype=False,pipe_dtype=dtype,local_attn_size=-1,sink_size=0,infer_mode='causal_fast')
 # The source's CausalHead runs under autocast(dtype=float32) (which disables autocast). Ensure float32 arguments and weights for that explicit region.
 old=mf.CausalHead.forward
 def head_forward(self,x,e):return old(self,x.float(),e.float())
 mf.CausalHead.forward=head_forward
 # CPU BF16 T5 exact prompt contexts, then release encoder before any video inference.
 with torch.no_grad():
  for c in CASES:
   t=time.perf_counter();ctx=pipe.text_encoder([c['prompt']],torch.device('cpu'));assert all(torch.isfinite(x).all() for x in ctx)
   pipe._t5_cache[hashlib.sha256(c['prompt'].encode()).hexdigest()]=[x.to(device=pipe.device,dtype=dtype) for x in ctx]
   print('T5',c['id'],round(time.perf_counter()-t,3),flush=True)
 del pipe.text_encoder;gc.collect();torch.cuda.empty_cache()
 return pipe,dtype
def decode_and_probe(path,d):
 ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
 # Raw MP4 silent output; verify frame count by actual decoding, not container metadata alone.
 cap=imageio.get_reader(path);meta=cap.get_meta_data();frames=[np.asarray(x) for x in cap];cap.close()
 assert len(frames)==21 and abs(meta['fps']-16)<.05,(len(frames),meta)
 arr=np.stack(frames);assert arr.shape[0]==21 and arr.std()>1 and np.abs(arr[1:].astype(np.float32)-arr[:-1].astype(np.float32)).mean()>.02
 duration=len(frames)/meta['fps']
 probe=subprocess.run([ffmpeg,'-hide_banner','-i',str(path)],capture_output=True,text=True)
 assert 'Audio:' not in probe.stderr,'Unexpected audio stream'
 indices=[0,5,10,15,20];thumbs=[]
 for i in indices:
  im=Image.fromarray(frames[i]);im.save(d/f'frame_{i:03}.png');im.thumbnail((320,180));thumbs.append(im.copy())
 sheet=Image.new('RGB',(320*len(thumbs),200),'white');draw=ImageDraw.Draw(sheet)
 for j,(i,im) in enumerate(zip(indices,thumbs)):sheet.paste(im,(j*320,0));draw.text((j*320+4,183),f'frame {i}',fill='black')
 sheet.save(d/'contact_sheet.jpg',quality=93)
 return dict(decoded_frames=len(frames),fps=float(meta['fps']),duration_seconds=duration,output_dimensions=list(frames[0].shape[:2][::-1]),mean_consecutive_RGB_MAE=float(np.abs(arr[1:].astype(np.float32)-arr[:-1].astype(np.float32)).mean()),rgb_std=float(arr.std()),decoded_frame_indices=indices)
def run():
 prop,cc=validate_gpu();attention_selftest();setup_source()
 started=time.perf_counter();ck,assets=download();download_s=time.perf_counter()-started
 started=time.perf_counter();pipe,dtype=patch_and_load(ck,assets,cc);load_s=time.perf_counter()-started
 atomic_json(OUT/'run_metadata.json',{'source':REV,'model_revision':MANIFEST[0]['revision'],'shared_assets_revision':MANIFEST[-1]['revision'],'gpu':prop.name,'compute_cap':cc,'vram_bytes':prop.total_memory,'torch':torch.__version__,'dtype':str(dtype),'seed':42,'frames':21,'fps':16,'chunk_size':3,'steps_per_chunk':4,'timesteps_index':[0,250,500,750],'sample_shift':5,'attention':'exact query-chunked SDPA, global 6 latent frames','T5':'official BF16 CPU, mask-preserving crop padding, precomputed all prompts','vae':'official FP32','download_verify_seconds':download_s,'model_setup_and_prompt_contexts_seconds':load_s,'license':'CC BY-NC-SA 4.0','compatibility_status':'experimental single GPU path, success only if original video verifies'})
 # 480p native first case. If and only if OOM no videos have succeeded, retry full suite at reduced 320x560. Never silently mix dimensions.
 profile=(480,832)
 profpath=OUT/'profile.json'
 if profpath.exists():profile=tuple(json.loads(profpath.read_text())['height_width'])
 for index,c in enumerate(CASES):
  d=OUT/c['id'];d.mkdir(exist_ok=True);rpath=d/'result.json';mp4=d/'original.mp4'
  if rpath.exists() and mp4.exists():
   j=json.loads(rpath.read_text())
   if j.get('status')=='generated' and j.get('output_sha256')==hash_file(mp4):print('RESUMED',c['id'],flush=True);continue
  for k in ('input','poses','intrinsics'):assert hash_file(FIX/c[k])==c[k+'_sha256']
  try:
   while True:
    pipe.model.to(pipe.device);torch.cuda.empty_cache();torch.cuda.reset_peak_memory_stats();torch.cuda.synchronize();t=time.perf_counter()
    try:
     im=Image.open(FIX/c['input']).convert('RGB')
     with torch.no_grad():
      video=pipe.generate(c['prompt'],im,action_path=str((FIX/c['poses']).parent),chunk_size=3,max_area=profile[0]*profile[1],frame_num=21,shift=5,seed=42,offload_model=True)
     torch.cuda.synchronize();elapsed=time.perf_counter()-t
     assert video.shape[0]==3 and video.shape[1]==21 and torch.isfinite(video).all(),('invalid output',video.shape)
     peak=torch.cuda.max_memory_allocated()
     break
    except torch.cuda.OutOfMemoryError:
     pipe.model.cpu();gc.collect();torch.cuda.empty_cache()
     if index==0 and profile==(480,832) and not any(OUT.glob('W*/original.mp4')):
      profile=(320,560);print('OOM on native 480x832; retry all cases with reduced area 320x560',flush=True);continue
     raise
   # Output is silent libx264 original encoded from model's RGB frames, no interpolation or synthetic substitutions.
   v=video.detach().cpu().float().clamp(-1,1);v=((v+1)*127.5).to(torch.uint8).permute(1,2,3,0).numpy()
   assert v.shape[1]%16==0 and v.shape[2]%16==0
   writer=imageio.get_writer(mp4,fps=16,codec='libx264',quality=8,macro_block_size=1)
   try:
    for fr in v:writer.append_data(fr)
   finally:writer.close()
   probe=decode_and_probe(mp4,d);atomic_json(profpath,{'height_width':profile,'actual_dimensions':probe['output_dimensions']})
   j={**c,'status':'generated','output':'original.mp4','output_sha256':hash_file(mp4),'inference_seconds':elapsed,'peak_cuda_allocated_bytes':peak,'requested_max_area':profile[0]*profile[1],'precision':str(dtype),**probe}
   atomic_json(rpath,j);print('GENERATED',c['id'],elapsed,probe,flush=True);del video,v;gc.collect();torch.cuda.empty_cache();checkpoint()
  except Exception as e:
   if mp4.exists():mp4.rename(d/'invalid_output.mp4')
   atomic_json(rpath,{**c,'status':'failed','error':repr(e),'traceback':traceback.format_exc()});print('FAILED',c['id'],repr(e),flush=True);checkpoint();raise
 completed=[json.loads(x.read_text()) for x in OUT.glob('W*/result.json')];completed=[x for x in completed if x['status']=='generated']
 atomic_json(OUT/'completion.json',{'expected':10,'generated':len(completed),'all_complete':len(completed)==10});checkpoint();assert len(completed)==10
if __name__=='__main__':
 try:run()
 except BaseException as e:
  atomic_json(OUT/'error.json',{'error':repr(e),'traceback':traceback.format_exc()});checkpoint();raise
