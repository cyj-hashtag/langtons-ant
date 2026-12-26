# full library: every connecting word of a proved spiral after its nucleus, including words that contain starting squares.
# usage: mklib2.py out.h [extra file with alive starts (tokens x,y)]
import sys,collections
sys.path.insert(0,'tools')
from lib import *
M=(1<<64)-1
def h(w):
    v=1469598103934665603
    for c in w: v=((v^(2 if c=='L' else 1))*1099511628211)&M
    return v
S=list(load())
for fn in sys.argv[2:]:
    for l in open(fn):
        c=[tuple(map(int,q.split(','))) for q in l.split() if ',' in q]
        if c: S.append((fn,c))
late=collections.Counter(); early=collections.Counter(); inst=collections.Counter()
for name,bl in S:
    tu,order,r=segs(bl,30000); last=order[-1][1]; ts=[t for _,t in order]; seen=set()
    # start of the good phase: first run from which every later wait is < 1000
    q=[i for i in range(len(r)-1) if r[i+1][0]-r[i][1]>=1000]; i0=q[-1]+1 if q else 0
    for (s,e,d),(s2,e2,d2) in list(zip(r,r[1:]))[i0:]:
        w=(tu[e:s2],(d2-d)%4)
        if s2-e>460: continue
        (late if e>=last else early)[w]+=1
        if w not in seen: seen.add(w); inst[w]+=1
allw=dict(late)
new=[(w,c) for w,c in early.items() if w not in late]
print('late',len(late),'early only',len(new))
for w,c in sorted(new,key=lambda z:-inst[z[0]])[:25]: print(len(w[0]),'sbxc'[w[1]] if w[1] in(0,3) else 'sxbc'[w[1]],'count',c,'starts',inst[w])
with open(sys.argv[1],'w') as f:
    it=[(w,c) for w,c in late.items()]+new
    f.write(f'#pragma once\nstatic const int NLIB={len(it)};\nstruct LibE{{unsigned long long h;int len,turn,cnt;}};\nstatic const LibE LIB[]={{\n')
    for (w,t),c in it: f.write(f'{{{h(w)}ull,{len(w)},{t},{c}}},\n')
    f.write('};\n')
