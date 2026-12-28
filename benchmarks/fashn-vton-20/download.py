from pathlib import Path
import concurrent.futures,subprocess,hashlib,time
root=Path('weights');files=[('fashn-ai/fashn-vton-1.5','b56146615d758bcdfa0af3083b567c459ac8cde5','model.safetensors','model.safetensors',1943668048,'d6cd38286885bc29fa487ea9383f80ffeb95862e7747c630d42c5d3c05bdd35a'),('fashn-ai/DWPose','548b5df25b84d9f4aac0611dfa1c2a7a12f15571','dw-ll_ucoco_384.onnx','dwpose/dw-ll_ucoco_384.onnx',134399116,'724f4ff2439ed61afb86fb8a1951ec39c6220682803b4a8bd4f598cd913b1843'),('fashn-ai/DWPose','548b5df25b84d9f4aac0611dfa1c2a7a12f15571','yolox_l.onnx','dwpose/yolox_l.onnx',216746733,'7860ae79de6c89a3c1eb72ae9a2756c0ccfbe04b7791bb5880afabd97855a411'),('fashn-ai/fashn-human-parser','1f80c34dbab321c5730dda5c3fea279fd3e97498','model.safetensors','parser/model.safetensors',256146352,'e43c8c8a9b04f28798f0a4630cf18caa2cdb27a0d454fae43a5716e6f7078244')]
t=time.monotonic();chunk=64*1024**2;jobs=[]
for repo,rev,name,local,total,expected in files:
 out=root/local;out.parent.mkdir(parents=True,exist_ok=True)
 if out.is_file() and out.stat().st_size==total and hashlib.file_digest(out.open('rb'),'sha256').hexdigest()==expected:
  print(out,'existing pinned file SHA VERIFIED; skip unchanged download',flush=True);continue
 with out.open('wb') as f:f.truncate(total)
 for a in range(0,total,chunk):jobs.append((repo,rev,name,out,a,min(total,a+chunk)-1))
def pull(job):
 repo,rev,name,out,a,b=job;part=Path(str(out)+f'.part{a}');url=f'https://huggingface.co/{repo}/resolve/{rev}/{name}'
 for attempt in range(4):
  if part.exists():part.unlink()
  p=subprocess.run(['curl','-fsSL','--connect-timeout','25','--max-time','180','-r',f'{a}-{b}',url,'-o',str(part)])
  if p.returncode==0 and part.stat().st_size==b-a+1:
   with out.open('r+b',buffering=0) as f:
    f.seek(a)
    with part.open('rb') as sf:
     while x:=sf.read(1024*1024):f.write(x)
   part.unlink();print(f'{out} {a}-{b} OK {time.monotonic()-t:.1f}s',flush=True);return
 raise RuntimeError(f'failed range {out} {a}-{b}')
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(pull,jobs))
for repo,rev,name,local,total,expected in files:
 out=root/local;assert out.stat().st_size==total and hashlib.file_digest(out.open('rb'),'sha256').hexdigest()==expected;print(out,'SHA VERIFIED',flush=True)
print('download seconds',time.monotonic()-t,flush=True)
