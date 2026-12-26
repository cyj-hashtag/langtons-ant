# pictures and counts for the post (page convention: ant on (0,0) facing north; white right, black left, flip, step)
DX=(0,1,0,-1); DY=(1,0,-1,0)
def start(L,n): return {(x,-1) for x in range(2-L,2)}|{(-L,-1),(0,0),(1,0)}|{(1-L,4*k) for k in range(n)}
def walk(b,steps,s=(0,0,0)):
    x,y,h=s
    for _ in range(steps):
        if (x,y) in b: b.remove((x,y)); h=(h-1)%4
        else: b.add((x,y)); h=(h+1)%4
        x+=DX[h]; y+=DY[h]
    return x,y,h
def pic(L,cyc,n=12,top=14,bot=-3):
    b=start(L,n); food={(1-L,4*k) for k in range(n)}; s=walk(b,cyc*(16*L+32)); out=[]
    for y in range(top,bot-1,-1): out.append(''.join('A' if (x,y)==s[:2] else ('o' if (x,y) in food and y>=4*cyc else '#') if (x,y) in b else '.' for x in range(-L-1,4)))
    return out
for L in (5,9):
    ps=[pic(L,c) for c in (0,1,2)]; print('L =',L,' steps',[c*(16*L+32) for c in (0,1,2)])
    for r in zip(*ps): print('   '.join(r))
    print()
for L in (5,9,21):
    b=start(L,60); c0=len(b); s=(0,0,0); P=16*L+32; g=[]
    for c in range(20): s=walk(b,P,s); g.append(len(b))
    left={(x,y) for x,y in b if y<4*20-1 }           # everything below the line after 20 cycles
    print('L',L,'black squares after each cycle',[c0]+g[:5],'growth',{g[i+1]-g[i] for i in range(19)},'| left below the line, columns used:',sorted({x for x,y in left}),'per 4 rows:',sorted((x,(y+400)%4) for x,y in left if 30<=y<34))
# every column length n = 0..100: exactly n cycles?
word=None
def reads(b,steps):
    x=y=h=0; w=[]
    for _ in range(steps):
        v=(x,y) in b; w.append(v)
        if v: b.remove((x,y)); h=(h-1)%4
        else: b.add((x,y)); h=(h+1)%4
        x+=DX[h]; y+=DY[h]
    return w
for L in (5,7,11):
    P=16*L+32; word=reads(start(L,60),P); bad=[]; ons=[]
    for n in range(0,101):
        w=reads(start(L,n),(n+1)*P+9000); c=0
        while w[c*P:(c+1)*P]==word: c+=1
        if c!=n: bad.append((n,c))
        e=len(w)
        t=e-104
        while t>0 and w[t-1]==w[t+103]: t-=1
        ons.append((t,(e-t)//104))
    print('L',L,'n cycles for a column of n squares, n = 0..100:','yes' if not bad else bad[:12],'| usual highway reached in all:',all(q>=20 for _,q in ons),'fewest periods seen',min(q for _,q in ons),'| n=20: from step',ons[20][0])
