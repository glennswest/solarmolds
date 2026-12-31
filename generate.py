"""Generate the side-pour form. Units mm. Requires SolidCraft CLI for CAD."""
import math as m, json, subprocess, sys
from pathlib import Path
T=float(sys.argv[1]) if len(sys.argv)>1 else 18.25625
N=int(sys.argv[2]) if len(sys.argv)>2 else (4 if T>21 else 5)
L=1160
pad=110
low=165
web=110
slope=m.tan(m.radians(15))
high=low+L*slope
M=50
Z=N*T
assert 16<=T<=26 and 3<=N<=6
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
    offset=8*m.tan(m.radians((a-b)/2))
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
steps=[]
def add(command,**params):
    steps.append(dict(command=command,params=params))
add('parameters.add',name='stock',expression=f'{T} mm')

names=['Backing']+[f'Frame{i+1}' for i in range(N)]
for i,name in enumerate(names):
    add('sketch.create',plane='XY',offset=f'{i-1}*stock',name=name+'Outline')
    def fixed(p):
        return [f'{v:.10f} mm + 0*stock' for v in p]
    for poly in ([outer,casting] if i else [outer]):
        for a,b,mid in edges(poly):
            if mid:
                add('sketch.arc.three_point',start=fixed(a),end=fixed(b),through=fixed(mid))
            else:
                add('sketch.line',points=[fixed(a),fixed(b)],infer=False)
    add('sketch.solve')
    add('sketch.finish')
    add('solid.extrude',name=name,body_name=name,operation='new',distance='stock')
for i,(x,y) in enumerate(holes):
    add('solid.cylinder',name=f'Clearance{i+1}',base=[x,y,'-stock-1 mm'],height=f'{N+1}*stock+2 mm',
        diameter=7,operation='cut',targets=names)
add('inspect.interference')
add('inspect.measure')
Path('build.json').write_text(json.dumps(steps,indent=1))
subprocess.run(['solidcraft-cli','run','build.json','--save','mold.sc','--out','mold.step','--json-out','checks.json','--results','--quiet'],check=True)
report=json.loads(Path('checks.json').read_text())
fit,model=report[-2:]
assert not any(fit[k] for k in ('count','unchecked','budget_exceeded','truncated'))
assert model['body_count']==N+1 and all(i.get('dof',0)==0 for i in report)
for body in model['bodies']:
    name=body['name']

    expected=(area(outer)-len(holes)*m.pi*3.5**2-(abs(area(casting)) if name!='Backing' else 0))*T
    assert body['closed'] and abs(body['volume_mm3']-expected)<.01
print(names,abs(area(casting))*Z/1e6)

def export(filename,layout):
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
export('A-mm',[(9,20,True),(9,620,True)])
export('B-mm',[(9,20,False),(9,620,True)])
export('backing-mm',[(9,20,False)])
export('extra-layer-mm',[(9,20,True)])
def path(poly):
    d=f'M{poly[0][0]} {poly[0][1]}'
    for (x,y,b),(u,v,_) in zip(poly,poly[1:]+poly[:1]):
        if b:
            radius=m.hypot(u-x,v-y)*(1+b*b)/(4*abs(b))
            d+=f' A{radius} {radius} 0 0 {int(b>0)} {u} {v}'
        else: d+=f' L{u} {v}'
    return d+' Z'
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="940" viewBox="0 0 1440 940">
<rect width="1440" height="940" fill="#f7f6f0"/>
<g font-family="Helvetica,Arial,sans-serif" fill="#173344">
<text x="90" y="62" font-size="36" font-weight="bold">15° PV base   /   Stackable CNC form</text>
<text x="90" y="103" font-size="22">Plan view · pour on its side · provisional dimensions in mm</text>
<g transform="translate(140 680) scale(1 -1)" stroke="#183648" stroke-width="2">''']
svg.append(f'<path d="{path(outer)}" fill="#eab66f"/>')
svg.append(f'<path d="{path(casting)}" fill="#b3dcd8"/>')
for x,y in holes:
    svg.append(f'<circle cx="{x}" cy="{y}" r="4" fill="white"/>')
svg.append('</g>')
for x,y,t in [(155,560,f'{high:.1f}'),(520,632,'Concrete cavity  ·  110 web'),(1190,605,f'{low}'),(610,330,'One continuous frame per layer'),(610,370,'Solid backing with matching perimeter'),(610,410,f'{N} × {T:.3f} mm  =  {Z:.2f} mm casting'),(90,788,'1200 × 575.82 outer profile    /    1160 casting length    /    15° pads'),(90,833,'16 × Ø7 through-bores for M6 bolts    /    countersink the upper layer only'),(90,878,f'{abs(area(casting))*Z/1e6:.2f} L cavity    /    confirm panel bearing locations before cutting')]:
    svg.append(f'<text x="{x}" y="{y}" font-size="21">{t}</text>')
Path('preview.svg').write_text('\n'.join(svg)+'</g></svg>')
