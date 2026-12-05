"""Deterministic Route B renderer. Python stdlib + Pillow; all stories in stories.py."""
from pathlib import Path
import hashlib
import json
import math
from PIL import Image, ImageDraw, ImageFont
from stories import CARDS, ALSO_TODAY, NUMBERS

ROOT = Path(__file__).resolve().parent
SCALE = 2
PAPER, INK, RED = '#F7F3E8', '#14213D', '#B42318'
SEA, LAND, OUTLINE = '#DCE8F2', '#9DB98A', '#567247'
im = Image.new('RGB', (2048, 2048), PAPER)
draw = ImageDraw.Draw(im)
REPORT = []
FONTS = {}
REGION_COLORS = {'PAKISTAN':'#B42318','USA':'#22577A','MARKETS':'#6A4C93',
 'LEBANON':'#AD6117','TUNISIA':'#347C65','INDIA':'#A65916',
 'VENEZUELA':'#256279','GAZA':'#B42318','CHINA':'#7D3C68',
 'NORWAY':'#22577A','HONG KONG':'#7D3C68','MADAGASCAR':'#347C65'}

def font(size, bold=False):
    key=(size,bold)
    if key not in FONTS:
        name='DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
        FONTS[key]=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/'+name, round(size*SCALE))
    return FONTS[key]

def rect(box,fill,outline=None,width=1):
    draw.rectangle(tuple(round(v*SCALE) for v in box),fill=fill,outline=outline,width=round(width*SCALE))

def line(points,fill,width=1):
    draw.line([(round(x*SCALE),round(y*SCALE)) for x,y in points],fill=fill,width=round(width*SCALE))

def text(value,box,size,bold=False,fill=INK,leading=None,max_lines=None,name=None):
    """Wrap by getlength; validate ink bounds and record every string. Never truncate."""
    x,y,w,h=box; f=font(size,bold); leading=leading or math.ceil(size*1.16)
    lines=[]
    for part in value.split('\n'):
        current=''
        for word in part.split():
            trial=(current+' '+word).strip()
            if current and f.getlength(trial)>w*SCALE:
                lines.append(current); current=word
            else:current=trial
        lines.append(current)
    widths=[f.getlength(s)/SCALE for s in lines]
    bottoms=[]
    for i,s in enumerate(lines):
        b=draw.textbbox((0,0),s,font=f,anchor='lt')
        bottoms.append(i*leading+(b[3]-b[1])/SCALE)
    fits=all(v<=w+0.01 for v in widths) and max(bottoms,default=0)<=h+0.01 and (max_lines is None or len(lines)<=max_lines)
    REPORT.append(dict(name=name or value,text=value,box=box,font_px=size,lines=len(lines),fit=fits,width_px=round(max(widths,default=0),2),ink_height_px=round(max(bottoms,default=0),2)))
    if not fits:
        raise ValueError('TEXT OVERFLOW: '+json.dumps(REPORT[-1],ensure_ascii=False))
    for i,s in enumerate(lines):
        draw.text((round(x*SCALE),round((y+i*leading)*SCALE)),s,font=f,fill=fill,anchor='lt')

def circle(x,y,r,fill):
    draw.ellipse(((x-r)*SCALE,(y-r)*SCALE,(x+r)*SCALE,(y+r)*SCALE),fill=fill)

def number(n,x,y):
    circle(x,y,11,RED)
    s=str(n);f=font(12,True);w=f.getlength(s)/SCALE
    text(s,(x-w/2,y-5, w+0.2,12),12,True,'#FFFFFF',name='pin/card number '+s)

# Header: date stays at 44px, counts occupy the right-hand column.
rect((0,0,1024,104),INK)
text('THE WORLD IN ONE PICTURE',(16,12,590,32),30,True,'#FFFFFF',max_lines=1)
tag='make.fun daily news image'
text(tag,(1008-font(12.5).getlength(tag)/SCALE,16,220,18),12.5,False,'#FFFFFF',max_lines=1)
text('SATURDAY 5 DECEMBER 2026',(16,53,738,46),44,True,'#FFFFFF',max_lines=1)
for label,top in [('12 BIG STORIES + 8 MORE',53),('•  20 STORIES, 10 REGIONS',78)]:
    width=font(15,True).getlength(label)/SCALE
    text(label,(1008-width,top,width+0.1,18),15,True,'#FFFFFF',max_lines=1)

# Map: coarse original polygons, no country borders.
rect((8,112,1016,396),SEA)
text('THE MAP OF THE DAY',(20,120,500,29),26,True)
text("Where today's news happened — numbers match the cards below",(20,152,970,20),15)

def project(lon,lat):return (24+(lon+180)/360*976,181+(85-lat)/145*190)
continents={
'North America':[(-168,70),(-145,71),(-128,60),(-125,49),(-117,32),(-105,23),(-90,18),(-84,10),(-77,8),(-82,23),(-66,45),(-54,52),(-60,62),(-93,74),(-120,72)],
'Greenland':[(-72,60),(-48,60),(-22,76),(-42,83),(-61,79)],
'South America':[(-81,12),(-66,12),(-50,3),(-35,-6),(-43,-23),(-54,-38),(-69,-55),(-77,-29),(-80,-7)],
'Europe':[(-11,36),(-10,44),(-4,49),(5,53),(5,60),(15,72),(30,70),(41,57),(40,46),(30,40),(22,36),(13,37),(3,42)],
'Africa':[(-17,35),(12,37),(28,32),(35,31),(42,16),(51,11),(43,-13),(33,-34),(18,-35),(10,-5),(-7,5),(-17,21)],
'Asia':[(26,40),(35,48),(40,64),(70,75),(110,72),(145,65),(180,65),(168,52),(143,47),(132,35),(120,22),(109,19),(105,4),(99,7),(91,22),(81,7),(72,14),(66,25),(51,12),(43,13),(35,31)],
'Australia':[(113,-22),(130,-11),(143,-13),(153,-27),(145,-39),(131,-34),(115,-35)],
'Madagascar':[(45,-12),(50,-14),(50,-21),(46,-27),(44,-21)],
'Japan':[(130,31),(135,34),(143,45),(145,43),(139,34)],
'Britain':[(-7,50),(-2,50),(0,58),(-4,59)],
}
for poly in continents.values():
    pts=[tuple(round(v*SCALE) for v in project(*p)) for p in poly]
    draw.polygon(pts,fill=LAND,outline=OUTLINE,width=SCALE)
# Crowded eastern Mediterranean badges use short leaders; badge centres stay on land.
pin_offsets={4:(10,-15),8:(-8,13)}
label_positions={1:('Pakistan',660,281),2:('Texas',185,264),5:('Tunisia',479,270),
6:('India',731,278),7:('Venezuela',269,302),9:('Beijing',843,223),
10:('Oslo',557,201),11:('Hong Kong',840,270),12:('Madagascar',652,329)}
pin_checks=[]
for c in CARDS:
    if not c['pin']:continue
    n=c['id'];p=c['pin'];ax,ay=project(p['lon'],p['lat']);dx,dy=pin_offsets.get(n,(0,0));x,y=ax+dx,ay+dy
    land_rgb=tuple(bytes.fromhex(LAND[1:]))
    outline_rgb=tuple(bytes.fromhex(OUTLINE[1:]))
    on_land=im.getpixel((round(x*SCALE),round(y*SCALE))) in (land_rgb,outline_rgb)
    assert on_land, f'Pin {n} centre is not on land'
    for other in pin_checks:
        assert math.hypot(x-other['x'],y-other['y'])>22, f'Pins {n} and {other["id"]} overlap'
    pin_checks.append(dict(id=n,x=x,y=y,on_land=on_land,leader=bool(dx or dy)))
    if dx or dy:line([(ax,ay),(x,y)],RED,1)
    number(n,x,y)
    if n in label_positions:
        label,lx,ly=label_positions[n]
        text(label,(lx,ly,140,17),14,max_lines=1)
text('3 BITCOIN — no place: a market, not a location',(624,376,380,17),14,max_lines=1)

for index,c in enumerate(CARDS):
    col=index%3; row=index//3;x=8+col*336;y=404+row*100
    rect((x,y,x+328,y+92),'#FFFFFF')
    rect((x,y,x+328,y+3),REGION_COLORS[c['region']])
    number(c['id'],x+18,y+16)
    text(c['region']+'  •  '+c['topic'],(x+34,y+8,286,20),17,True,max_lines=1,name=f"card {c['id']} region/topic")
    text(c['display_headline'],(x+8,y+31,312,24),20,True,max_lines=1,name=f"card {c['id']} title")
    text(c['display_body'],(x+8,y+55,312,17),14.5,max_lines=1,name=f"card {c['id']} body")
    text(c['display_why'],(x+8,y+73,223,18),14.5,max_lines=1,name=f"card {c['id']} WHY")
    chip=c['label'];cw=font(12,True).getlength(chip)/SCALE+8
    rect((x+324-cw,y+76,x+324,y+91), '#E7EDF3' if chip=='OFFICIAL' else '#F1EBE0')
    text(chip,(x+328-cw,y+78,cw-8,13),12,True,max_lines=1,name=f"card {c['id']} source chip")

rect((8,812,1016,856),INK)
text('THE DAY\nIN NUMBERS',(18,821,127,31),14,True,'#FFFFFF',leading=16,max_lines=2)
positions=[dict(x=152,w=241,caption='Bitcoin • Friday'),dict(x=395,w=159,caption='Since 1961'),dict(x=565,w=139,caption='India quota • 2029'),dict(x=713,w=99,caption='Tunisia deaths'),dict(x=829,w=176,caption='Rajya Sabha vote')]
for n,pos in zip(NUMBERS,positions):
    text(n['number'],(pos['x'],815,pos['w'],26),26,True,'#FFFFFF',max_lines=1)
    text(pos['caption'],(pos['x'],842,pos['w'],14),12.5,False,'#FFFFFF',max_lines=1)

text('ALSO TODAY',(16,866,300,24),20,True)
for i,item in enumerate(ALSO_TODAY):
    col=i//4;row=i%4
    text('• '+item['display'],(16+col*504,893+row*15,490,16),15,max_lines=1,name='also '+item['id'])

footer1="SOURCES: Reuters • Al Jazeera • WSJ • Barron's • NY Post • USA Today • CNN • NPR/AP • The Hindu BusinessLine • Cricbuzz • The Hindu — Built 5 Dec 2026 from overnight + morning reports."
footer2="CLAIM = one side's unproven assertion. DATE CHECK: Sarov fire (4 Dec) and the 2 Dec NSA warning are NOT in this picture — they are yesterday's news."
footer3='OFFICIAL = govt/court/company statement • REPORTED = newsroom reporting • SOURCES = several outlets.'
text(footer1,(16,960,992,26),12.5,leading=13,max_lines=2)
text(footer2,(16,986,992,26),12.5,leading=13,max_lines=2)
text(footer3,(16,1012,992,12),11.5,max_lines=1)

im=im.resize((1024,1024),Image.Resampling.LANCZOS)
path=ROOT/'entry.png'
im.save(path,format='PNG',optimize=True,compress_level=9)
data=path.read_bytes()
assert len(data)<=1048576, 'PNG exceeds 1 MiB'
result=dict(canvas=list(im.size),file_bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),text_checks=REPORT,pin_checks=pin_checks)
(ROOT/'render-report.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('text_checks','pin_checks')},ensure_ascii=False))
for r in REPORT:
    print(('FIT' if r['fit'] else 'FAIL')+' | '+r['name']+' | '+repr(r['text']))
