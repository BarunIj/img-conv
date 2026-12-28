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
 rgb=np.empty((H,W,3),np.float32);colors=np.array(wall_rgb,np.float32)
 rgb[:]=colors[axis]
 # Floor checker joints, wall panel bands and ceiling slats from world coordinates
 floor=(axis==1)&(D[...,1]>0);ceil=(axis==1)&~floor
 ix=np.floor(hit[...,0]).astype(int);iz=np.floor(hit[...,2]).astype(int)
 checker=(ix+iz)%2==0;rgb[floor]=np.where(checker[floor,None],np.array(floor_rgb_a),np.array(floor_rgb_b))
 grout=(np.abs(np.mod(hit[...,0],1)-.5)>.485)|(np.abs(np.mod(hit[...,2],1)-.5)>.485)
 rgb[floor&grout]*=.62
 rgb[ceil]=ceiling_rgb
 panel=(np.abs(np.mod(hit[...,2],2)-1)>.985)&(axis==0);rgb[panel]*=.75
 wallline=(axis!=1)&(np.abs(hit[...,1]+3.6)<.04);rgb[wallline]=wallline_rgb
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

# Ten self-authored neutral gallery layouts. All retain teal and ochre sculptures to
# match the one exact neutral prompt; geometry changes and distinct planned paths
# are recorded. Original input renders only, not model output.
from copy import deepcopy
base_objects=deepcopy(objects)
SCENE_NAMES=["Open gallery","Narrow sculpture hall","Wide exhibition aisle","Staggered atrium","Central plinth room","Tall pillars","Low geometric seats","Compact display corridor","Symmetric installation","Offset sculpture passage"]
Deltas=[(0.,0.,0,0,1.,1.),(-.6,-1.4,-.4,.8,1.25,.9),(.35,1.2,.7,-.8,.8,1.15),(-.4,1.,-.6,-1.8,1.1,.8),(.5,-2.,-.7,-1.,.7,1.3),(-.7,-.5,.5,1.3,1.35,.72),(.7,.6,-.25,-.4,.55,.6),(-.5,-2.2,.5,-2.0,.9,.85),(.25,1.5,-.25,-1.5,1.05,1.05),(-.7,1.2,-.3,-2.2,1.15,1.2)]
palettes=[([211,219,221],[185,198,205],[175,184,181],[162,171,170]),([225,214,198],[200,182,155],[180,170,157],[165,152,140]),([199,218,228],[165,193,206],[177,193,196],[145,164,170]),([234,229,213],[197,206,190],[191,187,170],[166,171,153]),([198,208,192],[182,196,178],[174,187,159],[156,173,146]),([218,222,231],[189,197,217],[186,189,209],[154,163,181]),([231,222,210],[207,194,170],[195,184,171],[171,154,138]),([205,220,213],[174,195,188],[179,192,184],[142,164,151]),([224,217,231],[192,183,206],[185,175,199],[155,145,174]),([222,228,210],[196,203,181],[187,195,169],[156,170,146])]

# Short-horizon source design: trajectory changes occur right at the first AR
# predicted pixel frame (33), so one actual rollout can meaningfully compare controls.
# 65 source frames remain exactly rendered and aligned; target tail 33..36 is a
# progressive-generation/reconstruction window inside the complete guide, NOT a
# continuation past all 65 supplied images.
def short_pose_case(c):
 k,label,desc,dz,dx,dy,yaw,mode=c
 poses=[]
 for i in range(TOTAL):
  if i<=32: poses.append(pose(0,-1.6,.01*i,0));continue
  # Immediate bounded linear motion; a downstream hold/return completes the
  # 233-pose array without moving outside the original room.
  u=min(1.,(i-32)/32.)
  if mode=='return':
   # forward first, then return after frame64, with a distinct gentle yaw
   u=max(0.,1-(i-64)/64.) if i>64 else u
  poses.append(pose(dx*u,-1.6+dy*u,.32+dz*u,yaw*u))
 poses=np.stack(poses)
 assert poses.shape==(TOTAL,4,4) and np.allclose(np.linalg.det(poses[:,:3,:3]),1.)
 p=root/f'{k}_poses_palindrome.npy';np.save(p,poses,allow_pickle=False)
 n=root/f'{k}_intrinsics_palindrome.npy';np.save(n,np.tile(K,(TOTAL,1)),allow_pickle=False)
 row={'id':k,'trajectory':label,'description':desc,'prompt':PROMPT,'seed':42,'cond_video':f'{k}_conditioning.mp4','cond_frames':COND,'pose_frames':TOTAL,'pose_path':p.name,'intrinsics_path':n.name,'pose_sha256':sha(p),'intrinsics_sha256':sha(n),'width':W,'height':H,'fps':FPS,'camera_convention':'RDF/OpenCV camera-to-world 4x4; K=(fx,fy,cx,cy) in original 1920x1080 units (scaled to rendered view)','bounded_control_divergence_frame':33,'expected_one_AR_generated_frame_indices':[33,34,35,36],'target_pose_displacement_32_to_36_m':(poses[36,:3,3]-poses[32,:3,3]).tolist(),'target_yaw_32_to_36_deg':yaw*4/32}
 return row,poses
cases=[]
for i,case in enumerate(CASES):
 row,poses=short_pose_case(case); cid=row["id"]
 dx1,dz1,dx2,dz2,s1,s2=Deltas[i]
 objects=deepcopy(base_objects)
 for j,(dx,dz,hscale) in enumerate(((dx1,dz1,s1),(dx2,dz2,s2))):
  l,h,col=objects[j];l[0]+=dx;h[0]+=dx;l[2]+=dz;h[2]+=dz;l[1]*=hscale
 # Give each gallery an original non-personal low plinth to vary scene geometry.
 l,h,col=objects[4];l[0]+=(-1)**i*.32*i;h[0]+=(-1)**i*.32*i;l[2]+=.15*i;h[2]+=.15*i;l[1]*=(.75+.07*i)
 w1,w2,floor_rgb_a,floor_rgb_b=palettes[i];wall_rgb=[w1,[220,221,208],w2];ceiling_rgb=[223,225,225];wallline_rgb=[102,157,168]
 row["scene"]=SCENE_NAMES[i];row["scene_geometry"]={"objects":objects,"room_bounds":[lo.tolist(),hi.tolist()],"wall_rgb":wall_rgb,"floor_rgb":[floor_rgb_a,floor_rgb_b],"ceil_rgb":ceiling_rgb,"band_rgb":wallline_rgb}
 output=root/f"{cid}_conditioning.mp4";row["cond_video"]=output.name
 if a.dry_run:
  Image.fromarray(render(poses[36])).save(root/f"{cid}_preview.png");cases.append(row);continue
 cmd=["ffmpeg","-nostdin","-hide_banner","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-preset","fast","-crf","14","-pix_fmt","yuv420p","-threads","1",str(output)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for T in poses[:COND]:
  frame=render(T);assert frame.shape==(H,W,3);proc.stdin.write(frame.tobytes())
 proc.stdin.close();assert proc.wait()==0
 probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-of","json",str(output)]))
 assert len(probe["streams"])==1;v=probe["streams"][0]
 assert v["codec_type"]=="video" and (v["width"],v["height"],int(v["nb_read_frames"]),v["avg_frame_rate"])==(W,H,COND,"30/1")
 row["conditioning_sha256"]=sha(output);row["decoded_reference_frames"]={}
 for k in (0,32,64):
  png=root/f"{cid}_conditioning_decoded_{k:03d}.png";subprocess.run(["ffmpeg","-v","error","-y","-i",str(output),"-vf",f"select=eq(n\\,{k})","-frames:v","1","-threads","1",str(png)],check=True);row["decoded_reference_frames"][png.name]=sha(png)
 cases.append(row);print(cid,SCENE_NAMES[i],row["conditioning_sha256"],flush=True)
manifest={"fixture_kind":"original synthetic neutral source only; NOT model output","render_calibration":{"width":W,"height":H,"fps":FPS,"condition_frames":COND,"pose_frames":TOTAL},"cases":cases}
if not a.dry_run:
 assert len({c["conditioning_sha256"] for c in cases})==10
 assert len({c["pose_sha256"] for c in cases})==10
 assert len({str(c["target_pose_displacement_32_to_36_m"])+str(c["target_yaw_32_to_36_deg"]) for c in cases})==10
(root/"fixture_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print("10 distinct input scene layouts and immediate short-horizon camera controls; model output count zero.")
