import sys
sys.path.insert(0,'tools')
from anat import *
def runs(turns,path,minrep=1):
    """maximal stretches where the turn sequence has V-periodicity: list of (start,len) with len>=32*minrep, any phase"""
    W=WALL*4
    rot={WALL[i:]+WALL[:i]:i for i in range(32)}
    n=len(turns); out=[]; i=0
    # position i is 'in wall' if turns[i:i+32] is a rotation of V
    t=0
    while t+32<=n:
        w=turns[t:t+32]
        if w in rot:
            s=t
            while t+32<n and turns[t+32]==turns[t]: t+=1
            e=t+32
            if e-s>=32*minrep: out.append((s,e,rot[w]))
            t=e-31 if e-31>s else s+1
        else: t+=1
    return out
def hw(turns):
    n=len(turns)
    if n<104*12: return None
    if turns[-104*8:]==turns[-104*9:-104]:
        t=n-1
        while t-104>=0 and turns[t]==turns[t-104]: t-=1
        return t+1-104
    return None
if __name__=='__main__':
    names=sys.argv[1].split(','); N=int(sys.argv[2])
    L=dict(load())
    for nm in names:
        bl=L[nm]
        _,order,_,_=run(bl,12000)
        o=[c for c,_ in order]
        ts=[t for _,t in order]
        for drop in range(0,len(o)-2):
            sub=o[:len(o)-drop]
            tu,_,_,pa=run(sub,N)
            r=runs(tu,pa,1)
            h=hw(tu)
            cells=[]
            for (s,e,ph) in r:
                if h is not None and s>h: break
                x,y,d=pa[s]; x2,y2,_=pa[min(e,N-1)]
                dx,dy=x2-x,y2-y
                dr='E' if dx>abs(dy) else 'W' if -dx>abs(dy) else 'N' if dy>0 else 'S'
                cells.append(f"{dr}{(e-s)}@{s}")
            print(nm,'first',len(sub),'last t',ts[len(sub)-1],'highway from',h,'|',' '.join(cells[:40]))
