"""Exact normalized albedo checkpoint + original native bake staging.
Experimental memory lifetime change, not a rasterizer/model/shape change.
No Torch import at module import: offline NumPy serialization tests available.
"""
from pathlib import Path
import hashlib, json, os, gc, time, traceback
import numpy as np
PINS={'pipeline.py':'897f21367d0993a75da3779282ccf56806262d53066a9a4ad043cdf1284ce037',
      'texture/bake.py':'9c16080f76b2e1f8426bb49a8aa6cdb6df863d006340706be2290e95d7f870d0',
      'texture/surface.py':'4867db2a2e0e66635962814e46b5185ec963321a97af0c2aa70a2834f3d7fac1',
      'schedulers/x0_prediction_sampler.py':'2809e41970ed449d137b30da6eb46abe058efd47d25783bf5b4c5e9bfe9eeddc'}
SOURCE_REV='9e5dbb7604f8e641735939c6b53a68f8d451c610'
MODEL_REV='f0054d67677fdc33b627d7420092ea44764421fa'
MODEL_SHA='eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493'
DINO_SHA='3e1d4d18b9bfa9f28fad8e9de6a783f1313532d3460efa4cd0b12521d81d1a4d'
ARRAY_NAMES=('colors','xyz','tri','normal','coords','owners_point','owners_normal','table_directory','table_blocks','mesh_vertices','mesh_faces','mesh_vertex_normals')
def sha_file(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
def raw_sha(arr):
 a=np.ascontiguousarray(arr);return hashlib.sha256(memoryview(a).cast('B')).hexdigest()
def atomic_json(p,value):
 p=Path(p);tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n');os.replace(tmp,p)
def verify_exact_sources(source_root):
 root=Path(source_root)
 for name,expected in PINS.items():
  if sha_file(root/name)!=expected:raise RuntimeError('Pinned source mismatch: '+name)
 p=(root/'pipeline.py').read_text()
 if p.count('return bake_texture(surface, colors, texture_size)')!=1 or p.count('colors = sample_albedo(')!=1:raise RuntimeError('Original exact post-denoise bake anchor missing')
 if p.index('colors = sample_albedo(')>p.index('return bake_texture(surface, colors, texture_size)'):raise RuntimeError('Invalid stage order')
 b=(root/'texture/bake.py').read_text()
 if 'context = dr.RasterizeCudaContext(device=device)' not in b or 'atlas, rast, patches = _prepare_atlas(surface, size, colors.device)' not in b:raise RuntimeError('Original native raster/bake anchor missing')
 return dict(PINS)

def persist_arrays(folder, arrays, metadata):
 folder=Path(folder);folder.mkdir(parents=True,exist_ok=False)
 if set(arrays)!=set(ARRAY_NAMES):raise RuntimeError('Unexpected exact checkpoint array names')
 records={}
 for name in ARRAY_NAMES:
  value=arrays[name]
  if callable(value):value=value()
  a=np.asarray(value)
  if a.dtype.hasobject:raise ValueError('Object arrays forbidden')
  a=np.ascontiguousarray(a)
  path=folder/(name+'.npy');tmp=folder/(name+'.tmp')
  with tmp.open('wb') as f:
   np.save(f,a,allow_pickle=False);f.flush();os.fsync(f.fileno())
  os.replace(tmp,path)
  check=np.load(path,mmap_mode='r',allow_pickle=False)
  rec=dict(dtype=a.dtype.str,shape=list(a.shape),raw_sha256=raw_sha(a),file_sha256=sha_file(path),bytes=path.stat().st_size)
  if check.dtype.str!=rec['dtype'] or list(check.shape)!=rec['shape'] or raw_sha(check)!=rec['raw_sha256']:raise RuntimeError('Roundtrip array mismatch '+name)
  records[name]=rec
  del a,check,value
 manifest=dict(format='direct3d_exact_normalized_colors_and_surface_v1',metadata=metadata,arrays=records)
 atomic_json(folder/'manifest.json',manifest)
 return manifest

def load_verified_arrays(folder, metadata_expected=None):
 folder=Path(folder);m=json.loads((folder/'manifest.json').read_text())
 if m.get('format')!='direct3d_exact_normalized_colors_and_surface_v1' or set(m['arrays'])!=set(ARRAY_NAMES):raise RuntimeError('Unsupported intermediate schema')
 if metadata_expected is not None:
  for key,val in metadata_expected.items():
   if m['metadata'].get(key)!=val:raise RuntimeError('Intermediate metadata mismatch '+key)
 out={}
 for name in ARRAY_NAMES:
  p=folder/(name+'.npy');r=m['arrays'][name]
  if p.stat().st_size!=r['bytes'] or sha_file(p)!=r['file_sha256']:raise RuntimeError('Corrupt intermediate file '+name)
  a=np.load(p,mmap_mode='r',allow_pickle=False)
  if a.dtype.str!=r['dtype'] or list(a.shape)!=r['shape'] or raw_sha(a)!=r['raw_sha256']:raise RuntimeError('Corrupt intermediate tensor '+name)
  out[name]=a
 return m,out

def _tensor_cpu(t):
 return t.detach().cpu().contiguous().numpy()

def capture_exact_surface(surface,colors,folder,meta):
 if surface.resolution!=1024 or surface.table.resolution!=1024 or surface.table.width!=128:raise RuntimeError('Original native surface grid required')
 if colors.ndim!=2 or tuple(colors.shape)!=(len(surface.coords),3) or colors.device!=surface.coords.device:raise RuntimeError('Unexpected original color tensor shape/device')
 if set(surface.owners)!= {'point','normal'} or getattr(surface.mesh.visual,'uv',None) is not None:raise RuntimeError('Exact original no-UV fixture required')
 arrays={'colors':lambda:_tensor_cpu(colors),'xyz':lambda:surface.xyz,'tri':lambda:_tensor_cpu(surface.tri),
 'normal':lambda:_tensor_cpu(surface.normal),'coords':lambda:_tensor_cpu(surface.coords),
 'owners_point':lambda:_tensor_cpu(surface.owners['point']),'owners_normal':lambda:_tensor_cpu(surface.owners['normal']),
 'table_directory':lambda:_tensor_cpu(surface.table.directory),'table_blocks':lambda:_tensor_cpu(surface.table.blocks),
 'mesh_vertices':lambda:np.asarray(surface.mesh.vertices),'mesh_faces':lambda:np.asarray(surface.mesh.faces),
 'mesh_vertex_normals':lambda:np.asarray(surface.mesh.vertex_normals)}
 meta=dict(meta,resolution=surface.resolution,table_width=surface.table.width,table_resolution=surface.table.resolution,source_pins=PINS,source_revision=SOURCE_REV,model_revision=MODEL_REV,model_sha256=MODEL_SHA,dino_sha256=DINO_SHA)
 m=persist_arrays(folder,arrays,meta)
 # Re-read exact byte arrays from disk, not merely serialization metadata.
 _,a=load_verified_arrays(folder,meta)
 if a['colors'].shape!=(a['coords'].shape[0],3) or not np.isfinite(a['colors']).all() or (a['colors']<0).any() or (a['colors']>1).any():raise RuntimeError('Invalid normalized original colors')
 del a
 return m

def _memory():
 import torch
 return [{'device':i,'free_total_bytes':list(torch.cuda.mem_get_info(i)),'allocated_bytes':torch.cuda.memory_allocated(i),'reserved_bytes':torch.cuda.memory_reserved(i)}for i in range(torch.cuda.device_count())]

def _host_capacity():
 import psutil
 free=psutil.virtual_memory().available
 try:
  limit=Path('/sys/fs/cgroup/memory.max').read_text().strip()
  if limit!='max':free=min(free,int(limit)-int(Path('/sys/fs/cgroup/memory.current').read_text()))
 except (OSError,ValueError):pass
 return free

def install_staged_bake(pipeline,source_root,work,cid,fixture,settings,checkpoint_callback):
 import torch
 from direct3d.texture import bake as bake_module
 verify_exact_sources(Path(source_root)/'direct3d')
 if cid!='A01' or settings!={'seed':42,'texture_size':2048,'steps':15,'cfg':2.0,'time_shift':2.0,'voxel_grid':1024}:raise RuntimeError('Exact failed A01 case/settings required')
 model=pipeline._texture_stage[1]
 if model._dual_devices!=(torch.device('cuda:0'),torch.device('cuda:1')):raise RuntimeError('Exact prior two-card mapping required')
 original=bake_module.bake_texture
 if getattr(original,'__module__',None)!='direct3d.texture.bake':raise RuntimeError('Original bake already replaced')
 work=Path(work);case_dir=work/cid;folder=case_dir/'exact_post_denoise'
 call_count=0
 def guarded_bake(surface,colors,size=2048):
  nonlocal call_count
  call_count+=1
  if call_count!=1 or size!=2048:raise RuntimeError('One exact native A01 bake authorized')
  if not model._dual_telemetry.get('first_forward_complete'):raise RuntimeError('Actual dual forward telemetry missing')
  src=case_dir/'input_mesh.obj';ref=case_dir/'input_reference.png'
  if sha_file(src)!=fixture['mesh_sha256'] or sha_file(ref)!=fixture['reference_sha256']:raise RuntimeError('Exact original A01 fixture mismatch')
  meta={'id':cid,'task':'texture_only','mesh_sha256':fixture['mesh_sha256'],'reference_sha256':fixture['reference_sha256'],'camera':fixture['camera'],'settings':settings,'backend':'experimental_t4_fp16_sdpa_dual_layer_split','dual_telemetry':dict(model._dual_telemetry)}
  start=time.perf_counter()
  torch.cuda.synchronize(0);torch.cuda.synchronize(1)
  manifest=capture_exact_surface(surface,colors,folder,meta)
  atomic_json(case_dir/'post_denoise_status.json',{'status':'actual_colors_persisted_before_bake','manifest_sha256':sha_file(folder/'manifest.json'),'capture_seconds':time.perf_counter()-start,'exact_color_sha256':manifest['arrays']['colors']['raw_sha256']})
  checkpoint_callback() # durable ZIP already contains exact model-produced arrays BEFORE any bake attempt
  print('EXACT_POST_DENOISE_READY',sha_file(folder/'manifest.json'),flush=True)
  before=_memory();need=sum(p.numel()*p.element_size() for p in model.parameters())
  if _host_capacity()<need+2*2**30:raise RuntimeError('Insufficient host RAM for exact transformer offload')
  t=time.perf_counter()
  model.cpu()
  if any(p.is_cuda for p in model.parameters()) or any(b.is_cuda for b in model.buffers()):raise RuntimeError('Transformer remained on CUDA')
  gc.collect()
  for i in (0,1):
   with torch.cuda.device(i):torch.cuda.synchronize();torch.cuda.empty_cache()
  after=_memory()
  atomic_json(case_dir/'prebake_offload.json',{'before':before,'after':after,'offload_seconds':time.perf_counter()-t,'checkpoint_sha256':sha_file(folder/'manifest.json'),'original_bake_unchanged':True})
  checkpoint_callback()
  print('STAGED_BAKE_MODEL_OFFLOAD_VERIFIED',before,after,flush=True)
  try:
   return original(surface,colors,size)
  except Exception:
   # Only native bake failure traceback; no credential variables/local dump.
   (case_dir/'native_bake_exception.txt').write_text(traceback.format_exc())
   checkpoint_callback()
   raise
 bake_module.bake_texture=guarded_bake
 return original

def restore_surface_and_colors(folder,mesh_path,ref_path,source_root,device='cuda:0'):
 import torch
 from direct3d.texture.surface import Surface,_BlockTable
 from direct3d.utils.mesh import load_coarse
 verify_exact_sources(Path(source_root)/'direct3d')
 m,a=load_verified_arrays(folder,{'id':'A01','task':'texture_only','source_revision':SOURCE_REV,'model_revision':MODEL_REV,'model_sha256':MODEL_SHA,'dino_sha256':DINO_SHA,
 'settings':{'seed':42,'texture_size':2048,'steps':15,'cfg':2.0,'time_shift':2.0,'voxel_grid':1024},'resolution':1024,'table_width':128,'table_resolution':1024,'source_pins':PINS})
 meta=m['metadata']
 if sha_file(mesh_path)!=meta['mesh_sha256'] or sha_file(ref_path)!=meta['reference_sha256']:raise RuntimeError('Wrong original fixture for exact bake-only')
 mesh=load_coarse(mesh_path)
 for name,value in [('mesh_vertices',mesh.vertices),('mesh_faces',mesh.faces),('mesh_vertex_normals',mesh.vertex_normals)]:
  if raw_sha(np.asarray(value))!=m['arrays'][name]['raw_sha256']:raise RuntimeError('Original source mesh changed: '+name)
 if getattr(mesh.visual,'uv',None) is not None:raise RuntimeError('Unexpected preexisting UV')
 if a['colors'].shape!=(a['coords'].shape[0],3):raise RuntimeError('Color-to-voxel row mismatch')
 def tt(name):
  arr=np.array(a.pop(name),copy=True)
  return torch.from_numpy(arr).to(device)
 surface=Surface.__new__(Surface);surface.resolution=1024;surface.mesh=mesh;surface.xyz=np.array(a.pop('xyz'),copy=True)
 surface.tri=tt('tri');surface.normal=tt('normal');surface.coords=tt('coords')
 surface.owners={'point':tt('owners_point'),'normal':tt('owners_normal')}
 surface.table=_BlockTable.__new__(_BlockTable);surface.table.resolution=1024;surface.table.width=128
 surface.table.directory=tt('table_directory');surface.table.blocks=tt('table_blocks')
 colors=tt('colors')
 if set(a)!= {'mesh_vertices','mesh_faces','mesh_vertex_normals'}:raise RuntimeError('Unexpected unconsumed array')
 if surface.tri.shape!=(len(mesh.faces),3,3) or surface.normal.shape!=(len(mesh.faces),3) or colors.shape!=(len(surface.coords),3) or surface.owners['point'].shape!=colors.shape or surface.owners['normal'].shape!=colors.shape:raise RuntimeError('Invalid exact restored surface shape')
 return surface,colors,m
