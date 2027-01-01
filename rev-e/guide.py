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
 txt(40,705,title,28,True);txt(1184,710,'FIT PROTOTYPE    /    NO STRUCTURAL RATING',12,True,rust,'right')
 line(40,687,1184,687,teal,1.6);line(40,65,1184,65)
 txt(40,39,'SM-01    /    REV E',13,True);txt(220,39,'mm     /     '+scale+'     /     11 × 17 in at 100%     /     Use stated dimensions',12)
 txt(1184,39,f'{i:02}    /    04',14,True,teal,'right')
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
# Nominal section of the left end joint, looking along the support.
steel='#485F70'
page(1,'Closed outer face and flush joint','1:1')
s=72/25.4
def f(x,y):return 184+x*s,228+y*s
def block(x,y,w,d,col):
 shape(rect(w,d),lambda a,b:f(x+a,y+b),col,.6)
face=axes[0]-5*T
wall=axes[0]+2*T
shape([pt(face,0),pt(wall,0),pt(wall,floor),pt(-4,floor),pt(-4,110),pt(face,110)],f,pale)
tip=[*blend(0,58,180,90),*blend(0,110,90,0,4),pt(222,110),pt(222,26),*blend(135,26,180,90),*blend(135,58,90,180)]
shape(tip,f,wood)
q=axes[0]
block(q-10,22,20,36,steel);block(q-5,34,10,24,'#FFFFFF')
block(q-7,58,14,34,'#FFFFFF');block(q-16,92,32,18,'#FFFFFF')
block(q-12,92,24,2,steel);block(q-5,39,10,55,rust);block(q-8,94,16,10,rust)
block(q-15.5,104,31,6,wood)
dim(*[f(v,0)[0] for v in (face,wall)],228,185,'127.79')
dim(228,f(0,110)[1],f(face,0)[0],85,'110',True)
dim(*[f(v,0)[0] for v in (0,q)],f(0,110)[1],600,'69.025')
txt(163,303,'OUTER SUPPORT',12,True,teal)
txt(610,443,'BEAM',13,True)
txt(180,128,'The beam end stops 4 short of the inside face. The continuous outer skin is one sheet thickness.',13,True)
txt(180,100,'All insert and fastener dimensions are appearance envelopes. No load capacity or final hardware specification is implied.',12)
note(842,614,'Top access','Ø31 × 6 removable cover','Ø32 × 18 flat-bottom recess','Ø16 × 10 head envelope','Ø24 × 2 washer','Ø14 beam passage')
note(842,438,'Permanent insert','Ø20 × 36 placeholder','M10 × 55 bolt envelope','19 nominal engagement','22 concrete below insert')
note(842,284,'Center support','Same connection on both sides.','219.08 wide with 8 between beams.','One insert per beam end.')
c.showPage()
page(2,'How the threads stay in the casting','Schematic')
note(60,636,'1     Before pouring','The temporary screw passes through the plywood','seat tab into the insert. Its head stays accessible.','The insert mouth sits flush against the mold.')
note(449,636,'2     When stripping','Unscrew the holder through the same opening.','The insert stays embedded. The flat bottom','has no bolt or opening.')
note(838,636,'3     Final appearance','The permanent bolt goes in from above.','Its head sits below the beam surface.','A removable cover hides the recess.')
for i,x in enumerate([214,603,992]):
 def b(u,v,w,d,col):shape(rect(w,d),lambda a,c:(x+u+a,210+v+c),col,.8)
 b(-132,0,264,145,pale)
 b(-25,55,50,90,steel);b(-12.5,85,25,60,'#FFFFFF')
 if i==0:
  b(-132,145,264,137,wood);b(-14,145,28,137,'#FFFFFF')
  b(-12.5,98,25,184,rust);b(-23,282,46,20,rust)
 elif i==1:
  b(-12.5,198,25,100,rust);b(-23,298,46,20,rust)
  line(x+44,379,x+44,489,teal,2);line(x+37,479,x+44,489,teal,2);line(x+51,479,x+44,489,teal,2)
 else:
  b(-132,145,264,130,wood);b(-17.5,145,35,85,'#FFFFFF');b(-40,230,80,45,'#FFFFFF')
  b(-30,230,60,5,steel);b(-12.5,97.5,25,137.5,rust);b(-20,235,40,25,rust);b(-38.75,260,77.5,15,wood)
 txt(x,176,['Plywood tab above the insert','Holder out, socket stays','Beam above the insert'][i],13,True,teal,'mid')
txt(60,111,'The first two sections are rotated for clarity. The support is poured on its side, so the temporary screw is horizontal in the actual mold.',13,True)
c.showPage()
page(3,'One support profile with a closed outer layer','1:3')
s=72/25.4/3
f=mold(support,45,106,s)
for j in stations:
 a,b=f(j,0)
 c.setDash(4,3)
 for dx in (-5.5,5.5):line(*f(j+dx,floor),*f(j+dx,160),rust)
 c.setDash()
 line(a,b+160*s,a,317,teal)
 txt(a,327,f'{j} from tall end',12,True,teal,'mid')
dim(45,45+1200*s,106,84,'1200')
note(485,623,'A × 6 and B × 1   /   16 mold bolts','Center uses 12 tabbed frames. Outer uses 1 plain frame on the backing','with 6 tabbed frames above. Mirror the second outer mold left to right.','The plain frame fills the outside wall. The backing adds no casting depth.')
note(485,484,'Edge drilling   /   Ø11 holder holes','Use the 555 guide against the straight inner rim. Offset its start 395 from the','tall outside edge, measured along X. Drill 102 through the tab only.','Center axes are 2 and 10 sheets from the backing. Outer axis is 5 sheets up.')
c.showPage()
page(4,'Beam mold and edge drilling guides','1:3')
f=mold(cross,60,495,s)
for u in (inset,length-inset):
 c.setDash(4,3)
 for dx in [-7.25,7.25]:line(*f(u+dx,-64),*f(u+dx,0),rust)
 for dx in [-16.25,16.25]:line(*f(u+dx,52),*f(u+dx,92),rust)
 c.setDash()
dim(60,60+1170*s,495,471,'1170')
for i,(_,_,w,d,pins,diam) in enumerate(jigs):
 y=355-i*112
 shape(rect(w,d),lambda u,v:(48+u*s,y+v*s),gray)
 for a in pins:bore(48+a*s,y+d*s/2,diam*s/2)
 txt(48+w*s/2,y+d*s/2-4,['SUPPORT   /   555 long   /   Ø11 at 50 and 505','BEAM   /   Ø14.5 at 109.025 and 1060.975   /   bottom edge','BEAM   /   Ø32.5 at 109.025 and 1060.975   /   top edge'][i],12,True,ink,'mid')
note(625,409,'C × 1   /   4 frames and 1 solid backing','Align the beam guides across the four frames only. The two','different drill sizes meet on each beam axis. Withdraw the','stepped former toward the larger opening.')
txt(48,91,'Nominal stock 18.25625. Template bores are centered across the 73.025 guide width. The stepped former has a Ø14 pin and Ø32 collar.',12,True)
c.showPage();c.save()
