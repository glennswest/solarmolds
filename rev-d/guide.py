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
 txt(40,39,'SM-01    /    REV D',13,True);txt(220,39,'mm     /     '+scale+'     /     11 × 17 in at 100%     /     Use stated dimensions',12)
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
# Section through the two center connections, looking across the seat.
steel='#3B5366'
page(1,'Bolted center joint   /   section through one seat','1:1')
s=72/25.4
def section(a,b):return 612+a*s,125+b*s
def block(a,b,w,h,col):
 shape(rect(w,h),lambda u,v:section(u+a,v+b),col,.7)
half=6.5*T
block(-half,20,2*half,58,pale)
for sign in [-1,1]:
 q=sign*4*T
 # Clip the long members at the drawing boundaries.
 tip=[pt(4,8),*blend(4,80,90,0),pt(188,80),pt(188,-18),
      *blend(139,-18,180,90),*blend(139,0,90,180),*blend(4,0,180,90)][:-1]
 shape(tip,lambda a,b:section(sign*a,b+floor),wood)
 block(q-8,20,16,138,'#FFFFFF')
 for z in (17,158):block(q-18.5,z,37,3,steel)
 block(q-6,17,12,160,steel)
 block(q-11,9,22,8,steel)
 block(q-11,161,22,10,steel)
txt(612,247,'CENTER SUPPORT',13,True,teal,'mid')
txt(195,457,'BEAM',13,True,ink,'mid');txt(1029,457,'BEAM',13,True,ink,'mid')
dim(612-half*s,612+half*s,125+20*s,98,'237.33 overall width')
dim(612-4*T*s,612+4*T*s,125+177*s,652,'146.05 bolt centers')
txt(612,595,'8 mm gap',12,True,ink,'mid');line(612,588,612,545,teal)
txt(94,269,'M12 × 160 from below',12,True)
txt(94,247,'Ø16 cast passages',12)
txt(94,225,'37 × 3 washers',12)
txt(960,269,'20 deep underside relief',12,True)
txt(960,247,'9 nominal head clearance',12)
txt(960,225,'Diagram uses hex envelopes',12)
c.showPage()
page(2,'Dry fit   /   three supports and four keyed beams','1:7')
s=72/25.4/7
def plan(u,v):return 168+u*s,146+v*s
for x,n in zip([axes[0],mid,axes[-1]],[5,13,5]):
 shape(rect(n*T,L),lambda u,v:plan(x+u-n*T/2,v),pale)
for j in stations:
 for i in range(2):
  shape(rect(length,4*T),lambda u,v:plan(u+i*(length+gap),v+j-2*T),wood)
 for a in axes:bore(*plan(a,j),6)
for a,b in zip(axes,axes[1:]):
 dim(plan(a,0)[0],plan(b,0)[0],plan(a,L)[1],650,round(b-a,2))
dim(146,146+L*s,plan(axes[0]-Z/2,0)[0],122,'1160',True)
txt(310,381,'Beam length 1090',14,True);txt(731,381,'Two rows of four bolts',14,True)
txt(340,178,'HIGH END',12,True,teal);txt(340,572,'LOW END',12,True,teal)
txt(45,102,'Bolt dimensions are center to center. Seat rows are 425 and 880 from the high end. Panel clamps, reinforcement and ground anchorage are outside this fit study.',12,True)
c.showPage()
page(3,'Support mold   /   one frame profile, two stacks','1:3')
s=72/25.4/3
f=mold(support,45,106,s)
for j in stations:
 a,b=f(j,0)
 c.setDash(4,3)
 for dx in [-8,8]:line(a+dx*s,b-50*s,a+dx*s,b+160*s,rust)
 c.setDash()
 txt(a,327,f'{j} from high end',12,True,teal,'mid')
dim(45,45+1200*s,106,84,'1200')
note(474,612,'Cut A six times and B once','Stack 13 frames for the center. Reuse the bottom 5 for each outer support.','Fit both stacks to the same backing. The seat is 100 wide × 32 deep.','The opposite 80 wide relief clears the bolt head and washer.','Dashed lines mark removable cores. Do not cut slots in the frame.')
note(474,446,'Register the long drill guide on the straight edge','Two Ø16.5 bores at 445 and 900 from the tall outside end.','Bore through frames 3 and 11 for the center. Frame 3 alone serves each end.')
c.showPage()
page(4,'Beam mold and drilling templates','1:3')
f=mold(cross,60,460,s)
for u in (inset,length-inset):
 c.setDash(4,3)
 for dx in [-8,8]:line(*f(u+dx,-58),*f(u+dx,120),rust)
 c.setDash()
dim(60,60+1170*s,460,432,'1170')
for i,(_,_,w,d,pins) in enumerate(jigs):
 y=281-i*142
 shape(rect(w,d),lambda u,v:(48+u*s,y+v*s),gray)
 for a in pins:bore(48+a*s,y+d*s/2,8.25*s)
 txt(680 if i==0 else 617,y+d*s/2-4,['SUPPORT   /   1200 × 91.28     /     Ø16.5 at 445 and 900','BEAM   /   1170 × 73.03     /     Ø16.5 at 109.025 and 1060.975'][i],12,True,ink,'mid')
txt(52,97,'Cut C once. Stack four beam frames on one backing. Drill on the seam between frames 2 and 3. Guide offsets start at the outside left edge.',12,True)
c.showPage();c.save()
