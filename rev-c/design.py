"""Generate the side-pour form. Units mm. Requires SolidCraft CLI for CAD."""
import math as m, json, subprocess, sys
from pathlib import Path
T=float(sys.argv[1]) if len(sys.argv)>1 else 18.25625
N=5
P=float(sys.argv[2]) if len(sys.argv)>2 else 1049
L=1160
pad=110
low=165
web=110
slope=m.tan(m.radians(15))
high=low+L*slope
M=50
Z=N*T
assert 17<=T<=19.5 and 800<=P<=1100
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
def blend(x,y,a,b):
    offset=8*abs(m.tan(m.radians((a-b)/2)))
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
floor=78
def notch(center):
    a,b=center-50,center+50
    return [*blend(a,web,0,-90),*blend(a,floor,-90,0),
            *blend(b,floor,0,90),*blend(b,web,90,0)]
i=casting.index(pt(cx,web))+1
casting[i:i]=notch(stations[0])+notch(stations[1])
support=outer,casting,holes,E,M,N
length=P-6
h=80
beam=[*blend(0,0,180,90),*blend(0,h,90,0),*blend(length,h,0,-90),*blend(length,0,-90,-180)]
boundary=[pt(x-40,y-40) for x,y,_ in rect(length+80,h+80)]
bolts=[(x,y) for x in (-20,length/4,length/2,3*length/4,length+20) for y in (-20,h+20)]
cross=boundary,beam,bolts,40,40,4
assert 4*T<84 and floor+h<high-(stations[-1]+2*T)*slope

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
        add('solid.extrude',name=name,body_name=name,operation='new',distance=f'{depth}*stock')
        expected[name]=(abs(area(loops[0]))-sum(abs(area(q)) for q in loops[1:])-len(points)*m.pi*3.5**2)*T*depth
    for i,(x,y) in enumerate(points):
        add('solid.cylinder',name=f'Clearance{i+1}',base=[x,y,'-stock-1 mm'],height=f'{thickness+1}*stock+2 mm',
            diameter=7,operation='cut',targets=targets)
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
        for x,y in holes:
            emit(0,'CIRCLE',100,'AcDbEntity',8,'BORE_7MM',100,'AcDbCircle',10,X+E+x,20,Y+M+y,30,0,40,3.5)
        for layer,p in [('PROFILE_INSIDE',casting),('PROFILE_OUTSIDE',outer)]:
            if not frame and p is casting: continue
            emit(0,'LWPOLYLINE',100,'AcDbEntity',8,layer,100,'AcDbPolyline',90,len(p),70,1)
            for x,y,b in p:
                emit(10,X+E+x,20,Y+M+y,42,b)
    emit(0,'ENDSEC',0,'EOF')
    Path(filename+'.dxf').write_text('\n'.join(data)+'\n')

def build():
    export('A-support-pair',[(9,20,True),(9,620,True)],support)
    export('B-support-base',[(9,20,False),(9,620,True)],support)
    export('C-crossmember',[(25,20+182*i,i>0) for i in range(5)],cross)
    for tag,(outline,cavity,drills,_,_,count) in [('support',support),('crossmember',cross)]:
        names=['Backing']+[f'Frame{i+1}' for i in range(count)]
        profiles=[(n,'XY',f'{i-1}*stock',1,[outline,cavity] if i else [outline]) for i,n in enumerate(names)]
        cad(tag,profiles,names,drills,count)
        print(tag,'litres',abs(area(cavity))*count*T/1e6)
    # In assembly coordinates X follows the long panel dimension and Y runs downhill.
    layout=[(f'Support{i+1}','YZ',f'{i*P} mm - 2.5*stock',5,[casting]) for i in range(3)]
    for i in range(2):
        profile=[pt(x+i*P+3,-floor-y,-b) for x,y,b in beam]
        for j,y in enumerate(stations):
            layout.append((f'Beam{i+1}_{j+1}','XZ',f'{y} mm - 2*stock',4,[profile]))
    cad('cast-layout',layout)
if __name__=='__main__': build()
