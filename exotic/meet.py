# meet.py : order and step in which the ant meets the black squares of a start (ant on (0,0) facing north)
import sys
def meet(b,T=60000):
    b=set(b); sq=set(b); x=y=h=0; o=[]
    for t in range(T):
        if (x,y) in sq: sq.discard((x,y)); o.append(((x,y),t))
        if not sq: break
        if (x,y) in b: b.remove((x,y)); h=(h-1)%4
        else: b.add((x,y)); h=(h+1)%4
        x+=(0,1,0,-1)[h]; y+=(1,0,-1,0)[h]
    return o,sq
if __name__=='__main__':
    S={'9a':'-2,1 2,7 3,4 3,14 4,4 4,7 4,11 5,5 5,8','9b':'-2,1 3,4 4,4 5,5 4,7 7,11 6,11 5,8 2,7','9c':'-2,1 3,4 4,4 5,5 4,7 5,10 5,8 2,7 5,14','9d':'-11,-1 -7,-1 -2,-4 -2,-2 -1,1 -1,3 5,-8 6,0 9,2','9e':'-11,-1 -7,-1 -2,-6 -2,-2 -1,1 -1,3 5,-8 6,0 9,2','9f':'-11,-3 -8,-2 -2,-4 -2,-2 -1,1 -1,3 5,-8 6,0 9,2','9g':'-11,-3 -8,-2 -2,-6 -2,-2 -1,1 -1,3 5,-8 6,0 9,2'}
    for n,s in S.items():
        o,r=meet([tuple(map(int,q.split(','))) for q in s.split()]); print(n,' '.join('%d,%d@%d'%(*p,t) for p,t in o),'unread:',r or '-')
