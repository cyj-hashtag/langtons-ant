# one decorated corner, lap by lap: steps needed for the corner, where the ant leaves, what fails; sides are kept perfect as in corner2.cpp
import sys
K=3; D=[(0,1),(1,0),(0,-1),(-1,0)]
def lapper(deco,pose,ph,inc,laps,LEN=110,show=True,pic=0):
    b=set(); R=len(deco); C=0
    for i in range(-LEN-70,1): b.add((0,i)); b.add((i,0))
    Rz=R-2
    for i in range(R):                       # row i of the text is the top row
        for j,ch in enumerate(deco[i]):
            p=(C-Rz+1+j,C-Rz+1+(R-1-i)); (b.add if ch=='#' else b.discard)(p)
    out=[]
    for c in range(laps):
        X=K*c; ys=X-LEN+ph
        for y in range(-LEN-70,ys+35):
            b.add((X,y))
            for x in range(X+1,X+9): b.discard((x,y))
        x,y,h=X+pose[0],ys,pose[1]; t=[]; far=None; turn=None; path=[]; f=''
        for n in range(7000):
            p=(x,y); path.append(p); cc=p in b; (b.discard if cc else b.add)(p); t.append(cc); h=(h+(3 if cc else 1))%4; x+=D[h][0]; y+=D[h][1]
            if x<X-LEN: break
            if x>X+60 or y>X+60 or y<-LEN-60: f='left the area'; break
        else: f='lost'
        # corner part: steps that are not in the 20-step rhythm
        off=[i for i in range(60,len(t)) if t[i]!=t[i-20]]; w=(off[-1]-off[0]) if off else 0
        holesT=[xx for xx in range(X-LEN+34,X+K+1) if (xx,X+K) not in b]; holesS=[yy for yy in range(ys+40,X+K+1) if (X+K,yy) not in b]
        out.append((c,len(t),w,y-X,f,holesT[:6],holesS[:6]))
        if show: print('lap %2d: %d steps, irregular for %d, leaves at height %+d %s | holes in the new top line at %s, in the new side line at %s'%(c+1,len(t),w,y-X,f,[q-X for q in holesT[:8]],[q-X for q in holesS[:8]]))
        if pic and c+1 in pic:
            for yy in range(X+8,X-26,-1): print('   ',''.join('#' if (xx,yy) in b else '.' for xx in range(X-34,X+10)))
        if f: break
        for xx in range(-LEN-70,X-LEN+36):
            b.add((xx,X+K))
            for yy in range(X+K+1,X+K+9): b.discard((xx,yy))
        ph=(ph+inc)%4
    return out
if __name__=='__main__':
    for deco,pose,inc in(('#.##/.#.#/.###/..##',(1,0),1),('#.##/###.#/.#.. '.strip(),(1,0),1)):
        for ph in range(4):
            r=lapper(deco.split('/'),pose,ph,inc,16,show=False)
            print(deco,'phase',ph,'laps',len(r),'steps per corner',[z[2] for z in r],r[-1][4])
    best=max(range(4),key=lambda ph:len(lapper('#.##/.#.#/.###/..##'.split('/'),(1,0),ph,1,20,show=False))); print('phase',best); lapper('#.##/.#.#/.###/..##'.split('/'),(1,0),best,1,15,pic=(4,10))
