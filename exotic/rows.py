import sys; sys.path.insert(0,'tools')
D=[(0,1),(1,0),(0,-1),(-1,0)]
sq=[tuple(map(int,c.split(','))) for c in sys.argv[1].split()]; T=[int(z) for z in sys.argv[2].split(',')]; x0,x1,y0,y1=[int(z) for z in sys.argv[3].split(',')]
b=set(sq); x=y=h=0; out={}
for i in range(max(T)+1):
    if i in T: out[i]=[''.join('@' if (cx,cy)==(x,y) else '#' if (cx,cy) in b else '.' for cx in range(x0,x1+1)) for cy in range(y1,y0-1,-1)]; out[i].insert(0,'step %d ant (%d,%d) %s'%(i,x,y,'NESW'[h]))
    c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
for i in T: print('\n'.join(out[i])); print()
