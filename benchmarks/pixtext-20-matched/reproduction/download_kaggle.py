import pathlib,json,hashlib,subprocess,concurrent.futures,time
root=pathlib.Path(__file__).resolve().parent;rev='f0630bd03a83a0b3e9012e306359fbb09a8bc491'
def get(v,name,digest):
 dirname=root/'model'/v.lower();path=dirname/name;path.parent.mkdir(parents=True,exist_ok=True)
 def valid():return path.exists() and hashlib.file_digest(open(path,'rb'),'sha256').hexdigest()==digest
 if valid():return
 url=f'https://huggingface.co/ATH-MaaS/PixText/resolve/{rev}/models/PixText-{v}/{name}'
 tmp=path.with_suffix(path.suffix+'.part');t=time.monotonic()
 for _ in range(3):
  rr=subprocess.run(['curl','-fsSL','--retry','2','--retry-delay','2','--max-time','1800','-C','-',url,'-o',str(tmp)])
  if rr.returncode==0:
   if hashlib.file_digest(open(tmp,'rb'),'sha256').hexdigest()==digest:
    tmp.replace(path);print(v,name,path.stat().st_size,'seconds',round(time.monotonic()-t,2),flush=True);return
   tmp.unlink(missing_ok=True)
 raise RuntimeError(f'Failed hash or download: {v} {name}')
for v in ['MeanFlow','Teacher']:
 m=json.loads((root/'model'/v.lower()/'manifest.json').read_text())
 # Fetch smaller metadata/fonts first; reuse identical file by hardlink if same bytes.
 files=m['files']
 for n,h in files.items():
  if v=='Teacher':
   other=root/'model/meanflow'/n
   path=root/'model/teacher'/n
   if other.exists() and hashlib.file_digest(open(other,'rb'),'sha256').hexdigest()==h and not path.exists():
    path.parent.mkdir(parents=True,exist_ok=True);path.hardlink_to(other)
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:list(ex.map(lambda kv:get(v,*kv),files.items()))
