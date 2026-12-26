import sys
from PIL import Image,ImageDraw
D=[(0,1),(1,0),(0,-1),(-1,0)]
def setup(T,y0,ox,oy,J=90):
    b={(x,y0) for x in range(T+1)}|{(0,y0-1),(1,y0-1)}
    for j in range(1,y0+1): b.add((T+(((j+2)>>1)&1),y0-j))
    for j in range(1,J+1): b.add((T+ox+j,oy+(((j+2)>>1)&1)))
    return b,(1,y0-1,2)
def run(b,s,shots):
    x,y,h=s; out={}; t=[]; b=set(b)
    for i in range(max(shots)+1):
        if i in shots: out[i]=(set(b),(x,y))
        c=(x,y) in b; t.append(c); (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
    return out,t
def draw(out,fn,box,Z=5,cols=3):
    x0,x1,y0,y1=box; W=(x1-x0+1)*Z; H=(y1-y0+1)*Z; n=len(out); rows=(n+cols-1)//cols; im=Image.new('RGB',(cols*(W+8),rows*(H+20)),'white'); d=ImageDraw.Draw(im)
    for k,(t,(s,a)) in enumerate(sorted(out.items())):
        ox=(k%cols)*(W+8)+2; oy=(k//cols)*(H+20)+16; d.text((ox+2,oy-13),'step %d'%t,fill='black'); d.rectangle([ox-1,oy-1,ox+W,oy+H],outline=(200,200,200))
        for (cx,cy) in s:
            if x0<=cx<=x1 and y0<=cy<=y1: d.rectangle([ox+(cx-x0)*Z,oy+(y1-cy)*Z,ox+(cx-x0)*Z+Z-1,oy+(y1-cy)*Z+Z-1],fill=(20,20,20))
        d.rectangle([ox+(a[0]-x0)*Z-1,oy+(y1-a[1])*Z-1,ox+(a[0]-x0)*Z+Z,oy+(y1-a[1])*Z+Z],fill=(230,30,30))
    im.save(fn); print(im.size)
if __name__=='__main__':
    T=int(sys.argv[1]); y0=int(sys.argv[2]); ox=int(sys.argv[3]); oy=int(sys.argv[4]); shots=[int(z) for z in sys.argv[5].split(',')]
    b,s=setup(T,y0,ox,oy); out,t=run(b,s,shots); draw(out,sys.argv[6],(-6,T+75,-34,y0+6))
