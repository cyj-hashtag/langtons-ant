# octagon run without the seam: while the ant is far away on the opposite side, the first side is completed (line x=3 from the lower corner up to the starting height)
import sys; sys.path.insert(0,'exotic')
from loop import outline,pieces,D
NM={(0,1):'N',(-1,1):'NW',(-1,0):'W',(-1,-1):'SW',(0,-1):'S',(1,-1):'SE',(1,0):'E',(1,1):'NE'}
def run(a,b,s,pose,N,patch=True):
    g=outline(a,b,s); x,y,h=pose; t=[];path=[]; done=not patch; y0=pose[1]
    for n in range(N):
        p=(x,y); path.append(p); c=p in g; (g.discard if c else g.add)(p); t.append(c); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
        if not done and x<-a-s-1 and y<b/2 and n>800:      # the ant is on the far west side, going south
            T=[yy for yy in range(3,y0+60) if all((3,yy+k) in g for k in range(8))]
            if not T: return t,path,g,'first side not raised'
            top=min(T)
            for yy in range(3,top): g.add((3,yy)); g.discard((0,yy))
            for k in(1,2): g.add((k,k)); g.discard((0,k))
            for yy in range(top,top+8): g.discard((0,yy)); g.discard((1,yy)); g.discard((2,yy))
            done=True
        if len(t)>1200 and all(t[-i]==t[-i-104] for i in range(1,700)) : return t,path,g,'highway from about %d'%(n-800)
    return t,path,g,''
def seq(t,path):
    out=[];last=0
    for q in pieces(t,path):
        out.append(('%d%s'%(q[2],NM[((q[3]>0)-(q[3]<0),(q[4]>0)-(q[4]<0))]),q[1]-q[0],q[0]-last)); last=q[1]
    return out
if __name__=='__main__':
    good=[]
    for a in range(40,44):
        for b in range(40,44):
            for s in(11,12):
                for pose in((1,b//2,0),(2,b//2,1),(2,b//2,3),(1,b//2+1,0),(2,b//2+1,1),(2,b//2+1,3)):
                    t,path,g,e=run(a,b,s,pose,14000); q=seq(t,path); k=0
                    for i,z in enumerate(q):
                        if i and z[2]>90: break
                        k+=1
                    good.append((k,a,b,s,pose,e))
    good.sort(key=lambda z:-z[0]); print('sides passed in a row:',[z[0] for z in good[:20]]); print(good[:4])
    k,a,b,s,pose,e=good[0]; t,path,g,e=run(a,b,s,pose,60000); q=seq(t,path); print(len(t),e); print(' '.join('%s(%d)'%(z[0],z[1]) for z in q[:44]))
