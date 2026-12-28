"""Make a scalable harness and placement sheet directly from the checked map."""
from pathlib import Path
import csv
base=Path(__file__).resolve().parent.parent
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="1140" viewBox="0 0 1560 1140" role="img"><title>Gambit Rev A board interconnects and square assignments</title>']
def box(x,y,w,h,fill,r=0):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')
def t(x,y,label,size=18,c='#153c3b',weight=500,a='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Helvetica,Arial,sans-serif" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{a}">{label}</text>')
def line(x,y,u,v,col='#539489',w=3):
 s.append(f'<path d="M{x} {y} L{u} {v}" stroke="{col}" stroke-width="{w}" fill="none"/>')
pine='#184845';cream='#f8f6ed';teal='#166e66';gold='#edbe67';slate='#4c6460'
box(0,0,1560,1140,cream)
box(0,0,1560,115,pine)
t(55,49,'G A M B I T     /     E L E C T R O N I C S',16,gold,700)
t(52,90,'Wiring and square assignments',34,cream,700)
t(1503,73,'REV A     •     PROTOTYPE     /     01',19,cream,700,'end')
t(54,169,'01    Bridge connections',26,pine,700)
t(853,169,'02    Four Matrix tiles',26,pine,700)
t(54,205,'Numbers follow the PCB pads. Check the mating plug from its wire side.',18,slate)
t(853,205,'Viewed from White   •   50 mm pitch   •   components facing up',18,slate)
box(56,243,225,553,pine,13)
t(77,278,'BRIDGE',23,cream,700)
t(77,304,'ESP32  /  38 pins',17,gold)
for i,(id,name,target,detail) in enumerate([
 ('USB','DevKit','Raspberry Pi 5','USB serial and DevKit power'),
 ('J13','+5 V','Regulated 5 V  /  fused','1 positive    2 ground'),
 ('J14','VM','12 V  /  fuse and disconnect','1 positive    2 ground'),
 ('J10  J11','A  B','NEMA 17 motors','1–2 winding 1    3–4 winding 2'),
 ('J12','MAG','Electromagnet','1 VM positive    2 switched return'),
 ('J3  J4','X  Y','Home switches','1 signal    2 ground    •    dry contact'),
 ('J5','I²C','Auxiliary 3.3 V bus','1 logic supply    2 SDA    3 SCL    4 ground'),
 ('J6–J9','A–D','Four 10-wire looms','J6 → A     J7 → B     J8 → C     J9 → D')]):
 y=350+i*59
 t(77,y+6,id,18,cream,700)
 t(261,y+6,name,17,gold,500,'end')
 col=['#657c94','#c08322','#b65439',teal,teal,teal,teal,teal][i]
 line(281,y,345,y,col,4)
 box(337,y-5,10,10,col,5)
 t(362,y-2,target,20,pine,700);t(362,y+21,detail,17,slate)
grid={}
with (base/'Squares.csv').open() as f:
 for r in csv.DictReader(f):grid[r['Square']]=r
for i,k in enumerate('ABCD'):
 x=862+326*(i in [1,2]);y=287+266*(i>=2)
 box(x-2,y-2,308,252,pine,4)
 yy=y-38 if i<2 else y+293
 t(x+152,yy,f'{k}   /   J{6+i}     •     {0 if i<2 else 180}°',18,pine,700,'middle')
 for j in range(10):box(x+85+14*j,y-20 if i<2 else y+253,9,15,'#d2a044',1)
 for u in range(4):
  for v in range(4):
   a=x+76*u;b=y+62*v
   square=chr(97+u+4*(i in [1,2]))+str(8-v-4*(i>=2))
   p=grid[square]
   assert p['Tile']==k
   dark=(u+v)%2
   box(a,b,75.5,61.5,'#407166' if dark else '#e8e0c9')
   t(a+38,b+25,square,19,cream if dark else pine,700,'middle')
   t(a+38,b+47,"%02d / %02d"%(int(p['Channel']),int(p['Pixel_index'])),15,cream if dark else pine,500,'middle')
t(1176,889,'Below each square     •     Hall channel  /  global pixel index',17,slate,500,'middle')
t(56,859,'03    Tile looms',26,pine,700)
t(56,890,'JST PH pin n goes to TPn on each tile. Gold bars indicate the pad edge.',17,slate)
for i,net in enumerate(['5 V','GND','3V3','S0','S1','S2','S3','SENSE','DATA IN','DATA OUT']):
 x=56+146*i
 box(x,924,138,84,['#975225','#324b50','#475974'] [i] if i<3 else pine,6)
 t(x+69,953,'TP'+str(i+1),16,gold,700,'middle')
 t(x+69,985,net,19,cream,700,'middle')
t(56,1057,'Hall outputs are active low. Read A, B, C and D together for each address. LED data returns to Bridge between tiles.',20,pine,600)
t(56,1096,'Use common ground. Keep the Pi supply separate from J13. Verify module pinouts and load ratings before applying power.',18,slate)
s.append('</svg>')
(base/'Wiring.svg').write_text('\n'.join(s)+'\n')
