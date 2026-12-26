# library of connecting words (turn strings between maximal wall runs) seen after the last black square of proved spirals
import sys,collections
sys.path.insert(0,'tools')
from lib import *
M=(1<<64)-1
def h(w):
    v=1469598103934665603
    for c in w: v=((v^(2 if c=='L' else 1))*1099511628211)&M
    return v
cnt=collections.Counter()
extra=[]
try:
    for l in open('data/extra_spirals.txt'):
        c=[tuple(map(int,q.split(','))) for q in l.split() if ',' in q]
        if c: extra.append(('x',c))
except FileNotFoundError: pass
for name,bl in load()+extra:
    tu,order,r=segs(bl,40000); last=order[-1][1]
    for (s,e,d),(s2,e2,d2) in zip(r,r[1:]):
        if e<last: continue
        w=tu[e:s2]; cnt[(w,(d2-d)%4)]+=1
it=sorted(cnt.items(),key=lambda z:-z[1])
with open('engine/lib.h','w') as f:
    f.write(f'static const int NLIB={len(it)};\nstruct LibE{{unsigned long long h;int len,turn,cnt;}};\nstatic const LibE LIB[]={{\n')
    for (w,t),c in it: f.write(f'{{{h(w)}ull,{len(w)},{t},{c}}},\n')
    f.write('};\n')
print(len(it))
