from design import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pathlib import Path
c=Canvas('guide.pdf',pagesize=(1224,792))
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
 txt(40,39,'SM-01    /    REV C',13,True);txt(220,39,'mm     /     '+scale+'     /     11 × 17 in at 100%     /     Use stated dimensions',12)
 txt(1184,39,f'{i:02}    /    03',14,True,teal,'right')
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
 line(x,v,u,v,teal);txt((x+u)/2,v+6,t,12,True,teal,"mid");c.restoreState()
def mold(spec,x,y,s):
 a,p,drills,e,marg,n=spec
 def f(u,v):return x+(u+e)*s,y+(v+marg)*s
 shape(a,f,wood,1,p)
 for u,v in drills:bore(*f(u,v),s*3.5)
 return f
page(1,'Three supports and four drop-in crossmembers','1:7')
s=72/25.4/7
x,y=175,139
def plan(u,v):return x+u*s,y+v*s
for i in range(3):
 shape(rect(Z,L),lambda u,v:plan(u+i*P-Z/2,v),pale)
for j in stations:
 for i in range(2):
  shape(rect(length,4*T),lambda u,v:plan(u+i*P+3,v+j-2*T),wood)
c.setDash(6,4)
for a,b,_ in edges(rect(2278,1133*m.cos(m.radians(15)))):
 line(*plan(a[0]-90,a[1]+32.8),*plan(b[0]-90,b[1]+32.8),rust)
c.setDash()
for i in range(2):dim(x+i*P*s,x+(i+1)*P*s,y+L*s,642,'1049 centers')
dim(y,y+L*s,x-Z*s/2,94,'1160',True)
txt(300,528,'LOW END',13,True,teal);txt(300,189,'HIGH END',13,True,teal)
txt(231,399,'Reference panel projection   /   2278 × 1133 at 15°',13,True,rust)
txt(687,398,'6 mm gap at center support',12,True)
line(680,400,x+P*s,y+425*s)
txt(60,93,'Plan view  /  Nominal fit only. The seats are open above. Panel mounts, reinforcement, anchors and uplift resistance require separate design.',13,True)
c.showPage()
page(2,'Support mold   /   two open seats','1:3')
s=72/25.4/3
f=mold(support,45,106,s)
for j in stations:
 a,b=f(j,floor)
 line(a,b,a,315,teal)
 txt(a,327,f'{j} from high end',12,True,teal,'mid')
dim(45,45+1200*s,106,84,'1200')
note(495,615,'Five frames on one solid contoured backing','Cavity length 1160   /   nominal thickness 91.28   /   17.40 L per support','The seat centers are measured from the tall end of the casting.','Each seat is 100 wide × 32 deep, with R8 corners and 84 of flat bearing surface.','The section below each seat is 78 high. Leave the two tabs on every frame.')
note(505,455,'Cut A twice and B once','16 × Ø7 per piece. Drill all layers before profiling.','Use M6 bolts and countersink the upper frame only.')
c.showPage()
page(3,'Crossmember mold   /   cut C once','1:3')
f=mold(cross,80,462,s)
dim(80,80+1123*s,462,432,'1123')
dim(462,462+160*s,80,57,'160',True)
note(64,376,'Four frames and one solid backing','Each frame forms the same rounded rectangular cavity.','Length 1043   /   height 80   /   thickness 73.03   /   R8 corners','10 × Ø7 per piece. Use M6 flat heads flush with the top.','Cast four identical members, about 6.09 L each.','Stand each one on its 73.03 wide edge after stripping.')
note(64,216,'Trial assembly','Lower two members into each pair of aligned seats. Center','the 6 gap on the middle support. Allow for rounding and','casting variation. Dry-fit a sample before repeating the pour.')
txt(733,378,'Seat section   /   1:1',14,True,teal)
z=72/25.4
def section(u,v):return 889+u*z,132+(v-floor)*z
sectionpath=[pt(-88,60),pt(-88,web),*notch(0),pt(88,web),pt(88,60)]
shape(sectionpath,section,pale)
shape(rect(4*T,h),lambda u,v:section(u-2*T,v+floor),wood)
txt(889,235,'73.03 × 80',14,True,ink,'mid')
txt(889,166,'5.49 per side on flat',12,True,ink,'mid')
c.showPage();c.save()
