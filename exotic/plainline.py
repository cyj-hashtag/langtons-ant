# a plain black line of L squares and nothing else, ant at its left end in the perfect state (or at any pose next to the line): what happens?
import sys
D=[(0,1),(1,0),(0,-1),(-1,0)]
def run(b,x,y,h,N,L):
    from collections import deque
    b=set(b); t=[]; per=0; cyc=0; n=0; px,py=x,y
    for i in range(N):
        c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]; t.append(c)
        if i>=104 and t[i]==t[i-104]: per+=1
        else: per=0
        if x==1 and h==2 and y==-1-4*(cyc+1): cyc+=1
        if per>1200: return cyc,i-per-104
    return cyc,None
print('L : curtain cycles, highway begins at step')
row=[]
for L in range(2,61):
    b={(i,0) for i in range(L)}|{(0,-1),(1,-1)}
    c,hw=run(b,1,-1,2,60000,L); row.append('%d:%d,%s'%(L,c,hw))
print('  '.join(row))
