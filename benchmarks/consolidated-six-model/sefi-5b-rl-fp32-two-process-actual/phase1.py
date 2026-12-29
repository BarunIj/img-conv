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

PHASE="phase1"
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
        setup_s=install_packages(MODEL['pip'])
        # TorchAO is OPTIONAL and unused by every configured route here (unquantized or bitsandbytes NF4).
        # Diffusers v0.41.0 imports torchao.quantization.FqnToConfig based solely on package presence.
        # Older preinstalled torchao can break ordinary unquantized pipeline imports. Do not upgrade PyTorch.
        if importlib.util.find_spec('torchao') is not None:
            subprocess.run([sys.executable,'-m','pip','uninstall','-y','torchao'],check=True)
        importlib.invalidate_caches()
        if any(n=='diffusers' or n.startswith('diffusers.') or n=='transformers' or n.startswith('transformers.') or n=='torchao' or n.startswith('torchao.') for n in sys.modules):
            raise RuntimeError("Restart the notebook KERNEL without stopping the session, then Run All. Optional package availability was already cached. Existing scratch/working weights are retained in the same session.")
        assert importlib.util.find_spec('torchao') is None, 'Unused incompatible torchao package still present'
        # Fresh-process import test catches dependency conflicts BEFORE any large checkpoint downloads.
        probe={'flux2':'from diffusers import Flux2KleinPipeline','dreamlite':'from diffusers import DreamLitePipeline,DreamLiteMobilePipeline','dwd':'from diffusers import Flux2KleinPipeline','sefi':'from diffusers import Flux2Transformer2DModel'}[MODEL['family']]
        subprocess.run([sys.executable,'-c',probe+'; print("Official pipeline import preflight passed")'],check=True)
        import torch
        from PIL import Image,ImageOps
        from huggingface_hub import HfApi,hf_hub_download,snapshot_download
        import diffusers,transformers
        assert diffusers.__version__==MODEL['diffusers_version'],diffusers.__version__
        assert transformers.__version__==MODEL['transformers_version'],transformers.__version__
        token=False
        if MODEL['gated']:
            # Existing authorized Kaggle secret only. Never print/store/ship raw credentials.
            try:
                from kaggle_secrets import UserSecretsClient
                token=UserSecretsClient().get_secret('HF_Token')
            except Exception:
                raise RuntimeError("Missing Kaggle secret HF_Token; configure authorized HF read access for THIS specific checkpoint.")
            if not token:raise RuntimeError("Missing Kaggle HF_Token secret.")
            try:
                hf_hub_download(MODEL['repo'],MODEL.get('preflight_file','model_index.json'),revision=MODEL['revision'],token=token)
            except Exception:
                raise RuntimeError("Checkpoint access denied. Accept the official model's own terms in your HF account and grant read scope; cannot use another model to bypass gating.")
        torch.set_grad_enabled(False)
        torch.backends.cuda.matmul.allow_tf32=False
        # Explicit memory config determined before any inference, no hidden retry/quality changes.
        RUN_CONFIG={'model_slug':MODEL['slug'],'repo':MODEL['repo'],'revision':MODEL['revision'],'native_cuda_bf16':BF16,
                    'gpu':cuda0.name,'gpu_vram_bytes':cuda0.total_memory,'gpu_count_visible':torch.cuda.device_count(),
                    'torch':torch.__version__,'diffusers':diffusers.__version__,'transformers':transformers.__version__,
                    'setup_seconds':setup_s,'model_cache_root':str(CACHE_ROOT),'torchao_used':False,'generation_dimensions':'1024x1024','edit_dimensions':'512x512'}
        RUN_CONFIG['preflight_gpu_inventory']=preflight_gpu_inventory
        RUN_CONFIG['fp32_efficient_sdpa_gate']=gate
        oldpath=EVIDENCE/'run_metadata.json'
        old_meta=json.loads(oldpath.read_text()) if oldpath.exists() else None
        print("GPU:",cuda0.name,round(VRAM_GIB,2),"GiB, native BF16:",BF16)
        def verify_snapshot(repo, revision, folder, allowed=None, access_token=False):
            # Verify public/model-author SHA of every downloaded LFS object + size. Never load another revision.
            api=HfApi()
            meta=api.model_info(repo,revision=revision,files_metadata=True,token=access_token)
            assert meta.sha==revision,(meta.sha,revision)
            p=Path(folder);p.mkdir(parents=True,exist_ok=True)
            # Estimate missing selected files and verify disk budget BEFORE downloading.
            import fnmatch
            selected=[x for x in meta.siblings if not allowed or any(fnmatch.fnmatch(x.rfilename,a) for a in allowed)]
            missing_bytes=0
            for sibling in selected:
                target=p/sibling.rfilename
                size=sibling.size or 0
                if not target.is_file() or target.stat().st_size!=size:
                    missing_bytes+=size
            free_bytes=shutil.disk_usage(p).free
            print("Checkpoint location:",str(p),"free GiB:",round(free_bytes/1024**3,2),"remaining GiB:",round(missing_bytes/1024**3,2))
            if missing_bytes and free_bytes<missing_bytes+2*1024**3:
                raise RuntimeError("Insufficient scratch disk for exact verified official files (+2 GiB safety reserve). No alternate checkpoint.")
            started=time.perf_counter()
            snapshot_download(repo_id=repo,revision=revision,local_dir=p,allow_patterns=allowed,token=access_token,max_workers=2)
            records=[]
            for sibling in meta.siblings:
                f=p/sibling.rfilename
                if not f.is_file():continue
                lfs=getattr(sibling,'lfs',None)
                if lfs:
                    official=lfs.sha256 if hasattr(lfs,'sha256') else lfs.get('sha256')
                    expected_size=sibling.size
                    actual=file_sha(f)
                    assert actual==official,(sibling.rfilename,'SHA mismatch')
                    if expected_size is not None:assert f.stat().st_size==expected_size
                    records.append({'file':sibling.rfilename,'bytes':f.stat().st_size,'sha256':actual,'verified_official_lfs':True})
                elif f.suffix in ('.json','.txt','.yaml','.model','.py'):
                    records.append({'file':sibling.rfilename,'bytes':f.stat().st_size,'sha256':file_sha(f),'verified_official_lfs':False})
            assert any(r['verified_official_lfs'] for r in records),'No verified weight objects'
            return p,{'repo':repo,'revision':revision,'files':records,'download_and_verify_seconds':time.perf_counter()-started}
    except Exception as e:
        fail_setup(e,'dependency_or_gpu_or_auth_preflight');raise RuntimeError(scrub_error(e)) from None

# One exact original FP32 model-parallel smoke. No GPU/weights unless AUTHORIZE_SMOKE=True.
if not DRY_RUN:
    try:
        assert END_CASE==1 and START_CASE==1,"Only T01 is authorized for this experimental notebook."
        load_start=time.perf_counter()
        path,weights=verify_snapshot(MODEL['repo'],MODEL['revision'],cached_model_folder('SeFi-Image-5B-RL'),allowed=None,access_token=token)
        token=None  # only the authorized download used it; do not persist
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
        atomic_json(EVIDENCE/'verified_weight_snapshot.json',weights);checkpoint()
        for p in path.rglob('*'):
            if p.is_file() and p.suffix=='.safetensors':advise_own_file(p)
        cfg=load_config(path/'sefi_config.yaml');text_cfg=cfg.model.text_encoder
        assert _derive_text_output_dim(cfg)==7680 and int(text_cfg.max_length)==1024
        qwen_files=list((path/'Qwen3-VL-4B-Instruct').glob('*.safetensors'));assert len(qwen_files)==2
        largest=max_tensor_bytes(qwen_files);need=max(4*1024**3,largest*2+2*1024**3,max(p.stat().st_size for p in qwen_files)+1024**3)
        host_guard('before_qwen_direct_map',need)
        t=time.perf_counter();text_encoder=Qwen3VLTextEncoder(model_name=str(text_cfg.model_name),weights_root=str(text_cfg.get('weights_root','outputs/model_weights')),max_length=1024,hidden_layers=[int(x) for x in text_cfg.hidden_layers],torch_dtype=torch.float32).eval()
        placements={};trace={};hooks=[]
        for p in text_encoder.parameters():
            assert p.dtype==torch.float32 and p.device.type=='cuda' and p.device.index in (0,1)
            placements[str(p.device)]=placements.get(str(p.device),0)+p.numel()*p.element_size()
        assert set(placements)=={'cuda:0','cuda:1'} and all(v<=11*1024**3 for v in placements.values()),placements
        for name,mod in text_encoder.named_modules():
            if re.search(r'\.layers\.\d+$',name):
                p=next(mod.parameters(),None)
                if p is None:continue
                dev=str(p.device)
                # Accelerate's _old_forward runs AFTER its device align pre-hook and BEFORE output return routing.
                field='_old_forward' if callable(getattr(mod,'_old_forward',None)) else 'forward'
                original=getattr(mod,field)
                def timed(*args,original=original,dev=dev,**kwargs):
                    x=original(*args,**kwargs);v=x[0] if isinstance(x,(tuple,list)) else x
                    assert isinstance(v,torch.Tensor) and v.device==torch.device(dev) and bool(v.isfinite().all()),(dev,type(v),getattr(v,'device',None))
                    trace[dev]=trace.get(dev,0)+1
                    return x
                setattr(mod,field,timed);hooks.append(name)
        assert hooks,'No actual decoder layer hooks found; fail rather than assume dual execution.'
        rec=[];torch.cuda.synchronize(0);torch.cuda.synchronize(1)
        for p in qwen_files:advise_own_file(p)
        host_guard('qwen_loaded',max(3*1024**3,largest+1024**3))
        for prompt in (CASES[0]['prompt'],''):
            for i in (0,1):torch.cuda.reset_peak_memory_stats(i)
            trace.clear();st=time.perf_counter()
            with torch.inference_mode(),sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):emb,ids=text_encoder.encode([prompt],dtype=torch.float32)
            for i in (0,1):torch.cuda.synchronize(i)
            assert set(trace)=={'cuda:0','cuda:1'} and all(trace.values()),trace
            assert emb.shape==(1,1024,7680) and ids.shape==(1,1024,4) and emb.dtype==torch.float32 and ids.dtype==torch.int64 and bool(emb.isfinite().all())
            p=EVIDENCE/('embedding_'+sha(prompt.encode())[:16]+'.safetensors');save_file({'emb':emb.cpu().contiguous(),'ids':ids.cpu().contiguous()},str(p))
            rec.append({'prompt':prompt,'file':p.name,'sha256':file_sha(p),'seconds':time.perf_counter()-st,'dtype':'torch.float32','shape':list(emb.shape),'actual_layer_calls':dict(trace),'peak_allocated':[torch.cuda.max_memory_allocated(i) for i in (0,1)],'peak_reserved':[torch.cuda.max_memory_reserved(i) for i in (0,1)],'host':host_inventory()});del emb,ids
        atomic_json(EVIDENCE/'phase1_text_stage.json',{'status':'exact_fp32_embeddings_verified','records':rec,'parameter_bytes_by_gpu':placements,'total_seconds':time.perf_counter()-t,'host':host_inventory(),'largest_tensor_fp32_bytes':largest});checkpoint();print('PHASE1 VERIFIED',flush=True)
    except Exception as e:
        fail_setup(e,'phase1_text_stage');raise RuntimeError(scrub_error(e)) from None
