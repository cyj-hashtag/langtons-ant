# fingerprint (row and column charges mod 4) of the known starts and the smallest number of squares any board with that fingerprint can have (simple lower bound)
import sys,collections; sys.path.insert(0,'tools')
from anat import load
def charges(b):
    r=collections.Counter(); c=collections.Counter()
    for x,y in b: r[y]+=1-2*(x&1); c[x]+=1-2*(y&1)
    return {k:v%4 for k,v in r.items() if v%4},{k:v%4 for k,v in c.items() if v%4}
w=lambda v: {1:1,3:1,2:2}[v]
res=collections.defaultdict(list)
for n,b in load():
    r,c=charges(b); lb=max(sum(map(w,r.values())),sum(map(w,c.values()))); res[len(b)].append((lb,sum(v%2 for v in r.values()),sum(v%2 for v in c.values()),n))
for k in sorted(res): v=res[k]; print('%2d squares: %2d starts, lower bound from the fingerprint %s, odd rows %s, odd columns %s'%(k,len(v),sorted(collections.Counter(a[0] for a in v).items()),sorted(collections.Counter(a[1] for a in v).items()),sorted(collections.Counter(a[2] for a in v).items())))
for n,b in load():
    if len(b)==9: print(n,'rows',charges(b)[0],'columns',charges(b)[1])
