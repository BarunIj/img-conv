from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random,math,json,hashlib,pathlib
ROOT=pathlib.Path(__file__).parent
S=512
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def font(n):
 for path in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf']:
  try:return ImageFont.truetype(path,n)
  except OSError:pass
 return ImageFont.load_default(size=n)
def textured(top,bottom,seed):
 rng=np.random.default_rng(seed);base=np.linspace(0,1,S)[:,None,None];img=(1-base)*np.array(top)+base*np.array(bottom);img=np.tile(img,(1,S,1))
 noise=rng.normal(0,2.3,(S,S,1));return Image.fromarray(np.clip(img+noise,0,255).astype('uint8'),'RGB')
def scene(k,seed):
 rng=random.Random(seed)
 themes=['Lake landscape','Mountain silhouette','Brick courtyard','Dining tabletop','Wood panel','Modern library','Rainy city','Flower garden','Product shelf','Abstract graphic']
 theme=themes[k]
 bg=[((173,213,227),(88,124,138)),((153,188,210),(239,223,191)),((206,162,142),(168,119,105)),((237,221,183),(142,106,67)),((170,113,62),(110,69,34)),((225,207,164),(161,119,83)),((132,158,177),(68,85,105)),((150,185,126),(74,114,83)),((224,231,227),(159,171,172)),((224,225,235),(216,239,233))][k]
 im=textured(*bg,seed);d=ImageDraw.Draw(im)
 if k<2:
  d.ellipse((356,44,411,99),fill=(250,232,167))
  for i,col in enumerate([(110,138,159),(77,105,125),(61,86,97)]):
   x=[(-30,340-i*21),(85,205-i*25),(160,273-i*16),(270,95+i*34),(375,245-i*7),(520,165+i*18),(540,400),(-30,400)]
   d.polygon(x,fill=col)
  if k==0:
   d.rectangle((0,362,512,512),fill=(92,147,156))
   for i in range(70):
    y=rng.randrange(367,512);x=rng.randrange(512);d.line((x,y,min(512,x+rng.randrange(10,100)),y),fill=(121,171,176),width=1)
  else:
   d.rectangle((0,410,512,512),fill=(83,114,80))
   for x in range(0,512,25):
    h=rng.randint(24,65);d.polygon([(x,410-h),(x-15,420),(x+15,420)],fill=(48,85,60))
 elif k==2:
  for y in range(20,512,43):
   for x in range(-40 if (y//43)%2 else 0,512,82):
    col=(rng.randint(155,193),rng.randint(86,121),rng.randint(69,99))
    d.rounded_rectangle((x+3,y+3,x+78,y+38),radius=4,fill=col)
 elif k==3:
  d.rectangle((0,300,512,512),fill=(133,88,55));d.ellipse((72,220,260,407),fill=(221,220,204),outline=(91,107,108),width=5)
  d.ellipse((92,240,240,387),fill=(247,244,232),outline=(180,179,163),width=3)
  d.rounded_rectangle((367,125,453,222),radius=13,fill=(71,127,138));d.ellipse((372,117,448,140),fill=(42,60,61))
 elif k==4:
  for y in range(15,512,85):
   d.line((0,y,512,y),fill=(74,47,24),width=3)
   for i in range(10):
    yy=y+rng.randrange(10,72);d.arc((-100,yy,600,yy+18),180,360,fill=(120,76,39),width=1)
 elif k==5:
  for x in [12,175,338]:
   d.rectangle((x,40,x+155,446),outline=(101,68,43),width=9)
   for y in [54,187,318]:
    for xx in range(x+15,x+141,17):
     height=rng.randrange(60,113);col=(rng.randrange(80,200),rng.randrange(65,170),rng.randrange(50,160));d.rectangle((xx,y+120-height,xx+14,y+120),fill=col)
    d.rectangle((x+8,y+121,x+147,y+130),fill=(94,64,43))
 elif k==6:
  for i in range(12):
   x=i*46;h=rng.randrange(65,250);d.rectangle((x,350-h,x+36,380),fill=(65+i*4,81+i*3,100+i*3))
   for y in range(360-h,359,24):
    for xx in (x+8,x+22):d.rectangle((xx,y,xx+5,y+9),fill=(209,180,114))
  d.polygon([(0,512),(175,360),(335,360),(512,512)],fill=(85,93,103))
  for i in range(30):
   x,y=rng.randrange(512),rng.randrange(512);d.line((x,y,x-6,y+15),fill=(145,166,177))
 elif k==7:
  for i in range(45):
   x=rng.randrange(512);y=rng.randrange(210,500);h=rng.randint(30,100);col=rng.choice([(210,151,80),(202,99,122),(189,186,71),(228,204,162)])
   d.line((x,y,x,y-h),fill=(45,93,55),width=4);d.ellipse((x-12,y-h-12,x+12,y-h+12),fill=col)
 elif k==8:
  for y in [170,342]:
   d.rectangle((24,y,486,y+9),fill=(76,94,98))
   for x in [45,137,229,321,413]:
    h=rng.randrange(65,115);d.rounded_rectangle((x,y-h,x+48,y),radius=5,fill=rng.choice([(185,102,82),(91,128,144),(218,170,82),(124,147,102)]))
 elif k==9:
  for x,y,r,col in [(110,110,92,(104,142,182)),(392,180,103,(218,161,100)),(248,395,90,(137,173,144))]:d.ellipse((x-r,y-r,x+r,y+r),fill=col)
  for x in range(10,512,40):d.line((x,0,x,512),fill=(197,208,209),width=1)
 return im,theme
def generate():
 cases=[]
 for i in range(20):
  k=i//2;clean,theme=scene(k,20261228+i);source=clean.copy();d=ImageDraw.Draw(source);mask=Image.new('L',(S,S),0);m=ImageDraw.Draw(mask)
  mode=i%5
  # varied shapes, locations and sizes. Exact clean version known for evaluation only.
  x=94+(i*47)%180;y=96+(i*53)%200;w=86+(i*17)%80;h=42+(i*13)%70
  box=(x,y,x+w,y+h)
  if mode==0:
   d.rounded_rectangle(box,radius=10,fill=(242,231,194),outline=(63,68,62),width=3);d.text((x+8,y+10),'TEST',font=font(18),fill=(64,73,65));m.rounded_rectangle((x-6,y-6,x+w+6,y+h+6),radius=10,fill=255);target='Remove synthetic test label'
  elif mode==1:
   d.ellipse(box,fill=(196,56,49),outline=(94,32,30),width=4);m.ellipse((x-6,y-6,x+w+6,y+h+6),fill=255);target='Remove red elliptical obstruction'
  elif mode==2:
   d.rectangle(box,fill=(46,55,65));m.rectangle((x-6,y-6,x+w+6,y+h+6),fill=255);target='Remove rectangular occluder'
  elif mode==3:
   points=[(x,y),(x+w//3,y+h),(x+w//2,y+5),(x+w,y+h)]
   d.line(points,fill=(252,247,220),width=13,joint='curve');m.line(points,fill=255,width=25,joint='curve')
   for a,b in points:m.ellipse((a-12,b-12,a+12,b+12),fill=255)
   target='Remove synthetic scratch'
  else:
   points=[(x+w//2,y),(x+w,y+h),(x,y+h)]
   d.polygon(points,fill=(242,193,54),outline=(119,87,27));m.polygon([(x+w//2,y-9),(x+w+10,y+h+8),(x-10,y+h+8)],fill=255);target='Remove yellow triangle obstruction'
  cid=f'M{i+1:02}';p=ROOT/'cases'/cid;p.mkdir(parents=True,exist_ok=True)
  for im,name in [(source,'source.png'),(mask,'mask.png'),(clean,'clean_eval.png')]:im.save(p/name)
  delta=np.any(np.asarray(source)!=np.asarray(clean),axis=2);binary=np.asarray(mask)>0;assert np.all(~delta|binary)
  cases.append(dict(id=cid,scene=theme,task=target,mask_description='White pixels are to be inpainted, black pixels retained',seed=42,width=512,height=512,source_sha256=sha(p/'source.png'),mask_sha256=sha(p/'mask.png'),clean_eval_sha256=sha(p/'clean_eval.png'),mask_fraction=float(binary.mean()),source=f'cases/{cid}/source.png',mask=f'cases/{cid}/mask.png',clean_eval=f'cases/{cid}/clean_eval.png'))
 (ROOT/'cases.json').write_text(json.dumps(cases,indent=2));print(len(cases),'verified synthetic fixtures')
if __name__=='__main__':generate()
