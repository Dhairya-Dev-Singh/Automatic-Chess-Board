"""Generate the two KiCad 10 designs. Run with KiCad's Python (pcbnew)."""
import sys,os,uuid,json,math,re,subprocess,csv
from pathlib import Path
import pcbnew as k
base=Path(__file__).resolve().parent.parent
lib=Path(os.getenv('KICAD10_FOOTPRINT_DIR','/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints'))
unit=k.FromMM
def vec(x,y):return k.VECTOR2I(unit(x),unit(y))
def uid(n):return str(uuid.uuid5(uuid.NAMESPACE_URL,project+'/'+str(n)))
def init(name,w,h):
 global project,W,H,root,board,comps,netids,schtext,rootid
 project,W,H=name,w,h
 root=base/name
 root.mkdir(exist_ok=True)
 os.chdir(root)
 rootid=uid('sheet')
 board=k.BOARD()
 board.SetCopperLayerCount(4)
 comps=[];netids={};schtext=[]
 for x,y,x2,y2 in [(0,0,w,0),(0,0,0,h),(w,0,w,h),(0,h,w,h)]:
  line(x,y,x2,y2,.05,k.Edge_Cuts)
 cfg=json.loads((lib.parent/'template/kicad.kicad_pro').read_text())
 cfg['meta']['filename']=name+'.kicad_pro'
 cfg['board']['design_settings']['rules']={'min_clearance':.18,'min_track_width':.16,'min_via_diameter':.6,'min_through_hole_diameter':.3,'min_hole_clearance':.2,'min_copper_edge_clearance':.4}
 cfg['net_settings']['classes']=[dict(name='Default',clearance=.18,track_width=.2,via_diameter=.6,via_drill=.3)]
 Path(name+'.kicad_pro').write_text(json.dumps(cfg,indent=2)+'\n')
def line(x,y,u,v,t=.16,layer=k.F_SilkS):
 a=k.PCB_SHAPE(board);a.SetShape(k.SHAPE_T_SEGMENT);a.SetLayer(layer);a.SetStart(vec(x,y));a.SetEnd(vec(u,v));a.SetWidth(unit(t));board.Add(a)
def text(s,x,y,size=1,back=False):
 a=k.PCB_TEXT(board);a.SetText(s);a.SetPosition(vec(x,y));a.SetLayer(k.B_SilkS if back else k.F_SilkS);a.SetMirrored(back);a.SetTextSize(vec(size,size));a.SetTextThickness(unit(max(.13,size*.16)));board.Add(a)
def net(n):
 if n not in netids:
  a=k.NETINFO_ITEM(board,'/'+n)
  board.Add(a);netids[n]=a
 return netids[n]
def part(ref,val,fp,x,y,ns,sx,sy,names=None,angle=0,types=None):
 ns=ns.split() if isinstance(ns,str) else ns
 names=names.split() if names else [str(i+1) for i in range(len(ns))]
 assert len(ns)==len(names),(ref,ns,names)
 l,m=fp.split(':')
 a=k.FootprintLoad(str(lib/(l+'.pretty')),m)
 assert a,fp
 a.SetFPID(k.LIB_ID(l,m))
 a.SetAttributes(a.GetAttributes() & ~k.FP_EXCLUDE_FROM_BOM);a.SetReference(ref);a.SetValue(val);a.SetPosition(vec(x,y));a.SetOrientationDegrees(angle)
 a.Reference().SetVisible(False);a.Value().SetVisible(False)
 if fp.startswith('Module:Pololu'):
  a.Models().clear()
  for offset in (0,12.7):
   model=k.FP_3DMODEL()
   model.m_Filename='${KICAD10_3DMODEL_DIR}/Connector_PinSocket_2.54mm.3dshapes/PinSocket_1x08_P2.54mm_Vertical.step'
   model.m_Offset.x=offset
   a.Models().push_back(model)
 if fp.startswith('LED_SMD:'):
  a.Models()[0].m_Filename='${KIPRJMOD}/LED2020.step'
 a.SetPath(k.KIID_PATH('/'+rootid+'/'+uid(ref)))
 board.Add(a)
 for pad in a.Pads():
  if not pad.GetNumber():continue
  n=ns[int(pad.GetNumber())-1]
  if n!='-':pad.SetNet(net(n))
  else:
   num=pad.GetNumber()
   nc='unconnected-('+ref+'-'+names[int(num)-1]+'-Pad'+num+')'
   item=k.NETINFO_ITEM(board,nc);board.Add(item);pad.SetNet(item)
 comps.append((ref,val,fp,ns,names,sx,sy,types or {}))
 return a
def mounting(dx,dy):
 for i,(x,y) in enumerate([(dx,dy),(W-dx,dy),(dx,H-dy),(W-dx,H-dy)]):
  a=k.FootprintLoad(str(lib/'MountingHole.pretty'),'MountingHole_3.2mm_M3')
  a.SetFPID(k.LIB_ID('MountingHole','MountingHole_3.2mm_M3'))
  a.SetPosition(vec(x,y));a.Reference().SetVisible(False);a.Value().SetVisible(False);a.SetReference('H'+str(i+1))
  a.SetAttributes(a.GetAttributes()|k.FP_BOARD_ONLY|k.FP_EXCLUDE_FROM_BOM|k.FP_EXCLUDE_FROM_POS_FILES);board.Add(a)
  for pad in a.Pads():pad.SetLocalClearance(unit(1.5))
def cap(i,x,y,sx,sy,n='5V',v='100n',angle=0):
 part('C'+str(i),v,'Capacitor_SMD:C_0603_1608Metric' if v=='100n' else 'Capacitor_SMD:C_0805_2012Metric',x,y,[n,'GND'],sx,sy,angle=angle)
def res(i,x,y,sx,sy,a,b,v='10k',angle=0):
 part('R'+str(i),v,'Resistor_SMD:R_0603_1608Metric',x,y,[a,b],sx,sy,angle=angle)
def title(x,y,t,size=2):schtext.append((x,y,t,size))
def tile():
 init('Matrix',199.5,199.5)
 mounting(5.75,5.75)
 title(20,20,'GAMBIT    /    01     SENSOR MATRIX     +     16 SQUARES',3.5)
 title(20,31,'Local channels run left to right from the pad edge. LED data runs in a snake starting at the upper right.',1.75)
 for i in range(16):
  r,j=divmod(i,4)
  x=24.75+j*50;y=24.75+r*50
  sx=42+j*121;sy=62+r*70
  idx=r*4+(3-j if r%2==0 else j)
  title(sx-21,sy-13,'CHANNEL  %02d      /      PIXEL  %02d'%(i,idx),1.7)
  part('U'+str(i+1),'DRV5033AJDBZ','Package_TO_SOT_SMD:SOT-23',x,y,['5V','H%02d'%i,'GND'],sx,sy+4,'VCC OUT GND',types={1:'power_in',2:'open_collector'})
  cap(i+1,x,y-3.2,sx,sy+24)
  part('D'+str(idx+1),'WS2812B-2020','LED_SMD:LED_WS2812B-2020_PLCC4_2.0x2.0mm',x+5,y,['DOUT' if idx==15 else 'PX%02d'%(idx+1),'GND','DIN' if idx==0 else 'PX%02d'%idx,'5V'],sx+60,sy+4,'DO GND DI VDD',types={1:'output',3:'input',4:'power_in'})
  cap(i+17,x+5,y-3.2,sx+60,sy+24,angle=180)
  text('H%02d'%i,x-5.8,y,.95);text('L%02d'%idx,x+10.6,y,.95)
  for u in [-1,1]:
   for v in [-1,1]:
    line(x+u*15,y+v*15,x+u*11,y+v*15)
    line(x+u*15,y+v*15,x+u*15,y+v*11)
 ns=['SENSE']+['H%02d'%i for i in range(7,-1,-1)]+['S0','S1','GND','S3','S2','GND']+['H%02d'%i for i in range(15,7,-1)]+['3V3']
 part('U17','CD74HC4067PW','Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm',99.75,99.75,ns,548,95,'COM I7 I6 I5 I4 I3 I2 I1 I0 S0 S1 GND S3 S2 EN_L I15 I14 I13 I12 I11 I10 I9 I8 VCC',types={10:'input',11:'input',13:'input',14:'input',15:'input',24:'power_in'})
 cap(33,103,94,548,134,'3V3')
 cap(34,83,8,548,151,'5V','10u')
 res(1,94,96,548,168,'3V3','SENSE','4.7k')
 title(510,49,'U17    /    ACTIVE LOW',1.7)
 title(510,192,'TP1-10    /    HARNESS',1.7)
 for i,n in enumerate('5V GND 3V3 S0 S1 S2 S3 SENSE DIN DOUT'.split()):
  x=86.25+i*3
  part('TP'+str(i+1),'Pad '+str(i+1),'Connector_Wire:SolderWirePad_1x01_SMD_1.5x3mm',x,3,n,543,206+i*13,types={1:'power_out'} if n in ('5V','3V3') else {1:'output'} if n in ('DIN','S0','S1','S2','S3') else {})
  text(str(i+1),x,6,.8)
 text('G A M B I T    /    MATRIX   04',36,5.8,1.65);text('01    +5V      /      10    DATA OUT',150,5.8,1.1)
 text('U17   /   4067',99.75,107,1);text('R1',90,96,.9);text('C33',107,94,.9);text('C34',79,8,.9)
 text('50 mm     +     16 CHANNELS     /     A',96,194,1.25)
 text('GAMBIT   /   MATRIX     01',100,182,3,True)
 for i in [1,2,3]:
  for j in range(4):
   line(i*50-.25,j*50+19,i*50-.25,j*50+30,.13)
   line(j*50+19,i*50-.25,j*50+30,i*50-.25,.13)
def route():
 pads=[];links={};lookup={};refs=[]
 for a in board.GetFootprints():
  for p in a.Pads():
   n=p.GetNetname()[1:] if p.GetNetname().startswith('/') else ''
   # Rectangular pad bounds and drilled keepouts
   x,y=[z/1e6 for z in p.GetPosition()]
   w,h=[z/1e6 for z in p.GetSize()]
   if abs(p.GetOrientationDegrees())%180==90:w,h=h,w
   if not p.GetNumber():w=h=6.5
   layer=0 if p.GetAttribute()==k.PAD_ATTRIB_SMD else 2
   idx=len(pads)
   pads.append((x,y,w,h,layer,p.GetNetCode()))
   refs.append(a.GetReference()+'.'+p.GetNumber())
   if n:links.setdefault(n,[]).append(idx);lookup[p.GetNetCode()]=netids[n]
 jobs=[]
 for n,points in links.items():
  if n in ['5V','GND']:
   for i in points:
    if not pads[i][4]:
     jobs.append((0,i,-1,.75 if refs[i]=='Q1.2' else .24 if refs[i].startswith('U17.') else (.6 if refs[i].startswith('TP') else .32)))
   continue
  tree=[points[0]]
  todo=points[1:]
  while todo:
   d,i,j=min((math.hypot(pads[i][0]-pads[j][0],pads[i][1]-pads[j][1]),i,j) for i in tree for j in todo)
   width=.2
   if n.startswith('WIND') or n=='COIL_LO':width=.75
   if n=='VM':width=1
   if n=='3V3' and project=='Bridge':width=.28
   jobs.append((1 if n=='3V3' and project=='Bridge' and d>20 else d if width<.6 else d*.1,i,j,width))
   tree.append(j);todo.remove(j)
 raw=f'{W} {H} {len(pads)}\n'+''.join(' '.join(map(str,t))+'\n' for t in pads)+''.join(f'{i} {j} {w}\n' for _,i,j,w in sorted(jobs))
 out=subprocess.run([os.environ['ROUTER']],input=raw,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 for err in out.stderr.splitlines():
  print(err,refs[int(err.split()[1])],refs[int(err.split()[2])])
 if 'FAIL' in out.stderr:raise RuntimeError('Incomplete route')
 for line0 in out.stdout.splitlines():
  kind,code,*coords=line0.split()
  if kind=='v':
   a=k.PCB_VIA(board);a.SetPosition(vec(*map(float,coords)));a.SetWidth(unit(.6));a.SetDrill(unit(.3));a.SetLayerPair(k.F_Cu,k.B_Cu)
  else:
   z,width,x,y,u,v=map(float,coords)
   a=k.PCB_TRACK(board);a.SetStart(vec(x,y));a.SetEnd(vec(u,v));a.SetWidth(unit(width));a.SetLayer(k.F_Cu if z==0 else k.B_Cu)
  a.SetNet(lookup[int(code)]);board.Add(a)
 if project=='Bridge':
  # Second short source return to the ground plane.
  a=k.PCB_TRACK(board);a.SetLayer(k.F_Cu);a.SetWidth(unit(.75));a.SetStart(vec(128.125,49));a.SetEnd(vec(128.125,50.25));a.SetNet(netids['GND']);board.Add(a)
  a=k.PCB_VIA(board);a.SetPosition(vec(128.125,50.25));a.SetWidth(unit(.6));a.SetDrill(unit(.3));a.SetLayerPair(k.F_Cu,k.B_Cu);a.SetNet(netids['GND']);board.Add(a)
 for z,n in [(k.In1_Cu,'GND'),(k.In2_Cu,'5V')]:
  a=k.ZONE(board);a.SetLayer(z);a.SetNet(net(n));a.SetLocalClearance(unit(.23));a.SetMinThickness(unit(.2));a.SetPadConnection(k.ZONE_CONNECTION_FULL)
  a.Outline().NewOutline()
  relief=[(13,.5),(13,7.5),(34.4,7.5),(34.4,.5)] if project=='Bridge' else []
  for x,y in [(.5,.5),*relief,(W-.5,.5),(W-.5,H-.5),(.5,H-.5)]:a.Outline().Append(unit(x),unit(y))
  board.Add(a)
 k.SaveBoard(str(root/(project+'.kicad_pcb')),board)
def schematic():
 libsyms={};parts=[];wires=[]
 def font(s=1.27,just=''):
  return f'(effects (font (size {s} {s})) {just})'
 def prop(key,val,x,y,visible=True):
  return f'(property "{key}" "{val}" (at {x} {y} 0) '+font(1.27 if key=='Reference' else 1.05)+('' if visible else ' (hide yes)')+')'
 def line(x,y,u,v):
  wires.append(f'(wire (pts (xy {x} {y})(xy {u} {v}))(stroke(width 0)(type default))(uuid "{uid(str((x,y,u,v)))}"))')
 def titleBlock(x,y,s,size):
  return f'(text "{s}" (exclude_from_sim no)(at {x} {y} 0) '+font(size,'(justify left)')+f'(uuid "{uid(str((x,y,s)))}"))'
 for ref,val,fp,ns,names,sx,sy,types in comps:
  sx=round(sx/1.27)*1.27;sy=round(sy/1.27)*1.27
  pre=ref.rstrip('0123456789');count=len(ns);rows=(count+1)//2
  key='P_'+ref;label='Gambit:'+key
  half=8.89 if count>2 else 3.81
  height=rows*5.08/2
  props=lambda x,y,v,r:prop('Reference',r,x,y-height-4.4)+prop('Value',v,x,y-height-1.9)+prop('Footprint',fp,x,y,False)+prop('Datasheet','',x,y,False)
  drawing=f'(rectangle(start {-half} {height})(end {half} {-height})(stroke(width 0.28)(type default))(fill(type background)))'
  if pre in ('R','C'):
   drawing=''
   for side in [-1,1]:
    t=.65 if pre=='C' else 2.6
    drawing+=f'(polyline(pts(xy {half*side} 0)(xy {t*side} 0))(stroke(width .25)(type default))(fill(type none)))'
    if pre=='C':drawing+=f'(polyline(pts(xy {t*side} 1.9)(xy {t*side} -1.9))(stroke(width .45)(type default))(fill(type none)))'
   if pre=='R':drawing+='(rectangle(start -2.6 1)(end 2.6 -1)(stroke(width .32)(type default))(fill(type none)))'
  if pre=='C' and names[0]=='+':
   for x1,y1,x2,y2 in [(-3,1.4,-1.6,1.4),(-2.3,.7,-2.3,2.1)]:
    drawing+=f'(polyline(pts(xy {x1} {y1})(xy {x2} {y2}))(stroke(width .22)(type default))(fill(type none)))'
  ps='';ip=''
  for i,(func,n) in enumerate(zip(names,ns)):
   sign=-1 if i<rows else 1
   dx=sign*(half+2.54);dy=height-2.54-5.08*(i%rows)
   dirn=0 if sign==-1 else 180
   typ=types.get(i+1,'passive')
   ps+=f'(pin {typ} line (at {dx} {dy} {dirn})(length 2.54)(name "{func}" {font(1)})(number "{i+1}" {font(.85)}))'
   ip+=f'(pin "{i+1}" (uuid "{uid(ref+str(i+1)+"pin"+str(len(ref)))}"))'
   x=round(sx+dx,4);y=round(sy-dy,4);u=round(x+3.81*sign,4)
   if n=='-':
    wires.append(f'(no_connect(at {x} {y})(uuid "{uid("NC"+str((x,y)))}"))')
   else:
    line(x,y,u,y)
    wires.append(f'(label "{n}" (at {u} {y} {180-dirn}) '+font(1.14,'(justify left bottom)')+f'(uuid "{uid("net"+str((x,y)))}"))')
  hide='(pin_names (offset 0.7) (hide yes))' if pre in ('C','R') else '(pin_names(offset 0.8))'
  libsyms[key]=f'(symbol "{label}" {hide} (in_bom yes)(on_board yes) '+props(0,0,val,pre)+f'(symbol "{key}_0_1" {drawing})(symbol "{key}_1_1" {ps}))'
  parts.append(f'(symbol (lib_id "{label}")(at {sx} {sy} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{uid(ref)}")'+props(sx,sy,val,ref)+ip+f'(instances(project "{project}" (path "/{rootid}" (reference "{ref}")(unit 1)))))')
 syms='\n'.join(libsyms.values())
 Path('Gambit.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "Gambit")\n'+syms.replace('symbol "Gambit:','symbol "')+')\n')
 Path('sym-lib-table').write_text('(sym_lib_table\n (version 7)\n (lib (name "Gambit")(type "KiCad")(uri "${KIPRJMOD}/Gambit.kicad_sym")(options "")(descr "Gambit board symbols")))\n')
 data=f'(kicad_sch(version 20231120)(generator "Gambit")(uuid "{rootid}")(paper "A2")(title_block(title "GAMBIT    /    {project}")(rev "A")(company "Automatic Chess Board"))(lib_symbols '+syms+')\n'+'\n'.join(titleBlock(*args) for args in schtext)+'\n'+'\n'.join(wires+parts)+'\n(sheet_instances(path "/"(page "1"))))\n'
 Path(project+'.kicad_sch').write_text(data)
 with open('Parts.csv','w') as file:
  w=csv.writer(file,lineterminator='\n');w.writerow(['Reference','Value','Footprint'])
  for row in comps:w.writerow(row[:3])
 with open('Pins.csv','w') as file:
  w=csv.writer(file,lineterminator='\n');w.writerow(['Reference','Pin','Function','Net'])
  for ref,val,fp,ns,names,*rest in comps:
   for i,n in enumerate(ns):w.writerow([ref,i+1,names[i],n])
def xh(i,val,x,y,ns,sx,sy):
 m=len(ns.split())
 part('J'+str(i),val,'Connector_JST:JST_XH_B%dB-XH-A_1x%02d_P2.50mm_Vertical'%(m,m),x,y,ns,sx,sy)
def bridge():
 init('Bridge',151,83)
 mounting(4,4)
 title(20,20,'GAMBIT    /    02     MOTION AND SENSOR CARRIER',3.5)
 title(20,31,'USB powered ESP32 DevKit     /     separate regulated 5 V and protected 12 V inputs     /     common ground',1.75)
 title(20,47,'01     ESP32    /    ANTENNA END FIRST')
 left='3V3 - RD_A RD_B RD_C RD_D HOME_X HOME_Y S0 S1 S2 S3 - GND RGB - - - -'
 right='GND EN_L SCL - - SDA GND DIR_B STEP_B - DIR_A STEP_A MAG - - - - - -'
 head='Connector_PinSocket_2.54mm:PinSocket_1x19_P2.54mm_Vertical'
 part('J1','ESP32 left',head,11,9,left,49,88,'3V3 EN VP36 VN39 IO34 IO35 IO32 IO33 IO25 IO26 IO27 IO14 IO12 GND IO13 D2 D3 CMD VIN',types={1:'power_out',3:'input',4:'input',5:'input',6:'input',7:'input',8:'input',9:'output',10:'output',11:'output',12:'output',15:'output'})
 part('J2','ESP32 right',head,36.4,9,right,127,88,'GND IO23 IO22 TXD RXD IO21 GND IO19 IO18 IO5 IO17 IO16 IO4 IO0 IO2 IO15 D1 D0 CLK',types={2:'output',3:'bidirectional',6:'bidirectional',8:'output',9:'output',11:'output',12:'output',13:'output'})
 for x in (11,36.4):
  text('1',x,6,.9)
 text('ESP32',23.7,26,1.8);text('WROOM  38',23.7,30,1.2);text('USB',23.7,58,1.15)
 text('ANT',23.7,2.1,.95)
 for x in [8,39]:line(x,8,x,55,.2)
 title(20,142,'02     HOME SWITCHES AND AUXILIARY I2C')
 for i,axis in enumerate('XY'):
  x=12+11*i;n='HOME_'+axis
  xh(3+i,'Limit '+axis,x,71,n+' GND',45+62*i,159)
  res(1+i,x,64,45+62*i,179,'3V3',n)
  cap(1+i,x,66,45+62*i,196,n)
  text('J%d  %s'%(3+i,axis),x+1.25,77.5,.9)
 xh(5,'I2C',34,71,'3V3 SDA SCL GND',166,159)
 text('J5   I2C',37.75,77.5,.9)
 title(193,47,'03     TILE LOOMS    /    A TO D')
 for i,key in enumerate('ABCD'):
  x=46+i*24.5
  ns='5V GND 3V3 S0 S1 S2 S3 RD_'+key+' DI_'+key+' DO_'+key
  # 2.0 mm JST PH spacing
  part('J'+str(6+i),'Tile '+key,'Connector_JST:JST_PH_B10B-PH-K_1x10_P2.00mm_Vertical',x,7,ns,222+i*95,80)
  text('J%d   TILE  %s'%(6+i,key),x+9,13,1)
  text('1',x,2.2,.8)
  cap(3+i,x+2,13.7,222+i*95,108,'5V','10u')
  res(3+i,x+16,16,222+i*95,125,'BUF' if i==0 else 'DO_'+'ABC'[i-1],'DI_'+key,'68R')
 # Final return pad makes the last data-out accessible
 part('TP1','LED return','Connector_Wire:SolderWirePad_1x01_SMD_1.5x3mm',145,14,'DO_D',530,145)
 title(20,224,'04     LED LOGIC LEVEL')
 part('U1','SN74AHCT1G125DBV','Package_TO_SOT_SMD:SOT-23-5',48,24,'GND RGB GND BUF 5V',46,246,'OE_L IN GND OUT VCC',types={4:'output',2:'input',5:'power_in'})
 res(7,44,24,110,246,'RGB','GND','47k',90)
 cap(7,49,21,170,246)
 text('U1',48,27.5,.9)
 title(213,151,'05     STEP AND DIRECTION    /    STANDALONE')
 for i,key in enumerate('AB'):
  x=64+i*34
  ns='EN_L GND GND - - - STEP_'+key+' DIR_'+key+' GND 3V3 WIND_'+key+'1 WIND_'+key+'2 WIND_'+key+'3 WIND_'+key+'4 GND VM'
  part('A'+str(i+1),'TMC2209 socket '+key,'Module:Pololu_Breakout-16_15.2x20.3mm',x,32,ns,247+i*117,188,'EN_L MS1 MS2 CFG CFG CFG STEP DIR GND VIO M1B M1A M2A M2B GND VM',types={1:'input',7:'input',8:'input',10:'power_in',11:'output',12:'output',13:'output',14:'output',16:'power_in'})
  text('EN',x,28.7,.85);text('VM',x+12.7,28.7,.85)
  text('AXIS   '+key,x+6.35,54.5,1)
  part('C'+str(8+i),'100u 25V','Capacitor_THT:CP_Radial_D8.0mm_P3.50mm',x+20,32,'VM GND',247+i*117,220,'+ -')
  cap(10+i,x+16.5,35,247+i*117,237,'VM')
  cap(12+i,x+16.5,47.24,247+i*117,254,'3V3')
  xh(10+i,'Motor '+key,x+8,65,' '.join(['WIND_'+key+str(j) for j in range(1,5)]),247+i*117,275)
  text('J%d    MOTOR  %s'%(10+i,key),x+12,71,1)
 res(8,59,32,474,181,'3V3','EN_L','4.7k',90)
 title(420,211,'06     MAGNET SWITCH')
 part('Q1','AO3400A','Package_TO_SOT_SMD:SOT-23',129,48,'GATE GND COIL_LO',452,236,'G S D')
 res(9,125,47,450,259,'MAG','GATE','100R')
 res(10,125,50,450,277,'GATE','GND','47k')
 part('D1','SS34','Diode_SMD:D_SMA',136,42,'VM COIL_LO',532,236,'K A')
 xh(12,'Magnet',135,53,'VM COIL_LO',532,260)
 text('J12   MAG',136,59,.9)
 text('+',130.9,53,1.2);text('Q1',129,51.5,.9);text('D1',136,38.5,.9)
 title(20,291,'07     EXTERNAL POWER')
 for i,n in enumerate(['5V','VM']):
  x=51 if not i else 129
  part('J'+str(13+i),['5V IN','12V IN'][i],'TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal',x,75,[n,'GND'],49+i*86,309,'POS GND',types={1:'power_out'})
  text(['+5V   GND','+12V   GND'][i],x+2.54,68,1)
 part('C14','470u 10V','Capacitor_THT:CP_Radial_D8.0mm_P3.50mm',51,60,'5V GND',49,330,'+ -')
 for ref,x,y in [('R1',8.3,64),('R2',19.3,64),('C1',8.3,66),('C2',19.3,66),
                 ('R7',41.5,24),('C7',53,21),('R8',56,32),('R9',121,47),('R10',121,50),
                 ('C8',86,26),('C9',120,26),('C14',59,60),('TP1',145,17.5)]:
  text(ref,x,y,.85)
 for i in range(4):
  text('R'+str(3+i),62+i*24.5,18,.85)
  text('C'+str(3+i),48+i*24.5,16,.85)
 for i in range(2):
  text('C'+str(10+i),80.5+i*34,37,.85)
  text('C'+str(12+i),80.5+i*34,49.5,.85)
 text('G A M B I T',95,76,2);text('BRIDGE   /   REV A',95,80,.92)
 text('GAMBIT    /    BRIDGE     01',76,23,2,True)
 title(200,307,'SETUP    /    BEFORE POWER')
 for i,t in enumerate(['J13 supplies the LED and Hall bus only. The DevKit takes USB power from the Pi.', 'J14 takes externally fused 12 V. Put the emergency disconnect upstream of J14.', 'Verify 25.40 mm header spacing and pin order before inserting the DevKit.', 'Leave driver configuration pins 4 to 6 open. Confirm VM and EN orientation.', 'SDA and SCL require external pull-ups to 3.3 V.']):title(200,322+i*10,t,1.65)
