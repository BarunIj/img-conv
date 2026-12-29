"""Offline exact source anchor + array serialization tests, no model inference."""
import importlib.util, pathlib,tempfile,numpy as np,json,sys,hashlib
root=pathlib.Path(sys.argv[1]);module=root/'Direct3D_Exact_Staged_Native_Bake.py'
spec=importlib.util.spec_from_file_location('stage',module);stage=importlib.util.module_from_spec(spec);spec.loader.exec_module(stage)
pins=stage.verify_exact_sources(root/'staged_bake_pinned_source')
rng=np.random.default_rng(42)
a={'colors':rng.random((17,3),dtype=np.float32),'xyz':rng.random((8,3)),'tri':rng.random((4,3,3),dtype=np.float32),
'normal':rng.random((4,3),dtype=np.float32),'coords':rng.integers(0,1024,(17,3),dtype=np.int64),
'owners_point':rng.random((17,3),dtype=np.float32),'owners_normal':rng.random((17,3),dtype=np.float32),
'table_directory':rng.integers(0,10,(20,),dtype=np.int32),'table_blocks':rng.integers(-1,17,(5,512),dtype=np.int32),
'mesh_vertices':rng.random((8,3)),'mesh_faces':rng.integers(0,8,(4,3),dtype=np.int64),
'mesh_vertex_normals':rng.random((8,3))}
# Verify exact signed zero and dtype bit representation survive.
a['normal'][0,0]=np.float32(-0.0)
meta={'id':'A01','resolution':1024,'settings':{'seed':42,'texture_size':2048,'steps':15,'cfg':2.0,'time_shift':2.0,'voxel_grid':1024}}
with tempfile.TemporaryDirectory() as tmp:
 p=pathlib.Path(tmp)/'intermediate';m=stage.persist_arrays(p,{k:(lambda x=v:x)for k,v in a.items()},meta)
 back,b=stage.load_verified_arrays(p,meta)
 for k,v in a.items():
  assert v.dtype.str==b[k].dtype.str and v.shape==b[k].shape and stage.raw_sha(v)==stage.raw_sha(b[k])
 assert np.signbit(b['normal'][0,0])
 try:stage.load_verified_arrays(p,{'id':'A04'})
 except RuntimeError:pass
 else:raise AssertionError('Wrong case accepted')
 data=bytearray((p/'colors.npy').read_bytes());data[-1]^=1;(p/'colors.npy').write_bytes(data)
 try:stage.load_verified_arrays(p,meta)
 except RuntimeError:pass
 else:raise AssertionError('Corrupted exact model colors accepted')
print(json.dumps({'source_anchors_verified':len(pins),'array_dtype_shape_raw_file_hash_roundtrips':len(a),'signed_zero_preserved':True,'wrong_case_rejected':True,'corrupt_data_rejected':True,'scope':'offline serialization/source anchor test only, no GPU, no model generated inputs'},indent=2))
