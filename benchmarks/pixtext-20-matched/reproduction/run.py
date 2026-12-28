import pathlib,sys,time,torch,json,hashlib,resource,platform,os,numpy as np,subprocess,argparse
from PIL import Image,features
root=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(root/'code/src'))
from pixtext import PixTextPipeline,TextEdit
from pixtext.modeling import attention,transformer,rope
import torch.nn.functional as F
assert features.check_feature('raqm')
transformer.build_flex_attention_block_mask=attention.build_dense_attention_mask
attention._compiled_normalize_and_apply_rotary=attention._normalize_and_apply_rotary
rope._compiled_apply_rotary_factors=rope._apply_rotary_factors
def dense_sdpa(q,k,v,*,block_mask):
 assert block_mask.dtype==torch.bool and block_mask.shape==(q.shape[-2],k.shape[-2])
 return torch.cat([F.scaled_dot_product_attention(q[:,:,i:i+128],k,v,attn_mask=block_mask[i:i+128][None,None],dropout_p=0.0) for i in range(0,q.shape[-2],128)],dim=-2)
attention.run_flex_attention=dense_sdpa
torch.set_num_threads(4);torch.set_num_interop_threads(1)
ap=argparse.ArgumentParser();ap.add_argument('variant',choices=['meanflow','teacher']);ap.add_argument('start',type=int);ap.add_argument('end',type=int);args=ap.parse_args()
# Optional boundary-only prioritization; active model invocations have already read source.
priority=root/'priority_teacher.json'
priority_stop=False
if args.variant=='meanflow' and priority.exists():
    wanted=json.loads(priority.read_text())
    pending=[i for i in wanted if not (root/'evidence'/'teacher'/f'E{i:02}'/'result.json').exists()]
    if not pending:
        priority.unlink()
        raise SystemExit(75)
    args.variant='teacher';args.start=args.end=pending[0]
    priority_stop=len(pending)==1
    print('BOUNDARY PRIORITY Teacher',pending[0],flush=True)
variant=args.variant;steps=4 if variant=='meanflow' else 25
out=root/'evidence';cases=json.loads((out/'cases.json').read_text());path=root/'model'/variant
def sha(p):return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def ocr(p,psm):return subprocess.run(['tesseract',str(p),'stdout','--psm',str(psm)],capture_output=True,text=True).stdout.strip()
t=time.perf_counter();pipe=PixTextPipeline.from_pretrained(path,device='cpu',dtype=torch.float32);load=time.perf_counter()-t
print('loaded',variant,load,flush=True)
for c in cases:
 n=int(c['id'][1:]);d=out/variant/c['id']
 if not args.start<=n<=args.end or (d/'result.json').exists() and json.loads((d/'result.json').read_text()).get('status')=='generated':continue
 d.mkdir(parents=True,exist_ok=True);src=out/c['input'];assert sha(src)==c['source_sha256'];img=Image.open(src).convert('RGB');bbox=tuple(c['bbox'])
 t=time.perf_counter();print('CASE',variant,c['id'],c['new_text'],flush=True)
 result=pipe.edit(img,[TextEdit(bbox=bbox,text=c['new_text'])],seed=42,steps=steps,guidance_scale=3.3,sample_id=c['sample_id'],progress_callback=lambda done,total:print(f'{variant} {c["id"]} step {done}/{total}',flush=True))
 seconds=time.perf_counter()-t;p=d/'output.png';tmp=d/'output.tmp.png';result.image.save(tmp);tmp.replace(p)
 a=np.asarray(img,dtype=np.int16);b=np.asarray(Image.open(p).convert('RGB'),dtype=np.int16);changed=np.any(a!=b,axis=2);h,w=changed.shape
 mask=np.zeros((h,w),dtype=bool);x0,y0,x1,y1=bbox;mask[y0:y1,x0:x1]=True
 actual=np.zeros_like(mask)
 for g in result.metadata['geometry']:
  for x,y,cw,ch in g['crops']:actual[max(y,0):min(y+ch,h),max(x,0):min(x+cw,w)]=True
 assert actual.any()
 roi=result.image.crop(bbox);roi.resize((roi.width*4,roi.height*4)).save(d/'output_roi_4x.png')
 inp=img.crop(bbox);inp.resize((inp.width*4,inp.height*4)).save(d/'input_roi_4x.png')
 text=ocr(d/'output_roi_4x.png',7);full=ocr(p,11);before=ocr(d/'input_roi_4x.png',7)
 r={**c,'variant':variant,'status':'generated','steps':steps,'guidance_scale':3.3,'precision':'CPU FP32','threads':4,'torch':torch.__version__,'hardware':'Dot CPU','source_commit':'3ba8100171ab54ce26271590332ddb5481664d7b','model_revision':'f0630bd03a83a0b3e9012e306359fbb09a8bc491','weight_sha256':json.loads((path/'manifest.json').read_text())['files']['model.safetensors'],'model_load_seconds':load,'inference_seconds':seconds,'loaded_parameters':sum(x.numel() for x in pipe.model.parameters()),'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'official_metadata':result.metadata,'output_sha256':sha(p),'changed_pixels_total':int(changed.sum()),'changed_pixels_outside_actual_crop':int((changed&~actual).sum()),'changed_pixels_outside_target_bbox':int((changed&~mask).sum()),'outside_actual_crop_mae':float(np.abs(a-b)[~actual].mean()),'ocr':{'input_roi_raw':before,'target_roi_raw':text,'target_exact':c['new_text'] in text,'full_raw':full,'controls':{k:k in full for k in c['controls']}}}
 tmp=d/'result.tmp';tmp.write_text(json.dumps(r,indent=2,ensure_ascii=False));tmp.replace(d/'result.json')
 print('DONE',variant,c['id'],round(seconds,2),repr(text),flush=True)

if priority_stop:
 priority.unlink(missing_ok=True)
 raise SystemExit(75)  # stop legacy all-MeanFlow loop at the case boundary
