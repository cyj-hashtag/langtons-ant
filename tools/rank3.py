# rank3.py kept_file h2.score out.cores [exclude.cores:n ...] : best cores first, from the streaming score (one extra square) and the 2-square score
import sys,math
W=1100; SL=3; h1={}; info={}; skip=set()
for a in sys.argv[4:]:
    f,n=a.rsplit(':',1); skip|={' '.join(l.split()[6:]) for l in list(open(f))[:int(n)]}
for l in open(sys.argv[1]):
    f=l.split(); c=' '.join(f[6:]); h1[c]=(int(f[0]),int(f[1])); info[c]=(int(f[2]),int(f[3]),int(f[5]))
h2={}
for l in open(sys.argv[2]):
    s,b=l.split('|'); s=list(map(int,s.split())); b=b.split(); c=' '.join(b[3:]); h2[c]=max([4.0**(SL+j)*(1+0.25*math.log2(n)) for j,n in enumerate(s[2:]) if n] or [0]); info.setdefault(c,(int(b[0]),int(b[1])-W,int(b[2])))
g=lambda t: 4.0**t[0]*(1+0.25*math.log2(max(t[1],1)))
tot={c:6*g(h1.get(c,(0,1)))+h2.get(c,0) for c in set(h1)|set(h2)}; L=sorted((c for c in tot if c not in skip),key=lambda c:-tot[c])
with open(sys.argv[3],'w') as f:
    for c in L: f.write('1 1 %d %d 0 %d %s\n'%(info[c]+(c,)))
print(len(L),'cores,',len(tot)-len(L),'left out; best:'); [print('  %.0f  %s'%(tot[c],c)) for c in L[:8]]
