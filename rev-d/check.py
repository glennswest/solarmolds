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
        for p,layer in [(inside,'PROFILE_INSIDE'),(rim,'PROFILE_OUTSIDE')]:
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
        for x,y,w,d,pins in jigs:
            assert y-last>12.7 and y+d+6.35<1205 and x>=9 and x+w+6.35<1217
            for u in pins:
                kind,data,layer=items.pop(0)
                assert (kind,layer)==('CIRCLE','JIG_16_5MM')
                assert m.dist(data,[x+u,y+d/2,8.25])<1e-6
            kind,data,layer=items.pop(0)
            assert (kind,layer)==('LWPOLYLINE','JIG_OUTSIDE')
            assert m.dist(data,[x,y,0,x+w,y,0,x+w,y+d,0,x,y+d,0])<1e-6
            last=y+d
    assert not items
    print(name,'verified')
check('A-support-pair',support,[(9,20,1),(9,620,1)])
check('B-support-base',support,[(9,20,0),(9,620,1)])
check('C-crossmember',cross,[(16,14+195*i,i!=0) for i in range(5)])
# Independent alignment from the left face of each support and ends of beams.
centers=[axes[0],mid,axes[3]]
drilled=[x-n*T/2+level*T for x,n in zip(centers,(5,13,5))
         for level in ([2.5,10.5] if n==13 else [2.5])]
beam_axes=[i*(length+gap)+u-40 for i in (0,1) for u in jigs[1][-1]]
assert m.dist(drilled,beam_axes)<1e-6
for xx,yy in holes:
    assert all(abs(xx-s)>8.25+3.5 for s in stations)
for xx,yy in bolts:
    assert min(abs(xx-v) for v in (inset,length-inset))>8.25+3.5
assert 84-4*T>=6 and 5*T/2>18.5 and 4*T>37
assert all((j-42,floor) in [p[:2] for p in casting] for j in stations)
assert 20-3-8>0 and 17+160>158+3+10
assert 6.5*T-gap/2>100 and shoulder-8-inset-Z/2>0
print('Axes',drilled,'flat seat margin',42-2*T,'center overlap',6.5*T-gap/2)
