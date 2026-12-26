# Pipeline sensitivity for new families, strict rule against phase rule. Pipeline: the start without its last 2 squares must show a nucleus corner;
# then either the board without its last square shows a corner after that square, or the last two squares are met within 250 steps of each other.
import sys,collections,re
sys.path.insert(0,'tools')
from holdout import info,fam,W,S,segs
src=open('engine/wallconst.h').read()
arr=lambda name:[int(v,0) for v in re.search(r'\b'+name+r'\s*\[[^\]]*\]\s*=\s*\{([^}]*)\}',src).group(1).replace('u','').split(',') if v.strip()]
HT,HP=arr('HT'),arr('HP')
PL={5,6,15}; PE={2,8,17,18,24,27,29}
def phase(tu,s):
    w=int(tu[s:s+32].replace('L','1').replace('R','0'),2); i=((w*0x4f193f01)&0xFFFFFFFF)>>27
    return HP[i] if HT[i]==w else None
def corners(sub,tl,lib):
    """(strict, regular, any) number of corners after step tl under the stop rules"""
    t2,_,r2=segs(sub,tl+4500); st=rg=an=0; last=None; prev=None
    for (s,e,d) in r2:
        if e-s<32: continue
        if s+32>tl:
            ref=tl if last is None else last
            if s+32-ref>(640 if last is None else (950 if lreg else 345)): break
            lreg=0
            if prev is not None:
                ps,pe,pd=prev; k=(t2[pe:s],(d-pd)%4); gap=s-pe
                if 0<=gap<=460:
                    strict=k in lib; f0,f1=phase(t2,ps),phase(t2,s); fe=(f0+pe-ps)%32 if f0 is not None else -1
                    regular=strict or (k[1] in(0,3) and fe in PL and f1 in PE) or (k[1]==3 and fe==22 and f1==29)
                    lreg=int(regular)
                    if k[1]==3: st+=strict; rg+=regular; an+=1
            last=e
        prev=(s,e,d)
    return st,rg,an
tot=collections.Counter(); print('family (size): core found by strict / phase rule / any corner ; whole pipeline strict / phase')
for F,mem in sorted(fam.items(),key=lambda z:-len(z[1])):
    lib={w for i in range(len(S)) if i not in mem for w,_,_ in W[i]}; c=collections.Counter()
    for i in mem:
        order=info[i][3]; sq=[p for p,_ in order]; t=[x for _,x in order]
        a=corners(sq[:-2],t[-3],lib); b=corners(sq[:-1],t[-2],lib); near=t[-1]-t[-2]<=250
        c['s']+=a[0]>0; c['r']+=a[1]>0; c['a']+=a[2]>0; two=b[1]>0 or near; c['ps']+=a[0]>0 and two; c['pr']+=a[1]>0 and two; c['pa']+=a[2]>0 and two
    n=len(mem); print('%5s (%2d): %3.0f%% %3.0f%% %3.0f%% ; %3.0f%% %3.0f%% %3.0f%%'%(S[mem[0]][0],n,*(100*c[k]/n for k in('s','r','a','ps','pr','pa'))))
    for k in('s','r','a','ps','pr','pa'): tot[k]+=c[k]/n/len(fam)
print('average over families: core strict %.0f%% phase %.0f%% any %.0f%% ; pipeline strict %.0f%% phase %.0f%% any %.0f%%'%tuple(100*tot[k] for k in('s','r','a','ps','pr','pa')))
