"""Generate the side-pour form. Units mm. Requires SolidCraft CLI for CAD."""
import math as m, json, subprocess, sys
from pathlib import Path
T=float(sys.argv[1]) if len(sys.argv)>1 else 18.25625
N=7
P=float(sys.argv[2]) if len(sys.argv)>2 else 1090
L=1160
pad=110
low=165
web=110
slope=m.tan(m.radians(15))
high=low+L*slope
M=50
Z=N*T
assert 18<=T<=19.5 and 900<=P<=1100
# Traverse the concrete contact face from high to low end.
angle=m.radians(20)
R,r=145,60
Y=high-pad*slope
cx=pad+(Y-web-R)*m.tan(angle)+R/m.cos(angle)
cy=web+R
dx=L-pad-r
dy=web+r
def polar(x,y,r,a):
    return (x+r*m.cos(m.radians(a)),y+r*m.sin(m.radians(a)))
def pt(x,y,b=0):
    return (x,y,b)
def arc(x,y,r,a,b):
    return pt(*polar(x,y,r,a),m.tan(m.radians(b-a)/4))
# 8 mm internal rounds where the pad turns into the recess
def blend(x,y,a,b,radius=8):
    offset=radius*abs(m.tan(m.radians((a-b)/2)))
    start=polar(x,y,-offset,a)
    end=polar(x,y,offset,b)
    return [pt(*start,m.tan(m.radians(b-a)/4)),pt(*end)]
rail=[pt(0,high),*blend(pad,Y,-15,-70),arc(cx,cy,R,200,270),pt(cx,web),
      arc(dx,dy,r,270,360),pt(L-pad,dy),*blend(L-pad,low+pad*slope,90,-15),pt(L,low),
      pt(L,low+M),pt(L-pad-M,low+M+(pad+M)*slope),
      arc(dx,dy,r-M,360,270),pt(dx,web+M),
      arc(cx,cy,R-M,270,200),pt(*polar(cx,cy,R-M,200)),
      pt(pad+32,Y+M-32*slope),pt(0,high+M)]
def rect(w,h):
    return [pt(0,0),pt(w,0),pt(w,h),pt(0,h)]
def edges(poly):
    for (x,y,b),(u,v,_) in zip(poly,poly[1:]+poly[:1]):
        mid=((x+u+b*(v-y))/2,(y+v-b*(u-x))/2) if b else None
        yield [x,y],[u,v],mid
def area(poly):
    a=0
    for (x,y,b),(u,v,_) in zip(poly,poly[1:]+poly[:1]):
        a+=(x*v-y*u)/2
        if b:
            t=4*m.atan(b)
            a+=((x-u)**2+(y-v)**2)*(t-m.sin(t))/(8*m.sin(t/2)**2)
    return a

casting=[*blend(0,0,180,90),*blend(0,high,90,-15),*rail[1:9],
         *blend(L,low,-15,-90),*blend(L,0,-90,-180)]
E=20
outer=[pt(-E,-M),pt(L+E,-M),pt(L+E,low+M),*rail[10:],pt(-E,high+M)]
holes=[(x,-25) for x in (50,315,580,845,1110)]+[(0,-25),(-10,240),(0,high+22),(L,-25),(L,low+25)]
holes += [(50,high-50*slope+25),(185,320),(330,135),(620,135),(900,135),(1110,low+50*slope+25)]

# R8 rounded notches, tangent to the horizontal web. Angles are signed.
stations=(425,880)
plain=casting.copy()
floor=58
def notch(center):
    a,b=center-2*T-6,center+2*T+6
    return [*blend(a,web,0,-90,4),*blend(a,floor,-90,0,4),
            *blend(b,floor,0,90,4),*blend(b,web,90,0,4)]
i=casting.index(pt(cx,web))+1
casting[i:i]=notch(stations[0])+notch(stations[1])
support=outer,casting,holes,E,M,N
length=P
gap=8
inset=4*T-gap/2
mid=length+gap/2
axes=(inset,mid-4*T,mid+4*T,2*mid-inset)
# Beam end shoulders sit clear of the sides of both types of support.
shoulder=135
assert shoulder-8>inset+2*T

h=web-floor
beam=[*blend(0,0,180,90),*blend(0,h,90,0,4),*blend(length,h,0,-90,4),*blend(length,0,-90,-180)]
beam+= [*blend(length-shoulder,0,180,270),*blend(length-shoulder,-32,270,180),
        *blend(shoulder,-32,180,90),*blend(shoulder,0,90,180)]
boundary=[pt(x-40,y-64) for x,y,_ in rect(length+80,h+104)]
bolts=[(x,y) for x in (-20,length/4,length/2,3*length/4,length+20) for y in (-48,h+20)]
cross=boundary,beam,bolts,40,64,4
assert floor+h<high-(stations[-1]+2*T)*slope

def cad(tag,profiles,targets=(),points=(),thickness=0):
    steps=[]
    def add(command,**params):
        steps.append(dict(command=command,params=params))
    add('parameters.add',name='stock',expression=f'{T} mm')
    expected={}
    for name,plane,offset,depth,loops in profiles:
        add('sketch.create',plane=plane,offset=offset,name=name+'Outline')
        def fixed(p):
            return [f'{v:.10f} mm + 0*stock' for v in p]
        for poly in loops:
            for a,b,mid in edges(poly):
                if mid: add('sketch.arc.three_point',start=fixed(a),end=fixed(b),through=fixed(mid))
                else: add('sketch.line',points=[fixed(a),fixed(b)],infer=False)
        add('sketch.solve')
        add('sketch.finish')
        if name.startswith('Face'):
            target='Support'+name[-1]
            add('solid.extrude',name=name,targets=[target],operation='join',distance='stock')
            expected[target]+=abs(area(plain))*T
            continue
        add('solid.extrude',name=name,body_name=name,operation='new',distance=f'{depth}*stock')
        expected[name]=(abs(area(loops[0]))-sum(abs(area(q)) for q in loops[1:])-len(points)*m.pi*3.5**2)*T*depth
    for i,(x,y) in enumerate(points):
        add('solid.cylinder',name=f'Clearance{i+1}',base=[x,y,'-stock-1 mm'],height=f'{thickness+1}*stock+2 mm',
            diameter=7,operation='cut',targets=targets)
    def bore(title,start,direction,diam,span,loss):
        add('solid.cylinder',name=title,base=start,axis=direction,diameter=diam,
            height=span,operation='cut',targets=list(loss))
        for key,depth in loss.items():
            expected[key]-=m.pi*(diam/2)**2*depth
    def tooling(name,x,y,z,diam,span):
        add('solid.cylinder',name=name,body_name=name,base=[x,y,z],axis=[0,1,0],
            diameter=diam,height=span,operation='new')
        expected[name]=m.pi*(diam/2)**2*span
    if tag=='cast-layout':
        for k,x in enumerate(axes):
            for j,y in enumerate(stations):
                key=f'{k+1}_{j+1}'
                post=f'Support{(1,2,2,3)[k]}'
                bar=f'Beam{k//2+1}_{j+1}'
                bore('SocketVoid'+key,[x,y,22],[0,0,1],20,37,{post:36})
                bore('Clear'+key,[x,y,57],[0,0,1],14,54,{bar:52})
                bore('Rebate'+key,[x,y,92],[0,0,1],32,19,{bar:18*(1-14**2/32**2)})
                for title,diam,z,span in [('Socket_',20,22,36),('M10_',10,39,55),
                                          ('Washer_',24,92,2),('Head_',16,94,10),('Plug_',31,104,6)]:
                    n=title+key
                    add('solid.cylinder',name=n,body_name=n,base=[x,y,z],diameter=diam,
                        height=span,operation='new')
                    expected[n]=m.pi*(diam/2)**2*span
                bore('Thread'+key,[x,y,34],[0,0,1],10,25,{'Socket_'+key:24})
                bore('WasherID'+key,[x,y,91],[0,0,1],11,4,{'Washer_'+key:2})
    elif tag=='crossmember':
        for j,x in enumerate((inset,length-inset)):
            for label,y,diam,d in [('Pin',-65,14.5,64),('Former',h-1,32.5,40)]:
                bore(f'{label}{j}',[x,y,2*T],[0,1,0],diam,d+2,{'Frame2':d/2,'Frame3':d/2})
            tooling(f'PinBody{j}',x,-72,2*T,14,106)
            tooling(f'Collar{j}',x,34,2*T,32,58)
            tooling(f'PullEnd{j}',x,92,2*T,40,10)
    else:
        # Edge bores in seamed pairs of slotted layers, clear of the plain face.
        for level in ([2,10] if thickness==12 else [5]):
            for j,x in enumerate(stations):
                bore(f'Holder{level}_{j}',[x,floor-1,level*T],[0,1,0],11,104,
                     {f'Frame{level}':51,f'Frame{level+1}':51})
                suffix=f'{level}_{j}'
                tooling('Insert'+suffix,x,22,level*T,20,36)
                bore('Thread'+suffix,[x,34,level*T],[0,1,0],10,25,{'Insert'+suffix:24})
                tooling('Holder'+suffix,x,40,level*T,10,120)
                tooling('Grip'+suffix,x,160,level*T,20,8)
    add('inspect.interference')
    add('inspect.measure')
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        job=Path(tmp)/'build.json'
        job.write_text(json.dumps(steps))
        result=Path(tmp)/'checks.json'
        subprocess.run(['solidcraft-cli','run',str(job),'--save',str(Path(tmp)/'model.sc'),'--out',tag+'.step','--json-out',str(result),'--results','--quiet'],check=True)
        Path(tag+'.sc').write_bytes((Path(tmp)/'model.sc').read_bytes())
        report=json.loads(result.read_text())
    fit,model=report[-2:]


    assert not any(fit[k] for k in ('count','unchecked','budget_exceeded','truncated'))
    assert model['body_count']==len(expected) and all(i.get('dof',0)==0 for i in report)
    for body in model['bodies']:
        assert body['closed'] and abs(body['volume_mm3']-expected[body['name']])<.02,(body["name"],body["volume_mm3"],expected[body["name"]])
    print(tag,len(expected),'solids; zero collisions; volumes verified',flush=True)

def export(filename,layout,spec):
    outer,casting,holes,E,M,_=spec
    data=[]
    def emit(*items):
        data.extend(str(round(i,7) if isinstance(i,float) else i) for i in items)
    emit(0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1015',9,'$INSUNITS',70,4,0,'ENDSEC',
         0,'SECTION',2,'ENTITIES')
    for X,Y,frame in layout:
        inner=plain if frame=="plain" else casting
        for x,y in holes:
            emit(0,'CIRCLE',100,'AcDbEntity',8,'BORE_7MM',100,'AcDbCircle',10,X+E+x,20,Y+M+y,30,0,40,3.5)
        for layer,p in [('PROFILE_INSIDE',inner),('PROFILE_OUTSIDE',outer)]:
            if not frame and p is inner: continue
            emit(0,'LWPOLYLINE',100,'AcDbEntity',8,layer,100,'AcDbPolyline',90,len(p),70,1)
            for x,y,b in p:
                emit(10,X+E+x,20,Y+M+y,42,b)
    if filename=='C-crossmember':
        for x,y,width,depth,pins,diam in jigs:
            for u in pins:
                emit(0,'CIRCLE',100,'AcDbEntity',8,'JIG_'+str(diam).replace('.','_')+'MM',100,'AcDbCircle',10,x+u,20,y+depth/2,30,0,40,diam/2)
            emit(0,'LWPOLYLINE',100,'AcDbEntity',8,'JIG_OUTSIDE',100,'AcDbPolyline',90,4,70,1)
            for u,v,_ in rect(width,depth):emit(10,x+u,20,y+v,42,0)
    emit(0,'ENDSEC',0,'EOF')
    Path(filename+'.dxf').write_text('\n'.join(data)+'\n')

# Drill the small beam pilot from both sides, enlarge only the top wall.
jigs=[(16,900,555,4*T,[x-375 for x in stations],11),
      (16,997,length+80,4*T,[40+inset,40+length-inset],14.5),
      (16,1094,length+80,4*T,[40+inset,40+length-inset],32.5)]

def build():
    export('A-support-pair',[(9,20,True),(9,620,True)],support)
    export('B-support-base',[(9,20,False),(9,620,'plain')],support)
    export('C-crossmember',[(16,14+173*i,i>0) for i in range(5)],cross)
    for tag,(outline,cavity,drills,_,_,count) in [('support',support),('center',(*support[:-1],12)),('crossmember',cross)]:
        names=['Backing']+[f'Frame{i+1}' for i in range(count)]
        profiles=[(n,'XY',f'{i-1}*stock',1,[outline,cavity] if i else [outline]) for i,n in enumerate(names)]
        if tag=='support': profiles[1][-1][1]=plain
        cad(tag,profiles,names,drills,count)
        gross=abs(area(cavity))*count*T
        if count==7: gross+=(abs(area(plain))-abs(area(casting)))*T
        voids=2*m.pi*(7**2*34+16**2*18) if count==4 else (4 if count==12 else 2)*m.pi*100*36
        print(tag,'litres',(gross-voids)/1e6)
    # One closed exterior on each outer support, open on both sides at center.
    layout=[('Support1','YZ',axes[0]-4*T,6,[casting]),('Face1','YZ',axes[0]-5*T,1,[plain]),
            ('Support2','YZ',mid-6*T,12,[casting]),
            ('Support3','YZ',axes[-1]-2*T,6,[casting]),('Face3','YZ',axes[-1]+4*T,1,[plain])]
    for i in range(2):
        profile=[pt(x+i*(length+gap),-floor-y,-b) for x,y,b in beam]
        for j,y in enumerate(stations):
            layout.append((f'Beam{i+1}_{j+1}','XZ',y-2*T,4,[profile]))
    cad('cast-layout',layout)
if __name__=='__main__': build()
