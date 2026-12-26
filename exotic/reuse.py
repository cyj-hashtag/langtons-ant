# which walls can the SAME ant run again and again?  x+y+heading (mod 2) never changes for an ant. For every wall list the parity of the ant relative to the wall pattern, and how the pattern moves in one passage.
D=[(0,1),(1,0),(0,-1),(-1,0)]
T={'32':['XX..','XXXX','XX..'],'24':['XX..','....','..XX'],'20 one line':['XX'],'20 three lines':['XX','XX','XX'],'16':['.XX.','..XX','.XX.','..XX'],'48b':['.XXXX...','........','X....XXX']}
for name,r in T.items():
    w=len(r[0]); n=len(r); res={}
    def ideal(Y,ph,lo,hi): return {(x,Y-d) for d in range(n) for x in range(lo,hi) if r[d][(x+ph)%w]=='X'}
    for x0 in range(w):
        for dy in range(-n,6):
            for h in range(4):
                b=ideal(0,0,-260,60); x,y,d=x0,dy,h; per=0
                for t in range(4000):
                    if x<-150 or abs(y)>25 or x>50: break
                    p=(x,y); c=p in b; (b.discard if c else b.add)(p); d=(d+(3 if c else 1))%4; x+=D[d][0]; y+=D[d][1]
                if x>=-150: continue
                reg={q for q in b if -130<=q[0]<-20}
                for s in range(1,9):
                    for ph in range(w):
                        if reg==ideal(s,ph,-130,-20): res.setdefault((s,ph),[]).append((dy+h+x0)%2)
    for (s,ph),v in res.items(): print('%-15s moves out %d rows, pattern shifts by %d: class changes by %d each lap; ants that can run it: parity %s (%d poses)'%(name,s,ph,(s+ph)%2,sorted(set(v)),len(v)))
