"""Original synthetic benchmark inputs, NOT model results. Blender 4.3 CPU."""
import bpy, math, json, os, hashlib, sys
from mathutils import Vector, Matrix
from pathlib import Path
OUT=Path(sys.argv[sys.argv.index('--')+1]);OUT.mkdir(parents=True,exist_ok=True)

def mat(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.65;return m

def finish(o,n,c):
 o.name=n;o.data.materials.append(mat(n,c));return o

def sphere(n,loc,scale,c):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=loc);o=bpy.context.object;o.scale=scale
 for p in o.data.polygons:p.use_smooth=True
 return finish(o,n,c)

def box(n,loc,scale,c,bevel=.08):
 bpy.ops.mesh.primitive_cube_add(size=2,location=loc);o=bpy.context.object;o.scale=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  mod=o.modifiers.new('edge rounding','BEVEL');mod.width=min(bevel,min(scale)*.7);mod.segments=3
 return finish(o,n,c)

def cyl(n,loc,r,d,c,rot=(0,0,0)):
 bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r,depth=d,location=loc,rotation=rot);o=bpy.context.object
 return finish(o,n,c)

def tor(n,loc,r,minor,c,rot=(0,0,0)):
 bpy.ops.mesh.primitive_torus_add(major_segments=48,minor_segments=12,location=loc,major_radius=r,minor_radius=minor,rotation=rot);return finish(bpy.context.object,n,c)

def lathe(n,profile,c,N=64):
 verts=[];faces=[]
 for r,z in profile:
  for k in range(N):a=2*math.pi*k/N;verts.append((r*math.cos(a),r*math.sin(a),z))
 for j in range(len(profile)-1):
  for k in range(N):a=j*N+k;b=j*N+(k+1)%N;faces.append((a,b,b+N,a+N))
 mesh=bpy.data.meshes.new(n);mesh.from_pydata(verts,[],faces);mesh.update();o=bpy.data.objects.new(n,mesh);bpy.context.collection.objects.link(o);return finish(o,n,c)

def rod(n,a,b,r,c):
 a,b=Vector(a),Vector(b);o=cyl(n,(a+b)/2,r,(b-a).length,c);o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();return o

red=(.7,.035,.045);blue=(.02,.19,.65);green=(.04,.42,.1);yellow=(.95,.55,.02);dark=(.018,.022,.03);wood=(.33,.14,.051);white=(.82,.84,.87);gray=(.29,.32,.34)
def mug():
 lathe('hollow ceramic mug',[(0,.1),(.63,.1),(.63,1.28),(.56,1.34),(.5,1.28),(.5,.22),(0,.22)],blue)
 tor('red accent handle',(.68,0,.78),.4,.10,red,(math.pi/2,0,0));tor('yellow rim',(0,0,1.25),.595,.025,yellow)
def shoe():
 box('white outsole',(0,0,.18),(.50,1.1,.15),white,.12);sphere('blue upper',(0,-.15,.46),(.50,.98,.40),blue);sphere('red heel',(0,.58,.60),(.43,.48,.52),red)
 for i in range(4):box('laces',(0,-.55+i*.22,.72-i*.005),(.28,.05,.035),white,.02)
def chair():
 box('seat',(0,0,1.02),(.58,.53,.1),wood,.035);box('blue backrest',(0,.48,1.68),(.58,.095,.43),blue,.045)
 for x in [-.43,.43]:
  for y in [-.4,.4]:rod('wood leg',(x,y,.05),(x,y,1.0),.075,wood)
 for x in [-.45,.45]:rod('backrest support',(x,.43,1.05),(x,.48,1.72),.055,wood)
def plant():
 lathe('terracotta vessel',[(0,.06),(.42,.06),(.62,.68),(.62,.73),(.55,.73),(.48,.18),(0,.18)],(.68,.22,.09));cyl('soil',(0,0,.67),.50,.04,wood)
 for i in range(7):
  a=i*2.399;end=(.6*math.cos(a),.6*math.sin(a),1.0+.10*i);rod('stem',(0,0,.65),end,.045,green);o=sphere('leaf',end,(.18,.35,.10),(.07,.57,.16));o.rotation_euler[2]=a

def robot():
 box('body',(0,0,1),(.38,.27,.42),blue);box('head',(0,0,1.65),(.33,.28,.26),yellow)
 for x in [-.16,.16]:sphere('black eye',(x,-.27,1.69),(.072,.05,.07),dark)
 for x in [-.55,.55]:rod('arm',(x,0,1.28),(x,0,.79),.115,red);sphere('hand',(x,0,.7),(.13,.15,.13),gray)
 for x in [-.19,.19]:box('leg',(x,0,.46),(.12,.14,.28),gray);box('foot',(x,-.06,.15),(.17,.24,.10),dark)
 box('panel',(0,-.28,1.08),(.18,.035,.15),white)
def car():
 box('red chassis',(0,0,.48),(.64,1.10,.22),red,.17);box('blue cabin',(0,.05,.82),(.52,.54,.24),blue,.18);box('dark windshield',(0,-.39,.84),(.42,.05,.15),dark)
 for x in [-.59,.59]:
  for y in [-.70,.70]:cyl('tire',(x,y,.32),.29,.20,dark,(0,math.pi/2,0));cyl('silver hub',(x*1.16,y,.32),.16,.06,gray,(0,math.pi/2,0))
 for x in [-.43,.43]:sphere('headlight',(x,-1.05,.5),(.14,.055,.07),white)
def fruit():
 sphere('red apple body',(0,0,.66),(.66,.61,.64),red);sphere('apple shoulder left',(-.28,0,.99),(.39,.43,.35),red);sphere('apple shoulder right',(.28,0,.99),(.39,.43,.35),red);rod('stem',(0,0,1.08),(.06,.04,1.46),.055,wood);o=sphere('green leaf',(.28,.04,1.36),(.26,.12,.045),green);o.rotation_euler[1]=-.25

def animal():
 sphere('fox orange body',(0,.15,.54),(.33,.65,.43),(.82,.22,.03));sphere('head',(0,-.47,.92),(.38,.36,.33),(.82,.22,.03));sphere('cream muzzle',(0,-.73,.83),(.23,.22,.15),white)
 for x in [-.21,.21]:
  bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.17,radius2=0,depth=.42,location=(x,-.44,1.29));finish(bpy.context.object,'pointed ear',(.82,.22,.03));sphere('black eye',(x*.75,-.76,1.0),(.065,.03,.06),dark)
 for x in [-.21,.21]:
  for y in [-.2,.45]:rod('leg',(x,y,.10),(x,y,.55),.11,dark)
 o=sphere('fluffy tail',(0,.9,.76),(.25,.60,.25),(.82,.22,.03));o.rotation_euler[0]=.42;sphere('cream tail tip',(0,1.17,.91),(.19,.25,.18),white)
def bag():
 box('green travel bag',(0,0,.72),(.65,.33,.58),green,.23);box('brown side pocket',(0,-.33,.63),(.48,.10,.31),wood,.10)
 tor('dark handle',(0,0,1.32),.25,.055,dark,(math.pi/2,0,0));box('gold zipper',(0,-.44,.83),(.39,.02,.025),yellow,.012)
 for x in [-.38,.38]:box('black trim',(x,-.34,.95),(.07,.045,.32),dark,.02)
def sculpture():
 cyl('dark granite plinth',(0,0,.10),.58,.20,gray);sphere('teal stone base',(0,0,.44),(.46,.29,.25),(.03,.42,.43));tor('twisted abstract sculpture',(0,0,.97),.48,.15,(.03,.42,.43),(math.pi/2,0,.28));sphere('gold carved sphere',(.10,-.05,1.0),(.21,.21,.21),yellow)

CASES=[('A01','ceramic mug','blue mug red handle yellow rim',mug),('A02','sneaker','blue upper red heel white laces',shoe),('A03','wooden chair','wooden seat and legs blue back',chair),('A04','potted plant','terracotta pot green leaves',plant),('A05','toy robot','blue body yellow head red arms',robot),('A06','toy vehicle','red car blue cabin black tires',car),('A07','fruit','red apple green leaf',fruit),('A08','animal figurine','orange fox cream muzzle dark paws',animal),('A09','travel bag','green bag brown pocket gold zipper',bag),('A10','stone sculpture','teal loop gray base gold inlay sphere',sculpture)]
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=[]
for cid,category,description,make in CASES:
 bpy.ops.wm.read_factory_settings(use_empty=True);make();scene=bpy.context.scene;objs=[o for o in bpy.context.scene.objects if o.type=='MESH'];deps=bpy.context.evaluated_depsgraph_get();vs=[];fs=[]
 for o in objs:
  ev=o.evaluated_get(deps);me=ev.to_mesh();me.calc_loop_triangles();offset=len(vs);vs.extend([o.matrix_world@v.co for v in me.vertices]);fs.extend([tuple(offset+k for k in tri.vertices) for tri in me.loop_triangles]);ev.to_mesh_clear()
 lo=Vector([min(v[i] for v in vs) for i in range(3)]);hi=Vector([max(v[i] for v in vs) for i in range(3)]);center=(lo+hi)/2;extent=max(hi-lo)
 # Exact uncolored geometric input in right-handed Y-up GLTF convention. Camera transformed identically.
 tr=lambda v:(v.x,v.z,-v.y)
 d=OUT/cid;d.mkdir(exist_ok=True);obj=d/'mesh.obj';obj.write_text('# Untextured ORIGINAL synthetic mesh; model input, NOT output\n'+''.join('v %.9g %.9g %.9g\n'%tr(v) for v in vs)+''.join('f %d %d %d\n'%tuple(k+1 for k in t) for t in fs))
 def point(o,target):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
 bpy.ops.object.camera_add(location=center+Vector((3.1,-4.6,2.5))*extent);cam=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=extent*1.35;point(cam,center);scene.camera=cam
 for loc,pow,size in [((3,-4,5),900,5),((-3,-2,2),500,4),((0,5,4),600,4)]:
  bpy.ops.object.light_add(type='AREA',location=center+Vector(loc)*extent);l=bpy.context.object;l.data.energy=pow*extent**2;l.data.shape='DISK';l.data.size=size*extent;point(l,center)
 scene.world=bpy.data.worlds.new('world');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.45,.45,.45,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.55
 scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=8;scene.cycles.use_denoising=False;scene.render.threads_mode='FIXED';scene.render.threads=4
 scene.render.resolution_x=512;scene.render.resolution_y=512;scene.render.resolution_percentage=100;scene.render.film_transparent=True;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA';scene.render.filepath=str(d/'reference.png');bpy.ops.render.render(write_still=True)
 rows.append({'id':cid,'category':category,'description':description,'task':'albedo_texture_only','mesh_file':cid+'/mesh.obj','mesh_sha256':sha(obj),'reference_file':cid+'/reference.png','reference_sha256':sha(d/'reference.png'),'vertices':len(vs),'triangles':len(fs),'camera':{'position_y_up':tr(cam.location),'target_y_up':tr(center),'orthographic_scale':cam.data.ortho_scale},'seed':42,'texture_size':2048,'texture_grid':1024,'steps':15,'cfg':2.0,'time_shift':2.0,'provenance':'Synthetic Blender source geometry and matching colored render. Not model-generated; no person/trademark.'});print('FIXTURE',cid,len(vs),len(fs),flush=True)
(OUT/'cases.json').write_text(json.dumps(rows,indent=2)+'\n')
