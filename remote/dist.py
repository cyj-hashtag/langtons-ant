# dist.py : distinct spirals (same last tidy corner words = same spiral) among all 8-square boards with F>=6, computed on the rented CPUs; survival table and the best ones
import sys,glob,os
os.chdir('/hy-tmp/ant'); sys.path.insert(0,'tools')
from multiprocessing import Pool
from distinct import run
def job(sq):
    T,b,t=run([tuple(map(int,c.split(','))) for c in sq.split()],11000)
    if not b: return None
    c=sum(T[j][3]=='C' for j in b); k=sum(T[j][3]=='C' and T[j][1] for j in b); sig=' '.join(('K' if T[j][1] else 'r')+T[j][3]+str(T[j][4]) for j in b); nx=T[b[-1]+1] if b[-1]+1<len(T) else None
    return c,k,sig,T[b[0]][0],sq,t,(nx[3]+str(nx[4])) if nx else '-'
if __name__=='__main__':
    P={}; per={}
    for fn in glob.glob('runs/*.out'):
        b=os.path.basename(fn)
        if b.startswith(('n9','cen','t.','k5.','k4.','k6s')): continue
        for l in open(fn,errors='replace'):
            f=l.split(); F=0
            for t in f[6:]:
                if t[0]=='F': F=int(t[1:])
            if F<6 and int(f[0])<9: continue
            sq=[t for t in f[6:] if ',' in t]
            if len(sq)!=8: continue
            key=(' '.join(sq[:5]),F,int(f[3])//64)
            if per.get(key,0)>=3: continue
            per[key]=per.get(key,0)+1; P[' '.join(sq)]=b
    print('boards to examine',len(P)); D={}
    with Pool(40) as p:
        for r in p.imap_unordered(job,list(P),chunksize=8):
            if r and r[0]>=6:
                s=' '.join(r[2].split()[-8:])
                if s not in D or r[0]>D[s][0]: D[s]=r
    h={}
    for r in D.values(): h[r[0]]=h.get(r[0],0)+1
    tot=0; print('distinct spirals with at least n tidy corners:',' '.join('%d:%d'%(n,sum(v for k,v in h.items() if k>=n)) for n in range(6,max(h)+1)))
    cores=len({r[4].split()[0]+r[4].split()[1]+r[4].split()[2]+r[4].split()[3] for r in D.values()}); print('from',cores,'different 4-square beginnings')
    def firstr(r):
        c=[w for w in r[2].split() if w[1]=='C']; return next((i for i,w in enumerate(c) if w[0]=='r'),len(c))
    for lo,hi in((0,0),(1,1),(2,2),(3,3),(4,4),(5,5),(6,99)):
        X=[r for r in D.values() if lo<=firstr(r)<=hi]
        if X: print('  known corners before the first unknown one: %d%s : %d spirals, reaching 7: %d, 8: %d, 10: %d'%(lo,'+' if hi>9 else '',len(X),sum(r[0]>=7 for r in X),sum(r[0]>=8 for r in X),sum(r[0]>=10 for r in X)))
    import collections
    nr=lambda r: sum(w[0]=='r' and w[1]=='C' for w in r[2].split()[:9])
    print('  number of unknown corners:',' '.join('%d: %d spirals (7+: %d, 8+: %d)'%(n,sum(nr(r)==n for r in D.values()),sum(nr(r)==n and r[0]>=7 for r in D.values()),sum(nr(r)==n and r[0]>=8 for r in D.values())) for n in range(0,7)))
    w=collections.Counter(x for r in D.values() for x in r[2].split() if x[0]=='r' and x[1]=='C'); print('  most frequent unknown corners:',w.most_common(16))
    for r in sorted(D.values(),key=lambda r:(-r[0],-r[1]))[:int(sys.argv[1]) if len(sys.argv)>1 else 12]: print('%2d (%d known) from %d: %s | then %s | %s | %s'%(r[0],r[1],r[3],r[2],r[6],r[4],P[r[4]]))
