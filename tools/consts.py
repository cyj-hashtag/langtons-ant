import random
WALL="RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR"
bits=[1 if c=='L' else 0 for c in WALL]
rots=[]
D=[(0,1),(1,0),(0,-1),(-1,0)]
# phase f: window ends after f letters of V (f=0: window == V exactly, started aligned)
for f in range(32):
    w=0
    seq=bits[f:]+bits[:f]          # oldest..newest, the newest is bits[f-1]
    for b in seq: w=(w<<1)|b
    rots.append(w)
assert len(set(rots))==32
# displacement direction relative to heading after f letters
def disp(h):
    x=y=0
    hs=[]
    for f in range(32):
        hs.append(h)
        h=(h+ (3 if bits[f] else 1))%4
        x+=D[h][0]; y+=D[h][1]
    return (x,y),h,hs
(dx,dy),hend,hs=disp(0)
print('disp from N',(dx,dy),'heading end',hend)
wd=[i for i in range(4) if (D[i][0]*4,D[i][1]*4)==(dx,dy)][0]
off=[(wd-hs[f])%4 for f in range(32)]   # wall dir = heading(after f letters) + off[f]
random.seed(1)
best=None
for bitsn in (5,6,7,8):
    for _ in range(4000000 if bitsn==5 else 400000):
        m=random.getrandbits(32)|1
        s={((r*m)&0xffffffff)>>(32-bitsn) for r in rots}
        if len(s)==32: best=(bitsn,m); break
    if best: break
print(best)
bn,m=best
tab=[0xffffffff]*(1<<bn); ph=[0]*(1<<bn); o=[0]*(1<<bn)
# make sure empty slots never match: use a value that hashes elsewhere
for i in range(1<<bn):
    v=1
    while ((v*m)&0xffffffff)>>(32-bn)==i or v in rots: v+=1
    tab[i]=v
for f,r in enumerate(rots):
    i=((r*m)&0xffffffff)>>(32-bn); tab[i]=r; ph[i]=f; o[i]=off[f]
open('engine/wallconst.h','w').write(
 f"static const unsigned HB={bn}; static const unsigned HM=0x{m:08x}u;\n"
 f"alignas(64) static const unsigned HT[{1<<bn}]={{{','.join('0x%08xu'%v for v in tab)}}};\n"
 f"alignas(64) static const unsigned char HP[{1<<bn}]={{{','.join(map(str,ph))}}};\n"
 f"alignas(64) static const unsigned char HO[{1<<bn}]={{{','.join(map(str,o))}}};\n")
print(open('engine/wallconst.h').read()[:600])
