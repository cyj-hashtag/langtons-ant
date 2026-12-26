# corner sequence of a board: end-of-wall step, K known word / r regular / . other, C corner S straight x wrong turn b back, word length
import sys; sys.path.insert(0,'tools')
from tidy import segs,lib,phase,PL,PE
def seq(sq,N):
    tu,o,r=segs(sq,N); r=[x for x in r if x[1]-x[0]>=32]; out=[]
    for (s1,e,d),(s2,e2,d2) in zip(r,r[1:]):
        g=s2-e; tn=(d2-d)%4; k=(tu[e:s2],tn) in lib; rg=tn in(0,3) and g<=460 and (phase(tu,s1)+e-s1)%32 in PL and phase(tu,s2) in PE
        out.append('%d%s%s%d'%(e,'K' if k else 'r' if rg else '.',{3:'C',0:'S',1:'x',2:'b'}[tn],g))
    return [t for _,t in o],out
if __name__=='__main__':
    N=int(sys.argv[1])
    for l in sys.argv[2:]:
        t,q=seq([tuple(map(int,c.split(','))) for c in l.split()],N); print(l,'| met at',t); print('   ',' '.join(q))
