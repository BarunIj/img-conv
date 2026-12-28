from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,zipfile,random
root=Path(__file__).resolve().parent;out=root/'evidence';(out/'inputs').mkdir(parents=True,exist_ok=True);(out/'masks').mkdir(exist_ok=True)
def sha(p):return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def font(size):return ImageFont.truetype(str(root/'model/meanflow/fonts/AlibabaPuHuiTi-3-55-Regular.ttf'),size)
# Historical matched exact archive: original input and actual output PNGs are retained, not rerendered.
prior=root.parent/'pixtext-recovery'
a=zipfile.ZipFile(prior/'PixText_CPU_evidence.zip');b=zipfile.ZipFile(prior/'PixText_Teacher_CPU_evidence.zip')
ra=json.loads(a.read('PixText_CPU_report.json'));rb=json.loads(b.read('PixText_Teacher_CPU_report.json'))
assert a.read('PixText_input.png')==b.read('PixText_input.png')
(out/'inputs/E01.png').write_bytes(a.read('PixText_input.png'));assert sha(out/'inputs/E01.png')==ra['files_sha256']['PixText_input.png']
cases=[{'id':'E01','input':'inputs/E01.png','old_text':'A7X-25','new_text':'A7X-29','prompt':ra['historical_task_description'],'bbox':ra['bbox'],'controls':['EQUIPMENT ID','Reference A7X-25'],'fixture':'prior exact matched synthetic equipment label','seed':42,'sample_id':'T02','source_sha256':sha(out/'inputs/E01.png'),'historical':True}]
for variant,z,r,name in [('meanflow',a,ra,'PixText_CPU_output.png'),('teacher',b,rb,'PixText_Teacher_CPU_output.png')]:
 d=out/variant/'E01';d.mkdir(parents=True,exist_ok=True);(d/'output.png').write_bytes(z.read(name));assert sha(d/'output.png')==r['files_sha256'][name]
 r.update(case_id='E01',historical=True,input_sha256=cases[0]['source_sha256'],output_sha256=sha(d/'output.png'),status='generated')
 (d/'result.json').write_text(json.dumps(r,indent=2))
# distinct synthetic signage, ordinary props; same 512x320 source across variants.
spec=[
('CAFE MENU','Espresso','Mocha','$3.50','Freshly brewed',24),
('BOOK SHOP','OPEN','CLOSED','HOURS 09-18','FICTION AND ARTS',30),
('PLANT POT','BASIL','MINT','Herb garden','Water gently',28),
('BEVERAGE LABEL','LEMON','PEACH','SPARKLING','250 mL',28),
('GALLERY SIGN','ROOM 2','ROOM 4','EXHIBITION','East wing',26),
('BUS STOP','LINE 5','LINE 8','Local route','Every 15 min',25),
('SAMPLE TIMER','08:30','08:45','Workshop timer','DEMO ONLY',24),
('BAKERY MENU','$4.20','$4.80','Chocolate cake','Daily special',24),
('TRAVEL POSTER','OCEAN','FOREST','VISIT THE COAST','Art print',28),
('MUSEUM LABEL','BLUE','GREEN','Ceramic collection','Object study',27),
('WORKSHOP LABEL','R-017','R-019','TOOL BOX','Sample equipment',25),
('RECORD SLEEVE','SUNSET','SUNRISE','VOL. 01','Instrumental',27),
('TEA PACKAGE','JASMINE','OOLONG','LOOSE LEAF','50 grams',24),
('DESK NOTEPAD','MONDAY','FRIDAY','Weekly list','Keep notes here',24),
('TOY BOX','ROBOT','ROVER','PLAY SERIES','Ages 8+',28),
('LIBRARY SIGN','QUIET','SILENT','READING AREA','Books welcome',26),
('FICTION POSTER','NOVA','ORION','SCIENCE FAIR','Illustrated demo',30),
('JAR LABEL','SALT','SUGAR','PANTRY','Store dry',29),
('ART STUDIO','MIX 03','MIX 07','COLOR STUDY','Test swatch',24)]
pal=[((246,231,204),(58,80,70),(28,54,45)),((224,236,250),(32,64,102),(21,39,65)),((248,225,230),(115,53,80),(73,29,46)),((236,233,213),(95,77,44),(37,42,32)),((228,241,231),(50,97,81),(29,52,45))]
for i,(title,old,new,ctl1,ctl2,size) in enumerate(spec,2):
 id=f'E{i:02}';bg,accent,ink=pal[(i-2)%len(pal)]
 im=Image.new('RGB',(512,320),bg);d=ImageDraw.Draw(im)
 # Slight paper variation and decorative geometry, not real document.
 rng=random.Random(100+i)
 for n in range(1400):
  x=rng.randrange(512);y=rng.randrange(320);delta=rng.choice([-3,-2,2,3]);d.point((x,y),fill=tuple(max(0,min(255,c+delta)) for c in bg))
 d.rounded_rectangle((18,18,494,302),radius=18,outline=accent,width=3)
 d.rectangle((36,38,476,80),fill=accent);d.text((46,45),title,fill='white',font=font(22))
 y=115+(i%3)*9;x=43+(i%2)*20
 d.text((x,y),old,fill=ink,font=font(size))
 a=d.textbbox((x,y),old,font=font(size));b=d.textbbox((x,y),new,font=font(size))
 bbox=[min(a[0],b[0])-7,min(a[1],b[1])-7,max(a[2],b[2])+7,max(a[3],b[3])+7]
 d.line((34,190,478,190),fill=accent,width=2)
 d.text((43,213),ctl1,fill=ink,font=font(16));d.text((43,243),ctl2,fill=ink,font=font(16))
 # Icon at right separated from target.
 d.ellipse((354,101,435,182),outline=accent,width=3);d.polygon([(364,164),(394,110),(426,164)],fill=accent)
 path=out/'inputs'/f'{id}.png';im.save(path)
 cases.append({'id':id,'input':f'inputs/{id}.png','old_text':old,'new_text':new,'prompt':f'Replace only the exact text "{old}" with "{new}". Preserve all remaining text, color, style and layout.','bbox':bbox,'controls':[title,ctl1,ctl2],'fixture':'synthetic '+title.lower(),'seed':42,'sample_id':id,'source_sha256':sha(path),'historical':False,'target_font_size':size})
for c in cases:
 mask=Image.new('L',(512,320),0);ImageDraw.Draw(mask).rectangle((c['bbox'][0],c['bbox'][1],c['bbox'][2]-1,c['bbox'][3]-1),fill=255);mp=out/'masks'/f'{c["id"]}.png';mask.save(mp);c['mask']=f'masks/{c["id"]}.png';c['mask_sha256']=sha(mp)
(out/'cases.json').write_text(json.dumps(cases,indent=2))
print('Created exact 20 matched fixtures, historical pair retained.')
