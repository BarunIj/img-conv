from pathlib import Path
from PIL import Image,ImageDraw
import hashlib,json,zipfile,shutil,math
import numpy as np
from skimage import data
root=Path(__file__).resolve().parent
directory=root/'fixtures';directory.mkdir(exist_ok=True)
(directory/'inputs').mkdir(exist_ok=True);(directory/'reference').mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
cases=[]
def add(label,category,im,provenance,license,gray=None,raw_reference=None):
 cid=f'C{len(cases)+1:02d}';inp=directory/'inputs'/f'{cid}.png';ref=directory/'reference'/f'{cid}.png'
 im=im.convert('RGB');assert im.width>0 and im.height>0
 if max(im.size)>640:
  im.thumbnail((640,640),Image.Resampling.LANCZOS)
 if raw_reference is not None:ref.write_bytes(raw_reference)
 else:im.save(ref)
 if gray is not None:inp.write_bytes(gray)
 else:Image.open(ref).convert('L').convert('RGB').save(inp)
 with Image.open(inp) as g,Image.open(ref) as r:
  assert g.size==r.size;arr=np.array(g.convert('RGB'));assert np.array_equal(arr[:,:,0],arr[:,:,1]) and np.array_equal(arr[:,:,1],arr[:,:,2])
  cases.append({'id':cid,'label':label,'category':category,'input':f'inputs/{cid}.png','reference':f'reference/{cid}.png','input_sha256':sha(inp),'reference_sha256':sha(ref),'width':g.width,'height':g.height,'source':provenance,'license':license})
with zipfile.ZipFile(root.parent/'ColorMF_Tiny_CPU_evidence.zip') as z:
 gray=z.read('ColorMF_new_chelsea_gray.png');ref=z.read('ColorMF_new_chelsea_color_reference.png')
 assert hashlib.sha256(gray).hexdigest()=='c394d73d8d21defe3b93d15247cff892b4520db3d28e3340208b9acf5d7904fe'
 assert hashlib.sha256(ref).hexdigest()=='9540e8d656047041ae92c8c19f8aeb2baa4ede5a17030470e8a1cfc7bb26182a'
 import io
 add('Chelsea cat (exact prior fixture)','photograph',Image.open(io.BytesIO(ref)),'skimage.data.chelsea — Stefan van der Walt; archived exact prior benchmark input/reference bytes','CC0',gray,ref)
photos=[
 ('Astronaut Eileen Collins','astronaut','NASA Great Images / skimage.data.astronaut','Public domain'),
 ('Coffee cup on wood','coffee','Rachel Michetti / Pikolo Espresso Bar / skimage.data.coffee','CC0'),
 ('SpaceX Falcon 9 launch','rocket','SpaceX photos / skimage.data.rocket','Public domain'),
 ('Hubble eXtreme Deep Field','hubble_deep_field','NASA/HubbleSite / skimage.data.hubble_deep_field; long edge downscaled to 640','Public domain'),
 ('Histology staining','immunohistochemistry','Center for Microscopy and Molecular Imaging / skimage.data.immunohistochemistry','No known copyright restrictions per scikit-image official data docs'),
]
for label,name,source,license in photos:
 add(label,'photograph/scientific image',Image.fromarray(getattr(data,name)()),source+'; https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.'+name,license)
synthetic=[
 ('lion','Lion portrait'),('mountain','Alpine mountain'),('coffee-shop','Cafe interior'),('city-street','City street'),('robot','Robot portrait'),('red-sports-car','Sports car'),('two-elephants','Two elephants'),('dragon','Fantasy dragon')]
for slug,label in synthetic:
 p=root/f'GenFirst-{slug}-384-CPU.png'
 add(label,'prior model-generated synthetic reference',Image.open(p),f'User-authorized preceding GenFirst Variant A seed42 384x384 benchmark original: {p.name}, SHA256 {sha(p)}','GenFirst CC BY-NC 4.0 model; research benchmark only',raw_reference=p.read_bytes())
# Original procedural graphics are clearly synthetic reference colors for diagnostic generalization.
for name in ['fruit still life','cottage','alpine landscape illustration','sailboat','clothing display','geometric swatches']:
 im=Image.new('RGB',(512,384),'#e3dccd');d=ImageDraw.Draw(im)
 if name=='fruit still life':
  d.rectangle((0,220,512,384),fill='#886341');d.ellipse((90,265,406,335),fill='#745345');d.ellipse((75,110,205,265),fill='#bf3533');d.ellipse((160,100,298,250),fill='#e0a12d');d.ellipse((280,125,415,275),fill='#789d46');d.line((129,119,140,82),fill='#513728',width=10);d.ellipse((134,83,190,112),fill='#398044')
 elif name=='cottage':
  d.rectangle((0,225,512,384),fill='#8baf68');d.rectangle((116,140,400,310),fill='#efe1c0');d.polygon([(88,143),(257,45),(430,143)],fill='#a44739');d.rectangle((227,220,285,310),fill='#745a40');d.rectangle((150,175,205,225),fill='#75b6c5');d.rectangle((322,175,377,225),fill='#75b6c5');d.polygon([(227,310),(285,310),(350,384),(160,384)],fill='#c7b9a4')
 elif name=='alpine landscape illustration':
  d.rectangle((0,0,512,248),fill='#86b6d3');d.polygon([(0,263),(190,42),(350,265),(420,110),(512,275)],fill='#5b7882');d.polygon([(147,92),(190,42),(235,104),(205,95),(190,116),(173,91)],fill='#f2f7f9');d.rectangle((0,270,512,384),fill='#5d885e');d.polygon([(0,330),(250,276),(512,320),(430,384),(0,384)],fill='#417f9c')
 elif name=='sailboat':
  d.rectangle((0,0,512,210),fill='#a9d7e6');d.rectangle((0,210,512,384),fill='#326e9b');d.polygon([(126,274),(405,274),(360,319),(164,319)],fill='#a83a32');d.line((265,71,265,274),fill='#6e5d43',width=8);d.polygon([(257,80),(257,252),(125,252)],fill='#f2dcb4');d.polygon([(276,99),(276,254),(389,254)],fill='#f2eae1')
 elif name=='clothing display':
  d.rectangle((0,0,512,384),fill='#d1c9b7');d.polygon([(145,100),(200,71),(234,89),(278,89),(312,71),(367,100),(422,155),(373,197),(343,166),(343,323),(169,323),(169,166),(139,197),(90,155)],fill='#316b8a');d.line((234,89,256,129,278,89),fill='#d0c9b7',width=4);d.rectangle((265,173,309,212),fill='#5795b0')
 else:
  d.rectangle((0,0,512,384),fill='#e7e2d2');colors=['#b74742','#e0ad35','#3c8d60','#396ca1','#89568c','#b88449']
  for j,c in enumerate(colors):
   x=45+(j%3)*155;y=55+(j//3)*145
   if j%2:d.ellipse((x,y,x+105,y+105),fill=c)
   else:d.rounded_rectangle((x,y,x+105,y+105),15,fill=c)
 add(name.title(),'original procedural illustration',im,'Original deterministic Pillow drawing, generated for this benchmark','Original benchmark illustration, user-authorized use')
assert len(cases)==20 and len({c['input_sha256'] for c in cases})==20
(directory/'cases.json').write_text(json.dumps(cases,indent=2))
with zipfile.ZipFile(root/'ColorMF_20_Canonical_Fixtures.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in directory.rglob('*'):
  if p.is_file():z.write(p,p.relative_to(directory))
print('20 canonical cases; source/reference hashes verified',flush=True)
