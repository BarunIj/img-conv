"""Deterministic synthetic garment product illustrations for local VTON benchmark."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, hashlib, json, pathlib, shutil
root=pathlib.Path(__file__).resolve().parent
fixtures=root/'fixtures'; fixtures.mkdir(exist_ok=True)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
source=root/'prior'
original=json.loads((source/'FASHN_CPU_report.json').read_text())
for f,h in original['files_sha256'].items(): assert sha(source/f)==h,(f,sha(source/f))
people={'P01':source/'person_input.png','P02':source/'garment_input.png'}
for k,p in people.items(): shutil.copyfile(p,fixtures/f'{k}.png')
assert sha(fixtures/'P01.png')==original['files_sha256']['person_input.png']
assert sha(fixtures/'P02.png')==original['files_sha256']['garment_input.png']
S=640
Y,X=np.indices((S,S))
def maskpoly(points):
 m=Image.new('L',(S,S));ImageDraw.Draw(m).polygon(points,fill=255);return m
def topmask(style):
 if style in ('long','hoodie','jacket'):
  p=[(260,100),(215,105),(153,141),(116,190),(60,452),(137,470),(195,272),(192,550),(448,550),(445,272),(503,470),(580,452),(524,190),(487,141),(425,105),(380,100)]
 elif style=='tank':
  p=[(270,100),(217,100),(181,123),(175,190),(202,235),(193,550),(447,550),(438,235),(465,190),(459,123),(423,100),(370,100)]
 else:
  p=[(260,100),(216,112),(156,132),(75,232),(143,300),(196,240),(190,550),(450,550),(444,240),(497,300),(565,232),(484,132),(424,112),(380,100)]
 m=maskpoly(p);d=ImageDraw.Draw(m)
 if style=='vneck': d.polygon([(256,95),(384,95),(320,178)],fill=0)
 elif style=='hoodie': d.ellipse((282,95,358,139),fill=0);d.rounded_rectangle((259,55,381,134),radius=45,fill=255);d.ellipse((282,80,358,132),fill=0)
 else: d.ellipse((263,70,377,143),fill=0)
 return m
def bottommask(style):
 if style=='shorts': return maskpoly([(194,120),(446,120),(465,345),(328,345),(320,290),(312,345),(175,345)])
 return maskpoly([(203,80),(437,80),(454,210),(460,556),(345,556),(322,258),(318,258),(295,556),(180,556),(186,210)])
def fullmask(style):
 return maskpoly([(260,55),(226,59),(178,92),(107,204),(163,238),(204,192),(204,290),(180,560),(293,560),(317,350),(323,350),(347,560),(460,560),(436,290),(436,192),(477,238),(533,204),(462,92),(414,59),(380,55),(363,80),(320,92),(277,80)])
def make_garment(gid,category,style,rgb,pattern='solid'):
 rng=np.random.default_rng(1000+int(gid[1:]))
 if category=='tops': m=topmask(style)
 elif category=='bottoms': m=bottommask(style)
 else: m=fullmask(style)
 mask=np.asarray(m)/255.
 # neutral background and soft contact shadow; cloth texture and fold ridges are deterministic synthetic illustration
 bg=np.array([237,236,233.]); canvas=np.empty((S,S,3),np.float32)
 canvas[:]=bg
 shadow=Image.new('L',(S,S)); shadow.paste(m,(4,7)); shadow=np.asarray(shadow.filter(ImageFilter.GaussianBlur(13)))/255
 canvas-=shadow[:,:,None]*18
 palette=np.broadcast_to(np.array(rgb,dtype=np.float32),(S,S,3)).copy()
 if pattern=='stripe':
  q=((Y//32)%2==0)&(Y>150)&(Y<505)
  palette[q]=np.array([230,224,211.])
 elif pattern=='checker':
  q=((X//29+Y//29)%2==0)
  palette[q]=np.array([240,231,208.])
 elif pattern=='pinstripe':
  q=(X%22<3)
  palette[q]=np.array([217,223,231.])
 elif pattern=='panel':
  q=(Y>265)&(Y<315)
  palette[q]=np.array([245,245,236.])
 elif pattern=='melange':
  palette+=rng.normal(0,4,(S,S,1))
 light=1.0+.06*np.sin(X*.066+Y*.013)+.045*np.cos(X*.057-Y*.01)+.04*np.cos(Y*.035)+.025*rng.standard_normal((S,S))
 light-=.09*((X-320)/310)**2
 cloth=np.clip(palette*light[:,:,None],0,255)
 canvas=canvas*(1-mask[:,:,None])+cloth*mask[:,:,None]
 img=Image.fromarray(np.clip(canvas,0,255).astype('uint8')); d=ImageDraw.Draw(img)
 seam=tuple(int(v*.70) for v in rgb); contrast=tuple(min(255,int(v*1.22)) for v in rgb)
 if category=='tops':
  d.line([(199,538),(441,538)],fill=seam,width=3)
  if style in ('long','hoodie','jacket'):
   d.line([(66,440),(139,456)],fill=seam,width=3);d.line([(501,456),(574,440)],fill=seam,width=3)
  elif style!='tank':
   d.line([(83,234),(143,289)],fill=seam,width=3);d.line([(497,289),(557,234)],fill=seam,width=3)
  if style in ('polo','button','jacket'):
   d.polygon([(265,103),(314,143),(290,174),(235,126)],fill=contrast)
   d.polygon([(375,103),(326,143),(350,174),(405,126)],fill=contrast)
   end=532 if style in ('button','jacket') else 245
   d.line((320,150,320,end), fill=seam,width=7)
   if style=='jacket': d.line((320,158,320,530),fill=(199,199,194),width=2)
   else:
    for yy in range(175,end,36):d.ellipse((315,yy,325,yy+10),fill=(231,228,215),outline=seam,width=1)
   if style=='button':
    d.rounded_rectangle((368,210,412,265),radius=3,outline=seam,width=3)
  elif style=='hoodie':
   d.line((288,128,279,233),fill=(221,221,214),width=3);d.line((352,128,361,233),fill=(221,221,214),width=3)
   d.polygon([(252,398),(388,398),(421,472),(219,472)],outline=seam,width=3)
  elif style=='vneck':d.line([(257,102),(320,177),(383,102)], fill=seam,width=4)
  else:d.arc((263,70,377,144),0,180,fill=seam,width=3)
 elif category=='bottoms':
  hem=341 if style=='shorts' else 548
  d.line((197,134 if style=='shorts' else 96,443,134 if style=='shorts' else 96),fill=seam,width=4)
  d.line((320,135,320,253 if style=='shorts' else 235),fill=seam,width=3)
  d.ellipse((315,139,325,149),fill=contrast,outline=seam,width=2)
  d.arc((199,137,253,200),-40,100,fill=seam,width=4)
  d.arc((387,137,441,200),80,220,fill=seam,width=4)
  d.line((183,hem,293,hem),fill=seam,width=4);d.line((347,hem,457,hem),fill=seam,width=4)
 else:
  d.line((205,284,435,284),fill=seam,width=5);d.line((320,100,320,288),fill=contrast,width=3)
  d.line((191,549,287,549),fill=seam,width=4);d.line((353,549,449,549),fill=seam,width=4)
  for x0 in (237,350):d.rounded_rectangle((x0,159,x0+53,213),radius=4,outline=seam,width=3)
 img.save(fixtures/(gid+'.png'))
garments={
'G01':('tops','tee',(167,37,35),'panel','Red short-sleeve T-shirt with a cream central panel'),
'G02':('tops','long',(28,91,97),'melange','Teal long-sleeve crewneck knit, mottled texture'),
'G03':('tops','button',(38,70,139),'pinstripe','Cobalt button-down pinstriped short-sleeve shirt with pocket'),
'G04':('tops','polo',(76,78,126),'stripe','Navy-and-cream striped polo, visible collar'),
'G05':('tops','hoodie',(104,124,92),'melange','Sage pullover hoodie with pouch pocket and drawstrings'),
'G06':('tops','vneck',(233,162,28),'solid','Mustard short-sleeve V-neck tee'),
'G07':('tops','jacket',(99,55,82),'solid','Burgundy long-sleeve zip-front jacket'),
'G08':('tops','tee',(43,107,139),'checker','Blue-and-cream checkerboard crewneck tee'),
'G09':('tops','tank',(48,112,69),'pinstripe','Forest-green sleeveless tank with fine pinstripes'),
'G10':('bottoms','pants',(35,54,100),'melange','Dark indigo denim-style long pants'),
'G11':('bottoms','pants',(116,92,62),'pinstripe','Tan lightweight pinstriped trousers'),
'G12':('bottoms','shorts',(31,106,111),'solid','Teal knee-length shorts with fly and pockets'),
'G13':('one-pieces','coverall',(35,91,88),'solid','Teal utility coverall with front closure and two breast pockets'),
'G14':('one-pieces','coverall',(117,76,50),'pinstripe','Rust-brown pinstriped full-body jumpsuit with front closure')}
for g,(cat,style,rgb,patt,desc) in garments.items():make_garment(g,cat,style,rgb,patt)

cases=[]
def add(p,g,category,phototype,desc,historical=False):
 a=fixtures/(p+'.png');b=fixtures/(g+'.png')
 cases.append({'id':f'V{len(cases)+1:02d}','person':a.name,'person_sha256':sha(a),'garment':b.name,'garment_sha256':sha(b),'category':category,'garment_photo_type':phototype,'task':f'Transfer {desc} from garment input onto the target person; preserve face, hair, pose, visible accessories, background and non-target clothing.','text_conditioning':False,'fixture_kind':'published official example pair' if phototype=='model' else 'deterministic synthetic flat-lay product illustration paired with official upstream example person','historical_prior_run':historical,'seed':42,'steps':20,'guidance_scale':1.5,'skip_cfg_last_n_steps':1,'segmentation_free':True})
add('P01','P02','tops','model','the black T-shirt with FASHN AI logo',True)
add('P02','P01','tops','model','the plain white short-sleeve T-shirt')
for g in ('G01','G02','G03','G04'):
 for p in ('P01','P02'):add(p,g,garments[g][0],'flat-lay',garments[g][-1])
for g in ('G05','G06','G07','G08','G09'):add('P02',g,garments[g][0],'flat-lay',garments[g][-1])
for g in ('G10','G11','G12','G13','G14'):add('P01',g,garments[g][0],'flat-lay',garments[g][-1])
assert len(cases)==20 and len(set((x['person_sha256'], x['garment_sha256'],x['category']) for x in cases))==20
(root/'cases.json').write_text(json.dumps(cases,indent=2)+'\n')
(root/'fixture_provenance.json').write_text(json.dumps({'official_source':'https://github.com/fashn-AI/fashn-vton-1.5/tree/194a30deb69ebf9acc445a13a8695a0d85aa16ea/examples/data','repo_license':'Apache-2.0; official sample images included in the repository at that pinned commit, no separate sample license located','P01':'model.webp decoded to RGB PNG; exact archived sample','P02':'garment.webp decoded to RGB PNG; exact archived sample, used as both target and garment photograph','synthetic_garments':'Original deterministic Python/Pillow/NumPy illustrations, not photographic data. No real people or brands incorporated into them.','limitations':'Two upstream model photos only, 14 synthetic garment illustrations. Not a comprehensive real-world fashion benchmark; vary garment category/color/style/pose within limited examples.','case_count':20,'files':{p.name:sha(p) for p in fixtures.glob('*.png')}},indent=2)+'\n')
print('20 exact fixtures:',len(cases),'; distinct source/garment files:',len(list(fixtures.glob('*.png'))))
