# randpre.py K TMAX N seed : N random beginnings with K squares, all met by step TMAX
import sys,random
K,T,N,s=map(int,sys.argv[1:5]); R=random.Random(s); D=((0,1),(1,0),(0,-1),(-1,0)); seen=set()
while len(seen)<N:
    ts=sorted(R.randrange(T) for _ in range(K)); b=set(); v=set(); x=y=h=0; o=[]
    for t in range(T):
        p=(x,y)
        if len(o)<K and t>=ts[len(o)] and p not in v and p not in b: b.add(p); o.append(p)
        v.add(p)
        if p in b: b.remove(p); h=(h-1)%4
        else: b.add(p); h=(h+1)%4
        x+=D[h][0]; y+=D[h][1]
        if len(o)==K: break
    if len(o)==K: seen.add(' '.join('%d,%d'%q for q in o))
print('\n'.join(sorted(seen)))
