"""pairs.py : exact tests of the statements in NOTES.md (no libraries, about ten seconds).   python pairs.py
Pair law: N + A + x0 mod 2 never changes, where
  N  = number of pairs of black squares of which one lies strictly to the upper left of the other,
  A  = number of black squares after the ant, reading column by column if the ant has just moved vertically and row by row if horizontally
       (left to right, bottom to top; the ant stands on the middle of the edge it has just crossed),
  x0 = x-coordinate of the ant on that edge, rounded down."""
import random, itertools
from collections import Counter
from ant import DX, DY, NINE, walk, curtain
def N(b):                                   # inversions of the x-list when the squares are read row by row (Fenwick tree)
    xs={x:i+1 for i,x in enumerate(sorted({q[0] for q in b}))}; T=[0]*(len(xs)+1); r=k=0
    for x,y in sorted(b,key=lambda q:(q[1],q[0])):
        i=j=xs[x]; s=0
        while j: s+=T[j]; j-=j&-j
        r+=k-s; k+=1
        while i<len(T): T[i]+=1; i+=i&-i
    return r
def law(b,x,y,h):                           # (x,y) = square that is read next, h = heading on arrival (0..3 = N E S W)
    c=(x,y) in b
    if h%2==0: return (N(b)+sum(q>(x,y) for q in b)+(c if h==0 else 0)+x)%2
    return (N(b)+sum((v,u)>(y,x) for u,v in b)+(c if h==1 else 0)+(x-1 if h==1 else x))%2
def follow(b,ant,steps,every,free=None):    # number of states checked, number of violations; free = random turns where the proof allows any turn
    b=set(b); x,y,h=ant; k=law(b,x,y,h); n=bad=0
    for t in range(1,steps+1):
        c=(x,y) in b; right=not c
        if free and ((h%2==0 and not c) or (h%2==1 and c)): right=free.random()<.5
        b^={(x,y)}; h=(h+1 if right else h-1)%4; x+=DX[h]; y+=DY[h]
        if t%every<4: n+=1; bad+=law(b,x,y,h)!=k
    return n,bad
def trail_pairs(O,v):                       # pairs of the endless trail of O (one representative per class) modulo translation by v, mod 2
    a,b=v; far=2+max(max(abs(p[0]-q[0]),abs(p[1]-q[1])) for p in O for q in O); n=N(set(O)); j=0
    for m in range(1,far+1): j=sum((p[0]-q[0]-m*a)*(p[1]-q[1]-m*b)<0 for p in O for q in O); n+=j
    assert j%2==0; return n%2               # far translates contribute an even number
s1=lambda k:-1 if k%2 else 1
if __name__=='__main__':
    R=random.Random(5); tot=Counter()
    for _ in range(300):
        b={(R.randrange(-5,6),R.randrange(-5,6)) for _ in range(R.randrange(25))}; assert N(b)==sum((p[0]-q[0])*(p[1]-q[1])<0 for p,q in itertools.combinations(b,2))
        ant=(R.randrange(-5,6),R.randrange(-5,6),R.randrange(4)); tot['ant']+=follow(b,ant,120,1)[1]; tot['free']+=follow(b,ant,120,1,R)[1]
    print('pair law, 300 random boards, every step: violations',tot['ant'],'; for walkers with free turns where the proof allows them:',tot['free'])
    for name,b,steps,every in (('empty board to the highway',[],14000,53),('nine-square spiral',NINE,50000,401),('fed curtain L=5',curtain(5,40),112*38,37),('fed curtain L=9',curtain(9,40),176*38,41)): print('pair law, %-27s states checked %d, violations %d'%(name+':',*follow(b,(0,0,0),steps,every)))
    A,B={(2,2),(4,4)},{(2,4),(4,2)}; clock=lambda b:4*sum(s1(x+y)*x*y for x,y in b)%16
    print('two boards with the same row and column sums and the same clock',clock(A),clock(B),'but different pair law:',law(A,0,0,0),law(B,0,0,0))
    # the known highway
    b,a,r,p=walk([],9977+104*60); t0=9977; v=(p[t0+104][0]-p[t0][0],p[t0+104][1]-p[t0][1]); y0=p[t0+104*30][1]; piece=lambda q:0<=(q[1]-y0)//v[1]<1
    O=[q for q in b if piece(q)]; print('known highway: drift',v,'gain',len(O),'pairs of the trail per period mod 2 =',trail_pairs(O,v),'(has to be',v[0]%2,')')
    V=Counter(c for q,c in Counter(p[t0:]).items() if piece(q)); print('  squares by number of visits',dict(sorted(V.items())),'; number with 3,4,5,6 mod 8:',sum(n for k,n in V.items() if k%8 in(3,4,5,6)),'has the parity of gain/4 =',len(O)//4)
    # counting laws, on any ground: g_H = P/2+a+b, g_V = -(P/2+a+b), and for even b both row parities gain P/2+b (all mod 4)
    for name,start,P,t,(a_,b_) in [('known highway',[],104,9977,v)]+[('fed curtain L=%d'%L,curtain(L,12),16*L+32,0,(0,4)) for L in (5,7,9,11)]:
        _,_,r,p=walk(start,t+P); G=Counter()
        for i in range(t,t+P): x,y=p[i]; s=-1 if r[i] else 1; G['HV'[(x+y+1)%2]]+=s; G[y%2]+=s
        M=P//2; assert (G['H']-M-a_-b_)%4==(G['V']+M+a_+b_)%4==(G[0]-M-b_)%4==(G[1]-M-b_)%4==0; print('counting laws,',name,': P',P,'gain on squares entered horizontally / vertically',G['H'],G['V'],', in even / odd rows',G[0],G[1],'ok')
    # winding numbers W around the corner points, known highway turned by 180 degrees (drift (2,2)): sum over the four corners of a square + final colour = 0 mod 4
    b,_,_,p=walk([],9977+104*60); b={(-x,-y) for x,y in b}; q=[(-x,-y) for x,y in p[9977:]]; up=Counter()
    for (x,y),(u,w) in zip(q,q[1:]):
        if x==u: up[(x,min(y,w))]+=w-y
    W=lambda i,j:sum(up.get((x,j),0) for x in range(i+1,i+50)); cx,cy=q[104*30]; box=[(x,y) for x in range(cx-12,cx+13) for y in range(cy-12,cy+13)]
    print('winding numbers: exceptions to the sum rule',sum((sum(W(i,j) for i in(x-1,x) for j in(y-1,y))+((x,y) in b))%4!=0 for x,y in box),'and to the quadrant rule',sum((s1(x+y)*sum(s1(u+w) for u,w in b if u>x and w<=y)-W(x,y))%4!=0 for x,y in box),'of',len(box))
    # the counting laws are pure geometry: all turn words of length <= 14 that restore the heading (start: heading north on a square entered vertically)
    n=0
    for P in range(2,15,2):
        for w in itertools.product((1,-1),repeat=P):
            if sum(w)%4: continue
            x=y=h=0; g=[0,0]; e=[0,0]
            for t in w: g[(x+y)%2]+=t; e[y%2]+=t; h=(h+t)%4; x+=DX[h]; y+=DY[h]
            M=P//2; n+=1; assert (g[1]-M-x-y)%4==(g[0]+M+x+y)%4==0 and (y%2 or (e[0]-M-y)%4==(e[1]-M-y)%4==0),w
    print('counting laws: all',n,'turn words of length <= 14 that restore the heading, no exception')
    # curtain: what an end without food has to leave opposite the clean tip (rows mod 4), and which patterns obey all laws
    P=16*9+32; b,_,_,_=walk(curtain(9,20),P*8); tip=[(x,y-8) for x,y in b if 8<=y<12 and x>=-1]; fed=[(x,y-8) for x,y in b if 8<=y<12 and x<-1]; row=lambda S,j:sum(s1(x) for x,y in S if y==j)
    need=[(2-row(tip,j))%4 for j in range(4)]; assert [(row(fed,j)-row([(1-9,0)],j))%4 for j in range(4)]==need
    cols=range(-40,-33); sets=[[c for k in range(5) for c in itertools.combinations(cols,k) if sum(map(s1,c))%4==need[j]] for j in range(4)]; res=Counter()
    for a_,c_ in itertools.product(sets[0],sets[2]):
        n=len(a_)+len(c_); E=Counter(a_)+Counter(c_)
        if n<=4:
            for b_,d_ in itertools.product(sets[1],sets[3]):
                if len(b_)+len(d_)==n and Counter(b_)+Counter(d_)==E: res[2*n,trail_pairs(tip+[(x,j) for j,c in enumerate((a_,b_,c_,d_)) for x in c],(0,4))]+=1
    print('curtain: chain of the clean tip',sorted(tip),'; row sums mod 4 for the other end',need,'(the fed end obeys, minus its food); lawful patterns in 7 columns by (squares per cycle, pair parity, 0 = allowed):',dict(res))
    # wall lemma on the real spiral: west wall of the nine-square spiral, ant far east
    b=set(NINE); x=y=h=0; S=[]
    for t in range(140000):
        c=(x,y) in b; b^={(x,y)}; h=(h-1 if c else h+1)%4; x+=DX[h]; y+=DY[h]
        if t>90000 and y==0 and x>40 and (not S or t-S[-1][0]>2500): e=min(u for u,w in b if abs(w)<12); S.append((t,{(u,w) for u,w in b if u<e+12 and -12<=w<12}))
    A,B=S[-2][1],S[-1][1]; shift=[(d,s) for d in range(-5,6) for s in range(4) if all((u+d,w+s) in B for u,w in A if -9<=w<=7)]; sig=lambda W,j:sum(s1(u) for u,w in W if w==j)%4
    print('west wall of the nine-square spiral: moves by',shift,'per lap; row sums mod 4',[sig(A,j) for j in range(4)],'->',[sig(B,j) for j in range(4)])
