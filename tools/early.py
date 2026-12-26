import sys,collections
sys.path.insert(0,'tools')
from lib import *
import hashlib
libw={}
cnt=collections.Counter()
S={}
for name,bl in load():
    tu,order,r=segs(bl,16000); last=order[-1][1]; S[name]=(tu,order,r,last)
    for (s,e,d),(s2,e2,d2) in zip(r,r[1:]):
        if e>=last: libw[(tu[e:s2],(d2-d)%4)]=1
def tag(w,t): return f"{len(w)}{'scxb'[0 if t==0 else 1 if t==3 else 2 if t==1 else 3]}"+('*' if (w,t) in libw else '')
for name in ['9','9b','9c','10.0','10.2','10.5','10.17','10.18','11.11','11.13','12.0','15','18','19']:
    tu,order,r,last=S[name]; ts=[t for _,t in order]
    out=[]
    for i,(s,e,d) in enumerate(r[:16]):
        if i:
            pe=r[i-1][1]; w=tu[pe:s]; t=(d-r[i-1][2])%4
            nb=sum(1 for z in ts if pe<=z<s)
            out.append(tag(w,t)+('!'*nb))
        out.append('NESW'[d]+str(e-s))
    print(name,'last',last,' '.join(out))
early=collections.Counter(); 
for n,(tu,order,r,last) in S.items():
    ts=[t for _,t in order]
    for (s,e,d),(s2,e2,d2) in zip(r,r[1:]):
        if e<last and s2-e<700 and not any(e<=z<s2 for z in ts): early[(len(tu[e:s2]),(d2-d)%4,(tu[e:s2],(d2-d)%4) in libw,hashlib.md5(tu[e:s2].encode()).hexdigest()[:4])]+=1
print(early.most_common(25))
