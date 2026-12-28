import os,sys,json,pathlib,hashlib,resource,time,platform,random
import numpy as np
from PIL import Image,ImageFilter
ROOT=pathlib.Path(__file__).resolve().parent
UP=ROOT/'upstream';WEIGHTS=ROOT/'weights';sys.path.insert(0,str(UP))
os.chdir(UP)
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def atomic(p,d):
 t=p.with_suffix('.tmp');t.write_text(json.dumps(d,indent=2,ensure_ascii=False));t.replace(p)
case=next(x for x in json.loads((ROOT/'cases.json').read_text()) if x['id']==sys.argv[1])
p=ROOT/'cases'/case['id'];out=p/'result.json'
if out.exists():
 row=json.loads(out.read_text())
 if row.get('status')=='generated' and all(sha(p/f)==row[h] for f,h in [('raw.png','raw_sha256'),('composite.png','composite_sha256')]):
  print('Already verified',case['id']);sys.exit()
assert all(sha(p/f)==case[h] for f,h in [('source.png','source_sha256'),('mask.png','mask_sha256'),('clean_eval.png','clean_eval_sha256')])
# Official pinned student, optional teacher import omitted (unused eager CUDA teacher dependency).
init=UP/'model_lib/__init__.py'
text=init.read_text();text=text.replace('from .nets.unet_gla import UNet2DGLAConditionModel','# CPU student-only: unused teacher import omitted')
if init.read_text()!=text:init.write_text(text)
row={**case,'status':'failed','code_commit':'aa1438078b4a04fb2028adf8651cae0cb93c330f','weights_revision':'084ddbf609ca74d06ed3e2552341c52825415a5b','vae_revision':'b4d6c8e8fcb428b617c8d31c4be35dcd3bfeefe8','precision':'FP32','threads':4,'steps_requested':20,'actual_steps':19,'strength':.99,'CFG':2.,'scheduler':'DDIM','noise_offset':.0357,'model':'Moebius ft_places2','text_conditioning':False,'weight_sha256':'6525afb888e55f9b5c74fa0a5d19ca0762d720d6c716fb0f8422fbeb6868a09a','vae_sha256':'a59d7ea697f2942d22002dc3469e8c53db807a6b78f7f5ec03bd4c1f70f98efe'}
start=time.perf_counter()
try:
 import torch
 torch.set_num_threads(4);torch.set_num_interop_threads(1)
 from diffusers import AutoencoderKL,DDIMScheduler
 from removal.v1_2.removal_model import build_removal_model,load_removal_model,load_cfg
 from removal.v1_2.pipeline import RemovalSDXLPipeline_BatchMode
 import importlib.metadata as md
 row['torch']=torch.__version__;row['hardware']=platform.processor() or platform.machine();row['packages']={x:md.version(x) for x in ['diffusers','accelerate','transformers','Pillow','timm','einops']}
 t=time.perf_counter()
 model=build_removal_model(str(UP/'config/model_cfg/moebius.yaml'),20).to('cpu')
 message=load_removal_model(model,str(WEIGHTS/'student.bin'),'cpu');print(message,flush=True)
 vae=AutoencoderKL.from_pretrained(str(WEIGHTS/'vae'),local_files_only=True).to('cpu')
 scheduler=DDIMScheduler(beta_start=.00085,beta_end=.012,beta_schedule='scaled_linear',num_train_timesteps=1000,clip_sample=False)
 pipe=RemovalSDXLPipeline_BatchMode(model,vae,scheduler,device='cpu',dtype=torch.float32)
 row['student_parameters']=sum(x.numel() for x in model.parameters()); row['vae_parameters']=sum(x.numel() for x in vae.parameters())
 assert row['student_parameters']==226041531 and row['vae_parameters']==83653863
 row['load_seconds']=time.perf_counter()-t
 image=Image.open(p/'source.png').convert('RGB');mask=Image.open(p/'mask.png').convert('L');clean=Image.open(p/'clean_eval.png').convert('RGB')
 t=time.perf_counter()
 raw=pipe([image],[mask],image_size=512,num_steps=20,strength=.99,guidance_scale=2.,retry=42,paste=False,compensate=False,noise_offset=.0357,mute=False)[0]
 row['inference_seconds']=time.perf_counter()-t;raw.save(p/'raw.png')
 # Exact upstream standard paste semantics: GaussianBlur radius 3, no compensation. No second inference.
 t=time.perf_counter();blur=mask.point(lambda x:0 if x<128 else 255,'L').convert('RGB').filter(ImageFilter.GaussianBlur(radius=3))
 a=np.asarray(blur)/255.; src=np.asarray(image)/255.;gen=np.asarray(raw)/255.
 composite=Image.fromarray(np.uint8((gen*a+(1-a)*src)*255));composite.save(p/'composite.png');row['composite_seconds']=time.perf_counter()-t
 src=np.asarray(image,dtype=np.int16);gt=np.asarray(clean,dtype=np.int16);rr=np.asarray(raw,dtype=np.int16);cc=np.asarray(composite,dtype=np.int16);m=np.asarray(mask)>=128;outside=~m;transparent=np.asarray(blur)[:,:,0]==0
 row.update(raw_sha256=sha(p/'raw.png'),composite_sha256=sha(p/'composite.png'),raw_mae_inside_vs_clean=float(np.abs(rr-gt)[m].mean()),composite_mae_inside_vs_clean=float(np.abs(cc-gt)[m].mean()),source_mae_inside_vs_clean=float(np.abs(src-gt)[m].mean()),raw_outside_mask_mae=float(np.abs(rr-src)[outside].mean()),composite_outside_mask_mae=float(np.abs(cc-src)[outside].mean()),raw_changed_outside_mask_pixels=int(np.any(rr!=src,axis=2)[outside].sum()),composite_changed_outside_mask_pixels=int(np.any(cc!=src,axis=2)[outside].sum()),composite_changed_outside_blurred_mask_pixels=int(np.any(cc!=src,axis=2)[transparent].sum()),status='generated',timing_scope='fresh CPU run')
except Exception as e:
 row['error']=repr(e)
 raise
finally:
 row['peak_RSS_KiB']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss;row['total_process_seconds']=time.perf_counter()-start
 atomic(out,row);print('RESULT',json.dumps(row),flush=True)
