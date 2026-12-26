import sys,random
sys.path.insert(0,'tools')
from anat import *
import statistics as st
def walk_geom(cells,T):
    b=set(cells); x=y=h=0; vis=set()
    for t in range(T):
        p=(x,y); vis.add(p)
        if p in b: b.discard(p); h=(h-1)%4
        else: b.add(p); h=(h+1)%4
        x+=D[h][0]; y+=D[h][1]
    xs=[p[0] for p in vis]; ys=[p[1] for p in vis]; w=max(xs)-min(xs)+1; hh=max(ys)-min(ys)+1
    per=sum(((p[0]+dx,p[1]+dy) not in vis) for p in vis for dx,dy in D)
    return len(vis),w,hh,per
def feats(c,T):
    n,w,h,p=walk_geom(c,T); return n/(w*h), p/(2*(w+h)), max(w,h)/min(w,h), n
known=[('9 nucleus',[(-2,1),(3,4),(4,4),(5,5),(4,7)],1500),('10.17 nuc',[(2,0),(3,3),(-2,1),(7,-1),(4,7),(1,9)],1070),('10.2 nuc',[(2,0),(3,3),(-2,1),(7,-2),(7,-1),(4,7),(1,9)],1070),('10.0 nuc',[(2,0),(3,3),(-2,1),(7,1),(1,7),(0,6)],1070),('12 nuc',[(2,0),(-2,1),(2,-3),(1,9)],1160),
 ('new 2942',[(-2,1),(3,3),(2,6),(8,-3),(5,9)],1112),('new 466',[(2,3),(4,-1),(4,1),(6,5),(11,7)],1256),('new 689',[(2,0),(3,3),(-2,1),(7,1),(2,7)],1096),('new 3846',[(2,0),(4,0),(-2,1),(11,2),(2,7)],1208)]
for n,c,T in known: 
    f=feats(c,T); print(f'{n:10s} T={T} fill {f[0]:.3f} perimeter/box {f[1]:.3f} aspect {f[2]:.2f} area {f[3]}')
random.seed(2)
# random 5-square boards with squares placed at random first visits before 1200
def rboard():
    b=set(); S=[]; vis=set(); x=y=h=0; tk=sorted(random.sample(range(1200),5)); i=0
    for t in range(1300):
        p=(x,y)
        if p not in vis and i<5 and t>=tk[i]: b.add(p); S.append(p); i+=1
        vis.add(p)
        if p in b: b.discard(p); h=(h-1)%4
        else: b.add(p); h=(h+1)%4
        x+=D[h][0]; y+=D[h][1]
    return S
F=[feats(rboard(),1200) for _ in range(500)]
for j,nm in enumerate(['fill','perim/box','aspect','area']):
    v=sorted(f[j] for f in F); print(nm,'random quantiles 1% 10% 50% 90% 99%:',[round(v[int(q*len(v))],3) for q in (.01,.1,.5,.9,.99)])
g5=[l.split() for l in open('runs/g5.all')]; random.shuffle(g5)
G=[feats([tuple(map(int,q.split(','))) for q in l[6:]],int(l[2])) for l in g5[:400]]
for j,nm in enumerate(['fill','perim/box','aspect','area']):
    v=sorted(f[j] for f in G); print(nm,'all nuclei quantiles:',[round(v[int(q*len(v))],3) for q in (.01,.1,.5,.9,.99)])
