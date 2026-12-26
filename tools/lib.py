import sys,collections
sys.path.insert(0,'tools')
from anat import *
from runs import runs
D4={'N':0,'E':1,'S':2,'W':3}
def segs(cells,N):
    tu,order,_,pa=run(cells,N); r=runs(tu,pa); out=[]
    for s,e,ph in r:
        e2=min(e,N-1); a=s; b=s+32
        dx,dy=pa[min(b,N-1)][0]-pa[a][0],pa[min(b,N-1)][1]-pa[a][1]
        d=1 if dx==4 else 3 if dx==-4 else 0 if dy==4 else 2
        out.append((s,e,d))
    return tu,order,out
if __name__=='__main__':
    cnt=collections.Counter(); first={}; early=collections.Counter()
    for name,bl in load():
        tu,order,r=segs(bl,40000); last=order[-1][1]
        seen=set()
        for (s,e,d),(s2,e2,d2) in zip(r,r[1:]):
            if e<last: continue
            w=tu[e:s2]; k=(w,(d2-d)%4)
            cnt[k]+=1
            if k not in seen: seen.add(k); early[k]+=1
            first.setdefault(k,(name,e))
    print('distinct connectors after the last black square',len(cnt))
    by=collections.Counter()
    for (w,t),c in cnt.items(): by[(len(w),t)]+=c
    for (w,t),c in sorted(cnt.items(),key=lambda z:-z[1])[:45]: print(len(w),'turn',{0:'straight',3:'corner',1:'cw',2:'back'}[t],'count',c,'in starts',early[(w,t)],'first',first[(w,t)])
