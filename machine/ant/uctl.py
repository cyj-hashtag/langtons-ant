# control for the general growth: known 9-square starts without their last 1, 2 or 3 squares; can the closure put them back when judged only by "regular growth of any kind"?
import subprocess,os
os.chdir('/hy-tmp/ant'); K={'9a':[(-2,1),(2,7),(3,4),(3,14),(4,4),(4,7),(4,11),(5,5),(5,8)],'9b':[(-2,1),(3,4),(4,4),(5,5),(4,7),(7,11),(6,11),(5,8),(2,7)],'9c':[(-2,1),(3,4),(4,4),(5,5),(4,7),(5,10),(5,8),(2,7),(5,14)]}
D=[(0,1),(1,0),(0,-1),(-1,0)]
def order(sq,N=20000):
    S=set(sq);b=set(sq);x=y=h=0;seen=set();o=[]
    for t in range(N):
        p=(x,y)
        if p in S and p not in seen: o.append((t,p))
        seen.add(p); c=p in b; (b.discard if c else b.add)(p); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
    return o
for off in (1,2,3):
    lines=[]
    for n,sq in K.items():
        o=order(sq); core=o[:9-off]; lines.append('9 1 %d %d 0 %d %s'%(core[-1][0]+4,o[-1][0]+300-1100,9-off,' '.join('%d,%d'%p for _,p in core)))
        if off==1: print(n,'squares met at',[t for t,_ in o])
    open('uctl.cores','w').write('\n'.join(lines)+'\n')
    for f in ('runs/uctl.out','runs/uctl.out.done'):
        if os.path.exists(f): os.remove(f)
    env=dict(os.environ,UNI='9',MINOUT='13',GF='1536',GTE='12000',HMAX='9000',SL='9',SCORE='runs/uctl.score',L5='15360',CHUNK='40')
    r=subprocess.run(['./gpu/gclose6','runs/../uctl.cores','9','1100','2000','runs/uctl.out','0','64','9216','10000000','48','/hy-tmp/ant'],env=env,capture_output=True,text=True,timeout=100)
    last=[l for l in (r.stdout+r.stderr).splitlines() if 'DONE' in l or 'rror' in l]; print('-%d squares:'%off,last[-1][:330] if last else (r.stdout+r.stderr)[-300:])
    want={n:frozenset(sq) for n,sq in K.items()}; tot=0; got={}; hist={}
    for l in open('runs/uctl.out'):
        f=l.split(); k=int(f[5]); s=frozenset(tuple(map(int,q.split(','))) for q in f[6:6+k]); tot+=1; hist[int(f[0])]=hist.get(int(f[0]),0)+1
        for n,w in want.items():
            if s==w: got[n]=max(got.get(n,0),int(f[0]))
    print('   boards kept',tot,'; known starts found with wall count',got,'; counts',dict(sorted(hist.items())))
