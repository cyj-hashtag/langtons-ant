# compare engine output (chain statistics) with an independent python simulation
import sys,random
sys.path.insert(0,'tools')
from anat import run,WALL
rot={WALL[i:]+WALL[:i]:i for i in range(32)}
D=[(0,1),(1,0),(0,-1),(-1,0)]
def chains(cells,N):
    tu,order,seen,path=run(cells,N)
    ev=[]
    for t in range(32,N,1):
        if tu[t-32:t] in rot:
            dx=path[t][0]-path[t-32][0]; dy=path[t][1]-path[t-32][1]
            d=[i for i in range(4) if (D[i][0]*4,D[i][1]*4)==(dx,dy)][0]
            ev.append((t,d))
    # merge to runs
    runs=[]
    for t,d in ev:
        if runs and t-runs[-1][1]<=6 and d==runs[-1][2]: runs[-1][1]=t
        else: runs.append([t,t,d])
    best=c=0
    prev=None
    for a,b,d in runs:
        if prev and a-prev[1]<=450 and (d==prev[2] or d==(prev[2]+3)%4): c+=1
        else: c=1
        if c>best: best=c; bt=(a,b)
        prev=(a,b,d)
    return best,runs
if __name__=='__main__':
    ls=open(sys.argv[1]).read().split('\n')[:-1]
    random.seed(3); n=int(sys.argv[2]); bad=0
    for l in random.sample(ls,min(n,len(ls))):
        f=l.split(); cells=[tuple(map(int,c.split(','))) for c in f[6:]]
        b,runs=chains(cells,int(f[4]))
        if b!=int(f[0]): bad+=1; print('DIFF',l,b,runs)
    print('checked',min(n,len(ls)),'different',bad)
