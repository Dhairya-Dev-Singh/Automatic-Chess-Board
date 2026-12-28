"""Check the KiCad exports and derive the square map and fitted quantities."""
import csv,zipfile
from pathlib import Path
from collections import defaultdict
base=Path(__file__).resolve().parent.parent
def rows(file):
 with (base/file).open() as f:return list(csv.DictReader(f))
def save(file,header,items):
 with (base/file).open('w') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(header.split());w.writerows(items)
def pins(board):
 return {(r['Reference'],int(r['Pin'])):r['Net'] for r in rows(board+'/Pins.csv')}
b=pins('Bridge')
m=pins('Matrix')
bom=[]
for design,count in [('Bridge',1),('Matrix',4)]:
 root=base/design
 for check in ['0 DRC violations','0 unconnected pads','0 Footprint errors']:
  assert check in (root/'DRC.txt').read_text()
 assert 'ERC messages: 0' in (root/'ERC.txt').read_text()
 with zipfile.ZipFile(root/(design+'-review.zip')) as archive:
  assert not archive.testzip()
  for layer in ['F_Cu.gtl','B_Cu.gbl','In1_Cu.g1','In2_Cu.g2','F_Mask.gts','B_Mask.gbs','F_Paste.gtp','B_Paste.gbp','F_Silkscreen.gto','B_Silkscreen.gbo','Edge_Cuts.gm1','PTH.drl','NPTH.drl','job.gbrjob']:
   data=archive.read(design+'-'+layer)
   assert data.strip()
   if layer.endswith('drl'):assert b'M30' in data and b'X' in data
   elif layer!='job.gbrjob':assert b'M02*' in data
 parts=defaultdict(list)
 for row in rows(design+'/Parts.csv'):
  if row['Reference'].startswith('TP'):continue
  val=row['Value']
  footprint=row['Footprint']
  if row['Reference'] in ['A1','A2']:
   val='2 strips of 1x08 female per driver'
  parts[val,footprint].append(row['Reference'])
 for (v,f),refs in parts.items():bom.append([design,' '.join(refs),v,f,len(refs),len(refs)*count])
 print(design,'checks and manufacturing archive OK')
save('Board-BOM.csv','Board References Part Footprint Per_PCB Full_Set',bom)
pos={r['Ref']:(float(r['PosX']),-float(r['PosY'])) for r in rows('Matrix/Positions.csv')}
mapped=[]
for q,key in enumerate('ABCD'):
 conn='J'+str(6+q)
 rot=q>=2
 sense=(36,39,34,35)[q]
 assert b['J1',3+q]==b[conn,8]=='RD_'+key
 for i in range(1,8):assert b[conn,i]==m['TP'+str(i),1]
 assert b[conn,9]==b['R'+str(q+3),2]=='DI_'+key
 assert b[conn,10]==(b['TP1',1] if q==3 else b['R'+str(q+4),1])=='DO_'+key
 for ch in range(16):
  row,col=divmod(ch,4)
  x=(4 if key in 'BC' else 0)+(3-col if rot else col)
  y=(4 if rot else 0)+(3-row if rot else row)
  square=chr(97+x)+str(8-y)
  led=4*row+(col if row%2 else 3-col)
  hall='U'+str(1+ch)
  pixel='D'+str(1+led)
  assert pos[hall]==(24.75+50*col,24.75+50*row)
  assert pos[pixel]==(pos[hall][0]+5,pos[hall][1])
  assert m[hall,2]==m['U17',9-ch if ch<8 else 31-ch]=='H%02d'%ch
  assert m[pixel,3]==('DIN' if led==0 else 'PX%02d'%led)
  assert m[pixel,1]==('DOUT' if led==15 else 'PX%02d'%(led+1))
  mapped.append([square,key,conn,180 if rot else 0,sense,ch,format(ch,'04b'),hall,pixel,16*q+led,50*x-175,175-50*y])
assert len(set(r[0] for r in mapped))==64
assert sorted(r[9] for r in mapped)==list(range(64))
save('Squares.csv','Square Tile Connector Rotation_deg Sense_GPIO Channel S3_S2_S1_S0 Sensor LED Pixel_index X_mm Y_mm',sorted(mapped))
print('64 distinct squares, 64 LED indices. Placement, mux, LED chain and harness checks passed.')
