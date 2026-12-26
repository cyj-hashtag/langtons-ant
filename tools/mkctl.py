# controls for the closure: for every known start with n squares, its first n-m squares as a "core" and (per family) a library without that family
import sys,os
sys.path.insert(0,'tools')
from holdout import info,fam,W,S,segs
def lastcorner(sq,tl):
    # last wall start reached under the closure's stop limits (first wall within 1000 steps, 1200 after a corner-like or straight step up to 460 long, else 500)
    tu,_,r=segs(sq,tl+7000); last=None; prev=None; lim=1000; tB=tl
    for (s,e,d) in r:
        if e-s<32: continue
        if s+32<=tl: prev=(s,e,d); continue
        if s+32-(tl if last is None else last)>lim: break
        loose=prev is not None and s-prev[1]<=460 and (d-prev[2])%4 in(0,3); lim=1200 if loose else 500
        if loose and (d-prev[2])%4==3: tB=s+32
        last=e; prev=(s,e,d)
    return tB
m=int(sys.argv[1]); os.makedirs('runs/ctl',exist_ok=True); n=0
for F,mem in sorted(fam.items(),key=lambda z:-len(z[1])):
    lib={w for i in range(len(S)) if i not in mem for w,_,_ in W[i]}; tag=str(n); n+=1
    open(f'runs/ctl/lib{tag}.txt','w').write(''.join('%d %s\n'%(t,w or '-') for w,t in sorted(lib)))
    with open(f'runs/ctl/core{tag}_{m}.txt','w') as f, open(f'runs/ctl/want{tag}_{m}.txt','w') as g:
        for i in mem:
            o=info[i][3]; k=len(o)-m
            if k<3 or len(o)>12: continue
            t=o[k-1][1]; f.write('1 1 %d %d 0 %d %s\n'%(t+4,max(t,lastcorner([p for p,_ in o[:k]],t)),k,' '.join('%d,%d'%p for p,_ in o[:k]))); g.write(' '.join(sorted('%d,%d'%p for p,_ in o))+'\n')
    print(tag,S[mem[0]][0],len(mem),'words',len(lib))
