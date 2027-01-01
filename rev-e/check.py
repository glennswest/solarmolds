"""Compare all cut paths with the source profiles, including arc directions."""
from design import *

def check(name,spec,positions):
    rim,inside,bores,ox,oy,n=spec
    lines=iter(Path(name+'.dxf').read_text().splitlines())
    items=[]
    for k,v in zip(lines,lines,strict=True):
        if k=='0':items.append([v,[]])
        if k=='8':items[-1].append(v)
        if k in ('10','20','40','42'):items[-1][1].append(float(v))
        if k=='70' and items[-1][0]=='LWPOLYLINE':assert v=='1'
    items=[i for i in items if len(i)==3]
    last=0
    for X,Y,open_center in positions:
        for x,y in bores:
            kind,data,layer=items.pop(0)
            assert (kind,layer)==('CIRCLE','BORE_7MM')
            assert m.dist(data,[X+ox+x,Y+oy+y,3.5])<1e-6
        for p,layer in [(plain if open_center=="plain" else inside,'PROFILE_INSIDE'),(rim,'PROFILE_OUTSIDE')]:
            if p is inside and not open_center:continue
            kind,data,key=items.pop(0)
            assert (kind,key)==('LWPOLYLINE',layer)
            rows=list(zip(*[iter(data)]*3,strict=True))
            for (x,y,b),row in zip(p,rows,strict=True):
                assert m.dist(row,[x+X+ox,y+Y+oy,b])<1e-6
        x,y,_=zip(*rows)
        assert min(x)>6.35 and max(x)+6.35<1217
        assert min(y)-last>12.7 and max(y)+6.35<1205
        last=max(y)
    if spec==cross:
        for x,y,w,d,pins,diam in jigs:
            assert y-last>12.7 and y+d+6.35<1205 and x>=9 and x+w+6.35<1217
            for u in pins:
                kind,data,layer=items.pop(0)
                assert (kind,layer)==('CIRCLE','JIG_'+str(diam).replace('.','_')+'MM')
                assert m.dist(data,[x+u,y+d/2,diam/2])<1e-6
            kind,data,layer=items.pop(0)
            assert (kind,layer)==('LWPOLYLINE','JIG_OUTSIDE')
            assert m.dist(data,[x,y,0,x+w,y,0,x+w,y+d,0,x,y+d,0])<1e-6
            last=y+d
    assert not items
    print(name,'verified')
check('A-support-pair',support,[(9,20,1),(9,620,1)])
check('B-support-base',support,[(9,20,0),(9,620,"plain")])
check('C-crossmember',cross,[(16,14+173*i,i!=0) for i in range(5)])
# Independent alignment from the left face of each support and ends of beams.
left=-4-T
drilled=[left+5*T,mid-6*T+2*T,mid-6*T+10*T,2*mid-left-5*T]
for jig in jigs[1:]:
    beam_axes=[i*(length+gap)+u-40 for i in (0,1) for u in jig[4]]
    assert m.dist(drilled,beam_axes)<1e-6
assert [x+375 for x in jigs[0][4]]==list(stations)
for xx,yy in holes:
    assert all(abs(xx-s)>5.5+3.5 for s in stations)
for xx,yy in bolts:
    assert min(abs(xx-v) for v in (inset,length-inset))>16.25+3.5
assert all(abs(u-(j-2*T-2))<1e-5 for j in stations for u in [notch(j)[3][0]])
assert abs(min(y for x,y,_ in casting))<1e-7 and floor+h==web==104+6
assert abs(axes[0]-4*T+4)<1e-6 and 6*T-gap/2>100
assert shoulder-8-inset-2*T>0
print('Axes',drilled,'flat seat margin 2, end gap 4, center overlap',6*T-gap/2)
