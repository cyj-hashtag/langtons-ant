# a complete curtain: plain left tip, line, right end "##.#" and single black squares every 4 rows below the gap
D=[(0,1),(1,0),(0,-1),(-1,0)]
def build(xl,dots): return {(x,0) for x in range(xl,-4)}|{(-3,0),(xl,-1),(xl+1,-1)}|{(-4,-1-4*k) for k in range(dots)}
def run(xl,dots,N=10**7):
    b=build(xl,dots); n0=len(b); x,y,h=xl+1,-1,2; cyc=0; st=[]; last=0; per=0; t=[]
    for i in range(1,N):
        c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]; t.append(c)
        if (x,y,h)==(xl+1,-1-4*(cyc+1),2) and i-last>50: cyc+=1; st.append(i-last); last=i
        per=per+1 if i>104 and t[-1]==t[-105] else 0
        if per>2000: return n0,cyc,st,i-2104
    return n0,cyc,st,None
for xl in (-15,-17,-25,-41):
    for dots in (10,40):
        n,c,st,hw=run(xl,dots); print('line from %d, %d single squares: %d black squares in all, %d cycles, steps per cycle %s, highway from step %s'%(xl,dots,n,c,sorted(set(st[1:min(len(st),dots-2)])),hw))
b=build(-17,3)
for y in range(1,-11,-1): print('   '+''.join('#' if (x,y) in b else '.' for x in range(-19,1)))
print('smallest lines:')
for xl in range(-7,-24,-2):
    n,c,st,hw=run(xl,30); s=sorted(set(st[1:28])); print('  tip at %d: %d cycles with 30 squares, steps per cycle %s'%(xl,c,s))
