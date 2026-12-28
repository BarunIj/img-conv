import pathlib,zipfile,json,hashlib,os
root=pathlib.Path(__file__).resolve().parent
rs=[]
cases=json.loads((root/'cases.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for c in cases:
 a=root/'results'/c['id'];result=a/'result.json';out=a/'output.png'
 if not result.exists():continue
 meta=json.loads(result.read_text())
 if meta.get('status')=='generated':
  assert out.is_file() and sha(out)==meta['output_sha256'] and c['person_sha256']==sha(root/'fixtures'/c['person']) and c['garment_sha256']==sha(root/'fixtures'/c['garment']) and c['person_sha256']==meta['person_sha256'] and c['garment_sha256']==meta['garment_sha256']
 rs.append(meta)
done=sum(x['status']=='generated' for x in rs)
summary={'requested':20,'generated_verified':done,'failed':sum(x['status']=='failed' for x in rs),'results':rs}
(root/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
final=root/f'FASHN_VTON_{done:02d}_of_20_checkpoint.zip';tmp=final.with_suffix('.tmp')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
 for p in [root/'cases.json',root/'fixture_provenance.json',root/'make_cases.py',root/'run_single.py',root/'checkpoint.py',root/'download.py',root/'results.json',root/'fixture_preview.png',root/'bootstrap.sh',root/'run_all.sh',root/'make_report.py',root/'README.md',root/'reviews.json',root/'model_manifest.json',root/'requirements_cpu.txt',*sorted((root/'fixtures').glob('*.png')),*sorted((root/'prior').glob('*'))]:
  z.write(p,p.relative_to(root))
 if any(m.get('inference_device','').startswith('cuda') for m in rs if m.get('status')=='generated'):
  for f in ['FASHN_VTON_Exact_Remaining_13_GPU_Fallback.ipynb','ingest_gpu_checkpoint.py','gpu_ingest_records.json']:
   p=root/f
   if p.is_file():z.write(p,p.relative_to(root))
 for meta in rs:
  p=root/'results'/meta['id']
  for f in [p/'result.json',p/'output.png']:
   if f.is_file():z.write(f,f.relative_to(root))
os.replace(tmp,final)
print(final,done,sha(final),flush=True)
