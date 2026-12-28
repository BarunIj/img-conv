"""Original synthetic, silent camera-controlled input evidence; not model output.
OpenCV RDF camera c2w convention; intrinsics use 1920x1080 coordinate units,
because the pinned WorldCam convert_to_plucker scales from that size.
"""
from pathlib import Path
import numpy as np, hashlib, json, subprocess, math, argparse
from PIL import Image
P=argparse.ArgumentParser();P.add_argument('--out',default='neutral_fixtures');P.add_argument('--dry-run',action='store_true');a=P.parse_args();root=Path(a.out);root.mkdir(parents=True,exist_ok=True)
W,H,FPS,COND,TOTAL=832,480,30,65,233
# Original neutral geometric courtyard/indoor passage. No people, weapons, HUD, brands, or personal content.
# Down axis +Y, floor at y=0, center camera at y=-1.6, forward +Z.
K=np.array([722.91626,722.61450,960.,540.],dtype=np.float32)
fx,fy,cx,cy=(float(K[0])*W/1920,float(K[1])*H/1080,float(K[2])*W/1920,float(K[3])*H/1080)
Y,X=np.meshgrid(np.arange(H,dtype=np.float32)+.5,np.arange(W,dtype=np.float32)+.5,indexing='ij')
rays=np.stack([(X-cx)/fx,(Y-cy)/fy,np.ones_like(X)],axis=-1)
CASES=[('WC01','straight forward','Forward 2.4 m from the common conditioning endpoint.',2.4,0,0,0,'linear'),
       ('WC02','strafe left','Translate 1.5 m left while keeping forward heading.',0,-1.5,0,0,'linear'),
       ('WC03','strafe right','Translate 1.5 m right while keeping forward heading.',0,1.5,0,0,'linear'),
       ('WC04','gentle left arc','Move forward 1.6 m while shifting 0.9 m left and turning left 25 degrees.',1.6,-.9,0,-25,'linear'),
       ('WC05','gentle right arc','Move forward 1.6 m while shifting 0.9 m right and turning right 25 degrees.',1.6,.9,0,25,'linear'),
       ('WC06','stationary right turn','Rotate 45 degrees right around the same camera center.',0,0,0,45,'linear'),
       ('WC07','stationary left turn','Rotate 45 degrees left around the same camera center.',0,0,0,-45,'linear'),
       ('WC08','rise slowly','Raise camera 0.35 m while moving forward 1.2 m.',1.2,0,-.35,0,'linear'),
       ('WC09','lower slightly','Lower camera 0.3 m while moving forward 1.2 m.',1.2,0,.3,0,'linear'),
       ('WC10','forward and return','Move forward then back to the same spot, with gentle heading deviation returning to zero.',1.7,0,0,15,'return')]
PROMPT='An empty peaceful stylized 3D architectural game environment, first-person camera exploring a clean indoor courtyard with geometric teal and ochre sculptures, softly lit walls and tiled floor. Keep architecture, geometry and object appearance stable as the viewpoint changes.'
def pose(x,y,z,yaw):
 q=math.radians(yaw);c,s=math.cos(q),math.sin(q);m=np.eye(4,dtype=np.float64);m[:3,:3]=[[c,0,s],[0,1,0],[-s,0,c]];m[:3,3]=[x,y,z];return m
common=np.stack([pose(0,-1.6,.01*i,0) for i in range(COND)])
# static scene bounds and sculpture/column AABBs, RGB colors
lo=np.array([-6,-5,-4],np.float32);hi=np.array([6,0,20],np.float32)
objects=[([-3.5,-2.6,5.3],[-2.6,0,6.2],[35,141,147]),([2.8,-1.8,7.5],[3.8,0,8.6],[203,137,60]),([-4.4,-3.2,11.8],[-3.75,0,12.5],[166,181,189]),([3.7,-3.2,12.2],[4.35,0,12.9],[166,181,189]),([-1.1,-.55,11.8],[1.1,0,13.2],[112,145,177]),([-4.9,-2,2.2],[-4.3,0,3.6],[134,164,166])]
def render(T):
 origin=T[:3,3].astype(np.float32);D=rays@T[:3,:3].astype(np.float32).T
 inv=np.where(np.abs(D)<1e-9, np.where(D>=0,1e9,-1e9),1./np.where(np.abs(D)<1e-9,1.,D))
 # nearest positive room wall exit
 tlo=(lo-origin)*inv;thi=(hi-origin)*inv;out=np.maximum(tlo,thi);room_t=out.min(-1);axis=out.argmin(-1)
 t=np.maximum(room_t,.001);hit=origin+D*t[...,None]
 rgb=np.empty((H,W,3),np.float32);colors=np.array([[211,219,221],[220,221,208],[185,198,205]],np.float32)
 rgb[:]=colors[axis]
 # Floor checker joints, wall panel bands and ceiling slats from world coordinates
 floor=(axis==1)&(D[...,1]>0);ceil=(axis==1)&~floor
 ix=np.floor(hit[...,0]).astype(int);iz=np.floor(hit[...,2]).astype(int)
 checker=(ix+iz)%2==0;rgb[floor]=np.where(checker[floor,None],np.array([175,184,181]),np.array([162,171,170]))
 grout=(np.abs(np.mod(hit[...,0],1)-.5)>.485)|(np.abs(np.mod(hit[...,2],1)-.5)>.485)
 rgb[floor&grout]*=.62
 rgb[ceil]=[223,225,225]
 panel=(np.abs(np.mod(hit[...,2],2)-1)>.985)&(axis==0);rgb[panel]*=.75
 wallline=(axis!=1)&(np.abs(hit[...,1]+3.6)<.04);rgb[wallline]=[102,157,168]
 for l,h,col in objects:
  l=np.array(l,np.float32);h=np.array(h,np.float32)
  aa=(l-origin)*inv;bb=(h-origin)*inv
  entry=np.minimum(aa,bb);exit=np.maximum(aa,bb)
  tn=entry.max(-1);tf=exit.min(-1);valid=(tf>=np.maximum(tn,.001))&(tn>.001)&(tn<t)
  if not valid.any():continue
  ax=entry.argmax(-1);shade=np.array([.82,1.,.91],np.float32)[ax]
  rgb[valid]=np.array(col,np.float32)*shade[valid,None]
  t[valid]=tn[valid]
 # soft distance shading, consistent world geometry and no random rendering
 rgb=rgb*(.79+.21*np.exp(-t[...,None]/8.0));return np.clip(rgb,0,255).astype(np.uint8)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save_pose(c):
 k,label,desc,dz,dx,dy,yaw,mode=c
 poses=list(common)
 for i in range(COND,TOTAL):
  q=(i-(COND-1))/(TOTAL-COND);s=q*q*(3-2*q)
  if mode=='return':s=math.sin(math.pi*q)**2
  poses.append(pose(dx*s,-1.6+dy*s,.64+dz*s,yaw*s))
 arr=np.stack(poses);assert arr.shape==(TOTAL,4,4);assert np.array_equal(arr[:COND],common);assert np.allclose(arr[:,:3,:3]@np.transpose(arr[:,:3,:3],(0,2,1)),np.eye(3),atol=1e-7);assert np.allclose(np.linalg.det(arr[:,:3,:3]),1)
 p=root/f'{k}_poses_palindrome.npy';np.save(p,arr,allow_pickle=False)
 n=root/f'{k}_intrinsics_palindrome.npy';np.save(n,np.tile(K,(TOTAL,1)),allow_pickle=False)
 return {'id':k,'trajectory':label,'description':desc,'prompt':PROMPT,'seed':42,'cond_video':'common_conditioning.mp4','cond_frames':COND,'pose_frames':TOTAL,'pose_path':p.name,'intrinsics_path':n.name,'pose_sha256':sha(p),'intrinsics_sha256':sha(n),'width':W,'height':H,'fps':FPS,'camera_convention':'RDF/OpenCV camera-to-world 4x4; K=(fx,fy,cx,cy) in original 1920x1080 units (scaled to rendered view)'}
cases=[save_pose(c) for c in CASES]
if a.dry_run:
 Image.fromarray(render(common[0])).save(root/'source_preview.png');print('DRY RUN: no model inference; pose shapes validated, original synthetic input preview rendered');raise SystemExit
out=root/'common_conditioning.mp4'
cmd=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-threads','1',str(out)]
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i,T in enumerate(common):
 frame=render(T);assert frame.shape==(H,W,3);proc.stdin.write(frame.tobytes())
 if i%16==0:print('source frame',i,flush=True)
proc.stdin.close();assert proc.wait()==0
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(out)]))
streams=probe['streams'];assert not any(s['codec_type']=='audio' for s in streams);v=next(s for s in streams if s['codec_type']=='video');assert (v['width'],v['height'])==(W,H);assert int(v['nb_read_frames'])==COND
for j in (0,32,64):
 dest=root/f'conditioning_decoded_{j:03d}.png';subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',str(out),'-vf',f'select=eq(n\\,{j})','-frames:v','1','-threads','1',str(dest)],check=True)
manifest={'fixture_kind':'original synthetic neutral conditioning only; NOT WorldCam or SWM inference','scene':'stylized geometric indoor courtyard; no people, weapons, brands or HUD','renderer':'analytic ray intersections and world-space patterns; camera poses aligned exactly to rendering','common_conditioning_sha256':sha(out),'decoded_reference_frames':{p.name:sha(p) for p in root.glob('conditioning_decoded_*.png')},'input_dimensions':[W,H],'input_frames':COND,'fps':FPS,'audio_streams':0,'case_count':len(cases),'cases':cases}
(root/'fixture_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Verified 10 exact pose/intrinsics pairs, common 65-frame silent source and decoded representative frames. No model inference.')
