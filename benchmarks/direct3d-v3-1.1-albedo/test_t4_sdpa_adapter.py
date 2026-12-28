"""Numerical tests vs independently computed dense reference, 16 heads x 96 actual head dim."""
import math
import torch
import t4_sdpa_adapter as a

def dense(q,k,v):
    q,k,v=(x.float().transpose(0,1) for x in (q,k,v));return ((q@k.transpose(1,2)/math.sqrt(q.shape[-1])).softmax(-1)@v).transpose(0,1)
def check(got,expected,tol):
    assert got.shape==expected.shape and torch.isfinite(got).all()
    err=(got.float()-expected.float()).abs().max().item();assert err<tol,err;return err

def run(device='cpu',dtype=torch.float32):
    torch.manual_seed(42);H,D=16,96
    def rand(*s):return torch.randn(*s,device=device,dtype=dtype)
    def ends(x):return torch.tensor(x,device=device,dtype=torch.int32)
    tol=1e-4 if dtype==torch.float32 else 0.006
    results={}
    qkv=rand(2,43,3,H,D);a.MAX_QUERY_CHUNK=7
    out=a.flash_attn_qkvpacked_func(qkv);results['packed_qkv']=check(out,torch.stack([dense(x[:,0],x[:,1],x[:,2]) for x in qkv]),tol);assert out.dtype==dtype
    qkv=rand(31,3,H,D);qends=[0,3,14,31];out=a.flash_attn_varlen_qkvpacked_func(qkv,ends(qends),17);results['varlen_qkv']=check(out,torch.cat([dense(qkv[u:v,0],qkv[u:v,1],qkv[u:v,2]) for u,v in zip(qends,qends[1:])]),tol)
    q=rand(31,H,D);kv=rand(38,2,H,D);kends=[0,13,18,38];out=a.flash_attn_varlen_kvpacked_func(q,kv,ends(qends),ends(kends),17,20);results['varlen_kv']=check(out,torch.cat([dense(q[u:v],kv[s:t,0],kv[s:t,1]) for u,v,s,t in zip(qends,qends[1:],kends,kends[1:])]),tol)
    # Causal/dropout/window overrides deliberately rejected, no hidden semantic changes.
    try:a.flash_attn_qkvpacked_func(rand(1,8,3,H,D),causal=True)
    except NotImplementedError:pass
    else:raise AssertionError('Causal override accepted')
    try:a.flash_attn_varlen_qkvpacked_func(qkv,ends([0,10,30]),20)
    except ValueError:pass
    else:raise AssertionError('Bad layout accepted')
    a.MAX_QUERY_CHUNK=256
    return results
if __name__=='__main__':
 torch.set_num_threads(4);print('CPU FP32 dense reference',run());print('CPU FP16 dense reference',run(dtype=torch.float16));
 if torch.cuda.is_available():print('CUDA FP16 dense reference',run(device='cuda',dtype=torch.float16))
