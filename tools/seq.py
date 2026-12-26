import sys
sys.path.insert(0,'tools')
from lib import *
from libw import libw
def seq(cells,N=16000,maxr=28,lib=libw):
    tu,order,r=segs(cells,N); ts=[t for _,t in order]; out=[]
    for i,(s,e,d) in enumerate(r[:maxr]):
        if i:
            pe=r[i-1][1]; w=tu[pe:s]; t=(d-r[i-1][2])%4; nb=sum(1 for z in ts if pe<=z<s)
            out.append(f"{len(w)}{'sbxc'[t] if t in(0,3) else 'sxbc'[t]}"+('*' if (w,t) in lib else '')+'!'*nb)
        else: out.append(f'@{s}')
        out.append('NESW'[d]+str(e-s))
    return ts,' '.join(out)
if __name__=='__main__':
    sk=int(sys.argv[2]); n=int(sys.argv[3])
    seen=set()
    for l in open(sys.argv[1]):
        c=[tuple(map(int,q.split(','))) for q in l.split()[sk:]]
        if tuple(c) in seen: continue
        seen.add(tuple(c))
        ts,s=seq(c); print(ts,s)
        if len(seen)>=n: break
