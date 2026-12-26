import sys
sys.path.insert(0,'exotic')
from liftdbg import D
def start(T,H):
    b={(x,0) for x in range(0,T+1)}|{(0,-1),(1,-1)}
    for j in range(1,H+1): b.add((T+1+((j>>1)&1),-j))
    return b
T,H=int(sys.argv[1]),int(sys.argv[2]); shots=[int(z) for z in sys.argv[3].split(',')] if len(sys.argv)>3 else []
b=start(T,H); x,y,h=1,-1,2; mid=T//2; rows=[]; last=None; N=max(shots) if shots else 60000; out=[]
for t in range(N):
    c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
    if x==mid and (last is None or abs(y-last)>=3): rows.append((t+1,y)); last=y
    if t+1 in shots: out.append((t+1,set(b),(x,y,h)))
s=''; prev=None; seg=[]
for t,r in rows:
    if prev is not None and seg and (r-prev)*(seg[-1][1]-seg[0][1])<0 and len(seg)>1: s+=' %d(%d)..%d(%d)'%(seg[0][1],seg[0][0],seg[-1][1],seg[-1][0]); seg=[seg[-1]]
    seg.append((t,r)); prev=r
if not shots: print(s[:3000])
for t,bb,(x,y,h) in out:
    y0=int(sys.argv[4]); y1=int(sys.argv[5]); print('step',t,'ant',x,y,'NESW'[h])
    for yy in range(y1,y0-1,-1): print('%4d '%yy+''.join('@' if (xx,yy)==(x,y) else '#' if (xx,yy) in bb else '.' for xx in range(int(sys.argv[6]) if len(sys.argv)>6 else -22,int(sys.argv[7]) if len(sys.argv)>7 else 44)))
