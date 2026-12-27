# onset.py : first step from which position, heading and turns repeat with the 104-step highway (page convention: least T); full simulation
import sys
def onset(b,N=700000):
    b=set(b); x=y=h=0; tr=[]; run=0
    for t in range(N):
        c=(x,y) in b; tr.append(c); run=run+1 if t>=104 and tr[t]==tr[t-104] else 0
        if run>=104*30: return t-run+1-104
        if c: b.remove((x,y)); h=(h-1)%4
        else: b.add((x,y)); h=(h+1)%4
        x+=(0,1,0,-1)[h]; y+=(1,0,-1,0)[h]
if __name__=='__main__':
    for s in sys.stdin:
        s=s.strip()
        if s: b=[tuple(map(int,q.split(','))) for q in s.split()]; print(len(set(b)),s,'highway from about',onset(b))
