"""Build deterministic coarse inputs from original synthetic meshes and exact reference images. No inference."""
import hashlib,zipfile,numpy as np,json,io,sys
from PIL import Image
from pathlib import Path
source=Path(sys.argv[1]); dest=Path(sys.argv[2]); sha=lambda x:hashlib.sha256(x).hexdigest()
with zipfile.ZipFile(source) as z:
 raw=z.read('fixture_manifest.json');assert sha(raw)=='51866927122f616a93a3d16a88452f83a4234e48158cf19b01794add7e9d41a5'; rows=json.loads(raw)
 out={}; cases=[]
 for row in rows:
  a=row['id'];gid='G'+a[1:];obj=z.read(a+'/input_mesh.obj');ref=z.read(a+'/input_reference.png')
  assert sha(obj)==row['mesh_sha256'] and sha(ref)==row['reference_sha256']
  im=Image.open(io.BytesIO(ref));assert im.mode=='RGBA' and im.size==(512,512) and im.getchannel('A').getextrema()==(0,255)
  v=[];f=[]
  for line in obj.decode().splitlines():
   if line.startswith('v '):v.append([float(x) for x in line.split()[1:]])
   if line.startswith('f '):f.append([int(x.split('/')[0])-1 for x in line.split()[1:]])
  v=np.array(v,np.float64);f=np.array(f,np.int64);assert len(v)==row['vertices'] and len(f)==row['triangles']
  # Vertex clustering in a 16-cell longest-axis grid. Keep averaged positions in original units and viewpoint.
  low=v.min(0);extent=(v.max(0)-low).max();idx=np.minimum(np.floor((v-low)/extent*16).astype('int64'),15)
  unique,inv=np.unique(idx,axis=0,return_inverse=True);new=np.zeros((len(unique),3));cnt=np.bincount(inv)
  np.add.at(new,inv,v);new/=cnt[:,None];faces=inv[f]
  keep=(faces[:,0]!=faces[:,1])&(faces[:,1]!=faces[:,2])&(faces[:,0]!=faces[:,2]);faces=faces[keep]
  _,inds=np.unique(np.sort(faces,axis=1),axis=0,return_index=True);faces=faces[np.sort(inds)]
  used=np.unique(faces);mapping=np.full(len(new),-1,int);mapping[used]=np.arange(len(used));new=new[used];faces=mapping[faces]
  assert len(faces)>=50 and len(faces)<len(f) and np.isfinite(new).all()
  coarse=('# Deterministic clustered coarse input; not generated output\n'+''.join('v %.9g %.9g %.9g\n'%tuple(x) for x in new)+''.join('f %d %d %d\n'%tuple(x+1) for x in faces)).encode()
  files={'input_reference.png':ref,'input_full_reference_geometry.obj':obj,'input_coarse.obj':coarse}
  for name,data in files.items():out[gid+'/'+name]=data
  cases.append({'id':gid,'original_fixture':a,'category':row['category'],'description':row['description'],'camera':row['camera'],'coarse_method':'deterministic longest-axis 16-cell vertex clustering, degenerate/duplicate faces removed, referenced vertices retained','original_vertices':len(v),'original_faces':len(f),'coarse_vertices':len(new),'coarse_faces':len(faces),'files':{name:{'sha256':sha(data),'bytes':len(data)} for name,data in files.items()}})
  print(gid,row['category'],len(f),'->',len(faces))
 manifest={'purpose':'ten independent geometry refinement fixture pairs; exact original Blender references, coarse meshes deterministic derived inputs, full reference geometry evaluation only','original_fixture_manifest_sha256':sha(raw),'cases':cases}
 out['cases.json']=(json.dumps(manifest,indent=2)+'\n').encode()
 dest.parent.mkdir(exist_ok=True); 
 with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as w:
  for name,data in out.items():
   i=zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;w.writestr(i,data)
 print('manifest SHA',sha(out['cases.json']),'zip SHA',sha(dest.read_bytes()))
