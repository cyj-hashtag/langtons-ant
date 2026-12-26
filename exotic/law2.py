# Each visit to a row flips exactly two neighbouring squares. If the ant leaves on the side it came from, the signed count (black at even x minus black at odd x) is unchanged; if it crosses, it changes by exactly 2 (+2 or -2).
import random,collections
D=[(0,1),(1,0),(0,-1),(-1,0)]; stat=collections.Counter()
for seed in range(40):
    random.seed(seed); b={(random.randint(-10,10),random.randint(-10,10)) for _ in range(random.randint(0,70))}; x=y=h=0; visit=[]; came=None
    for t in range(20000):
        p=(x,y); c=p in b; visit.append((x,-1 if c else 1)); (b.discard if c else b.add)(p); h=(h+(3 if c else 1))%4; nx,ny=x+D[h][0],y+D[h][1]
        if ny!=y:                      # the ant leaves row y
            if came is not None:
                n=len(visit); adj=n==2 and abs(visit[0][0]-visit[1][0])==1; ch=sum(s*(-1)**(q&1) for q,s in visit); crossed=(ny-y)==came; stat[(n,adj,'crosses' if crossed else 'turns back',abs(ch))]+=1
            visit=[]; came=ny-y
        x,y=nx,ny
print('squares flipped per visit, neighbours, outcome, size of change : number of visits'); [print('  ',k,v) for k,v in sorted(stat.items())]
