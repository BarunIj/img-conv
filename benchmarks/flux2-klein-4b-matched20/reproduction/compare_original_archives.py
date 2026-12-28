from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import zipfile,json,hashlib,io,subprocess,re,statistics
import numpy as np
R=Path('flux2-4b-pub/flux2-klein-4b-matched20');P=R.parent/'review';P.mkdir(exist_ok=True)
F3=zipfile.ZipFile('library-read-k2cxmio7/FLUX3_Kaggle_50_of_50_Originals_1314_IST.zip')
M=zipfile.ZipFile('library-read-17ifsmv6/MOSS_Complete_Benchmark_62_Outputs.zip')
s3=Path('strict38-stage/flux3-moss-strict-38')
f3={r['id']:r for r in map(json.loads,F3.read('results.jsonl').splitlines())};m={r['id']:r for r in json.loads(M.read('metadata/results.json')) if r['variant']=='sft'}
s={r['id']:r for r in json.loads((s3/'matched_results.json').read_text())}
rows=json.loads((R/'results.json').read_text()); c={r['id']:r for r in json.loads((R/'matched20_cases.json').read_text())}
H=lambda b:hashlib.sha256(b).hexdigest()
im=lambda b:Image.open(io.BytesIO(b)).convert('RGB')
font=ImageFont.load_default(size=18)
def ocr(pic,psm=6):
 b=io.BytesIO();pic.save(b,'PNG')
 p=subprocess.run(['tesseract','stdin','stdout','--psm',str(psm)],input=b.getvalue(),capture_output=True)
 return p.stdout.decode(errors='replace').strip()
def norm(x):return re.sub(r'\s+',' ',x.strip()).casefold()
results=[];pairs=[]
for r in rows:
 k=r['id'];can=c[k];assert r['status']=='generated';assert r['prompt']==can['prompt']==m[k]['prompt'];assert r['seed']==can['seed']==42
 a=(R/r['output']).read_bytes();assert H(a)==r['output_sha256'];b=M.read('outputs/'+m[k]['png']);assert H(b)==m[k]['sha256'];moss=im(b)
 ref=None;row={'id':k,'task':r['task'],'prompt':r['prompt'],'flux2_sha256':H(a),'moss_sha256':H(b),'flux2_inference_seconds':r['inference_seconds'],'flux2_wall_seconds':r['wall_seconds_including_reference_prep_and_save'],'moss_wall_seconds':m[k]['wall_seconds_including_model_load'],'flux2_output_size':r['output_dimensions']}
 if k.startswith('T'):
  id3=k[1:];f=f3[id3];d=F3.read(f'{id3}/output.png');assert H(d)==f['output_sha256'] and f['prompt']==r['prompt'] and f['seed']==42
  row.update({'flux3_sha256':H(d),'flux3_graph_seconds':f['total_graph_seconds'],'flux3_pup_seconds':f['pup_seconds'],'flux3_generation_seconds':f['generation_seconds'],'flux3_report_path':f'../flux3-image-klein/{id3}/output.png','moss_report_path':f'../moss-image/outputs/{m[k]["png"]}'})
 else:
  sr=s[k];d=(s3/f'cases/{k}/flux.png').read_bytes();assert H(d)==sr['flux_sha256'];assert sr['prompt']==r['prompt'] and sr['seed']==42 and H(b)==sr['moss_sha256']
  ref=(R/can['input']).read_bytes();assert ref==(s3/f'cases/{k}/input.png').read_bytes()==M.read(can['input']);assert H(ref)==r['input_sha256']==can['input_sha256']==sr['input_sha256']
  row.update({'input':can['input'],'input_sha256':H(ref),'flux3_sha256':H(d),'flux3_graph_seconds':sr['flux_graph_seconds'],'flux3_pup_seconds':sr['flux_pup_seconds'],'flux3_generation_seconds':sr['flux_generation_seconds'],'flux3_report_path':f'../flux3-moss-strict-38/cases/{k}/flux.png','moss_report_path':f'../flux3-moss-strict-38/cases/{k}/moss.png'})
  refarr=np.array(im(ref),dtype=np.int16); mask=np.ones((512,512),bool);mask[205:310,60:452]=False
  for alias,pic in [('flux2',im(a)),('flux3',im(d)),('moss',moss)]:
   diff=np.abs(np.array(pic,dtype=np.int16)-refarr);row[alias+'_mae']=float(diff.mean())
   if k.startswith('E'):
    row[alias+'_outside_fixed_center_band_mae']=float(diff[mask].mean())
    whole=ocr(pic,6);roi=ocr(pic.crop((60,205,452,310)).resize((784,210)),7)
    row[alias+'_ocr_whole']=whole;row[alias+'_ocr_center_roi']=roi;row[alias+'_exact_target_roi']=norm(roi)==norm(can['new_text'])
  if k.startswith('E'):
   row['old_text']=can['old_text'];row['new_text']=can['new_text'];row['input_ocr_center_roi']=ocr(im(ref).crop((60,205,452,310)).resize((784,210)),7)
 assert im(d).size==moss.size==(512,512)
 assert im(a).size==tuple(r['output_dimensions'])
 results.append(row);pairs.append((k,im(ref) if ref else None,im(a),im(d),moss))
for n in range(0,len(pairs),2):
 block=pairs[n:n+2];sheet=Image.new('RGB',(4*380,420*len(block)),'white');draw=ImageDraw.Draw(sheet)
 for row,(k,*imgs) in enumerate(block):
  for j,(label,pic) in enumerate(zip(['Exact input','FLUX.2 4B','FLUX.3','MOSS SFT'],imgs)):
   x=j*380;y=row*420;draw.text((x+9,y+6),f'{k} {label}',font=font,fill='black')
   if pic:sheet.paste(pic.resize((360,360),Image.Resampling.LANCZOS),(x+9,y+32))
   else:draw.text((x+9,y+50),'No image input',font=font,fill='black')
 sheet.save(P/f'{n+1:02d}-{n+len(block):02d}.jpg',quality=94)
(R/'comparison_metrics.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
print('verified pairs',len(results),'exact refs',sum('input_sha256' in r for r in results))
for r in results:
 if r['id'].startswith('E'):
  print(r['id'],'target',r['new_text'],'src',r['input_ocr_center_roi'],[(a,r[a+'_ocr_center_roi'],round(r[a+'_outside_fixed_center_band_mae'],3)) for a in ['flux2','flux3','moss']])
