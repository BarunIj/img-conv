"""FASHN VTON v1.5 CPU benchmark, pinned upstream/checkpoint; separate process per case."""
import pathlib,sys
# Coordinator pause is checked only at case boundary, before model load (never interrupts running inference).
if pathlib.Path(__file__).resolve().with_name("pause_after_current").exists() and len(sys.argv)>1:
    print("Coordinator pause: permit other queued benchmark cases first",flush=True)
    raise SystemExit(75)
import time
def cpu_mem_available_kib():
    return int(next(x.split()[1] for x in pathlib.Path("/proc/meminfo").read_text().splitlines() if x.startswith("MemAvailable:")))
# Measured individual case peak ~4.5 GiB. Never load a new model when
# other processes have consumed memory; shared lock is already held.
for _ in range(7):
    mem_before_kib=cpu_mem_available_kib()
    if mem_before_kib >= int(5.25*1024**2):
        break
    print(f"Safety wait before model load: MemAvailable={mem_before_kib/1024**2:.2f}GiB; need 5.25GiB",flush=True)
    time.sleep(5)
else:
    print("Safety pause before model load (insufficient RAM); no case attempted",flush=True)
    raise SystemExit(75)
import torch,hashlib,json,resource,os,platform
from importlib.metadata import version
root=pathlib.Path(__file__).resolve().parent
sys.path[:0]=[str(root/'code/src'),str(root/'parser_code/src'),str(root/'pydeps')]
os.environ['HF_HUB_OFFLINE']='1'
os.environ['TRANSFORMERS_OFFLINE']='1'
from PIL import Image
import numpy as np
from fashn_vton import TryOnPipeline
from fashn_vton.tryon_mmdit import TryOnModel
from fashn_human_parser import FashnHumanParser
from safetensors.torch import load_file
import onnxruntime as ort
from torch.nn.attention import sdpa_kernel, SDPBackend
torch.set_num_threads(8)
torch.set_num_interop_threads(1)
with sdpa_kernel(SDPBackend.FLASH_ATTENTION):
 q=torch.randn(1,2,16,128,dtype=torch.bfloat16);torch.nn.functional.scaled_dot_product_attention(q,q,q)
class OfflineCPU(TryOnPipeline):
 def _setup_tryon_model(self):
  with torch.device('meta'): model=TryOnModel()
  state=load_file(str(root/'weights/model.safetensors'),device='cpu')
  print(model.load_state_dict(state,strict=True,assign=True),flush=True)
  del state
  self.inference_dtype=torch.bfloat16
  self.tryon_model=model.to('cpu',dtype=torch.bfloat16).eval().requires_grad_(False)
 def _setup_hp_model(self):
  self.hp_model=FashnHumanParser(model_id=str(root/'weights/parser'),device='cpu')
original_session=ort.InferenceSession
def cpu_session(*args,**kwargs):
 o=ort.SessionOptions();o.intra_op_num_threads=4;o.inter_op_num_threads=1
 kwargs.setdefault('sess_options',o);return original_session(*args,**kwargs)
ort.InferenceSession=cpu_session
def sha(p):return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def atomic_json(path,obj):
 tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(obj,indent=2)+'\n');os.replace(tmp,path)
def normalized_roi(img,box):
 w,h=img.size;x1,y1,x2,y2=box;return np.asarray(img.crop((int(w*x1),int(h*y1),int(w*x2),int(h*y2))),dtype=np.float32)
def roi_metrics(person,out,case):
 ref=person.resize(out.size,resample=Image.Resampling.LANCZOS)
 boxes=({'face':[.51,.116,.66,.222],'hat':[.43,.045,.72,.147],'background_topleft':[.025,.025,.29,.22],'background_topright':[.78,.025,.975,.20],'pants_if_tops':[.20,.65,.42,.77]} if case['person']=='P01.png' else {'face':[.375,.115,.625,.285],'hair':[.36,.055,.61,.12],'background_topleft':[.02,.025,.22,.26],'background_topright':[.78,.025,.975,.26],'pants_if_tops':[.40,.88,.62,.98]})
 if case['category']!='tops': boxes.pop('pants_if_tops',None)
 outmetrics={}
 for key,b in boxes.items():
  a=normalized_roi(ref,b);y=normalized_roi(out,b)
  outmetrics[key]={'normalized_xyxy':b,'RGB_MAE_0_255':float(np.abs(a-y).mean())}
 return outmetrics
case_id=sys.argv[1];cases=json.loads((root/'cases.json').read_text());case=next(x for x in cases if x['id']==case_id)
base=json.loads((root/'prior/FASHN_CPU_report.json').read_text())
res=root/'results'/case_id;res.mkdir(parents=True,exist_ok=True)
person_path=root/'fixtures'/case['person'];garment_path=root/'fixtures'/case['garment']
assert sha(person_path)==case['person_sha256']
assert sha(garment_path)==case['garment_sha256']
if (res/'result.json').exists():
 old=json.loads((res/'result.json').read_text())
 if old.get('status')=='generated' and (res/'output.png').exists() and sha(res/'output.png')==old.get('output_sha256'):
  assert old['person_sha256']==case['person_sha256'] and old['garment_sha256']==case['garment_sha256'];print(case_id,'already generated SHA verified',flush=True);raise SystemExit(0)
keys=['model','source_commit','parser_source_commit','model_revision','dwpose_revision','parser_revision','weight_hashes','native_resolution','license_note']
meta={k:base[k] for k in keys}
meta.update(case)
meta['memory_available_before_model_kib']=mem_before_kib
meta.update({'status':'starting','precision':'original checkpoint BF16 (CPU compatibility override); parser FP32','backend':'official PyTorch CPU flash SDPA; strict meta state assignment, local pinned parser and ORT thread limits; unchanged model weights','hardware':platform.machine()+' CPU local cloud; 8 Torch threads and 4 ORT threads','cpu_model':next((v.strip() for k,sep,v in (s.partition(':') for s in pathlib.Path('/proc/cpuinfo').read_text().splitlines()) if k.strip()=='model name'),'unknown'),'torch':torch.__version__,'torchvision':version('torchvision'),'transformers':version('transformers'),'onnxruntime':ort.__version__,'opencv':__import__('cv2').__version__,'numpy':np.__version__,'native_resolution':[576,864],'run_type':'new current local CPU inference','sampling':'fast Euler (official 20 steps)'})
try:
 start=time.perf_counter()
 for fn,digest in base['weight_hashes'].items():
  assert sha(root/'weights'/fn)==digest,fn
 meta['weight_verification_seconds']=time.perf_counter()-start
 atomic_json(res/'result.json',meta)
 t=time.perf_counter()
 pipe=OfflineCPU(weights_dir=str(root/'weights'),device='cpu')
 meta['model_load_seconds']=time.perf_counter()-t
 assert pipe.inference_dtype==torch.bfloat16 and next(pipe.tryon_model.parameters()).dtype==torch.bfloat16
 meta['actual_tryon_dtype']=str(next(pipe.tryon_model.parameters()).dtype)
 meta['tryon_parameter_count']=sum(p.numel() for p in pipe.tryon_model.parameters())
 meta['parser_parameter_count']=sum(p.numel() for p in pipe.hp_model.model.parameters())
 assert meta['tryon_parameter_count']==971813808
 assert meta['parser_parameter_count']==64006866
 meta['status']='running'
 atomic_json(res/'result.json',meta)
 print(case_id,'LOADED',meta['model_load_seconds'],flush=True)
 person=Image.open(person_path).convert('RGB');garment=Image.open(garment_path).convert('RGB')
 meta['person_size']=list(person.size);meta['garment_size']=list(garment.size)
 t=time.perf_counter()
 with sdpa_kernel(SDPBackend.FLASH_ATTENTION):
  result=pipe(person_image=person,garment_image=garment,category=case['category'],garment_photo_type=case['garment_photo_type'],num_samples=1,num_timesteps=20,guidance_scale=1.5,skip_cfg_last_n_steps=1,seed=42,segmentation_free=True)
 meta['inference_seconds_including_pose_and_parsing']=time.perf_counter()-t
 img=result.images[0];img.save(res/'output.tmp.png');os.replace(res/'output.tmp.png',res/'output.png')
 meta['output_sha256']=sha(res/'output.png')
 meta['output_size']=list(img.size)
 meta['peak_RSS_KiB']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
 meta['preservation_diagnostic']=roi_metrics(person,img,case)
 meta['status']='generated';atomic_json(res/'result.json',meta)
 print(case_id,'GENERATED',meta['inference_seconds_including_pose_and_parsing'],meta['output_sha256'],flush=True)
except Exception as e:
 meta['status']='failed';meta['error']=repr(e);atomic_json(res/'result.json',meta);raise
