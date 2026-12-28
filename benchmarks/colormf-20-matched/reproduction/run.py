import pathlib,sys,time,hashlib,json,resource,zipfile,numpy as np,cv2,fcntl,shutil,os
root=pathlib.Path(__file__).resolve().parent
lock=open(root.parent/'benchmark_cpu.lock','a');fcntl.flock(lock,fcntl.LOCK_EX)
import torch,psutil
from PIL import Image
from skimage.color import deltaE_ciede2000
sys.path.insert(0,str(root/'code'));from colormf import ColorMF
torch.set_num_threads(4);torch.set_num_interop_threads(1)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def lab(x):return cv2.cvtColor(np.array(x,dtype=np.float32)/255,cv2.COLOR_RGB2Lab)
def colorfulness(im):
 rgb=np.array(im,dtype=np.float32);r,g,b=rgb.transpose(2,0,1);rg=r-g;yb=.5*(r+g)-b
 return float(np.sqrt(rg.std()**2+yb.std()**2)+.3*np.sqrt(rg.mean()**2+yb.mean()**2))
variant=sys.argv[1];assert variant in ('tiny','s','b','l')
manifest=json.loads((root/'manifest.json').read_text());a=manifest[variant];p=root/'weights'/variant/'model.safetensors'
assert sha(p)==a['files']['model.safetensors']['lfs']['sha256']
assert psutil.virtual_memory().available>5e9 and shutil.disk_usage(root).free>3e9
cases=json.loads((root/'fixtures'/'cases.json').read_text());assert len(cases)==20
out=root/'evidence'/variant;out.mkdir(parents=True,exist_ok=True)
weight=a['files']['model.safetensors']['lfs']['sha256']
published={'tiny':4000000,'s':22000000,'b':116000000,'l':406000000}
t=time.perf_counter();model=ColorMF.from_pretrained(str(root/'weights'/variant),device='cpu');load_sec=time.perf_counter()-t
count=sum(p.numel() for p in model.model.parameters());dtype=str(next(model.model.parameters()).dtype)
print('MODEL_LOADED',variant,load_sec,count,dtype,flush=True)
def checkpoint():
 archive=root/'evidence'/f'ColorMF_{variant}_20_Evidence.zip';tmp=archive.with_suffix('.tmp')
 with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
  for f in out.rglob('*'):
   if f.is_file():z.write(f,f.relative_to(out))
  z.write(root/'fixtures'/'cases.json','cases.json')
 tmp.replace(archive)
for c in cases:
 cid=c['id'];co=out/cid;co.mkdir(exist_ok=True)
 ip=root/'fixtures'/c['input'];rp=root/'fixtures'/c['reference'];assert sha(ip)==c['input_sha256'] and sha(rp)==c['reference_sha256']
 op=co/'output.png';jp=co/'result.json'
 if op.exists() and jp.exists():
  old=json.loads(jp.read_text())
  if old['status']=='generated' and old['output_sha256']==sha(op) and old['input_sha256']==c['input_sha256'] and old['weight_sha256']==weight:continue
 gray=Image.open(ip).convert('RGB');ref=Image.open(rp).convert('RGB')
 row={**c,'variant':variant,'seed':42,'omega':2.0,'steps':1,'text_conditioning':False,'resolution_model':[256,256],'source_commit':'015d782267e386d8004493c6d2ec12ba95446e98','model_revision':a['revision'],'weight_sha256':weight,'published_active_parameters':published[variant],'loaded_parameters':count,'precision':dtype,'hardware':'Dot CPU','torch_version':torch.__version__,'threads':4,'model_load_seconds':load_sec,'status':'failed'}
 t=time.perf_counter()
 try:
  with torch.inference_mode():img=model.colorize(gray,seed=42,num_samples=1,omega=2.0)[0]
  inf=time.perf_counter()-t;assert img.size==gray.size
  img.save(op,format='PNG')
  wall=time.perf_counter()-t
  with Image.open(op) as im:assert im.size==(c['width'],c['height']);im.verify()
  pred,g,inp=lab(img),lab(ref),lab(gray)
  delta=np.linalg.norm(pred-g,axis=2);ab=np.linalg.norm(pred[:,:,1:]-g[:,:,1:],axis=2)
  row.update(status='generated',inference_seconds=inf,per_case_wall_seconds_excluding_shared_model_load=wall,output_sha256=sha(op),mean_absolute_luminance_error_vs_gray=float(np.abs(pred[:,:,0]-inp[:,:,0]).mean()),mean_lab_delta_e76_vs_color_reference=float(delta.mean()),mean_ciede2000_vs_color_reference=float(deltaE_ciede2000(pred,g).mean()),mean_chroma_ab_error_vs_color_reference=float(ab.mean()),predicted_colorfulness=colorfulness(img),reference_colorfulness=colorfulness(ref),peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
 except Exception as exc:row.update(error=repr(exc),inference_seconds=time.perf_counter()-t)
 jp.write_text(json.dumps(row,indent=2));checkpoint();print('RESULT',json.dumps(row),flush=True)
 if row['status']!='generated':break
 assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<8*1024**2,'8GiB peak RSS guard'
