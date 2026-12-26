# Sensitivity of the nucleus filter for NEW families: hide a family from the corner-word library, then ask whether the first n-m squares
# of its starts would still be recognised (a known corner word after the last of those squares, usual stop rules).
import sys,collections
sys.path.insert(0,'tools')
from lib import *
PL={5,6,15}; PE={2,8,17,18,24,27,29}
S=[(n,b) for n,b in load()]
info=[]
for n,b in S:
    tu,order,r=segs(b,14000); info.append((n,b,tu,order,r))
# families: starts sharing at least 3 of their first 5 squares (transitively)
par=list(range(len(S)))
def f(i):
    while par[i]!=i: i=par[i]
    return i
first=[{p for p,_ in x[3][:5]} for x in info]
for i in range(len(S)):
    for j in range(i):
        if len(first[i]&first[j])>=3: par[f(i)]=f(j)
fam=collections.defaultdict(list)
for i in range(len(S)): fam[f(i)].append(i)
def words(x):
    n,b,tu,order,r=x; q=[i for i in range(len(r)-1) if r[i+1][0]-r[i][1]>=1000]; i0=q[-1]+1 if q else 0
    return [((tu[e:s2],(d2-d)%4),e,s2) for (s,e,d),(s2,e2,d2) in list(zip(r,r[1:]))[i0:] if s2-e<=448]
W=[words(x) for x in info]
print('families',sorted((len(v) for v in fam.values()),reverse=True))
tot=collections.Counter(); perfam=[]
for F,mem in sorted(fam.items(),key=lambda z:-len(z[1])):
    lib={w for i in range(len(S)) if i not in mem for w,_,_ in W[i]}
    res=collections.Counter()
    for i in mem:
        n,b,tu,order,r=info[i]
        for m in(1,2,3):
            if len(order)-m<3: continue
            sub=[p for p,_ in order[:len(order)-m]]; tl=order[len(order)-m-1][1]
            t2,o2,r2=segs(sub,tl+5000); strict=0; lastw=tl; reg=0; ok=True
            for (s,e,d),(s2,e2,d2) in zip(r2,r2[1:]):
                if s2+32<=tl: continue
                if s2-max(e,tl)>(640 if lastw==tl else 950): break
                lastw=s2; k=(t2[e:s2],(d2-d)%4)
                if k[1]==3 and s2-e<=448:
                    if k in lib: strict+=1
            res[(m,min(strict,1))]+=1
    perfam.append((S[mem[0]][0],len(mem),dict(res)))
    for m in(1,2,3):
        a,c=res[(m,0)],res[(m,1)]
        if a+c: tot[(m,'families')]+=1; tot[(m,'recognised')]+=c/(a+c)
for p in perfam: print(p[0],'starts',p[1],' '.join('minus%d: %d of %d'%(m,p[2].get((m,1),0),p[2].get((m,0),0)+p[2].get((m,1),0)) for m in(1,2,3)))
for m in(1,2,3): print('squares removed',m,': average recognised share over families %.2f (%d families)'%(tot[(m,'recognised')]/max(1,tot[(m,'families')]),tot[(m,'families')]))
