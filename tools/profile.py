# chain profile: for every prefix (first j squares in time order) the number of corners in a row after square j (phase rule, library of the other families)
import sys,collections
sys.path.insert(0,'tools')
from holdout2 import info,fam,W,S,corners
def groups(t):
    g=[1]
    for a,b in zip(t,t[1:]): 
        if b-a<=250: g[-1]+=1
        else: g.append(1)
    return g
rows=[]
for F,mem in sorted(fam.items(),key=lambda z:-len(z[1])):
    lib={w for i in range(len(S)) if i not in mem for w,_,_ in W[i]}
    for i in mem:
        order=info[i][3]; sq=[p for p,_ in order]; t=[x for _,x in order]; prof=[]
        for j in range(3,len(sq)+1): a=corners(sq[:j],t[j-1],lib); prof.append((j,a[1]))
        rows.append((S[mem[0]][0],S[i][0],len(sq),t,prof))
seen=collections.Counter()
for fam_,n,k,t,prof in rows:
    seen[fam_]+=1
    if seen[fam_]<=5: print(fam_,'|',n,'k=%d'%k,'times',t,'| corners after square j:',' '.join('%d:%d'%p for p in prof))
# helpers needed after the earliest prefix that already makes a corner
h=collections.Counter()
for fam_,n,k,t,prof in rows:
    js=[j for j,c in prof if c>=1 and j<k]; h[(fam_,k,k-min(js) if js else None)]+=1
print('family, squares, helpers after the first prefix with a corner: count'); 
for z,c in sorted(h.items(),key=lambda q:(q[0][0],q[0][1],q[0][2] or 0)): print(z,c)
