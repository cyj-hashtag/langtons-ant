# How do 7 and 8 squares compare?  1) number of boards whose squares are all met by step T, measured on random walks;  2) a start with K squares always contains one with K+1 on the same walk.
import random
from math import comb
D=[(0,1),(1,0),(0,-1),(-1,0)]
def walk(sq,N):
    b=set(sq); x=y=h=0; seen=set(); new=[]; cnt=[len(b)]
    for t in range(N):
        p=(x,y)
        if p not in seen: seen.add(p)
        c=p in b; (b.discard if c else b.add)(p); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]; cnt.append(len(b)); new.append(len(seen))
    return new,cnt
random.seed(3); T=[500,1000,1500,2000,3000]; S={t:0 for t in T}; M=300
for _ in range(M):
    sq={(random.randint(-9,9),random.randint(-9,9)) for _ in range(8)}
    new,_c=walk(sq,max(T))
    for t in T: S[t]+=new[t-1]/M
for t in T:
    n=round(S[t]); print('step %5d: %3d different squares seen; boards with 7 squares %.2g, with 8 squares %.2g, ratio 1 : %d'%(t,n,comb(n,7),comb(n,8),round(comb(n,8)/comb(n,7))))
for name,sq in {'9a':[(-2,1),(2,7),(3,4),(3,14),(4,4),(4,7),(4,11),(5,5),(5,8)],'9b':[(-2,1),(3,4),(4,4),(5,5),(4,7),(7,11),(6,11),(5,8),(2,7)],'9c':[(-2,1),(3,4),(4,4),(5,5),(4,7),(5,10),(5,8),(2,7),(5,14)]}.items():
    _n,c=walk(sq,3000); print(name,'black squares after 0,1,2,3 steps:',c[:4],' every step changes the number by exactly one:',all(abs(a-b)==1 for a,b in zip(c,c[1:])),' smallest number on the first 3,000 steps:',min(c))
