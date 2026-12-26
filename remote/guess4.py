# where and when are the 8-square near misses born?  K = squares met before the first clean wall, tA = step of that wall
import os,re,glob,collections
from multiprocessing import Pool
os.chdir('/hy-tmp/ant'); D=[(0,1),(1,0),(0,-1),(-1,0)]
def met(a):
    sq,tA,F,g=a; S=set(sq); b=set(sq); x=y=h=0; seen=set(); o=[]
    for t in range(9000):
        p=(x,y)
        if p in S and p not in seen: o.append(t)
        if len(o)==len(S): break
        seen.add(p); c=p in b; (b.discard if c else b.add)(p); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
    return sum(t<tA for t in o),tA,F,o,g
if __name__=='__main__':
    seen=set(); J=[]
    for fn in glob.glob('runs/*.out'):
        b=os.path.basename(fn)[:-4]
        if b[0] in 'uw' or b.startswith(('n9','cen','k5r')): continue
        for l in open(fn,errors='replace'):
            f=l.split()
            if len(f)<9: continue
            F=next((int(t[1:]) for t in f[6:] if t[0]=='F' and t[1:].isdigit()),0); sq=[t for t in f[6:] if ',' in t]
            if F<6 or len(sq)!=8: continue
            sig=(' '.join(sq[:4]),F,int(f[2])//24,int(f[3])//24)
            if sig in seen: continue
            seen.add(sig); J.append(([tuple(map(int,q.split(','))) for q in sq],int(f[2]),F,b))
    with Pool(24) as p: R=p.map(met,J,chunksize=20)
    T=collections.defaultdict(collections.Counter)
    for K,tA,F,o,g in R: T[K][min(tA//500,9)]+=1
    print('squares before the first clean wall (rows) against step of that wall (columns: 0-499, 500-999, ...)')
    for K in sorted(T): print('  K=%d:'%K,[T[K][i] for i in range(10)],'sum',sum(T[K].values()))
    fam=collections.Counter(' '.join('%d,%d'%q for q in J[i][0][:4]) for i in range(len(J))); print('different first-four-square beginnings:',len(fam),'; the 10 best hold',sum(v for _,v in fam.most_common(10)),'; the 100 best',sum(v for _,v in fam.most_common(100)),'of',len(J))
    last=collections.Counter(min(o[-1]//500,14) for K,tA,F,o,g in R if o); print('step at which the last square is met (bins of 500):',[last[i] for i in range(15)])
