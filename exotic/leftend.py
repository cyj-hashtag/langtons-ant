# ideal left end: chain above, solid line to the right. What does it do with each arriving runner?
D=[(0,1),(1,0),(0,-1),(-1,0)]
def show(b,x,y,h,t,x0=-4,x1=18,y0=-9,y1=4):
    print('step %d ant (%d,%d) %s'%(t,x,y,'NESW'[h]))
    for cy in range(y1,y0-1,-1): print('   '+''.join('@' if (cx,cy)==(x,y) else '#' if (cx,cy) in b else '.' for cx in range(x0,x1+1)))
def base(R=300):
    b={(x,0) for x in range(0,R)}; b.add((0,-1)); b.add((1,-1))
    for i in range(1,40): b.add(((1 if ((i-1)//2)%2==0 else 0),i))
    return b
def run(b,x,y,h,stop,N=4000):
    for t in range(N):
        c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
        if stop(x,y,h): return x,y,h,t+1
    return x,y,h,None
b=base(); x,y,h=1,-1,2; x,y,h,t=run(b,x,y,h,lambda x,y,h:x>60); print('E20 leaves the left end:',t); show(b,x,y,h,t)
# the line is now 3 rows lower up to x~60; make it complete, send the 4-step walker back below it (both parities)
for par in (0,1):
    c={q for q in b if q[0]<50}|{(x,-3) for x in range(50,300)}; ax,ay,ah=80+par,-4,None
    for ah in range(4):
        cc=set(c); x,y,h,t=run(cc,ax,ay,ah,lambda x,y,h:x<30 or x>140 or y<-40,2000)
        if t and x<30:
            row=[yy for yy in range(-12,6) if all((xx,yy) in cc for xx in range(45,60))]
            x2,y2,h2,t2=run(cc,x,y,h,lambda x,y,h:x>40 or y<-60 or x<-40,3000); print('parity',par,'heading','NESW'[ah],'-> arrives below, line row',row,'; left end sends it off after',t2,'steps at',(x2,y2)); show(cc,x2,y2,h2,t2 or 0)
