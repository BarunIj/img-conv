import urllib.request,json,pathlib,hashlib,os,concurrent.futures,shutil,time
root=pathlib.Path(__file__).resolve().parent
REPO='AdelZakirov/ColorMF';REV='26e1e6b96bc44fe7e691896b9d7d70005809c2fe'
API=f'https://huggingface.co/api/models/{REPO}/revision/{REV}?blobs=true'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def request(url,headers=None):return urllib.request.urlopen(urllib.request.Request(url,headers=headers or {}),timeout=60)
def valid(p,a):
 if not p.is_file() or p.stat().st_size!=a['size']:return False
 if a.get('lfs',{}).get('sha256'):return sha(p)==a['lfs']['sha256']
 if a.get('blobId'):
  h=hashlib.sha1(f"blob {a['size']}\0".encode());h.update(p.read_bytes());return h.hexdigest()==a['blobId']
 return False
def download(a,p):
 n=a['size'];url=f'https://huggingface.co/{REPO}/resolve/{REV}/{a["rfilename"]}'
 if valid(p,a):return
 assert shutil.disk_usage(root).free>n+3e9
 part=p.with_suffix('.partial')
 if n<100e6:
  with request(url) as r,part.open('wb') as f:shutil.copyfileobj(r,f,1048576)
 else:
  fd=os.open(part,os.O_RDWR|os.O_CREAT|os.O_TRUNC,0o600);os.ftruncate(fd,n)
  def one(v):
   a,b=v
   for retry in range(3):
    try:
     with request(url,{'Range':f'bytes={a}-{b}'}) as r:
      assert r.status==206 and r.headers.get('Content-Range')==f'bytes {a}-{b}/{n}'
      p=a
      while p<=b:
       data=r.read(min(1048576,b-p+1));assert data
       assert os.pwrite(fd,data,p)==len(data);p+=len(data)
      assert p==b+1
     return b-a+1
    except Exception:
     if retry==2:raise
     time.sleep(retry+1)
  try:
   chunks=[(a,min(n-1,a+32*2**20-1)) for a in range(0,n,32*2**20)]
   done=0;t=time.perf_counter()
   with concurrent.futures.ThreadPoolExecutor(8) as ex:
    for future in concurrent.futures.as_completed([ex.submit(one,c) for c in chunks]):
     done+=future.result();print(p.parent.name,round(done/1e6),'/',round(n/1e6),'MB',round(time.perf_counter()-t,2),'s',flush=True)
   assert done==n;os.fsync(fd)
  finally:os.close(fd)
 assert valid(part,a),p
 part.replace(p)
d=json.load(request(API));assert d['sha']==REV and not d['gated'] and not d['private']
rows={a['rfilename']:a for a in d['siblings']};manifest={}
for v in ['tiny','s','b','l']:
 folder=root/'weights'/v;folder.mkdir(parents=True,exist_ok=True)
 for filename in ['config.json','model.safetensors']:
  a=rows[f'{v}/{filename}'];download(a,folder/filename)
  print('VERIFIED',v,filename,a['size'],flush=True)
 manifest[v]={'repo':REPO,'revision':REV,'files':{k:rows[f'{v}/{k}'] for k in ['config.json','model.safetensors']}}
 (root/'manifest.json').write_text(json.dumps(manifest,indent=2))
print('ALL FOUR VERIFIED',flush=True)
