# Would the last stage keep a true start whose family is unknown? For each known start (family hidden): the waits between walls after the last square,
# split by whether the previous transition was regular. Reports the limits needed and the share kept for several limits.
import sys,collections
sys.path.insert(0,'tools')
from holdout2 import info,fam,W,S,segs,phase,PL,PE
need=[]
for F,mem in sorted(fam.items(),key=lambda z:-len(z[1])):
    lib={w for i in range(len(S)) if i not in mem for w,_,_ in W[i]}
    for i in mem:
        n,b,tu,order,r=info[i]; tl=order[-1][1]; first=None; mi=mr=0; prev=None; lreg=0; last=None
        for (s,e,d) in r:
            if e-s<32: continue
            if s>max(9000,tl+3500): break
            if s+32>tl:
                if last is None: first=max(0,s+32-tl)
                else:
                    w=s+32-last
                    if lreg: mr=max(mr,w)
                    else: mi=max(mi,w)
                lreg=0
                if prev is not None:
                    ps,pe,pd=prev; k=(tu[pe:s],(d-pd)%4); gap=s-pe
                    if 0<=gap<=460:
                        f0,f1=phase(tu,ps),phase(tu,s); fe=(f0+pe-ps)%32 if f0 is not None else -1
                        lreg=int(k in lib or (k[1] in(0,3) and fe in PL and f1 in PE) or (k[1]==3 and fe==22 and f1==29))
                last=e
            prev=(s,e,d)
        need.append((S[mem[0]][0],n,len(mem),first if first is not None else 99999,mi,mr))
by=collections.defaultdict(list)
for f,n,m,a,b,c in need: by[f].append((n,a,b,c))
print('family: first wall after the last square | longest wait after an irregular step | after a regular step (median, max)')
for f,v in by.items():
    q=lambda j:(sorted(x[j] for x in v)[len(v)//2],max(x[j] for x in v)); print('%6s (%2d)'%(f,len(v)),q(1),q(2),q(3))
for GF in(400,640,1000,2500):
    for GA in(345,460,600,800,1200):
        fr=[sum(x[1]<=GF and x[2]<=GA and x[3]<=max(950,GA) for x in v)/len(v) for v in by.values()]; print('GF %d GA %d: kept, average over families %.0f%%, all starts %.0f%%'%(GF,GA,100*sum(fr)/len(fr),100*sum(sum(x[1]<=GF and x[2]<=GA and x[3]<=max(950,GA) for x in v) for v in by.values())/len(need)))
print([x for x in need if x[0] in('9','15','18','19','11.13','11.11')])
