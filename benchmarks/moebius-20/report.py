from pathlib import Path
import json,hashlib,zipfile,statistics,csv
from PIL import Image,ImageFilter
import numpy as np
root=Path(__file__).resolve().parent
cases=json.loads((root/'cases.json').read_text())
rows=[]
for c in cases:
 p=root/'cases'/c['id'];report=p/'result.json'
 if not report.exists():continue
 r=json.loads(report.read_text())
 if r.get('status')=='generated':
  for file,key in [('source.png','source_sha256'),('mask.png','mask_sha256'),('clean_eval.png','clean_eval_sha256'),('raw.png','raw_sha256'),('composite.png','composite_sha256')]:
   assert hashlib.sha256((p/file).read_bytes()).hexdigest()==c.get(key,r.get(key)),(c['id'],file)
  im=Image.open(p/'source.png').convert('RGB');mask=Image.open(p/'mask.png').convert('L');m=np.asarray(mask)>=128
  bl=np.asarray(mask.point(lambda x:0 if x<128 else 255,'L').filter(ImageFilter.GaussianBlur(3)))==0
  src=np.asarray(im,dtype=np.int16);gt=np.asarray(Image.open(p/'clean_eval.png').convert('RGB'),dtype=np.int16)
  rr=np.asarray(Image.open(p/'raw.png').convert('RGB'),dtype=np.int16);cc=np.asarray(Image.open(p/'composite.png').convert('RGB'),dtype=np.int16)
  r.update(source_mae_inside_vs_clean=float(np.abs(src-gt)[m].mean()),raw_mae_inside_vs_clean=float(np.abs(rr-gt)[m].mean()),composite_mae_inside_vs_clean=float(np.abs(cc-gt)[m].mean()),raw_outside_mask_mae=float(np.abs(rr-src)[~m].mean()),composite_outside_mask_mae=float(np.abs(cc-src)[~m].mean()),raw_changed_outside_mask_pixels=int(np.any(rr!=src,axis=2)[~m].sum()),composite_changed_outside_mask_pixels=int(np.any(cc!=src,axis=2)[~m].sum()),composite_changed_outside_blurred_mask_pixels=int(np.any(cc!=src,axis=2)[bl].sum()))
 rows.append(r)
(root/'results.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False))
generated={r['id']:r for r in rows if r.get('status')=='generated'}
fresh=[r for r in generated.values() if not r.get('historical')]
def img(cid,file):p=f'cases/{cid}/{file}';return f'<a href="{p}"><img src="{p}" width="150"></a>'
l=['# Moebius CPU mask-based removal benchmark (20 cases)','',f'**Verified outputs: {len(generated)}/20; {len(fresh)} newly generated and one historical source/output checkpoint.**','',
 'M01 is the prior verified rocket-label test. M02–M20 are generated, procedural synthetic scenes, with occluders deliberately inserted into known clean reference images. Clean references are used for evaluation only. No text prompt is supplied to Moebius (mask-conditioned, not text-conditioned); the task names describe the intended removal.', '',
 'Official pinned [Moebius source](https://github.com/hustvl/Moebius/tree/aa1438078b4a04fb2028adf8651cae0cb93c330f) + [ft_places2 weights](https://huggingface.co/hustvl/Moebius/tree/084ddbf609ca74d06ed3e2552341c52825415a5b/ft_places2) and [PixelHacker VAE](https://huggingface.co/hustvl/PixelHacker/tree/b4d6c8e8fcb428b617c8d31c4be35dcd3bfeefe8/vae). Student 226,041,531 parameters; VAE 83,653,863; total 309,695,394. CPU FP32, seed42, 512×512, DDIM, requested 20 / effective 19 steps, strength0.99, CFG2, noise offset0.0357. Fresh runs use four CPU threads and a serialized shared lock; the prior historical measurement is labeled separately. Raw output is directly decoded; composite is the upstream mask blend with Gaussian blur radius 3, not a second inference.',
 '',
 'Mask is white for missing/inpainted pixels, black otherwise. MAE is RGB mean absolute error on a 0–255 scale. Inside mask we compare to clean reference, outside mask directly against input. Zero changed pixels beyond positive blurred mask means hard preservation for the composited image (not for the raw output). Lower inside-mask MAE implies closeness to clean pixels, not perceptual or semantic correctness. Timing includes model pipeline preprocessing and decode, excludes one-time load and compositing, separately recorded.', '']
if fresh:l.append(f"Fresh inference average: {statistics.mean(r['inference_seconds'] for r in fresh):.2f}s/case ({len(fresh)} cases).")
l+=['','| ID and task | Source | Mask | Raw model output | Composite | Clean eval | Inference and assessment |','|---|---|---|---|---|---|---|']
for c in cases:
 cid=c['id'];r=generated.get(cid)
 if r:
  improve=r['source_mae_inside_vs_clean']-r['composite_mae_inside_vs_clean']; verdict='Closer to clean pixels' if improve>0 else 'No inside-mask MAE improvement'
  info=f"{r['inference_seconds']:.2f}s{' (historical)' if r.get('historical') else ''}; raw / comp MAE {r['raw_mae_inside_vs_clean']:.2f} / {r['composite_mae_inside_vs_clean']:.2f}; original {r['source_mae_inside_vs_clean']:.2f}; {verdict}; comp outside blur changed px {r['composite_changed_outside_blurred_mask_pixels']}."
  raw=img(cid,'raw.png');comp=img(cid,'composite.png')
 else:raw=comp='Pending';info='No verified output'
 l.append(f"| {cid}: {c['scene']} — {c['task']} | {img(cid,'source.png')} | {img(cid,'mask.png')} | {raw} | {comp} | {img(cid,'clean_eval.png')} | {info} |")
l+=['','[Full exact metadata/hashes/timing](results.json) · [Case plan](cases.json) · [Fixture generator](make_fixtures.py) · [CPU inference code](run_case.py) · [Batch runner](run_all.sh) · [Setup script](setup.sh). No weights or credentials in this archive.','']
(root/'MOEBIUS_BENCHMARK_REPORT.md').write_text('\n'.join(l))
zip_path=root.parent/f'Moebius_20_{len(generated):02d}_verified.zip'
with zipfile.ZipFile(zip_path.with_suffix('.tmp'),'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(root.rglob('*')):
  if p.is_file() and p.relative_to(root).parts[0] not in ('upstream','weights','__pycache__') and '.tmp' not in p.name:z.write(p,p.relative_to(root))
zip_path.with_suffix('.tmp').replace(zip_path)
print(zip_path,len(generated),len(fresh),zip_path.stat().st_size)
