
import os, re, hashlib, torch, json
from pathlib import Path
ROOT=Path(os.environ['MOSS_COND_CACHE'])
def p(name):
    assert re.fullmatch(r'[a-f0-9]{64}',name)
    return ROOT/(name+'.pt')
def cpu(v):
    if torch.is_tensor(v):
        if v.is_floating_point() and not torch.isfinite(v).all(): raise RuntimeError('Nonfinite conditioning')
        return v.detach().cpu()
    if isinstance(v,dict): return {k:cpu(x) for k,x in v.items()}
    if isinstance(v,list): return [cpu(x) for x in v]
    if isinstance(v,tuple): return tuple(cpu(x) for x in v)
    if v is None or type(v) in (str,int,float,bool): return v
    raise TypeError('Unsupported conditioning value: '+str(type(v)))
def describe(v):
    if torch.is_tensor(v): return {'shape':list(v.shape),'dtype':str(v.dtype)}
    if isinstance(v,dict): return {k:describe(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)): return [describe(x) for x in v]
    return v
class MOSSCacheSave:
    @classmethod
    def INPUT_TYPES(s):return {'required':{'positive':('CONDITIONING',),'negative':('CONDITIONING',),'key':('STRING',)}}
    RETURN_TYPES=()
    FUNCTION='save'
    OUTPUT_NODE=True
    CATEGORY='benchmark/cache'
    def save(self,positive,negative,key):
        q=p(key);tmp=q.with_suffix('.tmp');obj=cpu({'positive':positive,'negative':negative})
        torch.save(obj,tmp);tmp.replace(q)
        # prove safe deserialization and record full metadata schema
        x=torch.load(q,map_location='cpu',weights_only=True)
        assert describe(x)==describe(obj)
        q.with_suffix('.json').write_text(json.dumps({'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'schema':describe(x)},indent=2))
        return {}
class MOSSCacheLoad:
    @classmethod
    def INPUT_TYPES(s):return {'required':{'key':('STRING',)}}
    RETURN_TYPES=('CONDITIONING','CONDITIONING')
    FUNCTION='load'
    CATEGORY='benchmark/cache'
    def load(self,key):
        q=p(key);meta=json.loads(q.with_suffix('.json').read_text());assert hashlib.sha256(q.read_bytes()).hexdigest()==meta['sha256']
        x=torch.load(q,map_location='cpu',weights_only=True)
        assert describe(x)==meta['schema']
        return (x['positive'],x['negative'])
NODE_CLASS_MAPPINGS={'MOSSCacheSave':MOSSCacheSave,'MOSSCacheLoad':MOSSCacheLoad}
