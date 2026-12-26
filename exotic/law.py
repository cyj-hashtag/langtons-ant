# Row and column law: f_y = sum over black squares of row y of (-1)^x (mod 4). Claim: while the ant is outside row y, f_y(t) - f_y(0) = 2*(side(t) != side(0)) mod 4. Same for columns.
import random,sys
D=[(0,1),(1,0),(0,-1),(-1,0)]
def test(n,box,steps,seed):
    random.seed(seed); b=set(); 
    while len(b)<n: b.add((random.randint(-box,box),random.randint(-box,box)))
    x=y=h=0; R={}; C={}
    for (u,v) in b: R[v]=(R.get(v,0)+(-1)**(u&1))%4; C[u]=(C.get(u,0)+(-1)**(v&1))%4
    R0=dict(R); C0=dict(C); bad=0; checks=0
    for t in range(1,steps+1):
        p=(x,y); s=1
        if p in b: b.discard(p); h=(h-1)%4; s=-1
        else: b.add(p); h=(h+1)%4
        R[y]=(R.get(y,0)+s*(-1)**(x&1))%4; C[x]=(C.get(x,0)+s*(-1)**(y&1))%4
        x+=D[h][0]; y+=D[h][1]
        if t%97==0 or t==steps:
            for v in range(-60,61):
                if v in(0,y): continue   # the start row needs its own constant; skip the row the ant is in
                want=(R0.get(v,0)+(2 if (y>v)!=(0>v) else 0))%4; checks+=1; bad+=want!=R.get(v,0)
            for u in range(-60,61):
                if u in(0,x): continue
                want=(C0.get(u,0)+(2 if (x>u)!=(0>u) else 0))%4; checks+=1; bad+=want!=C.get(u,0)
    return checks,bad
tot=bad=0
for s in range(30):
    c,k=test(random.Random(s).randint(0,60),12,9000,s); tot+=c; bad+=k
print('checks of the row and column law:',tot,'violations:',bad)
