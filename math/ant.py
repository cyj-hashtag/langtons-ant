"""ant.py : a small exact toolbox for testing mathematical statements about Langton's ant on examples (no search, no libraries).
Rule: on white turn right, on black turn left, flip the square, step forward. x grows to the east, y to the north; headings 0..3 = N E S W.
python ant.py   runs the checks of the facts listed in BRIEF.md"""
DX=(0,1,0,-1); DY=(1,0,-1,0)
def walk(black, steps, ant=(0,0,0)):
    """returns (black set, (x,y,h), list of reads, list of squares read); a read is True if the square was black"""
    b=set(black); x,y,h=ant; r=[]; p=[]
    for _ in range(steps):
        c=(x,y) in b; r.append(c); p.append((x,y))
        if c: b.discard((x,y)); h=(h-1)%4
        else: b.add((x,y)); h=(h+1)%4
        x+=DX[h]; y+=DY[h]
    return b,(x,y,h),r,p
def S(b,y): return sum((-1)**(u%2) for u,v in b if v==y)          # signed row sum
def T(b,x): return sum((-1)**(v%2) for u,v in b if u==x)          # signed column sum
def highway(black, steps):
    """(onset, period 104 drift, gain per period) of the known highway, or None"""
    b,a,r,p=walk(black,steps); n=len(r); t=n-104
    while t>0 and r[t-1]==r[t+103]: t-=1
    if n-t<104*5: return None
    d=(p[n-1][0]-p[n-105][0],p[n-1][1]-p[n-105][1]); g=sum(1 if not c else -1 for c in r[n-104:]); return t,d,g
NINE=[(-2,1),(2,7),(3,4),(3,14),(4,4),(4,7),(4,11),(5,5),(5,8)]     # a start that never builds a highway
def curtain(L,n): return [(x,-1) for x in range(2-L,2)]+[(-L,-1),(0,0),(1,0)]+[(1-L,4*k) for k in range(n)]
if __name__=='__main__':
    # law: S_y mod 4 is s0(y) when the ant is on its first side of row y, and s0(y)+2 on the other side
    import random; R=random.Random(1); tested=0
    for trial in range(30):
        b0={(R.randrange(-6,7),R.randrange(-6,7)) for _ in range(20)}; b=set(b0); x=y=h=0; rows={v:S(b0,v) for v in range(-60,61)}; cols={u:T(b0,u) for u in range(-60,61)}
        for t in range(4000):
            if (x,y) in b: b.discard((x,y)); h=(h-1)%4
            else: b.add((x,y)); h=(h+1)%4
            x+=DX[h]; y+=DY[h]
            if t%97==0 and max(abs(x),abs(y))<55:
                for v in range(-20,21):
                    if v not in (0,y): tested+=1; assert (S(b,v)-rows[v])%4==(2 if (y>v)!=(0>v) else 0),(trial,t,v)
                for u in range(-20,21):
                    if u not in (0,x): tested+=1; assert (T(b,u)-cols[u])%4==(2 if (x>u)!=(0>u) else 0),(trial,t,u)
    print('row and column law:',tested,'checks, no exception')
    t,d,g=highway([],12000); print('highway of the empty board: from step',t,'drift',d,'gain',g); assert g==12 and abs(d[0])==abs(d[1])==2
    b,a,_,_=walk([],14000); far=[v for v in range(-60,61) if sum(1 for q in b if q[1]==v) and abs(v-a[1])>12 and abs(v)>30]
    print('black squares in far highway rows:',sorted({sum(1 for q in b if q[1]==v) for v in far}),'signed sums mod 4:',sorted({S(b,v)%4 for v in far}))
    for L in (5,7,9): b,a,r,p=walk(curtain(L,60),(16*L+32)*3); P=16*L+32; g=sum(1 if not c else -1 for c in r[-P:]); print('fed curtain L',L,'period',P,'P/2',P//2,'drift',(a[0],a[1]//3),'black squares gained per cycle',g)
    b,a,r,p=walk(NINE,200000); print('nine-square start: black squares',len(b),'after 200,000 steps; ant at',a[:2],'; highway:',highway(NINE,200000))
