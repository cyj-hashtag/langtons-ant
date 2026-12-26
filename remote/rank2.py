# rank2.py out.cores [-x cores_file:n_done] low.score high.score : best first, by the longest loose chain (4^length), a little credit for how many boards reach it;
# the low score (one square less) counts 6 times. Cores already finished (first n_done lines of cores_file) are left out.
import sys,math
W=1100; SL=3; a=sys.argv[2:]; skip=set()
while a and a[0]=='-x':
    f,n=a[1].rsplit(':',1); skip|={' '.join(l.split()[6:]) for l in list(open(f))[:int(n)]}; a=a[2:]
def sc(s):
    v=0
    for j,n in enumerate(s[2:]):
        if n: v=max(v,4.0**(SL+j)*(1+0.25*math.log2(n)))
    return v
tot={}; info={}
for f,w in zip(a,(6,1) if len(a)==2 else (1,)*len(a)):
    for l in open(f):
        s,b=l.split('|'); s=list(map(int,s.split())); b=b.split(); c=' '.join(b[3:]); info[c]=(int(b[0]),int(b[1])-W,int(b[2])); tot[c]=tot.get(c,0)+w*sc(s)
L=sorted((c for c in tot if c not in skip),key=lambda c:-tot[c])
with open(sys.argv[1],'w') as f:
    for c in L: f.write('1 1 %d %d 0 %d %s\n'%(info[c]+(c,)))
print(len(L),'cores,',len(skip),'left out; best:'); [print('  %.0f  %s'%(tot[c],c)) for c in L[:10]]
c='-2,1 3,4 4,4 5,5 4,7'
if c in tot: print('core of the known 9s: rank',sorted(tot,key=lambda c:-tot[c]).index(c)+1,'of',len(tot))
