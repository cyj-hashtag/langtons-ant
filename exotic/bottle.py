# bottleneck: for each known start and time t, R(t) = squares visited before t that are read again at or after t. The future of the walk depends only on the pose and on these |R(t)| bits.
import sys; sys.path.insert(0,'tools')
from anat import load,run
import collections
N=26000; rows=[]
for n,b in load():
    turns,order,seen,path=run(b,N); last=max(t for _,t in order); first={}; lastv={}
    for t,(x,y,h) in enumerate(path): p=(x,y); first.setdefault(p,t); lastv[p]=t
    d=[0]*(N+2)
    for p in first:
        if lastv[p]>first[p]: d[first[p]+1]+=1; d[lastv[p]+1]-=1
    c=0; R=[]; 
    for t in range(N+1): c+=d[t]; R.append(c)
    vis=0; V=[]; fs=sorted(first.values()); j=0
    for t in range(N+1):
        while j<len(fs) and fs[j]<t: j+=1
        V.append(j)
    lim=16000   # cells of the late laps are not all read again within N steps, so look only at t<=16000
    best=min(range(last+1,min(lim,last+9000)),key=lambda t:R[t]); rows.append((R[best],n,len(b),last,best,V[best],R[last+1],V[last+1]))
rows.sort(); print('bits that matter at the bottleneck | start | squares | last square met | step of the bottleneck | squares visited by then || bits right after the last square, visited by then')
for r in rows[:16]: print('  ',r)
by=collections.defaultdict(list)
for r in rows: by[r[2]].append(r[0])
print('smallest bottleneck by number of squares:',{k:min(v) for k,v in sorted(by.items())})
