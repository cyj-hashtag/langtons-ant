"""curtain_end.py : exact tests for sections 13 and 14 of NOTES.md (particle picture, moment law, top three rows). No libraries, about ten seconds.   python curtain_end.py"""
import random
from collections import Counter
from ant import DX, DY
def one_visit(b,x,y,h):
    """the ant arrives vertically on (x,y): two steps inside the row, then it leaves vertically"""
    for _ in range(2):
        c=(x,y) in b; b^={(x,y)}; h=(h-1 if c else h+1)%4; x+=DX[h]; y+=DY[h]
    return x,y,h
def particle(b,x,y,p): return ((x,y) in b)==((x+y)%2==p)      # p: parity of the squares that are entered vertically. entered vertically: black, horizontally: white
def test_particles(R):
    n=Counter()
    for _ in range(300):
        b={(R.randrange(-9,10),R.randrange(-9,10)) for _ in range(R.randrange(150))}; x,y,h=R.randrange(-3,4),R.randrange(-3,4),R.choice((0,2)); p=(x+y)%2
        for _ in range(1200):
            row,x0,h0=y,x,h; old=[particle(b,x0+i,row,p) for i in range(-3,4)]; x,y,h=one_visit(b,x,y,h); new=[particle(b,x0+i,row,p) for i in range(-3,4)]
            c=[i for i in range(7) if old[i]!=new[i]]; assert len(c)==2 and c[1]==c[0]+1
            n['from '+('below' if h0==0 else 'above')+' to '+('above' if h==0 else 'below'),{(0,1):'hop left',(1,0):'hop right',(0,0):'two appear',(1,1):'two vanish'}[old[c[0]],old[c[1]]]]+=1
    assert set(n)=={('from below to below','hop left'),('from above to above','hop right')}|{(a,k) for a in ('from below to above','from above to below') for k in ('two appear','two vanish')}; return n
def test_moments(R):
    """excursion above a row line, up in column a, down in column e: Q = 2(sum of +-w - a - e), 2P = sum of +-w^2 - 1 - 2a^2 - 2e^2"""
    n=0
    for _ in range(2500):
        b={(R.randrange(-8,9),R.randrange(14)) for _ in range(R.randrange(110))}; start=set(b); a=R.randrange(-5,6); x,y,h=a,0,0; p=(x+y)%2; W1=W2=0
        for _ in range(4000):
            h0,x0=h,x; x,y,h=one_visit(b,x,y,h); w=x0+x
            if h0!=h: s=1 if h0==0 else -1; W1+=s*w; W2+=s*w*w
            if y<0: break
        else: continue
        d=[(X,(1 if (X,Y) in b else -1)*(1 if (X+Y)%2==p else -1)) for X,Y in b^start]; assert sum(s for _,s in d)==2*(W1-a-x) and 2*sum(X*s for X,s in d)==W2-1-2*a*a-2*x*x; n+=1
    return n
def top_rows(K,D):
    """Rows 0..K-1 from below, nothing is ever visited in row K. T = highest level x+y visited in them; window: the last D levels. An adversary may send the ant in from below and from the left.
    In turn: E = local record event that starts in row 0, G = the ant enters the new square of level T+1 in row 0 from below. In rows 1..K-1 no local record event is allowed. Number of possible windows after each E and G."""
    def cells(depth): return [(-l-y,y) for y in range(K) for l in range(depth)]           # coordinates relative to T = 0
    def walk(st,x,y,h,depth,event):
        """runs until the ant leaves the window; returns ('rest',state), ('event',state) or None (forbidden)"""
        black,tops=set(st[0]),list(st[1]); done=False; top=0
        while True:
            if y<0 or (x+y<=-depth and not done) or (done and x+y<=-1): break
            if y>=K: return None
            c=(x,y) in black; black^={(x,y)}; h2=(h-1 if c else h+1)%4
            if h%2==1:                                                                          # entered horizontally: counts for the heights
                if h2==0 and y>=1 and not done and x+y>=tops[y]: return None                    # local event in an upper row
                for q in range(1,y+1): tops[q]=max(tops[q],x+y)
                if h2==0 and x+y==0 and not done:
                    if not event or y!=0: return None
                    done=True
            h=h2; x+=DX[h]; y+=DY[h]; top=max(top,x+y)
        if done: assert top==2 and (x,y)==(-1,0); return 'event',(frozenset(black),tuple(tops)),(x,y,h)
        return 'rest',(frozenset(black),tuple(tops)),None
    def shift(st,depth):                                                                        # T rises by 2: columns move by 2, older levels are forgotten
        return frozenset((x-2,y) for x,y in st[0] if x+y-2>-depth),tuple(max(t-2,-depth) if t>-99 else -99 for t in st[1])
    def cut(st,depth): return frozenset(q for q in st[0] if sum(q)>-depth),tuple(t if t>-depth else -99 for t in st[1])
    blank=(frozenset(),(0,)+(-99,)*(K-1)); states=set()
    for kind in 'AB':                                                                           # the first event starts on level 0, of which nothing is known: p black, p' black (A) or white (B)
        r=walk((frozenset({(0,0)}|({(-1,1)} if kind=='A' else set())),blank[1]),0,0,1,1,True)
        if r: states.add((cut(shift(r[1],2),2),True))
    sizes=[]; wait='G'
    for n in range(1,12):
        depth=min(D,2*n); seen=set(); todo=[]; new=set()
        def rest(s):
            if s not in seen: seen.add(s); todo.append(s)
        for s,at_z in states:
            if at_z and depth>3:                                                                # after an event the ant stands in row 0 on level T-3, coming from above
                r=walk(s,-3,0,2,depth,False)
                if r and r[0]=='rest': rest(cut(r[1],depth))
            else: rest(s)
        inside=set(cells(depth))
        while todo:
            s=todo.pop()
            if wait=='G':
                nd=min(D,depth+2); new.add((cut(shift((s[0]|{(1,0),(2,0)},s[1]),nd),nd),False))
            for x,y in inside:
                for h in range(4):
                    if (h%2==0)!=((x+y)%2!=0): continue                                         # levels are entered vertically and horizontally in turn; level T horizontally
                    q=(x-DX[h],y-DY[h])
                    if q in inside or q[1]>=K or sum(q)>0: continue
                    r=walk(s,x,y,h,depth,wait=='E')
                    if r and r[0]=='rest': rest(cut(r[1],depth))
                    if r and r[0]=='event': nd=min(D,depth+2); new.add((cut(shift(r[1],nd),nd),True))
        sizes.append((wait,len(new))); states=new; wait='E' if wait=='G' else 'G'
        if not new: break
    return sizes
if __name__=='__main__':
    R=random.Random(4); n=test_particles(R); print('particle picture:',sum(n.values()),'visits of a row, no exception:'); [print('    %s: %s %d'%(*k,v)) for k,v in sorted(n.items())]
    print('moment law:',test_moments(R),'random excursions, no exception')
    for K in (2,3):
        s=top_rows(K,6); print('local record events in row',K,'from the top: possible windows after each step',s,'-> impossible' if s[-1][1]==0 else '-> not excluded'); assert s[-1][1]==0
    s=top_rows(4,5); print('the same for row 4 (control, such events exist):',s,'-> impossible' if s[-1][1]==0 else '-> not excluded'); assert s[-1][1]>0
