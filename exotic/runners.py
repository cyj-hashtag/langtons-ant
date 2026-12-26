# all clean runs on a given strip, with the parity class of the ant (x+y+heading mod 2), the shift of the strip and the settling time
import sys,collections
D=[(0,1),(1,0),(0,-1),(-1,0)]
def runs(rows,w,span=170):
    n=len(rows); out={}
    def at(x,y): return 0<=y<n and rows[y][x%w]=='#'
    for x0 in range(w):
        for y0 in range(-4,n+4):
            for h0 in range(4):
                chg={}; x,y,h=x0,y0,h0; t=[]; P=[]
                for i in range(6500):
                    if abs(x)>span or abs(y)>30: break
                    c=chg.get((x,y),at(x,y)); P.append((x,y,h)); t.append(c); chg[(x,y)]=not c; h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
                if abs(x)<=span: continue
                p=next((q for q in range(2,130,2) if len(t)>4*q+60 and all(t[-i]==t[-i-q] for i in range(1,3*q+40))),0)
                if not p or P[-1][1]!=P[-1-p][1] or P[-1][0]==P[-1-p][0]: continue
                s=next(i for i in range(len(t)) if all(t[j]==t[j+p] for j in range(i,min(i+2*p+20,len(t)-p)))); d=1 if x>0 else -1; a=70 if d>0 else -70-24
                new={yy:''.join('#' if chg.get((xx,yy),at(xx,yy)) else '.' for xx in range(a-a%w,a-a%w+24)) for yy in range(-12,n+12)}; new={k:v for k,v in new.items() if '#' in v}
                key=(d,p,abs(P[-1][0]-P[-1-p][0]),tuple(sorted((k,v[:w]) for k,v in new.items()))); out.setdefault(key,[]).append((s,x0,y0,h0,(x0+y0+h0)%2))
    return out
if __name__=='__main__':
    for name,rows,w in [('solid line',['####'],4),('dominoes',['##..','..##'],4)]:
        print(name,'(rows from below:',rows,')')
        for (d,p,c,m),v in sorted(runs(rows,w).items()):
            v.sort(); print('   %s %d steps / %d squares, leaves %s ; parity classes %s ; quickest starts (settling,x,y,heading) %s'%('E' if d>0 else 'W',p,c,m,sorted(set(z[4] for z in v)),[z[:4] for z in v[:3]]))
