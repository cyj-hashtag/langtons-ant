# prod.py : beginnings (first 4, 5, 6 squares in time order) of all 8-square boards with F>=6, with the number of different spirals; writes super4/5/6.cores
import glob,os,collections
os.chdir('/hy-tmp/ant/runs'); P={4:collections.defaultdict(set),5:collections.defaultdict(set),6:collections.defaultdict(set)}; lo={}
for fn in glob.glob('*.out'):
    if fn.startswith(('n9','cen','k6s','ce4.','ce5.')): continue
    for l in open(fn,errors='replace'):
        f=l.split(); F=0
        for t in f[6:]:
            if t[0]=='F': F=int(t[1:])
        sq=[t for t in f[6:] if ',' in t]
        if len(sq)!=8 or not(F>=6 or (int(f[1])>=4 and int(f[0])>=5)): continue
        for k in P: P[k][' '.join(sq[:k])].add((F,int(f[3])//32,int(f[4])//64))
import subprocess
def walk(sq,N):   # steps at which the squares are met
    S=set(sq); b=set(sq); x=y=h=0; seen=set(); t=0; out={}
    D=[(0,1),(1,0),(0,-1),(-1,0)]
    while t<N and len(out)<len(sq):
        p=(x,y)
        if p in S and p not in seen: out[p]=t
        seen.add(p)
        if p in b: b.discard(p); h=(h-1)%4
        else: b.add(p); h=(h+1)%4
        x+=D[h][0]; y+=D[h][1]; t+=1
    return max(out.values()) if len(out)==len(sq) else None
for k in P:
    L=sorted(P[k],key=lambda c:-len(P[k][c])); n=0
    with open('super%d.cores'%k,'w') as f:
        for c in L:
            t=walk([tuple(map(int,q.split(','))) for q in c.split()],6000)
            if t is None: continue
            f.write('1 1 %d %d 0 %d %s\n'%(t+4,t+900,k,c)); n+=1
    print(k,'squares:',n,'beginnings; most productive:',' | '.join('%s (%d)'%(c,len(P[k][c])) for c in L[:7]))
