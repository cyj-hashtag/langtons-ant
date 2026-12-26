# templates: (phase at which the wall is left, connecting word, turn type, phase at which the next wall is entered) from proved spirals
# usage: mktmpl.py out.txt [extra files with alive starts]
import sys,collections
sys.path.insert(0,'tools')
from lib import *
rot={WALL[i:]+WALL[:i]:i for i in range(32)}
S=list(load())
for fn in sys.argv[2:]:
    for l in open(fn):
        c=[tuple(map(int,q.split(','))) for q in l.split() if ',' in q]
        if c: S.append((fn,c))
T=collections.Counter(); inst=collections.defaultdict(set)
for i,(name,bl) in enumerate(S):
    tu,order,r=segs(bl,30000)
    q=[i for i in range(len(r)-1) if r[i+1][0]-r[i][1]>=1100]; i0=q[-1]+1 if q else 0
    for (s,e,d),(s2,e2,d2) in list(zip(r,r[1:]))[i0:]:
        if s2<e or s2-e>1000 or e2-s2<33: continue
        fe=rot[tu[e-32:e]]; fs=rot[tu[s2:s2+32]]; k=(fe,tu[e:s2],(d2-d)%4,fs); T[k]+=1; inst[k].add(i)
print('templates',len(T),'leave phases',sorted(set(k[0] for k in T)),'enter phases',sorted(set(k[3] for k in T)))
with open(sys.argv[1],'w') as f:
    for (fe,w,t,fs),c in sorted(T.items(),key=lambda z:-z[1]): f.write(f"{fe} {t} {fs} {c} {len(inst[(fe,w,t,fs)])} {w or '-'}\n")
by=collections.Counter()
for (fe,w,t,fs),c in T.items(): by[(t,len(w)//50*50)]+=1
print(sorted(by.items()))
