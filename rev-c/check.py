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
    assert not items
    print(name,'verified')
check('A-support-pair',support,[(9,20,1),(9,620,1)])
check('B-support-base',support,[(9,20,0),(9,620,1)])
check('C-crossmember',cross,[(25,20+182*i,i!=0) for i in range(5)])
assert P-length==6 and 84-4*T>=6
assert all((j-42,floor) in [p[:2] for p in casting] for j in stations)
print('Flat seat allowance each side',42-2*T,'mm')
