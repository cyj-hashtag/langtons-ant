# Which ready-made zigzag chains can the right end of a sinking line eat? All positions of the chain relative to the tip, both parities. Then: is a chain laid by the same ant ever one of them?
D=[(0,1),(1,0),(0,-1),(-1,0)]
def ride(T,cells,need=8):
    b={(x,0) for x in range(T+1)}|{(0,-1),(1,-1)}|set(cells); x,y,h=1,-1,2; cyc=0; since=0
    while cyc<need:
        c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]; since+=1
        if since>16*T+700 or y>6 or x>T+25 or x<-8: return cyc
        if (x,y,h)==(1,-1-4*(cyc+1),2): cyc+=1; since=0
    return cyc
ok=[]
for T in (14,15):
    for dx in range(-3,6):
        for ph in range(4):
            for mir in (0,1):                       # zigzag: columns T+dx, T+dx+1, two rows each
                cells=[(T+dx+((((j+ph)>>1)&1)^mir),-j) for j in range(1,60)]
                if mir and ph>=0:                    # the mirror image is the same chain with ph+2
                    continue
                n=ride(T,cells)
                if n>=8: ok.append((T%2,dx,ph)); 
print('chains that are eaten for 8 cycles and more (parity of T, offset, phase):',ok)
# parity of the chain relative to the ant: p=(x+y+heading) of the ant is constant. For each eaten chain: (x+y-p) mod 2 of the UPPER square of a pair in the right-hand column
def cls_eaten(t,dx,ph):
    T=14+t; p=(1-1+2)%2
    for j in range(1,20):
        a=((j+ph)>>1)&1; prev=((j-1+ph)>>1)&1
        if a==1 and prev==0: return (T+dx+1-j-p)%2
print('  class of eaten chains (right column, upper square):',sorted({cls_eaten(*z) for z in ok}))
# chain laid by the left tip of a sinking line: squares (1,+1),(1,+2),(0,+3),(0,+4): right column, upper square = (1,2); p=0
print('  class of the chain laid by a sinking line:',(1+2-0)%2)
# chain laid by the right tip of a rising line = the same picture turned by 180 degrees: right column = turned left column; upper = turned lower: (0,+3) -> (0,-3); the ant (1,-1) S -> (-1,1) N, p=(-1+1+0)
print('  class of the chain laid by a rising line :',(0-3-0)%2)
