"""corners.py : exact tests of sections 9 to 12 of NOTES.md (records of x+y, corners, squares left behind). No libraries, a few seconds.   python corners.py"""
from collections import Counter, defaultdict
from itertools import product
from ant import DX, DY, curtain, walk
KIND={'LRRRRLL':'A','LRRRRLRRRRL':'B'}
# ---------------------------------------------------------------- records of x+y (section 9)
def records(path,reads,level,rec=None):
    """record events of a level function: (step, turns, start square p, 'up' or 'down' = how the ant came to the square before p, rise)"""
    ev=[]; n=len(path); i=1; rec=level(*path[0]) if rec is None else rec
    while i<n:
        if level(*path[i])<=rec: i+=1; continue
        e=i
        while e<n and level(*path[e])>=rec: e+=1
        if e==n: break
        top=max(level(*q) for q in path[i:e]); word=''.join('L' if c else 'R' for c in reads[i-1:e])
        ev.append((i,word,path[i-1],'?' if i<3 else 'up' if level(*path[i-3])<rec-1 else 'down',top-rec)); rec=top; i=e
    return ev
SIDES=[(lambda x,y:x+y,lambda x,y:y),(lambda x,y:y-x,lambda x,y:-x),(lambda x,y:-x-y,lambda x,y:-y),(lambda x,y:x-y,lambda x,y:x)]     # level and "y" after a quarter turn
def transitions(path,reads,side,start):
    """Counter of (kind, next kind, change j) of the record events after step start"""
    lev,up=SIDES[side]; ev=[e for e in records(path,reads,lev) if e[0]>start]; assert all(e[4]==2 and e[1] in KIND for e in ev)
    return Counter((KIND[a[1]]+a[3],KIND[b[1]]+b[3],up(*b[2])-up(*a[2])) for a,b in zip(ev,ev[1:]))
def adversary(W,D):
    """The half-plane x+y>0 is white and not visited. An adversary puts the ant D times on any square (-i,i), |i|<=W, heading east, whatever the colours behind the front are."""
    C=Counter()
    def go(col,path,reads,n):
        for i in range(-W,W+1):
            c=set(col); x,y,h=-i,i,1; p=list(path)+[(-2-i,i),(-1-i,i)]; r=list(reads)+[0,0]; m=0
            while x+y>=0 and m<400:
                k=(x,y) in c; p.append((x,y)); r.append(k); c^={(x,y)}; h=(h-1 if k else h+1)%4; x+=DX[h]; y+=DY[h]; m+=1
            p.append((x,y)); r.append(0); ev=records(p,r,SIDES[0][0],0)
            for e in ev: assert e[4]==2 and e[1] in KIND,(e,)
            for a,b in zip(ev,ev[1:]): C[KIND[a[1]]+(a[3] if sum(a[2])>0 else '?'),KIND[b[1]]+b[3],b[2][1]-a[2][1]]+=1     # on level 0 it is not known how the ant came
            if m<400 and n>1: go(c,p[:-1],r[:-1],n-1)
    go(set(),[(-3,0)],[0],D); return C
def lawful(C):
    """Theorem 9, parts 3 and 4"""
    for a,b,j in C:
        assert b!='Bdown'; assert a!='Aup' or (b,j)==('Bup',1); assert a!=b or j not in (0,1); assert b!='Adown' or j not in (0,1)
    return True
# ---------------------------------------------------------------- walls with white ground on both sides (section 12), from the turn words alone
A='RRRRLRRRRLLLLRLLLLRL'; B='LRRL'
WALLS={ # words of one cycle of laps, squares per word (west: negative), rows per cycle
 'V, 32 steps':(['RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR'],-4,2),'20 steps, rise 3':([A],-2,3),'20 steps, rise 1':(['RRRRLRRRRLRLLLLRLLLL'],-2,1),'24 steps':([A+B],-4,1),'16 steps':(['RRRRLRLRLLLLRLRL'],-4,1),
 '48 steps, 8 squares':(['RRRRLRRRRLLLLRLLLLRLRRRRLRRRRLLLLRLLLLRLLRRLLRRL'],-8,1),'32/32 steps':(['RRRRLLRRRRLLRLRRRRLLLLRLLLLRLRLL','RRRRLRRRRLLLLRLRRLLLLRRLLLLRRLRL'],-4,1),'28/44 steps':([A+B+B,B+A+A],-6,2),'32/64 steps':([A+B*3,B+A*3],-8,2),
 '4 steps, right':([B],2,1),'48 steps, right':(['RRRRLLRLRRRRLLLLRLRRLLLLRRLRRRRLLLLRLRRRRLLLLRLL'],4,1),
 '36/36/56 steps, right':(['RRRRLRLLRRRRLLRRRRLLRLRLLRRRRLLRLLLL','RRRRLRRLLLLRRLRLRRLLLLRRLLLLRRLRLLLL','RRRRLRRLLLLRRLRRRRLLLLRLRRRRLLLLRLLRRRRLLRLLLLRRRRLRLLLL'],4,1)}
def turn(h,c): return (h+(1 if c=='R' else 3))%4
def run(w,x,y,h):
    P=[(x,y,h)]
    for c in w: h=turn(h,c); x+=DX[h]; y+=DY[h]; P.append((x,y,h))
    return P
def period(w,dx): return next(P for P in (run(w,0,0,h) for h in range(4)) if P[-1]==(dx,0,P[0][2]))
def stack(name):
    """finds how the laps lie on each other so that every square is read white, black, white, ... and ends white. Returns shift S and the parities e (rows) and n (columns)"""
    words,dx,R=WALLS[name]; q=abs(dx); paths=[period(w,dx) for w in words]; m=len(words); found=[]
    offs=[[(0,0)]]+[[(u,v) for v in range(-7,8) for u in range(q) if (u+v+paths[0][0][2]+P[0][2])%2==0] for P in paths[1:]]
    for off in product(*offs):
        for S in range(R%2,q,2):
            H=defaultdict(list); hor=Counter(); ver=Counter()
            for k,P in enumerate(paths):
                for t,(a,b) in enumerate(zip(P,P[1:])):
                    x,y=a[0]+off[k][0],a[1]+off[k][1]; c,Y=divmod(y,R); X=(x-S*c)%q; H[X,Y].append((-c*m+k,t+(X+S*c-x)//dx*len(words[k]),words[k][t],a[2]%2))
                    if a[1]==b[1]: hor[(min(a[0],b[0])+off[k][0]-S*c)%q,Y]+=1
                    else: c,Y=divmod(min(a[1],b[1])+off[k][1],R); ver[(x-S*c)%q,Y]+=1
            if all(len(v)%2==0 and len({z[3] for z in v})==1 and all(z[2]=='RL'[i%2] for i,z in enumerate(sorted(v))) for v in H.values()): found.append((S,hor,ver))
    assert len(found)==1,name; S,hor,ver=found[0]; e=[{hor[i,j]%2 for i in range(q)} for j in range(R)]; n=[{ver[i,j]%2 for j in range(R)} for i in range(q)]
    assert all(len(z)==1 for z in e+n) and len(set(map(tuple,n)))==1; e=[min(z) for z in e]; n=min(n[0]); assert (S*n+sum(e)-m)%2==0     # Lemma 14
    return S,e,n
def concave(a,b,c):
    """concave corner with the turns ...aaa c bbb... , the same on every lap: squares left by rows and by columns (all phases that work)"""
    wa,da,sy=WALLS[a][0][0],WALLS[a][1],WALLS[a][2]; wb,db,rb=WALLS[b][0][0],WALLS[b][1],WALLS[b][2]; west=da<0; sx=rb if west else -rb; ka,kb=60//abs(da),60*sy//abs(db); out=set()
    for i,j in product(range(len(wa)),range(len(wb))):
        ua=wa[i:]+wa[:i]; ub=wb[j:]+wb[:j]; w=ua*ka+c+ub*kb; P=run(w,0,0,period(ua,da)[0][2]); na=len(ua)*ka; s,t=P[na+len(c)],P[na+len(c)+len(ub)]
        if (t[0]-s[0],t[1]-s[1],t[2])!=(0,abs(db),s[2]): continue
        cx,cy,_=P[na]; H=defaultdict(list); g=1 if west else -1
        for t,(x,y,h) in enumerate(P[:-1]): k,Y=divmod(y-cy,sy); H[x-cx-k*sx,Y].append((-k,t,w[t],h%2))
        rows=Counter(); cols=Counter(); good=True
        for (x,y),v in H.items():
            if not -34*abs(sx)<x*g<34: continue
            if len({z[3] for z in v})>1 or any(z[2]!='RL'[n%2] for n,z in enumerate(sorted(v))): good=False; break
            if len(v)%2: rows[y]+=1; cols[(x*g)%abs(sx)]+=1
        if good: out.add((tuple(rows[r] for r in range(sy)),tuple(cols[r] for r in range(abs(sx)))))
    return sorted(out)
SPIRALS={'9a':'-2,1 2,7 3,4 3,14 4,4 4,7 4,11 5,5 5,8','9b':'-2,1 3,4 4,4 5,5 4,7 7,11 6,11 5,8 2,7','10':'-2,1 0,6 1,7 2,0 3,3 3,9 6,5 7,1 9,-2 11,-3'}
if __name__=='__main__':
    C=adversary(2,6); assert lawful(C) and sum(C.values())>4000; print('Theorem 9 against an adversary:',sum(C.values()),'pairs of successive record events, no exception. Kinds and changes j that occur:')
    for k in sorted({z[:2] for z in C}): print('    %-6s -> %-6s j ='%k,sorted(j for a,b,j in C if (a,b)==k))
    _,_,R,P=walk([],14000); C=transitions(P,R,2,11000); assert lawful(C) and sum(C.values())>40; print('highway:',sorted(C)); assert (P[-1][0]-P[-105][0],P[-1][1]-P[-105][1])==(-2,-2)
    for L in (5,9): _,_,R,P=walk(curtain(L,60),30*(16*L+32)); C=transitions(P,R,0,3000); assert lawful(C) and C; print('curtain, L = %d, clean tip:'%L,sorted(C))
    for name,s in SPIRALS.items():
        b,_,R,P=walk([tuple(map(int,q.split(','))) for q in s.split()],260000); C=Counter(); left=[]; ok=True
        for k,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            C+=transitions(P,R,k,90000); f=lambda u,v:(sx*u,sy*v) in b
            m=[(u,v) for v in range(30,34) for u in range(v-28,v+29) if all(f(u+4*j,v+4*j) for j in range(8))]; left.append(len(m))     # squares that repeat with step (4,4)
            for z in (Counter(v%4 for u,v in m),Counter(u%4 for u,v in m)): ok&=all((z[i]+z[i+1])%2 for i in range(3))
        assert lawful(C) and sum(C.values())>200 and ok and all(z%8==6 for z in left); print('spiral %-3s four corners:'%name,sorted(C),'; squares left per two laps',left,', odd in every second row and column')
    T={}; print('walls with white ground on both sides: shift S per cycle, e by rows, n; the law of Lemma 14 holds for all')
    for w in WALLS: T[w]=stack(w); print('    %-22s S=%d e=%s n=%d'%((w,)+T[w]))
    right=lambda w:w.endswith('right'); print('pairs of walls that may have a corner that leaves nothing:',[(a,b) for a in T for b in T if a<=b and right(a)==right(b) and set(T[a][1])=={T[b][2]} and set(T[b][1])=={T[a][2]}])
    print('concave corners (Aether-254), squares left by rows and by columns:')
    for a,b,c in (('4 steps, right','4 steps, right',''),('20 steps, rise 1','20 steps, rise 1','LLL'),('20 steps, rise 3','20 steps, rise 1','LLLRRRRLRLLL'),('20 steps, rise 1','24 steps','RLR'),('V, 32 steps','V, 32 steps','LRRLRRRRLLLLRLRRRRLRRRRLLLL')):
        o=concave(a,b,c); assert o; e=lambda z,n:sorted((x+n)%2 for x in z)
        for r,s in o: assert sorted(z%2 for z in r)==e(T[a][1],T[b][2]) and sorted(z%2 for z in s)==e(T[b][1],T[a][2])
        print('    %s to %s:'%(a,b),o)
