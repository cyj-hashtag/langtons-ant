# All regular ways to run along an infinite solid black line (row 0). For every start pose: direction, period, squares per period, what is left behind.
D=[(0,1),(1,0),(0,-1),(-1,0)]; HN='NESW'
import collections
def go(rows,dy,h,x0=0,N=6000,R=400):
    b={(x,y) for y in rows for x in range(-R,R+1)}; x,y,d=x0,dy,h; tu=[]; path=[]
    for t in range(N):
        if abs(x)>R-60 or abs(y)>60: break
        c=(x,y) in b; path.append((x,y,d)); tu.append(c); (b.discard if c else b.add)((x,y)); d=(d+(3 if c else 1))%4; x+=D[d][0]; y+=D[d][1]
    return b,tu,path,(x,y,d)
def describe(rows,dy,h,x0=0):
    b,tu,path,e=go(rows,dy,h,x0)
    if abs(e[0])<300: return None
    per=next((p for p in range(2,200) if all(tu[-i]==tu[-i-p] for i in range(1,400))),None)
    if not per: return None
    dx=path[-1][0]-path[-1-per][0]; lo,hi=(60,260) if e[0]>0 else (-260,-60); after=collections.defaultdict(str)
    for y in range(-12,13):
        s=''.join('X' if (x,y) in b else '.' for x in range(lo if e[0]>0 else hi-24,(lo+24) if e[0]>0 else hi))
        if 'X' in s: after[y]=s
    settle=next((i for i in range(len(tu)-per) if all(tu[j]==tu[j+per] for j in range(i,min(i+300,len(tu)-per)))),None)
    return ('E' if dx>0 else 'W',per,abs(dx),dict(after),settle)
if __name__=='__main__':
    for rows in ([0],[0,-1],[0,-1,-2]):
        res=collections.defaultdict(list)
        for dy in range(-6,7):
            for h in range(4):
                r=describe(rows,dy,h)
                if r: res[(r[0],r[1],r[2],tuple(sorted((y,s[:12]) for y,s in r[3].items())))].append((dy,HN[h],r[4]))
        print('black rows',rows)
        for k,v in sorted(res.items(),key=lambda z:-len(z[1])): print('   %s period %d, %d squares, leaves %s   from (height,heading,settling) %s'%(k[0],k[1],k[2],k[3],v[:6]))
