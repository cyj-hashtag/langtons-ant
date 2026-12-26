import json,sys
getattr(sys.stdout,'reconfigure',lambda **k:None)(encoding='utf-8')
WALL="RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR"
D=[(0,1),(1,0),(0,-1),(-1,0)]
def run(black,n):
    b=set(map(tuple,black)); S=set(b); x=y=h=0
    seen={}; turns=[]; path=[]; order=[]
    for t in range(n):
        p=(x,y); path.append((x,y,h))
        if p not in seen:
            seen[p]=t
            if p in S: order.append((p,t))
        if p in b: b.discard(p); h=(h-1)%4; turns.append('L')
        else: b.add(p); h=(h+1)%4; turns.append('R')
        x+=D[h][0]; y+=D[h][1]
    return ''.join(turns),order,seen,path
def fv(seen,T): return sum(1 for v in seen.values() if v<T)
def load():
    out=[]
    d=json.load(open('sources/downloaded/nas/boards.json',encoding='utf-8'))['boards']
    for x in d:
        if x['id'] in('9','9b','9c'): out.append((x['id'],[tuple(c) for c in x['black']]))
    for f,n in(('ten','10'),('eleven','11'),('twelve','12')):
        for i,s in enumerate(json.load(open(f'sources/downloaded/nas/{f}.json',encoding='utf-8'))['starts']): out.append((f'{n}.{i}',[tuple(c) for c in s['black']]))
    for x in d:
        if x['id'] in('14','15','16','18','19'): 
            ax,ay=x['ant']; h=x['heading']
            bl=[(cx-ax,cy-ay) for cx,cy in x['black']]
            for _ in range(h): bl=[(-yy,xx) for xx,yy in bl]   # rotate so that heading becomes north
            out.append((x['id'],bl))
    return out
if __name__=='__main__':
    for name,bl in load():
        turns,order,seen,path=run(bl,12000)
        ts=[t for _,t in order]
        print(name,'k=%d'%len(bl),'times',ts,'waits',[b-a for a,b in zip([0]+ts,ts)],'firstvisits@last',fv(seen,ts[-1]) if ts else None)
