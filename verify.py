"""Check the actual output geometry in the three CNC files."""
from pathlib import Path
import math
def parse(file):
    lines=iter(Path(file+'.dxf').read_text().splitlines())
    shapes=[]
    for k,v in zip(lines,lines):
        if k=='0': shapes.append((v,[]))
        elif k=='8': shapes[-1][1].append(v)
        elif k in ('10','20','42','40'): shapes[-1][1].append(float(v))
        elif k=='70' and shapes[-1][0]=='LWPOLYLINE': assert v=='1'
    return [a for kind,a in shapes if kind in ('LWPOLYLINE','CIRCLE')]
def check(file,count,frame):
    data=parse(file)
    size=17+int(frame)
    assert len(data)==count*size
    boxes=[]
    for i in range(count):
        block=data[i*size:(i+1)*size]
        x,y=block[-1][1:3]
        assert x>=9 and y>=10 and x+1200<=1210.2 and y+575.822<=1209.2
        for a,b in boxes:
            assert abs(x-a)>=1213.99 or abs(y-b)>=590
        boxes.append((x,y))
        norm=[]
        for j,(layer,*coords) in enumerate(block):
            assert layer==('BORE_7MM' if j<16 else 'PROFILE_OUTSIDE' if j==size-1 else 'PROFILE_INSIDE')
            if j<16: assert coords[2]==3.5
            triples=list(zip(*[iter(coords)]*3))
            norm.append([(round(u-x,5),round(v-y,5),b) for u,v,b in triples])
        assert len(norm[-1])==12
        if frame: assert len(norm[-2])==16
        yield norm
base,=check('backing-mm',1,False)
extra,=check('extra-layer-mm',1,True)
assert extra[:16]+extra[-1:]==base
assert list(check('A-mm',2,True))==[extra]*2
print('Two identical one-piece frames, extra frame and matching solid backing verified.')
assert parse('B-mm')==parse('backing-mm')+parse('A-mm')[18:]
assert parse('extra-layer-mm')==parse('A-mm')[:18]
print('A x 2 + B x 1 = five frames and one solid backing. Fits 1218 x 1218.')
