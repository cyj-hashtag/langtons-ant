# ucore.py in.out out.cores TOP TMAX [skip ...]: best boards of a universal scan or closure as cores for gclose6 (window: from the last square to 300 steps after the best stretch)
import sys,os
os.chdir('/hy-tmp/ant/runs'); W=1100; TOP=int(sys.argv[3]); TM=int(sys.argv[4]); PER=int(sys.argv[5]) if len(sys.argv)>5 else 6; D=[(0,1),(1,0),(0,-1),(-1,0)]
def last(sq,N):
    S=set(sq);b=set(sq);x=y=h=0;seen=set();n=0
    for t in range(N):
        p=(x,y)
        if p in S and p not in seen: n+=1
        if n==len(S): return t
        seen.add(p); c=p in b; (b.discard if c else b.add)(p); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
L=[]; seen=set()
for l in open(sys.argv[1]):
    f=l.split(); k=int(f[5]); sq=f[6:6+k]; key=(' '.join(sorted(sq)))
    if key in seen or int(f[2])>TM: continue
    seen.add(key); L.append((int(f[0]),int(f[2]),sq))
L.sort(key=lambda z:(-z[0],z[1])); per={}; out=[]
for b,bt,sq in L:
    q=' '.join(sq[:3]); per[q]=per.get(q,0)+1
    if per[q]>PER: continue
    out.append((b,bt,sq))
    if len(out)>=TOP: break
def job(z):
    b,bt,sq=z; t=last([tuple(map(int,q.split(','))) for q in sq],bt+10)
    return None if t is None else '%d 1 %d %d 0 %d %s\n'%(b,t+4,max(bt+300,t+400)-W,len(sq),' '.join(sq))
if len(out)>3000:
    from multiprocessing import Pool
    with Pool(24) as p: R=p.map(job,out,chunksize=100)
else: R=[job(z) for z in out]
open(sys.argv[2],'w').write(''.join(r for r in R if r))
print(len(L),'boards,',len(out),'cores; wall counts',out[0][0] if out else 0,'to',out[-1][0] if out else 0)
