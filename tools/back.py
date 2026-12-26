import sys
sys.path.insert(0,'tools')
from anat import *
def back(cells,n):
    b=set(cells); x=y=0; h=0; cnt=len(b); best=(cnt,0,None); 
    for t in range(1,n+1):
        # previous position: the ant moved forward from (px,py) with heading h
        px,py=x-D[h][0],y-D[h][1]
        # the square there was flipped: if it is black now it was white before (ant turned right), else it was black (turned left)
        if (px,py) in b: b.discard((px,py)); h=(h-1)%4; cnt-=1
        else: b.add((px,py)); h=(h+1)%4; cnt+=1
        x,y=px,py
        if cnt<best[0]: best=(cnt,t,(x,y,h,frozenset(b)))
    return best,cnt
out=[]
for n,bl in load():
    b,c=back(bl,20000); out.append((n,len(bl),b[0],b[1],c))
print([o for o in out if o[2]<o[1]] or 'no known start gets smaller when run backwards'); print(out[:4])
