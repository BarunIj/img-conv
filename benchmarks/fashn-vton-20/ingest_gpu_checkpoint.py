"""Import only verified actual FASHN GPU benchmark originals into existing exact-pair report."""
import sys,pathlib,json,hashlib,zipfile,io,os
from PIL import Image
root=pathlib.Path(__file__).resolve().parent
archive=pathlib.Path(sys.argv[1]);assert archive.is_file()
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha(p):return sha_bytes(p.read_bytes())
cases=json.loads((root/'cases.json').read_text());canonical={c['id']:c for c in cases}
selected=[c['id'] for c in cases[7:]]
model=json.loads((root/'model_manifest.json').read_text())
with zipfile.ZipFile(archive) as z:
 names=z.namelist();assert len(names)==len(set(names));assert z.testzip() is None
 assert z.read('canonical_cases.json')==(root/'cases.json').read_bytes()
 for c in cases:
  for field in ('person','garment'):
   b=z.read('fixtures/'+c[field])
   assert sha_bytes(b)==c[field+'_sha256']==sha(root/'fixtures'/c[field])
 metadata=json.loads(z.read('run_metadata.json'));manifest=json.loads(z.read('results.json'))
 assert metadata['canonical_cases_sha256']==sha(root/'cases.json') and metadata['selected_ids']==selected
 assert metadata['source_commit']=='194a30deb69ebf9acc445a13a8695a0d85aa16ea'
 assert metadata['parser_source_commit']=='f2771f2fb8655349e87e2869bbde7ace0bd06f2c'
 assert metadata['model_revision']=='b56146615d758bcdfa0af3083b567c459ac8cde5'
 assert metadata['dwpose_revision']=='548b5df25b84d9f4aac0611dfa1c2a7a12f15571'
 assert metadata['parser_revision']=='1f80c34dbab321c5730dda5c3fea279fd3e97498'
 assert metadata['weight_hashes']==model['weights']
 assert metadata['actual_model_dtype'] in ('torch.bfloat16','torch.float32')
 assert metadata['actual_model_dtype']=='torch.bfloat16' if metadata['native_bf16'] else metadata['actual_model_dtype']=='torch.float32'
 assert not metadata['native_bf16'] or metadata['compute_capability'][0]>=8
 assert metadata['inference_device']=='cuda:0' and metadata['gpu_count_used']==1
 assert int(manifest['requested'])==13
 generated=[];failed=[];staged=[]
 for row in manifest['results']:
  i=row['id'];assert i in selected
  assert row==json.loads(z.read(f'results/{i}/result.json'))
  c=canonical[i]
  for k in ('person','garment','person_sha256','garment_sha256','seed','steps','guidance_scale','skip_cfg_last_n_steps','segmentation_free','category','garment_photo_type','task'):
   assert row[k]==c[k],(i,k)
  if row['status']=='failed':failed.append({'id':i,'error_type':row.get('error_type'),'error':row.get('error')});continue
  if row['status']!='generated':continue
  assert row['actual_model_dtype']==metadata['actual_model_dtype']
  assert row['inference_device']=='cuda:0' and row['inference_seconds_including_pose_and_parsing']>0
  b=z.read(f'results/{i}/output.png');assert sha_bytes(b)==row['output_sha256']
  with Image.open(io.BytesIO(b)) as im:assert im.size==(576,864)
  out=root/'results'/i
  if (out/'output.png').exists():
   old=json.loads((out/'result.json').read_text())
   assert old['status']=='generated' and sha(out/'output.png')==row['output_sha256'],'Refuse replacing different existing output '+i
  staged.append((i,row,b));generated.append(i)
 assert len(generated)==manifest['generated_verified'] and len(generated)==len(set(generated))
 for i,row,b in staged:
  out=root/'results'/i;out.mkdir(parents=True,exist_ok=True)
  if (out/'output.png').exists():continue
  tmp=out/'output.tmp.png';tmp.write_bytes(b);os.replace(tmp,out/'output.png')
  t=out/'result.tmp.json';t.write_text(json.dumps(row,indent=2)+'\n');os.replace(t,out/'result.json')
  assert sha(out/'output.png')==row['output_sha256']
 ingest=root/'gpu_ingest_records.json'
 receipts=json.loads(ingest.read_text()) if ingest.exists() else []
 digest=sha(archive)
 if not any(r['archive_sha256']==digest for r in receipts):
  receipts.append({'archive_sha256':digest,'generated_ids':generated,'failed':failed,'run_metadata':metadata})
  ingest.write_text(json.dumps(receipts,indent=2)+'\n')
 print(json.dumps({'generated_exact_matches':generated,'failures':failed,'archive_sha256':digest,'next':'visually assess each actual original before publication'},indent=2))
