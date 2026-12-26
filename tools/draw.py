import sys
sys.path.insert(0,'tools')
from anat import *
from PIL import Image,ImageDraw
def grid_at(cells,times):
    b=set(map(tuple,cells)); x=y=h=0; vis=set(); out=[]; t=0
    for T in times:
        while t<T:
            p=(x,y); vis.add(p)
            if p in b: b.discard(p); h=(h-1)%4
            else: b.add(p); h=(h+1)%4
            x+=D[h][0]; y+=D[h][1]; t+=1
        out.append((set(b),set(vis),(x,y,h)))
    return out
def draw(panels,fn,s=6,R=34,cols=4,seeds=None):
    rows=(len(panels)+cols-1)//cols; W=(2*R+1)*s+12
    im=Image.new('RGB',(W*cols,(W+14)*rows),'white'); d=ImageDraw.Draw(im)
    for i,(lab,(b,vis,(ax,ay,h)),S) in enumerate(panels):
        ox=(i%cols)*W+6; oy=(i//cols)*(W+14)+14; d.text((ox,oy-13),lab,fill='black')
        for (x,y) in vis:
            if abs(x)<=R and abs(y)<=R: d.rectangle([ox+(x+R)*s,oy+(R-y)*s,ox+(x+R)*s+s-1,oy+(R-y)*s+s-1],fill=(214,226,240))
        for (x,y) in b:
            if abs(x)<=R and abs(y)<=R: d.rectangle([ox+(x+R)*s,oy+(R-y)*s,ox+(x+R)*s+s-1,oy+(R-y)*s+s-1],fill=(30,30,30))
        for (x,y) in S:
            if abs(x)<=R and abs(y)<=R: d.rectangle([ox+(x+R)*s,oy+(R-y)*s,ox+(x+R)*s+s-1,oy+(R-y)*s+s-1],outline=(230,60,30),width=2)
        d.ellipse([ox+(ax+R)*s-1,oy+(R-ay)*s-1,ox+(ax+R)*s+s,oy+(R-ay)*s+s],fill=(255,0,0))
    im.save(fn); print(fn,im.size)
if __name__=='__main__':
    L=dict(load()); nm=sys.argv[1]; ts=list(map(int,sys.argv[2].split(','))); R=int(sys.argv[4]) if len(sys.argv)>4 else 34
    g=grid_at(L[nm],ts); draw([(f'{nm} t={t}',q,L[nm]) for t,q in zip(ts,g)],sys.argv[3],R=R)
