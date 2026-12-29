"""Mock arithmetic/device routing test, not real model numerical equivalence or GPU evidence."""
import ast,contextlib,types,hashlib,json,sys
from pathlib import Path
ORIG_SHA='ff4fb6fe11d2949938aace7d2e7d7da99347b100b673e471efebc6d9601ea829'
original=Path(sys.argv[1]).read_text()
assert hashlib.sha256(original.encode()).hexdigest()==ORIG_SHA
dual=Path(sys.argv[2]).read_text()
moves=[];logs=[]
class T:
 def __init__(self,v,device='d0',dtype='f16'):self.v=float(v);self.device=device;self.dtype=dtype
 def to(self,to):
  if to in ('d0','d1'):
   if self.device!=to:moves.append((self.device,to,self.v))
   return T(self.v,to,self.dtype)
  assert to in ('f16','f32')
  return T(self.v,self.device,to)
 def __mul__(self,k):return T(self.v*k,self.device,self.dtype)
 def reshape(self,*shape):return self
 def squeeze(self,*args):return self
 def clamp(self,a,b):return T(min(max(self.v,a),b),self.device,self.dtype)
def partition(index,size,shift):
 return T(index.v+shift/1000,index.device),T(index.v-shift/1000,index.device),[3,2]
def emb(expected,k):
 def f(a):
  assert a.device==expected
  return T(a.v*k,expected)
 return f
class Block:
 def __init__(self,layer,expected,needskip):self.layer=layer;self.expected=expected;self.needskip=needskip
 def __call__(self,s,c,cond,index,layout,skip_value,window_size,window_cache):
  assert all(t.device==self.expected for t in (s,c,cond,index))
  assert (skip_value is not None)==self.needskip
  if skip_value is not None:assert skip_value.device==self.expected
  assert all(a.device==self.expected and b.device==self.expected and n==[3,2] for a,b,n in window_cache)
  logs.append((self.layer,self.expected,skip_value.v if skip_value is not None else None))
  return T(s.v*.9+c.v*.02+cond.v*.03+index.v*.01+(skip_value.v*.04 if skip_value else 0),self.expected)
def decoder(expected):
 def f(x,s,index,window_cache,window_size):
  assert x.device==s.device==index.device==expected
  assert all(a.device==expected and b.device==expected and n==[3,2] for a,b,n in window_cache)
  return T(.1*x.v+.5*s.v+.2*index.v,expected)
 return f
fake_torch=types.SimpleNamespace(Tensor=T,cuda=types.SimpleNamespace(device=lambda d:contextlib.nullcontext()))
scope={'torch':fake_torch,'calc_window_partition':partition}
tree=ast.parse(original);cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='SparseDiT')
func=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='forward')
exec(compile(ast.fix_missing_locations(ast.Module(body=[func],type_ignores=[])),'original','exec'),scope)
fn=scope['forward']
tree2=ast.parse(dual);funcs=[n for n in tree2.body if isinstance(n,ast.FunctionDef) and n.name in ('_move_partition','_dual_forward')]
exec(compile(ast.fix_missing_locations(ast.Module(body=funcs,type_ignores=[])),'dual','exec'),scope)
dual_fn=scope['_dual_forward']
def model(depth,split):
 m=types.SimpleNamespace(depth=depth,cam_decoder=None,patch_size=8,in_channels=3,time_factor=2,
 window_size=6,shift_window=3,_dual_devices=('d0','d1'),_dual_split=depth//2+1,
 _dual_telemetry={'first_forward_complete':True},x_embedder=emb('d0',.7),t_embedder=emb('d0',.4))
 m.blocks=[Block(i,'d1' if split and i>=m._dual_split else 'd0',i>depth//2) for i in range(depth)]
 m.decoder=decoder('d1' if split else 'd0')
 return m
rows=[]
for depth in (4,8,24,32):
 args=(T(.3),T(.03),[slice(0,5)],T(.2),T(.1))
 logs.clear();a=fn(model(depth,False),*args);ref=list(logs)
 logs.clear();moves.clear();b=dual_fn(model(depth,True),*args);parallel=list(logs)
 # The actual same model architectural minimum is 4; at depth 2 no post-midpoint block exists.
 assert a.v==b.v and a.device==b.device=='d0'
 assert [(i,s) for i,d,s in ref]==[(i,s) for i,d,s in parallel]
 assert any(d=='d1' for _,d,_ in parallel)
 assert all(d=='d0' for _,d,_ in parallel[:depth//2+1])
 assert all(d=='d1' for _,d,_ in parallel[depth//2+1:])
 rows.append(dict(depth=depth,original=a.v,dual=b.v,cross_device_moves=len(moves),skip_sequence_equal=True))
print(json.dumps({'stage':'mock device/arithmetic path only','results':rows},indent=2))
