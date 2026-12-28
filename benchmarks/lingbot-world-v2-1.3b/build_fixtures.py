import json,zipfile,pathlib,hashlib,io
import numpy as np
from PIL import Image, ImageOps
from scipy.spatial.transform import Rotation
p=pathlib.Path(__file__).resolve().parent
z=zipfile.ZipFile(p.parent/'Consolidated_4B_FullSuite_COMPLETE.zip')
orig={x['id']:x for x in json.loads(z.read('results.json'))}
cases=[
 ('W01',None,'A serene lakeside scene with a lone tree standing in calm water, surrounded by distant snow-capped mountains under a bright blue sky with drifting white clouds — gentle ripples reflect the tree and sky, creating a tranquil, meditative atmosphere.','official camera first 21 frames','official',0,0,0,0,0),
 ('W02','T08','A realistic city street. The camera walks smoothly forward down the road, preserving the buildings and traffic layout.','forward dolly','synthetic',0,0,.32,0,0),
 ('W03','T06','A clear alpine landscape. The camera gently tilts upward toward the rocky mountain peaks as clouds drift slowly.','tilt up','synthetic',0,0,0,-8,0),
 ('W04','T07','A warm cozy coffee shop. The camera slowly pans to the left across tables and the counter; people remain naturally seated.','pan left','synthetic',0,0,0,0,-9),
 ('W05','T15','An empty wooden library with sweeping staircases. The camera glides forward slightly while preserving the architectural geometry.','forward + yaw right','synthetic',0,0,.20,0,5),
 ('W06','T30','A watercolor Japanese garden with red bridge, koi pond and cherry blossoms. A few petals drift as the camera gently pans right.','pan right','synthetic',0,0,0,0,9),
 ('W07','T31','A futuristic glass greenhouse among desert dunes. The viewpoint slowly moves right sideways, revealing parallax in the greenhouse and dunes.','strafe right','synthetic',.20,0,0,0,0),
 ('W08','T42','An underwater coral reef with a sea turtle and colorful fish. The turtle swims slowly while the camera tilts down slightly.','tilt down','synthetic',0,0,0,7,0),
 ('W09','T16','Two astronauts on a rocky moon beneath a pale planet. The camera stays still while the astronauts walk gently forward.','static camera + scene event','synthetic',0,0,0,0,0),
 ('W10','T43','A neon-lit city crossing at night with wet pavement. A light rain continues as the camera slowly tracks forward and left.','forward-left dolly','synthetic',-.10,0,.26,0,0)]
out=p/'fixtures';out.mkdir(exist_ok=True);md=[]
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for id,ref,prompt,action,typ,x,y,zpos,pitch,yaw in cases:
 d=out/id;d.mkdir(exist_ok=True)
 if typ=='official':
  source=p/'source/examples/03';im=Image.open(source/'image.jpg').convert('RGB')
  poses=np.load(source/'poses.npy')[:21];ks=np.load(source/'intrinsics.npy')[:21]
  refsha=sha(source/'image.jpg');provenance={'source':'official example03','license':'CC BY-NC-SA 4.0','url':'https://github.com/Robbyant/lingbot-world-v2/tree/1895d300d8ac936401689b26389f51cbd36530eb/examples/03','original_sha256':refsha}
 else:
  a=z.read(orig[ref]['output']);assert hashlib.sha256(a).hexdigest()==orig[ref]['output_sha256'];im=Image.open(io.BytesIO(a)).convert('RGB')
  t=np.linspace(0,1,21);t=t*t*(3-2*t)
  poses=np.tile(np.eye(4,dtype=np.float32),(21,1,1));poses[:,:3,:3]=Rotation.from_euler('yx',np.stack([yaw*t,pitch*t],-1),degrees=True).as_matrix();poses[:,:3,3]=np.stack([x*t,y*t,zpos*t],-1)
  ks=np.tile(np.array([415.5298,415.6922,415.77786,239.77779],dtype=np.float32),(21,1))
  provenance={'source':'user-authorized prior synthetic FLUX.2 Klein 4B benchmark output','case':ref,'original_sha256':orig[ref]['output_sha256'],'url':'https://github.com/BarunIj/img-conv/blob/main/benchmarks/consolidated-six-model/flux2-klein-4b/outputs/'+ref+'.png','source_model':'black-forest-labs/FLUX.2-klein-4B','source_model_revision':'e7b7dc27f91deacad38e78976d1f2b499d76a294','source_model_license':'Apache-2.0'}
 im=ImageOps.fit(im,(832,480),method=Image.Resampling.LANCZOS);im.save(d/'input.jpg',quality=93,subsampling=0)
 np.save(d/'poses.npy',poses.astype(np.float32));np.save(d/'intrinsics.npy',ks.astype(np.float32))
 assert poses.shape==(21,4,4) and ks.shape==(21,4) and np.allclose(poses[:,3],np.array([0,0,0,1])) and np.allclose(np.linalg.det(poses[:,:3,:3]),1,atol=1e-4)
 md.append(dict(id=id,prompt=prompt,action=action,provenance=provenance,source_processing='center crop and Lanczos resize to exact 832x480 JPEG quality93, subsampling0',fps=16,frames=21,seed=42,input=f'{id}/input.jpg',poses=f'{id}/poses.npy',intrinsics=f'{id}/intrinsics.npy',input_sha256=sha(d/'input.jpg'),poses_sha256=sha(d/'poses.npy'),intrinsics_sha256=sha(d/'intrinsics.npy'),control='OpenCV camera-to-world pose and intrinsics; official code normalizes relative translations, so not calibrated absolute distances. Text events are prompt-only; no explicit WASD/event conditioning in causal-fast source.'))
(out/'cases.json').write_text(json.dumps(md,indent=2))
print('10 fixtures',[(x['id'],x['action']) for x in md])
