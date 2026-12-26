# walk round one large octagon and list the regular pieces (20-step straight wall, 10-step diagonal wall) and the irregular gaps between them
import sys
D=[(0,1),(1,0),(0,-1),(-1,0)]
def outline(a,b,s):
    o=[];x=y=0
    def go(dx,dy,n):
        nonlocal x,y
        for _ in range(n): x+=dx;y+=dy;o.append((x,y))
    o.append((0,0)); go(0,1,b); go(-1,1,s); go(-1,0,a); go(-1,-1,s); go(0,-1,b); go(1,-1,s); go(1,0,a); go(1,1,s); return set(o)
def pieces(t,path,minrun=34):
    out=[];i=0;n=len(t);cov=[0]*n
    for p in(10,20):
        run=0
        for i in range(p,n+1):
            if i<n and t[i]==t[i-p] and not cov[i]: run+=1
            else:
                if run>=max(minrun-p,p):
                    s=i-run-p; dx=path[i-1][0]-path[i-1-p][0]; dy=path[i-1][1]-path[i-1-p][1]
                    if dx or dy:
                        out.append((s,i,p,dx,dy))
                        for j in range(s,i): cov[j]=1
                run=0
    return sorted(out)
def walk(b,pose,N):
    b=set(b); x,y,h=pose; t=[];path=[]
    for _ in range(N):
        p=(x,y); path.append(p); c=p in b; (b.discard if c else b.add)(p); t.append(c); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
    return t,path,b
if __name__=='__main__':
    from collections import Counter
    res=Counter()
    for a in range(40,44):
        for b in range(40,44):
            for s in(10,11,12,13):
                for pose in((1,b//2,0),(2,b//2,1),(2,b//2,3),(1,b//2+1,0)):
                    t,path,g=walk(outline(a,b,s),pose,6000); P=pieces(t,path); k=0; last=0; seq=[]
                    for q in P:
                        if q[0]-last>90: break
                        seq.append('%d%s'%(q[2],{(0,1):'N',(-1,1):'NW',(-1,0):'W',(-1,-1):'SW',(0,-1):'S',(1,-1):'SE',(1,0):'E',(1,1):'NE'}[((q[3]>0)-(q[3]<0),(q[4]>0)-(q[4]<0))])); last=q[1]
                    res[' '.join(seq)]+=1
    for r,c in res.most_common(14): print(c,r)
