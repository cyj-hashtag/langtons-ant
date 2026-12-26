# full cycles of the curtain with random right ends: how often is the 1st, 2nd, ... cycle completed? A cycle counts when the next 20-step walk has moved the middle of the line 3 rows further down.
import random
D=[(0,1),(1,0),(0,-1),(-1,0)]
def one(rng):
    L=20+rng.randrange(8); b={(x,0) for x in range(L+1)}|{(0,-1),(1,-1)}
    for i in range(1,40): b.add((0 if ((i-1)//2)%2 else 1,i))
    q=1+rng.randrange(5)
    for i in range(-2-rng.randrange(9),2+rng.randrange(8)):
        for j in range(-5,10):
            if rng.randrange(10)<q: b.symmetric_difference_update({(L+i,j)})
    x,y,h=1,-1,2; cyc=0; since=0; m=L//2
    while cyc<30:
        c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]; since+=1
        if since>2900 or x<-8 or x>L+60 or y>50 or y<-4*cyc-50: return cyc
        if x>m+4 and since%8==0 and all((m+k,-4*(cyc+1)-3) in b for k in(-1,0,1,2)): cyc+=1; since=0
    return cyc
rng=random.Random(5); H={}
for _ in range(2500): c=one(rng); H[c]=H.get(c,0)+1
n=sum(H.values()); print(dict(sorted(H.items()))); print('share with at least 1,2,3,4 full cycles:',[round(sum(v for k,v in H.items() if k>=j)/n,3) for j in(1,2,3,4)])
