# what does a sinking line leave on its right side when it eats a zigzag chain? own = the kind of chain the ant lays itself
D=[(0,1),(1,0),(0,-1),(-1,0)]
def ride(T,dx,ph,cyc=9):
    b={(x,0) for x in range(T+1)}|{(0,-1),(1,-1)}|{(T+dx+(((j+ph)>>1)&1),-j) for j in range(1,80)}; x,y,h=1,-1,2; c=0; since=0
    while c<cyc:
        q=(x,y) in b; (b.discard if q else b.add)((x,y)); h=(h+(3 if q else 1))%4; x+=D[h][0]; y+=D[h][1]; since+=1
        if since>16*T+700 or y>6 or x>T+25 or x<-8: return None
        if (x,y,h)==(1,-1-4*(c+1),2) and since>40: c+=1; since=0
    return b
for T in (16,17):
    for dx in range(-3,4):
        for ph in range(4):
            b=ride(T,dx,ph)
            if b is None: continue
            j=next(j for j in range(1,20) if ((j+ph)>>1)&1 and not ((j-1+ph)>>1)&1); own=(T+dx+1-j)%2==1
            rows=[(y,sorted(x-T for (x,yy) in b if yy==y and x>4)) for y in range(-12,-20,-1)]
            print('T %s, chain at tip%+d phase %d (%s): left behind per row, columns from the tip:'%('even' if T%2==0 else 'odd ',dx,ph,'OWN  ' if own else 'other'),' '.join(str(r[1]) for r in rows[:4]),'| again' if [r[1] for r in rows[:4]]==[r[1] for r in rows[4:]] else '| differs')
