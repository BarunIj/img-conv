MODEL={'slug': 'SeFi_5B_RL_T4x2_FP32_TwoProcess_Smoke', 'title': 'SeFi 5B RL official FP32 precision, experimental dual T4 block split', 'repo': 'SeFi-Image/SeFi-Image-5B-RL', 'revision': '4e1fbe9162c68f434aa505fcd1395902c798be72', 'source_revision': 'f5d85ef656b974a25f2e45fce4a17a3eeeea7eef', 'family': 'sefi', 'variant': '5B-RL', 'editing': False, 'gated': True, 'preflight_file': 'sefi_config.yaml', 'license': 'CC-BY-NC-4.0 research-only', 'diffusers_version': '0.43.0', 'transformers_version': '5.27.1', 'pip': ['diffusers==0.43.0', 'transformers==5.27.1', 'accelerate', 'safetensors', 'omegaconf', 'sentencepiece'], 'min_vram_gib': 13, 'native_bf16_required': False, 'docs': ['https://huggingface.co/SeFi-Image/SeFi-Image-5B-RL', 'https://github.com/jmliu206/SeFi-Image/tree/f5d85ef656b974a25f2e45fce4a17a3eeeea7eef']}
CASES=[{'id': 'T01', 'task': 'text_to_image', 'prompt': 'lion', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T02', 'task': 'text_to_image', 'prompt': 'tiger', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T03', 'task': 'text_to_image', 'prompt': 'lion and tiger', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T04', 'task': 'text_to_image', 'prompt': 'lion fighting tiger', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T05', 'task': 'text_to_image', 'prompt': 'lion at train station', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T06', 'task': 'text_to_image', 'prompt': 'mountain', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T07', 'task': 'text_to_image', 'prompt': 'coffee shop', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T08', 'task': 'text_to_image', 'prompt': 'city street', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T09', 'task': 'text_to_image', 'prompt': 'robot', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T10', 'task': 'text_to_image', 'prompt': 'red sports car', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T11', 'task': 'text_to_image', 'prompt': 'two elephants', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T12', 'task': 'text_to_image', 'prompt': 'dragon', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T13', 'task': 'text_to_image', 'prompt': 'Portrait photograph of a woman with curly hair wearing a green jacket in soft window light', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T14', 'task': 'text_to_image', 'prompt': 'A brass compass beside an antique map on a walnut desk', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T15', 'task': 'text_to_image', 'prompt': 'An empty modern library with sweeping wooden staircases and natural light', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T16', 'task': 'text_to_image', 'prompt': 'A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T17', 'task': 'text_to_image', 'prompt': 'A white porcelain teapot and two cups on a blue linen cloth', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T18', 'task': 'text_to_image', 'prompt': 'A watercolor painting of a rainy old city alley with umbrellas', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T19', 'task': 'text_to_image', 'prompt': 'A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY"', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T20', 'task': 'text_to_image', 'prompt': 'A colorful tropical fruit market with pineapples, mangoes and baskets of oranges', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T21', 'task': 'text_to_image', 'prompt': 'A wildlife photograph of a kingfisher perched on a mossy branch over still water, crisp blue and orange plumage', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T22', 'task': 'text_to_image', 'prompt': 'A macro photograph of a dew-covered spiderweb between lavender stems, soft dawn light', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T23', 'task': 'text_to_image', 'prompt': 'A snow leopard crossing a rocky mountain ridge during light snowfall, full body visible', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T24', 'task': 'text_to_image', 'prompt': 'Three yellow rubber ducks floating in a row on a clear pond, exactly three ducks', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T25', 'task': 'text_to_image', 'prompt': 'A red apple on the left of a green pear, both on a plain white table against a blue wall', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T26', 'task': 'text_to_image', 'prompt': 'Five wooden blocks stacked vertically, from bottom to top: red, blue, yellow, green, orange', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T27', 'task': 'text_to_image', 'prompt': 'A child-sized blue bicycle leaning against a brick wall, with a yellow flower basket on its handlebars', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T28', 'task': 'text_to_image', 'prompt': 'A transparent glass filled halfway with water beside a bright orange slice on a dark slate surface', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T29', 'task': 'text_to_image', 'prompt': 'A still-life photograph of a loaf of bread, a ceramic bowl of strawberries and a folded linen napkin', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T30', 'task': 'text_to_image', 'prompt': 'A watercolor illustration of a peaceful Japanese garden with a red bridge, koi pond and cherry blossoms', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T31', 'task': 'text_to_image', 'prompt': 'A wide-angle architectural photograph of a futuristic glass greenhouse set among desert dunes', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T32', 'task': 'text_to_image', 'prompt': 'An isometric pixel-art train station with a blue locomotive, tiny benches and a clock tower', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T33', 'task': 'text_to_image', 'prompt': 'A claymation-style miniature cafe kitchen with a steaming kettle, cups and shelves', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T34', 'task': 'text_to_image', 'prompt': 'A hand-drawn monochrome pencil sketch of a Victorian streetlamp beside a park bench', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T35', 'task': 'text_to_image', 'prompt': 'An oil painting of a lighthouse during a turbulent ocean storm, waves breaking against rocks', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T36', 'task': 'text_to_image', 'prompt': 'A flat vector illustration of a friendly green robot holding a red balloon, plain cream background', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T37', 'task': 'text_to_image', 'prompt': 'A close-up product photograph of a mechanical wristwatch on dark leather, readable simple clock face', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T38', 'task': 'text_to_image', 'prompt': 'A stylish sneaker in navy blue and white on a neutral gray studio backdrop', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T39', 'task': 'text_to_image', 'prompt': 'A professional food photograph of a steaming bowl of vegetable ramen with chopsticks and an egg', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T40', 'task': 'text_to_image', 'prompt': 'A cozy reading nook with a red armchair, a floor lamp and three stacked books under rainy window light', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T41', 'task': 'text_to_image', 'prompt': 'A cinematic desert scene of a camel caravan silhouetted under a sunset, distant dunes', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T42', 'task': 'text_to_image', 'prompt': 'An underwater coral reef with a sea turtle, colorful fish and shafts of sunlight', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T43', 'task': 'text_to_image', 'prompt': 'A night photograph of a busy city crossing with wet pavement and neon reflections', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T44', 'task': 'text_to_image', 'prompt': 'A vibrant comic-book illustration of two friendly robots playing chess on a wooden table', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T45', 'task': 'text_to_image', 'prompt': 'An editorial poster with the exact large title "SUMMER STUDIO" and smaller line "DRAW EVERY DAY"', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T46', 'task': 'text_to_image', 'prompt': 'A simple coffee shop window sign reading exactly "OPEN TODAY", black letters on a white sign', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T47', 'task': 'text_to_image', 'prompt': 'A chalkboard menu with the exact three words "TEA", "COFFEE", and "JUICE", neatly arranged in one column', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T48', 'task': 'text_to_image', 'prompt': 'A minimal botanical poster with the exact title "GREEN HOUSE" above a single illustrated fern', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T49', 'task': 'text_to_image', 'prompt': 'A clean square infographic with three horizontal colored bars labeled exactly "ONE", "TWO", and "THREE"', 'seed': 42, 'width': 1024, 'height': 1024}, {'id': 'T50', 'task': 'text_to_image', 'prompt': 'A photorealistic pair of hands arranging colorful origami paper cranes on a wooden craft table', 'seed': 42, 'width': 1024, 'height': 1024}]
CANONICAL_MANIFEST_SHA='6c89d3cc4f28f7153dba57b5091b42510e17cf63c07e54d98b0d28a41c5e75bf'
STRICT38_MANIFEST_SHA='76c57f88f100768ac96621a88e6d48e01ec0a81e9361f11b3babe0e6c6dc8e90'
PROMPT_REPORT_SHA='47e410e65434f008a573efb53190abaecf1ca63a78067eb2c6e9029e43a0d89d'

# Canonical fixture verification (can be run without any GPU, packages or model downloads).
import os,sys,json,hashlib,zipfile,time,pathlib,shutil,traceback,re,gc,platform,importlib.metadata
from pathlib import Path
sha=lambda b:hashlib.sha256(b).hexdigest()
def file_sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(16*1024*1024),b''): h.update(b)
    return h.hexdigest()
# MODEL and CASES are embedded exactly in this notebook. Edit DRY_RUN=True to check inputs only.
AUTHORIZE_SMOKE=True # Later explicit approval required, default offline manifest only
DRY_RUN=not AUTHORIZE_SMOKE
START_CASE=1
END_CASE=1 # one bounded smoke only; never expand without explicit approval
DATASET_OVERRIDE=""  # optional directory containing matched20_cases.json or original cases.json, or the canonical ZIP
RESUME_ARCHIVE=""    # optional mounted evidence ZIP from this same model/config
ROOT=Path('/kaggle/working')/MODEL['slug']
# Kaggle /kaggle/working has a small persistence quota; model weights are ephemeral and live on scratch.
CACHE_ROOT=Path('/tmp/kaggle_image_bench_models')/MODEL['slug']
CACHE_ROOT.mkdir(parents=True,exist_ok=True)
os.environ['HF_HOME']=str(CACHE_ROOT/'hf_home')
os.environ['HF_HUB_CACHE']=str(CACHE_ROOT/'hf_home'/'hub')
os.environ['HF_XET_CACHE']=str(CACHE_ROOT/'hf_home'/'xet')
os.environ['HF_XET_CHUNK_CACHE_SIZE_BYTES']='0'
EVIDENCE=ROOT/'evidence'
def cached_model_folder(name):
    legacy=ROOT/name
    # For v1 FLUX4B already downloaded in this same session, reuse complete matching files.
    # New runs and other variants always use ephemeral /tmp scratch.
    # A kernel restart retains files; stopping/recreating session may discard them.
    if MODEL['slug']=='FLUX2_Klein_4B_Matched20' and legacy.is_dir() and any(legacy.rglob('*.safetensors')):
        print("Reusing existing same-session v1 4B weights; official SHA verification still required.")
        return legacy
    return CACHE_ROOT/name
OUTPUT=EVIDENCE/'outputs'
EVIDENCE.mkdir(parents=True,exist_ok=True);OUTPUT.mkdir(exist_ok=True)
ARCHIVE=Path('/kaggle/working')/(MODEL['slug']+'_Evidence.zip')
def atomic_json(path,obj):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,p)
def checkpoint():
    tmp=ARCHIVE.with_suffix('.zip.tmp')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(EVIDENCE.rglob('*')):
            if p.is_file() and not p.name.endswith('.tmp'):
                z.write(p,str(p.relative_to(EVIDENCE)))
    os.replace(tmp,ARCHIVE)
def safe_extract_resume(archive):
    # Never extract arbitrary paths or load model objects from a checkpoint.
    with zipfile.ZipFile(archive) as z:
        for item in z.infolist():
            rel=Path(item.filename)
            if rel.is_absolute() or '..' in rel.parts or item.is_dir() or rel.suffix=='.tmp': continue
            dest=EVIDENCE/rel; dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(z.read(item))
if RESUME_ARCHIVE:
    safe_extract_resume(RESUME_ARCHIVE)
# Read either the newly generated shared dataset OR original strict-38 dataset already uploaded.
mount=Path(DATASET_OVERRIDE) if DATASET_OVERRIDE else Path('/kaggle/input')
sources=[]
if mount.is_dir():
    for manifest_name in ('matched20_cases.json','cases.json'):
        for m in mount.rglob(manifest_name):
            raw=m.read_bytes()
            if sha(raw) in (CANONICAL_MANIFEST_SHA,STRICT38_MANIFEST_SHA):
                sources.append(('directory',m.parent,m))
    for zpath in mount.rglob('*.zip'):
        if zpath.name in ('Exact_Generation10_Editing10_Inputs.zip','MOSS_Exact_Remaining_38_FLUX_Matched_Input.zip'):
            sources.append(('zip',zpath,None))
elif mount.is_file():
    sources=[('zip',mount,None)]
# Genuinely text-only runs need no uploaded fixture (case ledger is embedded).
REFS={}
for typ,path,m in sources:
    try:
        if typ=='directory':
            raw=m.read_bytes(); rows=json.loads(raw)
            assert sha(raw) in (CANONICAL_MANIFEST_SHA,STRICT38_MANIFEST_SHA)
            table={r['id']:r for r in rows}
            for c in CASES:
                if c['task']=='image_edit':
                    r=table[c['id']]
                    assert r['prompt']==c['prompt'] and r['input_sha256']==c['input_sha256']
                    b=(path/c['input']).read_bytes();assert sha(b)==c['input_sha256']
                    REFS[c['id']]=b
        else:
            with zipfile.ZipFile(path) as z:
                name='matched20_cases.json' if 'matched20_cases.json' in z.namelist() else 'cases.json'
                raw=z.read(name);assert sha(raw) in (CANONICAL_MANIFEST_SHA,STRICT38_MANIFEST_SHA)
                table={r['id']:r for r in json.loads(raw)}
                for c in CASES:
                    if c['task']=='image_edit':
                        r=table[c['id']]
                        assert r['prompt']==c['prompt'] and r['input_sha256']==c['input_sha256']
                        b=z.read(c['input']);assert sha(b)==c['input_sha256']
                        REFS[c['id']]=b
        if len(REFS)==sum(c['task']=='image_edit' for c in CASES):break
    except (OSError,KeyError,ValueError,AssertionError,zipfile.BadZipFile):
        REFS={}
assert len(REFS)==sum(c['task']=='image_edit' for c in CASES), "Attach exact shared dataset or existing MOSS strict38 dataset; no substitute source allowed."
for c in CASES:
    assert c['seed']==42
    if c['id'] in REFS:
        p=EVIDENCE/c['input']
        p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(REFS[c['id']])
        assert file_sha(p)==c['input_sha256']
atomic_json(EVIDENCE/'canonical_cases.json',CASES)
atomic_json(EVIDENCE/'model_plan.json',MODEL)
print("Verified",len(CASES),"cases and",len(REFS),"exact source reference uses.")
checkpoint()

PHASE="phase2"
# Explicit dependency setup. No weight downloads when DRY_RUN=True.
import subprocess,importlib.util
def install_packages(packages):
    t=time.perf_counter()
    subprocess.run([sys.executable,'-m','pip','install','--quiet','--upgrade','--upgrade-strategy','only-if-needed',*packages], check=True)
    return time.perf_counter()-t
def scrub_error(exc):
    # Do not retain any auth tokens or bearer headers in diagnostic output.
    return re.sub(r'hf_[A-Za-z0-9]{12,}|(?i:Bearer)\s+[A-Za-z0-9_.-]+','[REDACTED]',str(exc))[:5000]
def fail_setup(exc,stage):
    atomic_json(EVIDENCE/'setup_error.json',{'status':'blocked','stage':stage,'type':type(exc).__name__,'error':scrub_error(exc)})
    checkpoint()
if not DRY_RUN:
    try:
        import torch
        if not torch.cuda.is_available():raise RuntimeError("Select a Kaggle GPU accelerator; CPU is not this notebook's benchmark hardware.")
        cuda0=torch.cuda.get_device_properties(0)
        BF16=cuda0.major>=8 and torch.cuda.is_bf16_supported()
        VRAM_GIB=cuda0.total_memory/1024**3
        # Official native-BF16-only implementations are stopped before downloading on pre-Ampere cards.
        if MODEL.get('native_bf16_required') and not BF16:
            raise RuntimeError("This upstream pipeline requires native CUDA BF16. T4/P100 are not supported; request an Ampere-or-newer GPU. No substituted model/precision.")
        if VRAM_GIB<MODEL.get('min_vram_gib',0):
            raise RuntimeError("Insufficient GPU memory for the verified precision route. Use a larger supported GPU.")
        assert torch.cuda.device_count()==2, "Exactly two visible T4 GPUs required for the experimental split."
        assert all('T4' in torch.cuda.get_device_name(i) for i in range(2)), "T4×2 only."
        assert all(torch.cuda.get_device_properties(i).total_memory/1024**3 >= 13 for i in range(2))
        import gc, math
        from torch.nn.attention import sdpa_kernel,SDPBackend
        import resource,threading,struct
        def host_inventory():
            phys=int(next(x.split()[1] for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')))*1024
            limits=[];paths=[Path('/sys/fs/cgroup')]; cg=next((line.split(':',2)[2] for line in Path('/proc/self/cgroup').read_text().splitlines() if line.startswith('0::')),None)
            if cg is not None:
                p=Path('/sys/fs/cgroup')/cg.lstrip('/')
                while str(p).startswith('/sys/fs/cgroup') and p!=Path('/sys/fs/cgroup'):
                    paths.append(p);p=p.parent
            for p in paths:
                lim,cur,stat=p/'memory.max',p/'memory.current',p/'memory.stat'
                if lim.is_file() and cur.is_file() and stat.is_file() and lim.read_text().strip()!='max':
                    L=int(lim.read_text());U=int(cur.read_text());I=int(dict(x.split() for x in stat.read_text().splitlines()).get('inactive_file',0));limits.append({'limit':L,'current':U,'inactive_file':I,'raw':max(0,L-U),'estimated':max(0,L-U+I)})
            p=Path('/sys/fs/cgroup/memory');lim,cur,stat=p/'memory.limit_in_bytes',p/'memory.usage_in_bytes',p/'memory.stat'
            if lim.is_file() and cur.is_file() and stat.is_file() and int(lim.read_text())<2**60:
                L=int(lim.read_text());U=int(cur.read_text());I=int(dict(x.split() for x in stat.read_text().splitlines()).get('total_inactive_file',0));limits.append({'limit':L,'current':U,'inactive_file':I,'raw':max(0,L-U),'estimated':max(0,L-U+I)})
            rss=int(next(x.split()[1] for x in Path('/proc/self/status').read_text().splitlines() if x.startswith('VmRSS:')))*1024
            return {'physical_available':phys,'cgroup':limits,'raw':min([phys]+[x['raw'] for x in limits]),'estimated':min([phys]+[x['estimated'] for x in limits]),'rss':rss,'peak_rss':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024}
        def host_guard(stage,need=4*1024**3):
            d=host_inventory();d.update(stage=stage,required_estimated=int(need),required_raw=1024**3);atomic_json(EVIDENCE/(PHASE+'_host_'+stage+'.json'),d);checkpoint()
            assert d['estimated']>=need and d['raw']>=1024**3,(stage,d,'conservative streaming guard refused')
            return d
        def advise_own_file(p):
            p=Path(p).resolve();assert p.is_relative_to(CACHE_ROOT.resolve()) and p.is_file()
            if hasattr(os,'posix_fadvise'):
                with p.open('rb') as f:os.posix_fadvise(f.fileno(),0,0,os.POSIX_FADV_DONTNEED)
        def max_tensor_bytes(files):
            m=0
            for p in files:
                with p.open('rb') as f:
                    length=struct.unpack('<Q',f.read(8))[0];assert 0<length<64*1024**2;header=json.loads(f.read(length))
                for k,v in header.items():
                    if k!='__metadata__':m=max(m,(v['data_offsets'][1]-v['data_offsets'][0])*2)
            return m
        host_guard('preflight')
        # Record actual subprocess RSS/cgroup measurements during loading and generation; abort only this process on sustained low headroom.
        def watch_memory():
            min_raw=2**63;min_est=2**63;max_rss=0;bad=0
            while True:
                d=host_inventory();min_raw=min(min_raw,d['raw']);min_est=min(min_est,d['estimated']);max_rss=max(max_rss,d['rss']);bad=bad+1 if d['raw']<512*1024**2 or d['estimated']<2*1024**3 else 0
                atomic_json(EVIDENCE/(PHASE+'_memory_watch.json'),{'min_raw':min_raw,'min_estimated':min_est,'max_observed_rss':max_rss,'peak_rss':d['peak_rss'],'latest':d,'consecutive_low_samples':bad})
                if bad>=3:
                    atomic_json(EVIDENCE/'setup_error.json',{'status':'blocked','stage':PHASE+'_live_memory_guard','error':'Sustained low raw or estimated host headroom; subprocess stopped without retry.'});print('LIVE MEMORY GUARD STOP',flush=True);os._exit(74)
                time.sleep(2)
        threading.Thread(target=watch_memory,daemon=True).start()
        # Explicit efficient-only full real-shape test. No permitted math or Flash fallback.
        # One [batch,heads,sequence,head_dim] per Q/K/V, distinct tensors, real 4096+1024 length.
        gate=[]
        for i in (0,1):
            dev=torch.device(f'cuda:{i}')
            assert torch.cuda.mem_get_info(dev)[0]>=13*1024**3
            gen=torch.Generator(device=dev).manual_seed(42)
            torch.cuda.reset_peak_memory_stats(dev)
            with torch.inference_mode():
                q,k,v=[torch.randn((1,26,5120,128),device=dev,dtype=torch.float32,generator=gen) for j in range(3)]
                with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
                    t=time.perf_counter();y=torch.nn.functional.scaled_dot_product_attention(q,k,v);torch.cuda.synchronize(dev);sec=time.perf_counter()-t
                assert y.shape==q.shape and y.dtype==torch.float32 and bool(y.isfinite().all())
                # Compare exact full-key reference for tiny subset of queries and heads, no enormous math tensor.
                ref=torch.softmax((q[:,:2,:8]@k[:,:2].transpose(-2,-1))/math.sqrt(128),dim=-1)@v[:,:2]
                torch.testing.assert_close(y[:,:2,:8],ref,atol=2e-4,rtol=2e-4)
                torch.testing.assert_close(y[:,:1,:1].to(f'cuda:{1-i}').cpu(),y[:,:1,:1].cpu(),rtol=0,atol=0)
                gate.append({'gpu':i,'seconds':sec,'peak_allocated_bytes':torch.cuda.max_memory_allocated(dev),'peak_reserved_bytes':torch.cuda.max_memory_reserved(dev),'backend':'EFFICIENT_ATTENTION only','shape':[1,26,5120,128],'reference_max_abs':float((y[:,:2,:8]-ref).abs().max())})
                del q,k,v,y,ref
            torch.cuda.empty_cache()
        print('Full-shape FP32 efficient-only gate passed:',json.dumps(gate))
        atomic_json(EVIDENCE/(PHASE+'_fp32_efficient_sdpa_gate.json'),gate);checkpoint()
        def gpu_inventory():
            return {'nvidia_smi':subprocess.check_output(['nvidia-smi','--query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu','--format=csv,noheader,nounits'],text=True).strip(),
                    'cuda_devices':[{'cuda_index':i,'name':torch.cuda.get_device_name(i),'capability':list(torch.cuda.get_device_capability(i)),'total_bytes':torch.cuda.get_device_properties(i).total_memory,'free_bytes':torch.cuda.mem_get_info(i)[0],'memory_allocated_bytes':torch.cuda.memory_allocated(i),'memory_reserved_bytes':torch.cuda.memory_reserved(i)} for i in range(torch.cuda.device_count())]}
        preflight_gpu_inventory=gpu_inventory()
        print(json.dumps(preflight_gpu_inventory,indent=2))
        import diffusers,transformers
        assert diffusers.__version__=='0.43.0' and transformers.__version__=='5.27.1'
        from PIL import Image
        torch.set_grad_enabled(False);torch.backends.cuda.matmul.allow_tf32=False
        RUN_CONFIG={'repo':MODEL['repo'],'revision':MODEL['revision'],'torch':torch.__version__,'diffusers':diffusers.__version__,'transformers':transformers.__version__,'gpu':'Tesla T4','preflight_gpu_inventory':preflight_gpu_inventory,'fp32_efficient_sdpa_gate':gate}
    except Exception as e:
        fail_setup(e,'phase2_fp32_preflight');raise RuntimeError(scrub_error(e)) from None

# One exact original FP32 model-parallel smoke. No GPU/weights unless AUTHORIZE_SMOKE=True.
if not DRY_RUN:
    try:
        assert END_CASE==1 and START_CASE==1,"Only T01 is authorized for this experimental notebook."
        load_start=time.perf_counter()
        path=cached_model_folder('SeFi-Image-5B-RL');weights=json.loads((EVIDENCE/'verified_weight_snapshot.json').read_text());assert weights['revision']==MODEL['revision']
        for record in weights['files']:
            p=path/record['file'];assert p.is_file() and file_sha(p)==record['sha256'],record['file']
            if p.suffix=='.safetensors':advise_own_file(p)
        src=CACHE_ROOT/'SeFi-Image-source'
        if not src.exists():subprocess.run(['git','clone','--no-checkout','https://github.com/jmliu206/SeFi-Image.git',str(src)],check=True)
        subprocess.run(['git','-C',str(src),'checkout','--detach',MODEL['source_revision']],check=True)
        assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip()==MODEL['source_revision']
        PATCHES={'sefi/runner.py': [('self.component_dtype = _resolve_weight_dtype(config)', 'self.component_dtype = _resolve_weight_dtype(config, override=inference_dtype)'), ('self.transformer = components.transformer.to(\n            device=self.device,\n            dtype=self.weight_dtype,\n        ).eval()', 'self.transformer = components.transformer.eval()  # explicit immutable FP32 block placement already completed'), ('self.texture_codec = components.texture_codec.to(\n            device=self.device,\n            dtype=self.component_dtype,\n        ).eval()', 'self.texture_codec = components.texture_codec.to(device="cpu", dtype=torch.float32).eval()'), ('        if checkpoint_path:\n            self.load_checkpoint(checkpoint_path)', '        if checkpoint_path:\n            assert str(checkpoint_path)==STAGED_CHECKPOINT  # strict exact checkpoint already assigned per tensor'), ('            latents = torch.cat([lat_sem, lat_tex], dim=1)', '            latents = torch.cat([lat_sem, lat_tex], dim=1)\n            assert latents.dtype==torch.float32 and bool(latents.isfinite().all()), f"Nonfinite FP32 solver latent, step {step+1}"'), ('texture_latents.to(dtype=self.component_dtype),', 'texture_latents.to(device="cpu",dtype=torch.float32),'), ('        return self.image_processor.postprocess(decoded, output_type="pil")', '        assert decoded.dtype==torch.float32 and bool(decoded.isfinite().all()), "Nonfinite FP32 VAE decode"\n        return self.image_processor.postprocess(decoded, output_type="pil")')], 'sefi/modeling/flux2_sefi_transformer.py': [('        model_device = hidden_states.device', '        model_device = hidden_states.device\n        assert model_device==torch.device("cuda:0") and self._split_cut>0\n        assert hidden_states.dtype==torch.float32\n        import time\n        torch.cuda.synchronize(model_device)\n        phase_start = time.perf_counter()'), ('        for block in self.backbone.single_transformer_blocks:\n            if torch.is_grad_enabled()', '        for block_idx, block in enumerate(self.backbone.single_transformer_blocks):\n            if block_idx==self._split_cut:\n                assert hidden_states.device==torch.device("cuda:0") and bool(hidden_states.isfinite().all())\n                torch.cuda.synchronize("cuda:0")\n                self._split_trace["cuda:0"]["seconds"]+=time.perf_counter()-phase_start\n                self._split_trace["cuda:0"]["calls"]+=1\n                def move(v):\n                    if isinstance(v,torch.Tensor):return v.to("cuda:1")\n                    if isinstance(v,tuple):return tuple(move(x) for x in v)\n                    if isinstance(v,list):return [move(x) for x in v]\n                    if isinstance(v,dict):return {k:move(x) for k,x in v.items()}\n                    return v\n                transfer_start=time.perf_counter()\n                hidden_states=move(hidden_states)\n                single_stream_block_mod=move(single_stream_block_mod)\n                concat_rotary_emb=move(concat_rotary_emb)\n                temb=move(temb)\n                joint_attention_kwargs=move(joint_attention_kwargs)\n                torch.cuda.synchronize("cuda:1")\n                self._split_trace["transfer_seconds"]+=time.perf_counter()-transfer_start\n                phase_start=time.perf_counter()\n                assert hidden_states.device==torch.device("cuda:1")\n            assert hidden_states.device==next(block.parameters()).device\n            if torch.is_grad_enabled()'), ('        return model_pred', '        assert model_pred.device==torch.device("cuda:1") and model_pred.dtype==torch.float32 and bool(model_pred.isfinite().all()), "Nonfinite FP32 DiT output"\n        torch.cuda.synchronize("cuda:1")\n        self._split_trace["cuda:1"]["seconds"]+=time.perf_counter()-phase_start\n        self._split_trace["cuda:1"]["calls"]+=1\n        transfer_start=time.perf_counter()\n        model_pred=model_pred.to(model_device)\n        torch.cuda.synchronize(model_device)\n        self._split_trace["transfer_seconds"]+=time.perf_counter()-transfer_start\n        return model_pred')], 'sefi/modeling/qwen3vl_text_encoder.py': [('            device_map="cpu",', '            device_map="balanced",\n            max_memory={0:"11GiB",1:"11GiB"},\n            attn_implementation="sdpa",'), ('stacked = torch.stack([hidden_states[idx] for idx in self.hidden_layers], dim=1)', 'stacked = torch.stack([hidden_states[idx].to(device) for idx in self.hidden_layers], dim=1)')]}
        patch_record=[]
        for filename,changes in PATCHES.items():
            original=subprocess.check_output(['git','-C',str(src),'show',MODEL['source_revision']+':'+filename],text=True)
            changed=original
            for old,new in changes:
                assert changed.count(old)==1,(filename,'source anchor failed')
                changed=changed.replace(old,new)
            compile(changed,filename,'exec');(src/filename).write_text(changed)
            patch_record.append({'file':filename,'original_sha256':sha(original.encode()),'patched_sha256':sha(changed.encode())})
        atomic_json(EVIDENCE/'source_patches.json',patch_record)
        (EVIDENCE/'source_patch.diff').write_text(subprocess.check_output(['git','-C',str(src),'diff'],text=True));checkpoint()
        sys.path.insert(0,str(src))
        from sefi import SEFIInferencePipeline
        from sefi import runner as runner_mod
        from sefi.builder import SEFIComponents,build_lightweight_transformer,_derive_semantic_channels,_derive_texture_channels,_derive_text_output_dim,build_texture_vae,TextureLatentCodec,Qwen3VLTextEncoder
        from sefi.config import load_config
        from diffusers import FlowMatchEulerDiscreteScheduler,Flux2KleinPipeline
        from accelerate import init_empty_weights
        from accelerate.utils import set_module_tensor_to_device
        from safetensors import safe_open
        from safetensors.torch import save_file,load_file
        import gc,math
        cfg=load_config(path/'sefi_config.yaml');assert _derive_text_output_dim(cfg)==7680
        rec=json.loads((EVIDENCE/'phase1_text_stage.json').read_text());assert rec['status']=='exact_fp32_embeddings_verified'
        cached={r['prompt']:(EVIDENCE/r['file'],r['sha256']) for r in rec['records']};assert set(cached)=={CASES[0]['prompt'],''}
        class CachedOfficialText(torch.nn.Module):
            def __init__(self):super().__init__();self.output_dim=7680
            def encode(self,captions,dtype=None):
                assert len(captions)==1 and captions[0] in cached and dtype==torch.float32
                p,digest=cached[captions[0]];assert file_sha(p)==digest
                d=load_file(str(p),device='cpu');return d['emb'].to('cuda:0'),d['ids'].to('cuda:0')
        # Native VAE runs FP32 on CPU. Original scheduler is untouched.
        vae=build_texture_vae(cfg.model.texture_vae,torch_dtype=torch.float32).eval()
        codec=TextureLatentCodec(texture_vae=vae,texture_vae_name=str(cfg.model.texture_vae.name))
        assert all(p.device.type=='cpu' and p.dtype==torch.float32 for p in codec.parameters())
        semantic=_derive_semantic_channels(cfg);texture=int(codec.texture_channels);total=semantic+texture
        assert total==144,"Author channels differ from verified shape"
        host_guard('before_dit_meta')
        # Meta initialization avoids a full CPU FP32 denoiser allocation. Keep real buffers on CPU.
        with init_empty_weights(include_buffers=False):
            dit=build_lightweight_transformer(cfg,total_channels=total,text_output_dim=7680)
        param_dict=dict(dit.named_parameters());native_state=dit.state_dict()
        assert len(dit.backbone.transformer_blocks)==6 and len(dit.backbone.single_transformer_blocks)==21
        assert sum(p.numel() for p in param_dict.values())==4972626176
        assert all(p.is_meta for p in param_dict.values()),"Unexpected eager full parameter allocation"
        def device_for(name,cut):
            if name.startswith('backbone.single_transformer_blocks.'):
                return 1 if int(name.split('.')[2])>=cut else 0
            if name.startswith(('backbone.norm_out.','backbone.proj_out.')):return 1
            return 0
        def sizes(cut):
            return [sum((4 if torch.is_floating_point(t) else t.element_size())*t.numel() for k,t in native_state.items() if device_for(k,cut)==i) for i in (0,1)]
        candidates=[(max(sizes(c)),c,sizes(c)) for c in range(1,21)]
        _,cut,byte_counts=min(candidates)
        for i,b in enumerate(byte_counts):
            assert b<=10_500_000_000 and torch.cuda.mem_get_info(i)[0]-b>=4*1024**3,(i,b,'insufficient resident/activation headroom')
        print('Exact FP32 split bytes:',byte_counts,'single block index',cut)
        # Strict checkpoint key/shape set validated from index+metadata; one tensor copied at a time.
        index_path=path/'transformer'/'diffusion_pytorch_model.safetensors.index.json'
        idx=json.loads(index_path.read_text())['weight_map'];source_keys=set(idx);prefix='module.' if all(k.startswith('module.') for k in idx) else ''
        lookup={k[len(prefix):]:k for k in idx};assert set(lookup)==set(native_state),(set(native_state)-set(lookup),set(lookup)-set(native_state))
        # Verify each actual shard keys exactly match official index prior to copying.
        shards={}
        for target,orig in lookup.items(): shards.setdefault(idx[orig],[]).append((target,orig))
        assigned=set();started=time.perf_counter()
        largest=max_tensor_bytes([path/'transformer'/shard for shard in shards]);need=max(4*1024**3,largest*2+2*1024**3)
        for shard,entries in sorted(shards.items()):
            host_guard('before_'+shard.split('.')[0],need)
            with safe_open(str(path/'transformer'/shard),framework='pt',device='cpu') as f:
                assert set(f.keys())=={orig for _,orig in entries},shard
                for target,orig in entries:
                    t=f.get_tensor(orig); assert tuple(t.shape)==tuple(native_state[target].shape),(target,t.shape,native_state[target].shape)
                    dtype=torch.float32 if t.is_floating_point() else t.dtype
                    if t.is_floating_point():assert bool(t.isfinite().all()),target
                    set_module_tensor_to_device(dit,target,f'cuda:{device_for(target,cut)}',value=t,dtype=dtype)
                    assigned.add(target);del t
            advise_own_file(path/'transformer'/shard);host_guard('after_'+shard.split('.')[0],need);print('Assigned original shard',shard,flush=True)
        assert assigned==set(native_state)
        # Nonpersistent buffers were real before assignment and are placed explicitly; no missing/meta placeholders.
        for name,b in list(dit.named_buffers()):
            if name not in native_state:
                assert not b.is_meta,(name,'nonpersistent meta buffer')
                set_module_tensor_to_device(dit,name,f'cuda:{device_for(name,cut)}',value=b,dtype=torch.float32 if b.is_floating_point() else b.dtype)
        del native_state,param_dict;gc.collect()
        assert all(not p.is_meta and p.dtype==torch.float32 and p.device==torch.device(f'cuda:{device_for(k,cut)}') for k,p in dit.named_parameters())
        assert all(not b.is_meta and b.device==torch.device(f'cuda:{device_for(k,cut)}') for k,b in dit.named_buffers())
        dit._split_cut=cut
        def reset_trace():dit._split_trace={'cuda:0':{'calls':0,'seconds':0.0},'cuda:1':{'calls':0,'seconds':0.0},'transfer_seconds':0.0}
        reset_trace();dit.eval();torch.cuda.empty_cache()
        assert all(torch.cuda.mem_get_info(i)[0]>=4*1024**3 for i in (0,1)),"Actual post-load activation budget below safety gate"
        # Assemble the unchanged official components with pre-staged/split modules. No eager duplicate loader.
        scheduler=FlowMatchEulerDiscreteScheduler.from_pretrained(str(cfg.model.assets.scheduler_path),subfolder='scheduler',local_files_only=True)
        components=SEFIComponents(transformer=dit,text_encoder=CachedOfficialText(),texture_codec=codec,noise_scheduler=scheduler,pipeline_cls=Flux2KleinPipeline,semantic_channels=semantic,texture_channels=texture,total_channels=total)
        runner_mod.STAGED_CHECKPOINT=str(path)
        def staged_components(config,*,component_dtype):
            assert component_dtype==torch.float32
            return components
        runner_mod.build_components=staged_components
        pipe=SEFIInferencePipeline.from_pretrained(str(path),config=str(path/'sefi_config.yaml'),device='cuda:0',dtype='fp32')
        assert pipe.runner.transformer is dit and pipe.runner.weight_dtype==torch.float32 and pipe.spec.family=='rl' and pipe.spec.scale=='5b'
        assert pipe.spec.default_steps==50 and pipe.spec.default_guidance_scale==4.0 and pipe.spec.default_height==1024 and pipe.spec.default_width==1024
        assert abs(pipe.runner.timestep_shift_alpha-.3)<1e-8 and abs(pipe.runner.delta_t-.1)<1e-8
        # Force efficient SDPA only for DiT, not CPU VAE/text stage. Record per-card actual executed blocks.
        orig_forward=dit.forward
        def efficient_forward(*args,**kwargs):
            with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):return orig_forward(*args,**kwargs)
        dit.forward=efficient_forward
        RUN_CONFIG.update(weights=weights,source_patches=patch_record,source_revision=MODEL['source_revision'],precision_path='Original FP32 weights expanded from immutable author checkpoint, separate FP32 Qwen dual-T4 stage, FP32 DiT explicit split T4 cuda0/cuda1 efficient SDPA only, FP32 CPU VAE',steps=50,guidance_scale=4.0,timestep_shift_alpha=pipe.runner.timestep_shift_alpha,delta_t=pipe.runner.delta_t,model_load_seconds=time.perf_counter()-load_start,checkpoint_assignment_seconds=time.perf_counter()-started,device_parameter_bytes=byte_counts,split_cut=cut,after_load_gpu_inventory=gpu_inventory(),separate_text_stage=rec,seed_path='official FP32 torch.Generator(cuda:0), distinct from FP16 failed trial')
        keys=('repo','revision','source_revision','precision_path','steps','guidance_scale','torch','diffusers','transformers','gpu','split_cut')
        RUN_CONFIG['config_fingerprint']={k:RUN_CONFIG[k] for k in keys};atomic_json(EVIDENCE/'run_metadata.json',RUN_CONFIG);checkpoint()
        print('Exact original FP32 split loaded; no successful output yet.')
    except Exception as e:
        fail_setup(e,'fp32_staged_weight_or_model_load');raise RuntimeError(scrub_error(e)) from None

# One bounded T01 only. Never generate remaining cases until separate approval after visual smoke.
if not DRY_RUN:
    c=CASES[0];assert c['id']=='T01' and c['seed']==42 and c['height']==c['width']==1024 and END_CASE==START_CASE==1
    p=OUTPUT/'T01.png';rpath=EVIDENCE/'results'/'T01.json';rpath.parent.mkdir(exist_ok=True);row=dict(c,status='started',config_fingerprint=RUN_CONFIG['config_fingerprint'])
    if p.is_file() and rpath.is_file():
        old=json.loads(rpath.read_text());assert old.get('status')=='generated' and old['output_sha256']==file_sha(p) and old['config_fingerprint']==RUN_CONFIG['config_fingerprint'];print('Existing verified exact T01 skipped, no duplicate inference.')
    else:
        try:
            reset_trace()
            for i in (0,1):torch.cuda.synchronize(i);torch.cuda.reset_peak_memory_stats(i)
            t=time.perf_counter()
            with torch.inference_mode():result=pipe(c['prompt'],height=1024,width=1024,seed=42,num_inference_steps=50,guidance_scale=4.0,batch_size=1)[0]
            for i in (0,1):torch.cuda.synchronize(i)
            elapsed=time.perf_counter()-t
            assert dit._split_trace['cuda:0']['calls']==dit._split_trace['cuda:1']['calls']==100,dit._split_trace
            assert result.size==(1024,1024) and isinstance(result,Image.Image)
            import numpy as np
            a=np.asarray(result.convert('RGB'));assert a.std()>=1,"Near-constant output; not a successful smoke"
            tmp=p.with_suffix('.tmp');result.save(tmp,format='PNG');os.replace(tmp,p)
            row.update(status='generated',inference_seconds=elapsed,output_sha256=file_sha(p),output_dimensions=list(result.size),rgb_std=float(a.std()),requires_visual_review=True)
            from IPython.display import display
            display(result)
        except Exception as exc:
            row.update(status='failed',error_type=type(exc).__name__,error=scrub_error(exc));print('T01 failed:',row['error'])
        finally:
            row.update(actual_dit_block_execution=dit._split_trace,peak_cuda_allocated_bytes_by_gpu=[torch.cuda.max_memory_allocated(i) for i in (0,1)],peak_cuda_reserved_bytes_by_gpu=[torch.cuda.max_memory_reserved(i) for i in (0,1)],after_inference_gpu_inventory=gpu_inventory())
            atomic_json(rpath,row);atomic_json(EVIDENCE/'completion.json',{'expected_cases':50,'verified_outputs':int(row['status']=='generated'),'all_complete':False,'device_route':'FP32 explicit block split, conditional smoke only'});checkpoint()
            print('T01 actual diagnostic:',json.dumps(row))
else:print('Offline manifest-only; one third trial is NOT authorized by notebook default.')
