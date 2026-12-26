# which walls does a board use? lists the regular pieces (period, direction, length) in time order
import sys; sys.path.insert(0,'tools')
from anat import run
NM={(0,1):'N',(-1,0):'W',(0,-1):'S',(1,0):'E',(1,1):'NE',(-1,1):'NW',(-1,-1):'SW',(1,-1):'SE'}
def pieces(sq,N):
    tu,o,seen,path=run(sq,N); t=[c=='L' for c in tu]; n=len(t); cov=[0]*n; out=[]
    for p in(10,12,16,20,24,30,32,44,48,104):
        need=max(int(p*1.3),44-p) if p<104 else 300; r=0
        for i in range(p,n+1):
            if i<n and t[i]==t[i-p] and not cov[i]: r+=1
            else:
                if r>=need:
                    s=i-r-p; dx=path[i-1][0]-path[i-1-p][0]; dy=path[i-1][1]-path[i-1-p][1]; same=path[i-1][2]==path[i-1-p][2]
                    if same and (dx or dy): out.append((s,p,NM[((dx>0)-(dx<0),(dy>0)-(dy<0))],i-s))
                    for j in range(s,i): cov[j]=1
                r=0
    return sorted(out),[x for _,x in o]
if __name__=='__main__':
    N=int(sys.argv[1])
    for l in sys.argv[2:]:
        q,t=pieces([tuple(map(int,c.split(','))) for c in l.split()],N); print(l,'| met',t); print('   ',' '.join('%d:%d%s%d'%z for z in q))
