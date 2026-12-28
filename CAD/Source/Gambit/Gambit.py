"""Gambit | Fusion 360 build source. Distances in mm, Z=0 on the board."""
import adsk.core as c
import adsk.fusion as f
import math

PALETTE = {
 'pine':'215652', 'edge':'1E393B', 'sage':'437465', 'cream':'E9DCC0',
 'white':'FFF1D5', 'black':'405673', 'gold':'D79E51', 'bright':'FFE197',
 'rubber':'12191D', 'glass':'061C24', 'aqua':'66E6CF', 'silver':'A8B6BD',
 'steel':'465461', 'pcb':'136754', 'copper':'B3572F', 'blue':'246CBD',
 'red':'C94A38', 'ink':'262B2F', 'dark':'234D47'
}
APP=c.Application.get()
M=f.TemporaryBRepManager.get()
def P(x=0,y=0,z=0): return c.Point3D.create(x/10,y/10,z/10)
V=c.Vector3D.create
def matrix(x=0,y=0,z=0,a=0):
 t=c.Matrix3D.create()
 if a:t.setToRotation(a,V(0,0,1),P())
 t.translation=V(x/10,y/10,z/10)
 return t
def start():
 doc=APP.documents.add(c.DocumentTypes.FusionDesignDocumentType)
 doc.name='Gambit - Automatic Chess Board'
 APP.activeProduct.designType=f.DesignTypes.DirectDesignType
 setup()
def setup():
 global D,R,colors
 D=f.Design.cast(APP.activeProduct)
 R=D.rootComponent
 colors={}
 assert APP.activeDocument.name.startswith('Gambit')
def paint(k):
 if k not in colors:
  tag='GB '+k+' #'+PALETTE[k]
  ap=D.appearances.itemByName(tag)
  if not ap:
   lib=APP.materialLibraries.itemByName('Fusion Appearance Library').appearances
   a=lib.itemByName('Plastic - Matte (White)')
   ap=D.appearances.addByCopy(a,tag)
   rgb=[int(PALETTE[k][n:n+2],16) for n in (0,2,4)]
   for key in ['opaque_albedo','surface_albedo']:
    ap.appearanceProperties.itemById(key).value=c.Color.create(*rgb,255)
  colors[k]=ap
 return colors[k]
def group(name,parent=None):
 g=(parent or R).occurrences.addNewComponent(matrix()).component
 g.name=name
 return g
def add(g,b,k,name):
 assert b and b.isSolid,name
 o=g.bRepBodies.add(b)
 o.name=name
 o.appearance=paint(k)
 return o
def box(x,y,z,w,h,d):
 return M.createBox(c.OrientedBoundingBox3D.create(P(x,y,z+d/2),V(1,0,0),V(0,1,0),w/10,h/10,d/10))
def rod(a,b,r,s=None):
 return M.createCylinderOrCone(P(*a),r/10,P(*b),(s if s!=None else r)/10)
def cyl(x,y,z,r,h,s=None):
 return rod((x,y,z),(x,y,z+h),r,s)
def ball(x,y,z,r):
 return M.createSphere(P(x,y,z),r/10)
def op(a,b,mode):
 assert M.booleanOperation(a,b,mode)
 return a
def cut(a,b):return op(a,b,f.BooleanTypes.DifferenceBooleanType)
def join(a,b):return op(a,b,f.BooleanTypes.UnionBooleanType)
def disk(x,y,z,r,t,h):
 return cut(cyl(x,y,z,r,h),cyl(x,y,z-1,t,h+2))
def panel(x,y,z,w,h,d,r):
 a=box(x,y,z,w-2*r,h,d)
 join(a,box(x,y,z,w,h-2*r,d))
 for i in (-1,1):
  for j in (-1,1):join(a,cyl(x+i*(w/2-r),y+j*(h/2-r),z,r,d))
 return a
def frame(x,y,z,w,h,d,r,t):
 return cut(panel(x,y,z,w,h,d,r),panel(x,y,z-1,w-2*t,h-2*t,d+2,r-t))
def pose(b,x,y,z,a=0):
 assert M.transform(b,matrix(x,y,z,a))
 return b
def view(x,y,z,extent=0,cz=-12):
 vp=APP.activeViewport
 cam=vp.camera
 cam.isSmoothTransition=False
 cam.cameraType=c.CameraTypes.OrthographicCameraType
 cam.eye=P(x,y,z+cz)
 cam.target=P(0,0,cz)
 cam.upVector=V(0,0,1) if x or y else V(0,1,0)
 cam.isFitView=True
 vp.camera=cam
 if extent:
  cam=vp.camera
  cam.viewExtents=extent
  cam.isSmoothTransition=False
  vp.camera=cam
 vp.refresh()
def cabinet():
 g=group('01   |   Cabinet')
 wall=frame(0,0,-93,600,600,87,26,6)
 for side in [-1,1]:
  for j in range(-6,7):
   cut(wall,box(side*297,j*13,-81,14,5,24))
   for z in [-81,-57]:cut(wall,rod((side*289,j*13,z),(side*305,j*13,z),2.5))
 for x in [-137,-112,161]:
  cut(wall,rod((x,-303,-71),(x,-290,-71),6.5))
  add(g,rod((x,-300,-71),(x,-294,-71),6.4),'black','Panel socket')
  add(g,rod((x,-300.9,-71),(x,-300,-71),4.4),'silver','Socket rim')
  add(g,rod((x,-300.95,-71),(x,-300.9,-71),3.55),'rubber','Socket core')
 add(g,wall,'pine','Outer frame')
 add(g,frame(0,0,-94,598,598,1,25,7),'gold','Lower reveal')
 add(g,panel(0,0,-97,594,594,3,23),'edge','Service panel')
 for x in [-264,264]:
  for y in [-264,264]:add(g,cyl(x,y,-100,17,3),'rubber','Foot')

# Compact single-stroke lettering. Points lie on a 4 x 6 grid.
GLYPHS={
'A':'00 03 26 43 40/02 42','B':'00 06 36 45 44 33 03/33 42 41 30 00',
'C':'45 36 16 05 01 10 30 41','D':'00 06 26 44 42 20 00',
'E':'46 06 00 40/03 33','F':'46 06 00/03 33','G':'45 36 16 05 01 10 30 41 43 23',
'H':'00 06/40 46/03 43','M':'00 06 23 46 40','I':'06 46/26 20/00 40',
'T':'06 46/26 20','1':'04 26 20/00 40','2':'05 16 36 45 44 00 40',
'3':'06 46 23 33 42 41 30 10 01','4':'46 02 42/40 46','5':'46 06 03 33 42 41 30 00',
'6':'46 16 05 01 10 30 41 42 33 03','7':'06 46 10','8':'13 04 05 16 36 45 44 33 13 02 01 10 30 41 42 33',
'0':'10 01 05 16 36 45 41 30 10'}
def label(g,text,x,y,z,size,k,spacing=1.15):
 unit=size/6
 for i,ch in enumerate(text):
  cx=x+(i-(len(text)-1)/2)*size*spacing
  if ch==':':
   for v in (1,-1):add(g,cyl(cx,y+v*unit*1.4,z,unit*.5,.08),k,'Clock')
   continue
  for stroke in GLYPHS[ch].split('/'):
   pts=[((int(a)-2)*unit+cx,(int(b)-3)*unit+y) for a,b in stroke.split()]
   for (a,b),(u,v) in zip(pts,pts[1:]):
    l=math.hypot(u-a,v-b)
    add(g,pose(box(0,0,0,l+unit*.32,unit*.66,.08),(a+u)/2,(b+v)/2,z,math.atan2(v-b,u-a)),k,'Print '+ch)
def surface():
 g=group('02   |   Playing surface')
 for i in [-1,1]:
  for j in [-1,1]:add(g,box(i*100,j*100,-2,199.95,199.95,1),'edge','200 mm substrate')
 for i in range(8):
  for j in range(8):
   add(g,box(50*i-175,50*j-175,-1,49.94,49.94,1),'sage' if (i+j)%2==0 else 'cream','ABCDEFGH'[i]+str(j+1))
 b=cut(panel(0,0,-5,600,600,5,26),box(0,0,-6,400.1,400.1,8))
 for x in [-221,221]:
  cut(b,panel(x,0,-6,32,400,8,13))
 cut(b,panel(-17,-251,-6,109,66,8,6))
 for x,r in [(73,7),(101,7),(159,19)]:cut(b,cyl(x,-251,-6,r,8))
 for row in range(-3,4):
  for i in range(-4+abs(row)//2,5-abs(row)//2):
   cut(b,cyl(-157+6*i+3*(row%2),-251+row*5.2,-6,1.68,8))
 add(g,b,'pine','Deck surround')
 add(g,frame(0,0,-6,600,600,1,26,4),'gold','Perimeter accent')
 add(g,frame(0,0,0,590,590,.16,22,1.2),'gold','Pinstripe')
 add(g,frame(0,0,0,405,405,.10,2.4,1.35),'gold','Field border')
 for side in [-1,1]:
  x=side*221
  add(g,panel(x,0,-2,31.95,399.95,2,12.98),'edge','Capture strip')
  add(g,frame(x,0,0,35,403,.1,14.5,1),'gold','Tray trim')
  for j in range(16):
   y=24*j-180
   add(g,disk(x,y,0,10.9,10.25,.06),'sage' if side==1 else 'cream','Parking mark')
   add(g,cyl(x,y,0,1.15,.06),'gold','Target')
  for i in (-1,1):
   add(g,box(268*side,111*i,0,.8,177,.1),'gold','Side trim')
   add(g,pose(box(0,0,0,4,4,.1),268*side,15*i,0,.785),'gold','End mark')
  add(g,pose(box(0,0,0,11,11,.1),268*side,0,0,.785),'cream' if side<0 else 'black','Side marker')
 a=group('03   |   Inlaid lettering')
 for i in range(8):
  label(a,'ABCDEFGH'[i],i*50-175,-210,0,6,'cream')
  label(a,str(i+1),-248,50*i-175,0,6,'cream')
 label(a,'GAMBIT',0,248,0,19,'gold',1.48)
 for i in [-1,1]:
  add(a,box(i*168,248,0,131,1,.1),'gold','Signature line')
  add(a,pose(box(0,0,0,5,5,.1),i*94,248,0,.785),'bright','Diamond')
def controls():
 g=group('04   |   Clock and controls')
 add(g,panel(-17,-251,-5,108.8,65.8,5.6,5.9),'black','Clock housing')
 add(g,frame(-17,-251,.6,106,63,.65,5,1.2),'gold','Clock bezel')
 add(g,panel(-17,-251,.6,103,60,.4,3.5),'glass','Display')
 for y,k in [(-239,'aqua'),(-263,'cream')]:
  label(g,'10:00',-11,y,1,13,k,.93)
  add(g,cyl(-56,y,1,3,.18),k,'Side to move')
 add(g,box(-17,-251,1,90,.45,.05),'sage','Divider')
 for x,k in [(73,'cream'),(101,'sage')]:
  add(g,cyl(x,-251,-8,6.85,9),'edge','Switch')
  add(g,cyl(x,-251,1,6,2,5.4),k,'Key')
 add(g,cyl(159,-251,-10,18.8,11),'black','Encoder')
 add(g,cyl(159,-251,1,17,9,16.8),'gold','Brass dial')
 add(g,cyl(159,-251,10,14.8,1.2,14.1),'edge','Dial cap')
 add(g,box(159,-240,11.2,1.4,5,.2),'bright','Pointer')
 for i in range(25):
  a=math.pi*(i/16-.25)
  add(g,pose(box(0,0,0,3 if i%4==0 else 1.5,.8,.1),159+23*math.cos(a),-251+23*math.sin(a),0,a),'gold','Index')
 add(g,cyl(-157,-251,-15,32,10),'rubber','Speaker envelope')
def turn(profile):
 a=None
 for (z,r),(v,t) in zip(profile,profile[1:]):
  if v==z: continue
  b=cyl(0,0,z,r,v-z,t)
  a=join(a,b) if a else b
 return a
def horse(g):
 # Profile in the local YZ plane, extruded symmetrically about the centre.
 sk=g.sketches.add(g.xYConstructionPlane)
 pts=[(-6,13),(-8.6,20),(-8.9,28),(-7,34),(-5,37),(-3.8,41),(-1,37.5),(2.1,36.3),(4,33),(8.7,29),(8.9,26.2),(6.4,24.3),(2.2,26.4),(-.3,26.4),(0,23.4),(3.7,20.8),(6,17),(6,13)]
 for u,v in zip(pts,pts[1:]+pts[:1]):
  sk.sketchCurves.sketchLines.addByTwoPoints(P(*u),P(*v))
 ex=g.features.extrudeFeatures.addSimple(sk.profiles.item(0),c.ValueInput.createByReal(.72),f.FeatureOperations.NewBodyFeatureOperation)
 b=M.copy(ex.bodies.item(0))
 ex.bodies.item(0).deleteMe()
 sk.deleteMe()
 t=c.Matrix3D.create()
 t.setWithCoordinateSystem(P(-3.6,0,0),V(0,1,0),V(0,0,1),V(1,0,0))
 M.transform(b,t)
 for i in range(3):
  cut(b,rod((-5,-8.7,22+3*i),(5,-8.7,22+3*i),.92))
 cut(b,rod((-5,1.3,33.2),(5,1.3,33.2),1.02))
 return b
def shape(g,kind):
 base=[(0,9.3),(.65,10),(2.3,10),(3,9.2),(3.5,9.2),(4.4,9.8),(5.4,9.8),(6,9.2),(7,8.1),(8,7.4),(9,7),(10,7.5),(11,7.5),(11.5,6.6)]
 n={'Pawn':19,'Rook':27,'Knight':13,'Bishop':29,'Queen':34,'King':36}[kind]
 if kind=='Knight':
  b=turn(base+[(13,7.8),(14,8.4),(15,8.4),(16,7.3)])
  join(b,horse(g))
 else:
  stem=[(12,6.5),(14,5.7),(n,5.35),(n+1,7.9),(n+2.5,7.9)] if kind=='Rook' else [(12,5.9),(12+(n-12)*.35,4.65),(12+(n-12)*.7,3.85),(n,3.65),(n+.55,6.6),(n+1.5,7.1),(n+2.3,6.6),(n+2.9,4.8)]
  b=turn(base+stem)
 if kind=='Pawn':join(b,ball(0,0,26.35,6.3))
 if kind=='Rook':
  join(b,turn([(29,6.9),(30.7,8.6),(37.7,8.6),(38,8.3)]))
  cut(b,cyl(0,0,33.5,5.55,6))
  for j in range(3):cut(b,pose(box(0,0,34.6,21,2.6,5),0,0,0,j*math.pi/3))
 if kind=='Bishop':
  join(b,turn([(31,4.2),(33.4,5.8),(35,6.25),(37,6.25),(40,5.1),(45,1.5)]))
  join(b,ball(0,0,45.5,2.15))
  t=c.Matrix3D.create()
  t.setToRotation(.53,V(0,1,0),P(0,0,38))
  slot=box(0,0,37,1.65,16,11)
  M.transform(slot,t)
  cut(b,slot)
 if kind=='Queen':
  join(b,turn([(36,4),(37.7,5.1),(39,4.6),(46.2,8.4),(47.2,8.4),(47.8,7.7)]))
  for j in range(8):
   a=j*math.pi/4
   join(b,ball(6.9*math.cos(a),6.9*math.sin(a),48,1.48))
  join(b,ball(0,0,48,4.05))
  join(b,ball(0,0,52,1.8))
 if kind=='King':
  join(b,turn([(38,4.3),(39.5,6.9),(40.4,6.9),(41.4,5),(46.4,7.6),(47.6,7.6),(48.6,6.4),(50,3)]))
  join(b,box(0,0,49,3.2,3.2,11))
  join(b,box(0,0,54,10,3.2,3))
 cut(b,cyl(0,0,-.5,4.15,2.75))
 return b
def men():
 for side,k in [('White','white'),('Black','black')]:
  army=group(('05' if side=='White' else '06')+'   |   '+side)
  flip=side=='Black'
  cache={}
  for row in [0,1]:
   for i,kind in enumerate(['Rook','Knight','Bishop','Queen','King','Bishop','Knight','Rook'] if row==0 else ['Pawn']*8):
    t=matrix(i*50-175,(175-row*50)*(1 if flip else -1),0,math.pi if flip else 0)
    if kind in cache:
     repeat=army.occurrences.addExistingComponent(cache[kind],matrix())
     repeat.createForAssemblyContext(R.occurrences.item(R.occurrences.count-1)).transform2=t
     continue
    o=army.occurrences.addNewComponent(t)
    g=o.component
    cache[kind]=g
    g.name=side+' '+kind
    b=shape(g,kind)
    obj=add(g,b,k,kind+' | 8.3 mm recess')
    for face in obj.faces:
     z=face.pointOnFace.z*10
     if 3.51<z<5.39 or (kind=='King' and z>50.1) or (kind=='Queen' and z>47.85) or (kind=='Knight' and 14<z<15):
      face.appearance=paint('gold')
    add(g,cyl(0,0,.15,4,2),'silver','8 x 2 magnet')

def screw(g,x,y,z,r=2.3):
 b=cyl(x,y,z,r,1.1)
 cut(b,box(x,y,z+.6,r*1.48,.65,1))
 add(g,b,'silver','Slotted fastener')
def gantry():
 g=group('07   |   Linear guides')
 for s in [-1,1]:
  x=282*s
  add(g,box(x,0,-93,20,420,31),'edge','Y rail support')
  rail=box(x,0,-62,12,428,8)
  for y in range(-200,201,25):
   cut(rail,cyl(x,y,-63,1.75,10))
   cut(rail,cyl(x,y,-57,3,4))
  add(g,rail,'silver','Y guide 428')
  add(g,box(x,0,-54,20,34,6),'steel','Y bearing block')
  for y in [-18,18]:add(g,box(x,y,-54,20,2,6),'red','End seal')
  for y in [-202,202]:
   add(g,box(s*265,y,-69,12,18,7),'black','Homing switch envelope')
   add(g,box(s*268,y,-62,5,9,2),'red','Trigger')
 add(g,box(0,0,-48,582,26,7),'steel','X bridge')
 rail=box(0,0,-41,550,12,7)
 for x in range(-240,241,20):cut(rail,cyl(x,0,-42,1.7,10))
 add(g,rail,'silver','X guide 550')
 add(g,box(0,0,-34,34,24,5),'black','X carriage')
 add(g,box(0,0,-29,31,30,4),'pine','Keeper plate')
 for i in [-1,1]:
  for j in [-1,1]:screw(g,i*12,j*12,-25,1.8)
 add(g,disk(0,0,-25,12.4,10.2,14),'gold','Adjustable magnet collar')
 add(g,cyl(0,0,-25,10,19),'steel','Electromagnet envelope 20 x 19')
 add(g,disk(0,0,-6,9.8,5.5,.2),'copper','Coil')
 add(g,cyl(0,0,-6,5,.3),'silver','Pole')
 for x in [-19,19]:
  add(g,box(x,0,-34,4,24,21),'pine','Belt clamp')
  for y in [-8,8]:screw(g,x,y,-13,1.5)
def motor(g,x,y):
 for z,h,k in [(-85,7,'steel'),(-78,27,'black'),(-51,6,'steel')]:
  add(g,panel(x,y,z,42,42,h,4),k,'NEMA 17')
 add(g,cyl(x,y,-45,11,2),'silver','NEMA flange')
 add(g,cyl(x,y,-43,2.5,29),'silver','Motor shaft')
 for i in [-15.5,15.5]:
  for j in [-15.5,15.5]:screw(g,x+i,y+j,-45)
 add(g,panel(x,y,-94,39,44,9,4),'pine','Motor pedestal')
def belts():
 g=group('08   |   CoreXY routing study')
 # Two complementary open belts. Each end terminates at the carriage.
 for s,z,k in [(1,-32,'copper'),(-1,-22,'gold')]:
  rear=244 if s==1 else 225
  motor(g,-272*s,-240)
  for x,y,w,h in [(-136.5,8,231,1.35),(-260,-120,1.35,240),(-284,(rear-240)/2,1.35,rear+240),(-12,rear+8,528,1.35),(260,rear/2,1.35,rear),(136.5,-8,231,1.35)]:
   add(g,box(x*s,y,z,w,h,6),k,'GT2 straight run')
  for x,y,side,up in [(-252,0,-1,1),(-272,-240,0,-1),(-276,rear,-1,1),(252,rear,1,1),(252,0,1,-1)]:
   x*=s
   r=8 if side else 12
   a=disk(x,y,z,r+.675,r-.675,6)
   if side: cut(a,box(x-side*s*10,y,z-1,20,35,8))
   cut(a,box(x,y-up*10,z-1,35,20,8))
   add(g,a,k,'Belt wrap')
   axle=2.55 if not side else 2.1
   add(g,disk(x,y,z,r-.7,axle,6),'silver','Pulley')
   for h in [z-.8,z+6]:add(g,disk(x,y,h,r+.9,axle,.8),'steel','Pulley cheek')
   if side and (y!=0 or s==1):
    low=-94 if y else -34
    top=z+7 if y else -15
    add(g,cyl(x,y,low,2,top-low),'silver','Idler shaft')
    screw(g,x,y,top)
def sensors():
 g=group('09   |   Four Hall sensor tiles')
 for a in [-1,1]:
  for b in [-1,1]:
   x,y=a*100,b*100
   tile=box(x,y,-3.6,199.5,199.5,1.6)
   for i in [-94,94]:
    for j in [-94,94]:cut(tile,cyl(x+i,y+j,-4,1.6,3))
   add(g,tile,'pcb','4 by 4 sensor tile')
   add(g,box(x,y,-4.9,7.8,12,1.3),'black','16-channel multiplexer')
   for i in [-75,-25,25,75]:
    for j in [-75,-25,25,75]:
     add(g,box(x+i,y+j,-4.65,3,2,1.05),'ink','Hall sensor')
     add(g,box(x+i+5,y+j,-4.5,3,3,.9),'cream','LED')
def electronics():
 g=group('10   |   Logic and power layout')
 def block(x,y,w,h,z,t,k,name):
  return add(g,box(x,y,z,w,h,t),k,name)
 def mounting(x,y,w,h,z,dx,dy,name,k='pcb'):
  b=panel(x,y,z,w,h,1.6,2.3)
  for i in [-1,1]:
   for j in [-1,1]:
    u,v=x+i*dx/2,y+j*dy/2
    cut(b,cyl(u,v,z-1,1.5,4))
    add(g,disk(u,v,-94,2.7,1.5,z+94),'gold','M2.5 spacer')
    screw(g,u,v,z+1.6)
  add(g,b,k,name)
 mounting(-125,-240,85,56,-86,58,49,'Raspberry Pi 5 | layout envelope')
 for j in [-249,-232]:
  block(-89,j,16,12,-84.4,15,'silver','Stacked USB')
  block(-80.5,j,1,11,-82,10,'blue','USB insert')
 block(-86,-219,10,11,-84.4,12,'silver','Ethernet')
 block(-129,-240,44,32,-84.4,3,'steel','Cooler base')
 for i in range(8):block(-148+i*2.3,-240,1,28,-81.4,7,'silver','Fin')
 add(g,cyl(-119,-240,-81.4,11,6),'black','Blower')
 add(g,cyl(-119,-240,-75.4,3,1),'silver','Hub')
 block(-126,-259,51,5,-84.4,4,'black','40 pin header')
 for i in range(20):
  for j in [-1,1]:block(-150+i*2.54,-259+j*1.27,.65,.65,-80.4,4,'gold','GPIO')
 mounting(28,-236,151,83,-86,143,75,'Controller carrier envelope','dark')
 block(-10,-236,28,55,-78,1.6,'black','ESP32 DevKit | 38 pins')
 block(-10,-230,18,19,-76.4,2.5,'silver','WROOM shield')
 block(-10,-261,8,6,-76.4,3,'silver','Micro USB')
 for i in [-1,1]:
  block(-10+i*12,-236,2.5,49,-84.4,6.4,'black','Socket')
  for j in range(19):block(-10+i*12,-259+j*2.54,1,1,-76.4,1.4,'gold','Header')
 for x in [30,62]:
  block(x,-236,16,20,-84.4,6,'black','Socket')
  block(x,-236,16,20,-78.4,1.5,'red','TMC2209 module')
  for i in range(6):block(x-5+i*2,-236,1,12,-76.9,8,'silver','Driver cooling fins')
  block(x,-261,14,7,-84.4,6,'cream','Motor port')
  add(g,cyl(x,-216,-84.4,4,10),'steel','Bulk capacitor')
 for x in [-30,0,30,60]:block(x,-201,18,6,-84.4,6,'cream','Sensor port')
 block(86,-239,10,32,-84.4,10,'blue','Terminal block')
 mounting(175,-237,75,52,-86,67,44,'Power board envelope','blue')
 for x in [154,183]:
  add(g,cyl(x,-230,-84.4,7,14),'black','Capacitor')
  block(x,-250,17,10,-84.4,10,'pcb','Terminal')
 add(g,disk(199,-230,-84.4,8,4,9),'copper','Inductor')

def build():
 start()
 cabinet()
 surface()
 controls()
 men()
 gantry()
 belts()
 sensors()
 electronics()
 for index in (4,5):
  for i,o in enumerate(R.occurrences.item(index).childOccurrences):
   o.transform2=matrix(i%8*50-175,(175-50*(i//8))*(1 if index==5 else -1),0,math.pi if index==5 else 0)
 APP.activeViewport.visualStyle=c.VisualStyles.ShadedVisualStyle
 view(360,-950,820)

def photo(filename,w,h):
 o=c.SaveImageFileOptions.create(filename)
 o.width=w
 o.height=h
 o.isBackgroundTransparent=True
 o.isAntiAliased=True
 assert APP.activeViewport.saveAsImageFileWithOptions(o)
def validate():
 assert R.occurrences.count==10
 for index in (4,5):
  army=R.occurrences.item(index)
  assert army.childOccurrences.count==16
  for i,o in enumerate(army.childOccurrences):
   x=i%8*50-175
   y=(175-50*(i//8))*(1 if index==5 else -1)
   t=o.transform2.translation
   assert abs(t.x*10-x)<.001 and abs(t.y*10-y)<.001, o.name
   assert o.component.bRepBodies.count==2
   assert o.component.bRepBodies.item(0).isSolid
 objs=c.ObjectCollection.create()
 for ix in [0,1,3,6,7,8,9]:
  for b in R.occurrences.item(ix).bRepBodies:
   if not b.name.startswith(('Print ','Parking','Target','Index','Signature','Diamond')):objs.add(b)
 hits=D.analyzeInterference(D.createInterferenceInput(objs))
 print('Static bodies checked',objs.count,'overlaps',hits.count)
 for hit in hits:print(hit.entityOne.name,hit.entityTwo.name)
 assert not hits.count

def export_models(folder):
 ex=D.exportManager
 assert ex.execute(ex.createFusionArchiveExportOptions(folder+'/Gambit.f3d'))
 assert ex.execute(ex.createSTEPExportOptions(folder+'/Gambit.step'))
 seen=set()
 for o in R.occurrences.item(4).childOccurrences:
  kind=o.component.name.split()[-1]
  if kind in seen:continue
  seen.add(kind)
  opt=ex.createSTLExportOptions(o.component.bRepBodies.item(0),folder+'/Pieces/'+kind+'.stl')
  opt.unitType=f.DistanceUnits.MillimeterDistanceUnits
  opt.meshRefinement=f.MeshRefinementSettings.MeshRefinementHigh
  opt.isBinaryFormat=True
  assert ex.execute(opt)
  print(kind)

def previews(folder):
 APP.userInterface.activeSelections.clear()
 APP.activeViewport.visualStyle=c.VisualStyles.ShadedVisualStyle
 view(0,0,1100)
 photo(folder+'/Previews/Top.png',2000,2000)
 for index in [1,2,3,4,5,8]:R.occurrences.item(index).isLightBulbOn=False
 view(140,-610,1300,cz=-48)
 photo(folder+'/Previews/Mechanism.png',2100,1900)
 for index in [1,2,3,4,5,8]:R.occurrences.item(index).isLightBulbOn=True
 view(420,-1120,990)
 photo(folder+'/Previews/Gambit.png',2400,2020)

def lineup(folder):
 start()
 APP.activeDocument.name='Gambit - Six profiles'
 for i,name in enumerate(['Rook','Knight','Bishop','King','Queen','Pawn']):
  g=group(name)
  b=shape(g,name)
  b=pose(b,34*i-85,0,0,1.15 if name=='Knight' else 0)
  obj=add(g,b,'white' if i%2==0 else 'black',name)
  for face in obj.faces:
   z=face.pointOnFace.z*10
   if 3.51<z<5.39 or (name=='King' and z>50.1) or (name=='Queen' and z>47.85) or (name=='Knight' and 14<z<15):
    face.appearance=paint('gold')
 APP.activeViewport.visualStyle=c.VisualStyles.ShadedVisualStyle
 view(32,-600,162,cz=28)
 photo(folder+'/Previews/Profiles.png',2300,1040)
 assert D.exportManager.execute(D.exportManager.createFusionArchiveExportOptions(folder+'/Profiles.f3d'))

def kit(folder):
 # Divide the shell along seams clear of the vents, switches and display.
 sources={}
 for idx in [0,1,6]:
  for b in R.occurrences.item(idx).bRepBodies:
   if b.name in ['Outer frame','Deck surround','Service panel','Capture strip','Adjustable magnet collar']:
    sources[b.name]=M.copy(b)
 start()
 APP.activeDocument.name='Gambit - Panel cuts'
 def save(g,b,k,name):
  body=add(g,b,k,name)
  assert body.lumps.count==1, name
  opt=D.exportManager.createSTLExportOptions(body,folder+'/Print/'+name+'.stl')
  opt.unitType=f.DistanceUnits.MillimeterDistanceUnits
  opt.meshRefinement=f.MeshRefinementSettings.MeshRefinementHigh
  opt.isBinaryFormat=True
  assert D.exportManager.execute(opt),name
 def interp(a,l,r,u,v):
  b=M.copy(a)
  op(b,box((l+r)/2,(u+v)/2,-105,r-l,v-u,120),f.BooleanTypes.IntersectionBooleanType)
  return b
 for source,tag,k in [('Outer frame','Wall','pine'),('Deck surround','Deck','sage'),('Service panel','Floor','edge')]:
  g=group(tag)
  for i,(l,r) in enumerate([(-301,-100),(-100,122),(122,301)]):
   for j,(u,v) in enumerate([(-301,-100),(-100,100),(100,301)]):
    if i==j==1 and tag!='Floor': continue
    key=tag+'-'+'ABC'[i]+str(j+1)
    cuts=[(l,r,'')]
    if tag=='Deck' and j==1:
     x=221 if i==2 else -221
     cuts=[(l,x,'a'),(x,r,'b')]
    for startX,endX,suffix in cuts:
     b=interp(sources[source],startX,endX,u,v)
     save(g,pose(b,(i-1)*10,(j-1)*10,0),k,key+suffix)
 g=group('Repeat parts | one of each')
 save(g,box(0,0,-2,199.95,199.95,1),'pine','Field-substrate')
 save(g,box(0,0,-1,49.94,49.94,1),'cream','Square')
 save(g,pose(interp(sources['Capture strip'], -301,301,0,202),-80 if sources['Capture strip'].boundingBox.minPoint.x>0 else 80,-100,0),'black','Half-tray')
 save(g,sources['Adjustable magnet collar'],'gold','Collar')
 assert D.exportManager.execute(D.exportManager.createFusionArchiveExportOptions(folder+'/PanelCuts.f3d'))

def check_travel():
 # Conservative swept bounding boxes for the rigid motion parts.
 # Excludes flexible belts and wires. Positive volume intersection only.
 def bounds(b):
  b=b.boundingBox
  return [tuple(10*n for n in p.asArray()) for p in (b.minPoint,b.maxPoint)]
 moving=[]
 fixed=[]
 for ix in [0,1,3,6,7,8,9]:
  for b in R.occurrences.item(ix).bRepBodies:
   n=b.name.split(' (')[0]
   (x,y,z),(a,v,h)=bounds(b)
   if ix==7 and n=='GT2 straight run':continue
   if ix==6 and n in ['X carriage','Keeper plate','Slotted fastener','Adjustable magnet collar','Electromagnet envelope 20 x 19','Coil','Pole','Belt clamp']:
    moving.append((n,(x-221,y-180,z),(a+221,v+180,h)))
   elif (ix==6 and n in ['Y bearing block','End seal','X bridge','X guide 550']) or (ix==7 and abs(y+v)<30):
    moving.append((n,(x,y-180,z),(a,v+180,h)))
   elif n not in ['Outer frame','Lower reveal','Perimeter accent','Deck surround']:
    fixed.append((n,(x,y,z),(a,v,h)))
 problems=set()
 for n,lo,hi in moving:
  if lo[0]<-294 or hi[0]>294 or lo[1]<-294 or hi[1]>294 or hi[2]>-5:problems.add((n,'shell limits'))
  for label,low,high in fixed:
   if all(min(hi[i],high[i])-max(lo[i],low[i])>0.001 for i in range(3)):
    problems.add((n,label))
 print('Rigid travel bounds',len(moving),len(fixed),sorted(problems))

def exploded(folder):
 # Call on a fresh copy. Leave this document separated for inspection.
 for i,z in enumerate([0,720,720,720,815,815,235,235,465,60]):
  R.occurrences.item(i).transform2=matrix(0,0,z)
 APP.activeViewport.visualStyle=c.VisualStyles.ShadedVisualStyle
 view(480,-1150,480,cz=375)
 photo(folder+'/Previews/Exploded.png',1800,2480)
 assert D.exportManager.execute(D.exportManager.createFusionArchiveExportOptions(folder+'/Exploded.f3d'))

def run(context):
 build()
 validate()
 check_travel()
