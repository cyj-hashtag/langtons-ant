# connecting words in the final chain (every wait <= 460) of all published / built starts with coordinates
import json,sys,collections,pickle,multiprocessing as mp
sys.path.insert(0,'tools')
from anat import WALL,D
rot={WALL[i:]+WALL[:i]:i for i in range(32)}
def fast(cells,n):
    b=set(cells); x=y=h=0; tu=bytearray(n); X=[0]*(n+1); Y=[0]*(n+1); seen=set(); last=0
    S=set(cells); left=len(S)
    for t in range(n):
        p=(x,y); X[t]=x;Y[t]=y
        if p in S: S.discard(p); last=t
        if p in b: b.discard(p); h=(h-1)&3; tu[t]=76
        else: b.add(p); h=(h+1)&3; tu[t]=82
        x+=D[h][0]; y+=D[h][1]
    X[n]=x;Y[n]=y
    return tu.decode(),X,Y,last
def job(a):
    name,cells,N=a; tu,X,Y,last=fast(cells,N); r=[]; t=0; n=len(tu)
    # maximal V stretches
    while t+32<=n:
        i=-1
        w=tu[t:t+32]
        if w in rot:
            s=t
            while t+32<n and tu[t+32]==tu[t]: t+=1
            r.append((s,t+32)); t=t+1
        else: t+=1
    out=[]; i0=0
    for i in range(len(r)-1):
        if r[i+1][0]-r[i][1]>460: i0=i+1
    q=r[i0:]
    if len(q)<30: return name,[],len(q)
    for (s,e),(s2,e2) in zip(q,q[1:]):
        if s2<e or e2-s2<33 or e2>n-40: continue
        def dr(a): 
            dx,dy=X[a+32]-X[a],Y[a+32]-Y[a]; return 1 if dx==4 else 3 if dx==-4 else 0 if dy==4 else 2
        out.append((rot[tu[e-32:e]],tu[e:s2],(dr(s2)-dr(s))%4,rot[tu[s2:s2+32]]))
    return name,out,len(q)
if __name__=='__main__':
    d=json.load(open('sources/downloaded/nas/firsts.json',encoding='utf-8'))['firsts']; J=[]
    for x in d:
        if 'black' not in x: continue
        ax,ay=x['ant']; bl=[(c[0]-ax,c[1]-ay) for c in x['black']]
        for _ in range(x['heading']): bl=[(-yy,xx) for xx,yy in bl]
        J.append((x['count'],bl,max(30000,x['facts']['from']+3*x['facts']['lap'])))
    J=J[::int(sys.argv[1])] if len(sys.argv)>1 else J
    with mp.Pool(6) as p: R=p.map(job,J,chunksize=4)
    cnt=collections.Counter(); inst=collections.defaultdict(set); short=0
    for name,o,l in R:
        if not o: short+=1
        for k in o: cnt[k]+=1; inst[k].add(name)
    print('boards',len(R),'without a clean final chain',short,'distinct words',len(cnt)); pickle.dump((dict(cnt),{k:len(v) for k,v in inst.items()}),open('data/words722.pkl','wb'))
    h=collections.Counter(min(len(v),20) for v in inst.values()); print('words by number of boards',sorted(h.items()))
