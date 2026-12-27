"""compare_ke.py : NOTES.md, section 5.2. For trails that satisfy the signed residue laws of Jillhewar the pair count equals q + Omega,
the two parity characters of Hao Ke ("A quadratic wake obstruction for non-axis periodic Langton highways", section 1, written out literally here).
python compare_ke.py   (about 15 seconds)"""
import random
from collections import Counter, defaultdict
from pairs import trail_pairs, s1
def canon(p,a,b): k=p[0]//a; return (p[0]-k*a,p[1]-k*b)                       # representative with 0 <= x < a  (a > 0)
def residues(O,a,b):                                                            # signed sums 2 mod 4 in every class of columns mod |a| and of rows mod |b|
    X=Counter(); Y=Counter()
    for x,y in O: X[x%a]+=s1(x+y); Y[y%abs(b)]+=s1(x+y)
    return len(O)%4==0 and all(X[i]%4==2 for i in range(a)) and all(Y[j]%4==2 for j in range(abs(b)))
def omega(O,a,b): return sum(canon(p,a,b)[1]//abs(b) for p in O)%2
def q(O,a,b):                                                                   # q = E + N_+ + C on the graph of odd edges
    V={canon(p,a,b) for p in O}; c=lambda v:(v[0]+v[1])%2; key=lambda v,port:(v[1],v[0],port); col=defaultdict(list); row=defaultdict(list); E=[]
    for r,y in V: col[r].append(y); Y=y%abs(b); row[Y].append(r-(y-Y)//b*a)
    def add(lo,hi,first): s,t,port=(lo,hi,1) if first else (hi,lo,0); E.append((key(s,port),key(t,port),port))
    for r,ys in col.items():
        ys.sort()
        for lo,hi in zip(ys[::2],ys[1::2]):
            for y in range(lo,hi): add((r,y),(r,y+1),c((r,y))==1)
    for Y,xs in row.items():
        xs.sort()
        for lo,hi in zip(xs[::2],xs[1::2]):
            for x in range(lo,hi): u,w=canon((x,Y),a,b),canon((x+1,Y),a,b); add(u,w,c(u)==0)
    E.sort(); return (sum(E[i][1]<E[j][1] for i in range(len(E)) for j in range(i))+sum(e[2] for e in E)+sum(map(c,V)))%2
def table(a,b,trails):
    T=Counter((q(O,a,b),omega(O,a,b),trail_pairs(O,(a,b))) for O in trails); print('drift',(a,b),':',sum(T.values()),'trails, pairs = q + Omega in',sum(n for (x,w,m),n in T.items() if m==(x+w)%2),' (q, Omega, pairs):',dict(sorted(T.items())))
if __name__=='__main__':
    cells=[(r,t-r) for t in range(8) for r in range(2)]; table(2,-2,[O for O in ([cells[i] for i in range(16) if m>>i&1] for m in range(1,1<<16) if bin(m).count('1')%4==0) if residues(O,2,-2)])
    R=random.Random(11)
    for a,b,H,g in ((2,2,6,8),(3,1,7,8),(1,3,14,8),(3,-1,7,8),(4,2,5,8),(2,4,8,8),(3,3,5,8),(1,1,9,8)):
        S=set(); n=0
        while len(S)<250 and n<700000:
            n+=1; O=tuple(sorted({(R.randrange(a),R.randrange(-H,H)) for _ in range(g)}))
            if len(O)==g and residues(O,a,b): S.add(O)
        table(a,b,sorted(S))
    print("Ke's two examples for drift (3,1): pairs",[trail_pairs(O,(3,1)) for O in ([(0,1),(0,3),(1,-2),(1,-1),(1,0),(1,2),(2,0),(2,2)],[(0,1),(0,5),(1,-4),(1,-2),(1,5),(1,6),(2,-4),(2,4)])],'(1 is needed: the first is impossible, the second is not excluded)')
