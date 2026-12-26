import sys
D=[(0,1),(1,0),(0,-1),(-1,0)]
def start(T,H,extra=False):
    b={(x,0) for x in range(0,T+1+(1 if extra else 0))}|{(0,-1),(1,-1)}
    for j in range(1,H+1): b.add((T+1+((j>>1)&1),-j))
    return b
def track(T,H,N,extra=False):
    b=start(T,H,extra); x,y,h=1,-1,2; mid=T//2; rows=[]; last=None
    for t in range(N):
        c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
        if x==mid and (last is None or abs(y-last)>=3): rows.append((t+1,y)); last=y
    return b,rows,(x,y,h)
if __name__=="__main__":
  for T in (13,14,15,16):
      for extra in (False,True):
          b,rows,p=track(T,9,6000,extra); print('T',T,'extra' if extra else '     ','row of the line in time:',' '.join(str(r) for _,r in rows)[:170])
  b,rows,(x,y,h)=track(16,9,int(sys.argv[1]) if len(sys.argv)>1 else 2600)
  print('ant',x,y,'NESW'[h])
  for yy in range(12,-26,-1): print('%4d '%yy+''.join('@' if (xx,yy)==(x,y) else '#' if (xx,yy) in b else '.' for xx in range(-6,34)))
