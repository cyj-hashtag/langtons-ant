# distinct.py file [min] : boards with the same corner sequence are one spiral; print each distinct spiral once with its longest tidy run and the step that ends it
import sys; sys.path.insert(0,'tools')
from tidy import segs,lib,phase,PL,PE
def run(sq,N=11000):
    tu,o,r=segs(sq,N); r=[x for x in r if x[1]-x[0]>=32]; T=[]
    for (s1,e,d),(s2,e2,d2) in zip(r,r[1:]):
        g=s2-e; tn=(d2-d)%4; k=(tu[e:s2],tn) in lib; rg=tn in(0,3) and g<=200 and (phase(tu,s1)+e-s1)%32 in PL and phase(tu,s2) in PE
        T.append((e,k,k or rg,{3:'C',0:'S',1:'x',2:'b'}[tn],g))
    best=[];cur=[]
    for i,t in enumerate(T):
        if t[2]: cur.append(i)
        else: cur=[]
        if sum(T[j][3]=='C' for j in cur)>sum(T[j][3]=='C' for j in best): best=list(cur)
    return T,best,[x for _,x in o]
if __name__=='__main__':
    seen={}; m=int(sys.argv[2]) if len(sys.argv)>2 else 6; lines=sorted(open(sys.argv[1]),key=lambda l:-int(l.split()[0])); n=0
    done=set()
    for l in lines:
        f=l.split(); sq=[t for t in f if ',' in t]; key0=(' '.join(sq[:6]),f[0]); 
        if key0 in done or n>int(sys.argv[3] if len(sys.argv)>3 else 260): continue
        done.add(key0); n+=1; T,b,t=run([tuple(map(int,c.split(','))) for c in sq]); c=sum(T[j][3]=='C' for j in b)
        if c<m: continue
        sig=tuple(T[j][3]+str(T[j][4]) for j in b)[-7:]
        if sig in seen: seen[sig][0]+=1; continue
        nx=T[b[-1]+1] if b[-1]+1<len(T) else None; seen[sig]=[1,c,' '.join(sq),t,' '.join('%s%s%d'%('K' if T[j][1] else 'r',T[j][3],T[j][4]) for j in b),T[b[0]][0],nx]
    for s,v in sorted(seen.items(),key=lambda z:-z[1][1]): print('%2d tidy, from %d: %s | then %s at %s | %s | met %s'%(v[1],v[5],v[4],('.' if v[6] and not v[6][2] else '')+(v[6][3]+str(v[6][4]) if v[6] else '-'),v[6][0] if v[6] else '-',v[2],v[3]))
    print(len(seen),'distinct spirals from',n,'boards')
