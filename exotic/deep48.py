D=[(0,1),(1,0),(0,-1),(-1,0)]
r="XX.. ..XX X..X XX.. XX.. X..X .XX. ..XX ..XX .XX. X..X XX.. XX.. ...X".split(); w=4; n=14
def ideal(Y,ph,lo,hi,dm=n): return {(x,Y-d) for d in range(dm) for x in range(lo,hi) if r[d][(x+ph)%w]=='X'}
import collections; res=collections.Counter(); ex={}
for x0 in range(w):
    for dy in range(-n-1,7):
        for h in range(4):
            b=ideal(0,0,-330,60); x,y,d=x0,dy,h; tu=[]
            for t in range(6000):
                if x<-230 or abs(y)>40 or x>50: break
                p=(x,y); c=p in b; tu.append(c); (b.discard if c else b.add)(p); d=(d+(3 if c else 1))%4; x+=D[d][0]; y+=D[d][1]
            if x>=-230: continue
            per=next((p for p in range(4,120) if len(tu)>700 and all(tu[-i]==tu[-i-p] for i in range(1,500))),0)
            rows={yy:''.join('X' if (xx,yy) in b else '.' for xx in range(-120,-112)) for yy in range(-20,12)}
            key=(per,tuple(rows[yy] for yy in range(11,-21,-1))); res[key]+=1; ex[key]=(x0,dy,h)
import itertools
print(collections.Counter({p:0 for p in ()})+sum((collections.Counter({k[0]:c}) for k,c in res.items()),collections.Counter()))
for (per,rows),c in [z for z in res.most_common() if z[0][0]==48][:4]:
    print('period',per,'poses',c,'example',ex[(per,rows)]); print('  '+' '.join(('%d:'%(11-i))+s for i,s in enumerate(rows) if 'X' in s))
