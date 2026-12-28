"""Recompute common OCR/MAE diagnostics from published original files.
Run from the repository checkout: python benchmarks/consolidated-six-model/tiny_metrics_method.py
Requires Pillow, numpy, Tesseract executable. Outputs JSON to stdout.
The separate tiny_visual.json is a manual visual judgment not reproduced by OCR.
"""
from pathlib import Path
import json,io,re,hashlib,subprocess,os
from PIL import Image
import numpy as np
R=Path(__file__).parent
cases=json.loads((R/'tiny_metrics.json').read_text())
def norm(s):return re.sub(r'\s+',' ',s.strip()).casefold()
def ocr(im,psm):
 b=io.BytesIO();im.save(b,'PNG')
 return subprocess.run(['tesseract','stdin','stdout','--psm',str(psm)],input=b.getvalue(),capture_output=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'},check=True).stdout.decode(errors='replace').strip()
def verify(p,sha):assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
out=[]
for c in cases:
 k=c['id'];ck=c['consolidated_case'];p=R.parent/'synthetic-card-tiny-text'/'inputs'/f'{k}.png';verify(p,c['input_sha256']);ref=Image.open(p).convert('RGB')
 paths={'flux2':R/'flux2-klein-4b'/'outputs'/f'{ck}.png','flux9b':R/'flux2-klein-9b'/'outputs'/f'{ck}.png','flux3':R.parent/'synthetic-card-tiny-text'/'flux'/k/'output.png','moss':R.parent/'synthetic-card-tiny-text'/'moss'/k/'output.png','base':R/'dreamlite-historical-cpu'/'base'/k/'output.png','mobile':R/'dreamlite-historical-cpu'/'mobile'/k/'output.png'}
 for alias,p in paths.items():
  verify(p,c['models'][alias]['output_sha256']);im=Image.open(p).convert('RGB');x0,y0,x1,y1=c['bbox'];roi=im.crop(tuple(c['bbox'])).resize(((x1-x0)*4,(y1-y0)*4),Image.Resampling.LANCZOS)
  target=ocr(roi,7);whole=ocr(im.resize((1024,1024),Image.Resampling.LANCZOS),11);diff=np.abs(np.array(im,dtype=np.int16)-np.array(ref,dtype=np.int16));mask=np.ones((512,512),bool);mask[y0:y1,x0:x1]=False
  out.append({'id':k,'model':alias,'target_roi_ocr':target,'full_image_ocr':whole,'protected_ocr':{s:norm(s) in norm(whole) for s in c['unchanged_text']},'non_target_rgb_mae':float(diff[mask].mean())})
print(json.dumps(out,indent=2))
