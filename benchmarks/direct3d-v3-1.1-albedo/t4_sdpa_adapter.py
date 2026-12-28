"""Experimental Turing compatibility for exactly the three noncausal, zero-dropout
FlashAttention calls at Direct3D-V3 source revision 9e5dbb7. Not upstream.
No trained weight, mask, voxel, sampling or attention-equation change.
Q blocking keeps repeated K/V softmax normalization exact along full K sequence.
"""
import torch
import torch.nn.functional as F
# Estimate max float32 score/intermediate footprint of math fallback. A fused SDPA
# backend may need significantly less; conservative cap prevents giant score tensors.
SCORE_BUDGET_BYTES=64*1024**2
MAX_QUERY_CHUNK=256

def _options(args,kw):
    if args or kw:raise NotImplementedError('Only upstream call signatures (default noncausal, no dropout, scale=1/sqrt(head_dim)) are supported')

def _check(q,k,v):
    if q.ndim!=3 or k.ndim!=3 or v.ndim!=3 or k.shape!=v.shape or q.shape[1:]!=k.shape[1:]:raise ValueError('Expected [sequence, heads, head_dim] same-head Q/K/V')
    if q.dtype!=k.dtype or k.dtype!=v.dtype or q.device!=k.device or k.device!=v.device:raise ValueError('Different Q/K/V dtype or device')
    if q.shape[0]==0 or k.shape[0]==0:raise ValueError('Empty attention sequence')

def _one(q,k,v):
    _check(q,k,v);H=q.shape[1];K=k.shape[0]
    # Reserve for two float32 score/intermediate buffers if torch chooses math backend.
    cap=max(1,min(MAX_QUERY_CHUNK,SCORE_BUDGET_BYTES//max(1,8*H*K)))
    kt=k.transpose(0,1)[None];vt=v.transpose(0,1)[None]
    outputs=[]
    for j in range(0,len(q),cap):
        qt=q[j:j+cap].transpose(0,1)[None]
        x=F.scaled_dot_product_attention(qt,kt,vt,attn_mask=None,dropout_p=0.0,is_causal=False)
        outputs.append(x[0].transpose(0,1))
    return torch.cat(outputs,dim=0)

def _ends(cu,n,maxseqlen):
    if cu.ndim!=1 or cu.dtype!=torch.int32:raise ValueError('Expected int32 cumulative lengths')
    ends=cu.detach().cpu().tolist()
    if len(ends)<2 or ends[0]!=0 or ends[-1]!=n or any(a>=b for a,b in zip(ends,ends[1:])):raise ValueError('Invalid cumulative lengths')
    if max(b-a for a,b in zip(ends,ends[1:]))>int(maxseqlen):raise ValueError('max sequence length mismatch')
    return ends

def flash_attn_varlen_kvpacked_func(q,kv,cu_seqlens_q,cu_seqlens_k,max_seqlen_q,max_seqlen_k,*args,**kw):
    _options(args,kw)
    if kv.ndim!=4 or kv.shape[1]!=2:raise ValueError('KV packed [M,2,H,D]')
    qend=_ends(cu_seqlens_q,len(q),max_seqlen_q);kend=_ends(cu_seqlens_k,len(kv),max_seqlen_k)
    if len(qend)!=len(kend):raise ValueError('Different batch length')
    return torch.cat([_one(q[a:b],kv[c:d,0],kv[c:d,1]) for a,b,c,d in zip(qend,qend[1:],kend,kend[1:])])

def flash_attn_varlen_qkvpacked_func(qkv,cu_seqlens,max_seqlen,*args,**kw):
    _options(args,kw)
    if qkv.ndim!=4 or qkv.shape[1]!=3:raise ValueError('QKV packed [M,3,H,D]')
    ends=_ends(cu_seqlens,len(qkv),max_seqlen)
    return torch.cat([_one(qkv[a:b,0],qkv[a:b,1],qkv[a:b,2]) for a,b in zip(ends,ends[1:])])

def flash_attn_qkvpacked_func(qkv,*args,**kw):
    _options(args,kw)
    if qkv.ndim!=5 or qkv.shape[2]!=3 or qkv.shape[0]==0:raise ValueError('QKV packed [B,N,3,H,D]')
    return torch.stack([_one(x[:,0],x[:,1],x[:,2]) for x in qkv],dim=0)
