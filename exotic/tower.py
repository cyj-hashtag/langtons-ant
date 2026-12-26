import sys; sys.path.insert(0,'tools'); sys.path.insert(0,'exotic')
from anat import run
from what import pieces
import numpy as np
from PIL import Image,ImageDraw
sq=[tuple(map(int,c.split(','))) for c in sys.argv[1].split()]; N=int(sys.argv[2]); T0=int(sys.argv[3])
q,t=pieces(sq,N); tu,o,seen,path=run(sq,N)
print('met',t)
for s,p,d,n in q:
    if s<T0: continue
    a=path[s]; b=path[min(s+n-1,len(path)-1)]; print('%6d %3d%-2s %4d steps  (%d,%d) -> (%d,%d)'%(s,p,d,n,a[0],a[1],b[0],b[1]))
# picture: board at several times
D=[(0,1),(1,0),(0,-1),(-1,0)]
times=[int(z) for z in sys.argv[4].split(',')]; b=set(sq); x=y=h=0; shots=[]
for i in range(max(times)+1):
    if i in times: shots.append((i,set(b),(x,y)))
    c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
xs=[c[0] for _,s,_ in shots for c in s]; ys=[c[1] for _,s,_ in shots for c in s]; x0,x1,y0,y1=min(xs)-2,max(xs)+2,min(ys)-2,max(ys)+2; Z=5; W=(x1-x0+1)*Z; H=(y1-y0+1)*Z; n=len(shots); cols=min(n,4); rows=(n+cols-1)//cols
im=Image.new('RGB',(cols*(W+10),rows*(H+24)),'white'); dr=ImageDraw.Draw(im); prev=set()
for k,(ti,s,a) in enumerate(shots):
    ox=(k%cols)*(W+10); oy=(k//cols)*(H+24)+18; dr.text((ox+4,oy-15),'step %d'%ti,fill='black'); dr.rectangle([ox,oy,ox+W,oy+H],outline=(200,200,200))
    for (cx,cy) in s: dr.rectangle([ox+(cx-x0)*Z,oy+(y1-cy)*Z,ox+(cx-x0)*Z+Z-1,oy+(y1-cy)*Z+Z-1],fill=(20,20,20) if (cx,cy) in prev or not prev else (200,60,30))
    dr.rectangle([ox+(a[0]-x0)*Z-1,oy+(y1-a[1])*Z-1,ox+(a[0]-x0)*Z+Z,oy+(y1-a[1])*Z+Z],fill=(0,120,255)); prev=s
im.save(sys.argv[5]); print(im.size)
