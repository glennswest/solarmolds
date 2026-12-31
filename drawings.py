from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pathlib import Path
src=Path('generate.py').read_text()
exec(src.split('steps=[]')[0])


c=Canvas('solar-mold.pdf',pagesize=(1224,792))
c.setTitle('PV concrete base | CNC formwork drawings')
ink='#163043'; teal='#006D70'; pale='#C2E3DE'; wood='#EDC78F'; gray='#EDF1F2'; rust='#9D431F'
def line(x,y,u,v,col=ink,w=.7):
 c.setLineWidth(w);c.setStrokeColor(HexColor(col));c.line(x,y,u,v)
def txt(x,y,t,n=12,b=False,col=ink,align='left'):
 c.setFont('Helvetica-Bold' if b else 'Helvetica',n);c.setFillColor(HexColor(col));getattr(c,{'left':'drawString','mid':'drawCentredString','right':'drawRightString'}[align])(x,y,str(t))
def box(x,y,w,h,color=gray):
 c.setFillColor(HexColor(color));c.rect(x,y,w,h,fill=1,stroke=0)
def page(i,title,scale):
 txt(40,748,'SOLAR   /   CNC FORMWORK                                      15°   PV CONCRETE BASE',12,True,teal)
 txt(40,705,title,28,True);txt(1184,710,'DRAFT     /     CHECK PANEL FIT BEFORE CUTTING',12,True,rust,'right')
 line(40,687,1184,687,teal,1.6);line(40,65,1184,65)
 txt(40,39,'SM-01    /    REV B',13,True);txt(220,39,'mm     /     '+scale+'     /     11 × 17 in at 100%     /     Use stated dimensions',12)
 txt(1184,39,f'{i:02}    /    05',14,True,teal,'right')
def note(x,y,title,*rows):
 txt(x,y,title,14,True,teal)
 for i,t in enumerate(rows):txt(x,y-20*(i+1),t,12)
def shape(poly,f,color=wood,lw=1,cut=None):
 p=c.beginPath()
 trace(p,poly,f)
 if cut:trace(p,cut,f)
 c.setLineWidth(lw);c.setStrokeColor(HexColor(ink));c.setFillColor(HexColor(color));c.drawPath(p,fill=1,stroke=1,fillMode=0)
def trace(p,poly,f):
 p.moveTo(*f(*poly[0][:2]))

 for (x,y,b),(u,v,_) in zip(poly,poly[1:]+poly[:1]):
  if b:
   k=(1-b*b)/(4*b);a=(x+u)/2-(v-y)*k;d=(y+v)/2+(u-x)*k
   t=m.atan2(y-d,x-a);rad=m.hypot(x-a,y-d)
   for j in range(1,61):
    q=t+4*m.atan(b)*j/60;p.lineTo(*f(a+rad*m.cos(q),d+rad*m.sin(q)))
  else:p.lineTo(*f(u,v))
 p.close()
def bore(x,y,r=3.3):
 c.setFillColor(HexColor('#FFFFFF'));c.setStrokeColor(HexColor(ink));c.setLineWidth(.7);c.circle(x,y,r,fill=1)
def dim(x,u,y,v,t,vert=False):
 c.saveState()
 if vert:c.transform(0,1,-1,0,0,0);y,v=-y,-v
 for a in (x,u):
  line(a,y,a,v+(4 if v>y else -4),teal,.5);line(a-3,v-4,a+3,v+4,teal,1.3)
 line(x,v,u,v,teal);txt((x+u)/2,v+6,t,12,True,teal,'mid');c.restoreState()
def leader(x,y,u,v,t):
 line(x,y,u,v,teal);line(u,v,u+13,v,teal);txt(u+17,v-4,t,12,True,teal)
def view(x,y,s):return lambda a,b:(x+a*s,y+b*s)
s=72/25.4/3
page(1,'Casting profile and thickness','1:3')
x,y=65,187
f=view(x,y,s);shape(casting,f,pale)
dim(x,x+s*L,y,149,'1160');dim(y,y+s*high,x,49,'475.82',True);dim(y,y+s*low,x+s*L,1180,'165',True)
c.setDash(7,4);line(*f(0,high),*f(L,low),rust);c.setDash()
txt(523,538,'15° bearing plane',14,True,rust)
dim(y,y+s*110,x+s*560,x+s*604,'110',True)
leader(*f(235,149),335,395,'R145');leader(*f(1032.43,127.57),970,401,'R60')
txt(455,627,'Bearing reference points',15,True,teal)
txt(455,604,'55 from each end  /  1050 horizontal  /  1087.04 along slope')
txt(455,581,'Confirm the support spacing and anchor details with the panel system.')
for a in (55,1105):bore(*f(a,high-a*slope),3)
txt(82,110,'SIDE POUR',12,True,teal);txt(210,110,'Five 23/32 in frames give 91.28 mm nominal thickness and 17.99 L. All four casting corners have R8 rounds.')

c.showPage()
page(2,'Assembled mold and bolt locations','1:4')
s=72/25.4/4;x,y=85,212;f=view(x,y,s)
shape(outer,f,wood)
shape(casting,f,pale)
for i,(a,b) in enumerate(holes):
 X,Y=f(a,b);bore(X,Y);txt(X+6,Y-3,i+1,9,True)
dim(x-E*s,x+(L+E)*s,y-50*s,139,'1200')
dim(y-50*s,y+(high+50)*s,x-E*s,42,'575.82',True)
txt(360,530,'ONE FRAME PER LAYER',14,True)


txt(360,504,'16 × Ø7 through all layers for M6 bolts')
txt(360,481,'Countersink upper face of top layer only.')
txt(360,458,'Hole numbers correspond to the table at right.')
txt(425,245,'OPEN CAVITY',14,True,teal)
txt(963,630,'Backing drill table',15,True,teal)
for j,row in enumerate([('ID','X','Y')]+[(str(i+1),f'{a+E:.2f}',f'{b+50:.2f}') for i,(a,b) in enumerate(holes)]):
 Y=596-j*25
 if j%2==0:box(956,Y-6,228,24)
 for X,t in zip([971,1020,1110],row):txt(X,Y,t,12,j==0)
txt(963,156,'Origin at lower left of backing',11,True)
txt(963,134,'+X right     /     +Y up',11)
txt(50,95,'Backing follows the same outer profile and hole pattern. Leave its center solid. All coordinates are local to the part.',13)
c.showPage()
page(3,'One-piece frame and matching backing','1:3')
s=72/25.4/3;x,y=65,119;f=view(x,y,s)
shape(outer,f,wood,1,casting)




for a,b in holes:bore(*f(a,b))


dim(x,x+110*s,y+high*s,653,'110');dim(x+1050*s,x+1160*s,y+215*s,450,'110')
leader(*f(110,445),240,585,'R8   /   15° pad')
leader(*f(163.28,300),342,501,'20° from vertical')
leader(*f(266.78,187.82),381,412,'R95 outer')
leader(*f(234,150),115,335,'R145 inner')
leader(*f(1000,170),864,463,'R10 outer')
leader(*f(1032.43,127.57),902,194,'R60')
leader(*f(1053,192),1085,389,'R8')
dim(y+110*s,y+160*s,x+500*s,x+550*s,'50',True)
note(585,620,'Arc centers from the casting origin','X 333.95   Y 255     /     R145 and R95','X 990.00   Y 170     /     R60 and R10','Origin at the high end on the flat bottom.','110 pad runs are to theoretical sharp corners.')
txt(87,145,'20 mm end walls    /    50 mm bottom wall    /    R8 at all four cavity corners and both pad transitions    /    Bore coordinates on sheet 2',12,True)


c.showPage()
page(4,'Stacking and assembly','Exploded view, schematic')
def iso(a,b,z):return (82+a*.475+b*.25,115+b*.29+a*.057+z)
for i in range(6):
 z=i*71
 for dz in (-10,-5,0):
  shape(outer,lambda u,v:iso(u,v,z+dz),('#CFDADF' if i==0 else wood) if not dz else '#AD865D',.6,casting if i else None)
 for u,v in holes:bore(*iso(u,v,z),2)




 txt(40,110+z,'B' if i==0 else str(i),12,True,teal)
note(835,645,'01   Prepare the stack','Seal faces, cut edges and bores. Let dry.','Stack five continuous frames on the matching','solid backing B. Keep all faces aligned.')
note(835,522,'02   Fasten','Use 16 M6 flat-head bolts, washers and nuts.','Allow for the measured stack plus washer,','nut and thread clearance. Tighten evenly.','Keep heads flush for screeding.')

note(835,379,'03   Cast on a level support','Allow clearance for nuts underneath. Seal','seams and apply compatible form release.','Trial-fill to check for leaks or movement.','Strike the top flush with the rails.')
note(835,235,'04   Strip the form','After adequate curing, support the casting.','Remove bolts and lift the frames straight up,','one at a time. No draft is built in. Test release','before committing to repeated pours.')
c.showPage()
page(5,'48 × 48 CNC layouts','1:12')
s=72/25.4/12
for name,X in [('A',118),('B',705)]:
 txt(X,646,'JOB '+name+('    /    RUN TWICE' if name=='A' else '    /    RUN ONCE'),14,True,teal)
 Y=338;shape(rect(1218,1218),view(X,Y,s),gray)
 lines=iter(Path(name+'-mm.dxf').read_text().splitlines());pieces=[]





 for key,v in zip(lines,lines):
  if key=='0':pieces.append((v,[]))
  elif key in ('10','20','42'):pieces[-1][1].append(float(v))
 for kind,p in reversed(pieces):
  if kind=='LWPOLYLINE':
   poly=list(zip(*[iter(p)]*3))
   shape(poly,view(X,Y,s),wood if len(poly)==12 else gray,.6)
 for kind,p in pieces:
  if kind=='CIRCLE':bore(*view(X,Y,s)(*p),1)
 dim(X,X+1218*s,Y,318,'1218 nominal')
 txt(X,289,'Two frames per blank' if name=='A' else 'One frame above one solid backing',13,True)
note(53,246,'Stock  /  two 23/32 in plywood sheets','Crosscut into three usable half sheets and keep the fourth for spares.','Allow for saw kerf. Use at least 1217 × 1205 with full width along X.','Check measured stock and machine travel before routing.','Four 1 in frames use job A twice plus backing-mm.dxf on a separate blank.')
note(653,246,'CAM  /  lower-left origin in mm','Use a 1/4 in cutter. Verify at least 1206.35 travel across the profile.','Bore Ø7 first, cut inside the cavity and outside the perimeter.','Secure both waste and frame. Keep clamps clear of narrow margins.','Simulate toolpaths. Actual casting thickness equals the stack height.')








txt(53,108,'Photo-based prototype. No physical pour or structural validation. Check panel fit, anchorage and site loads separately.',13,True,rust)
c.showPage();c.save()