# rank.py out.cores score1[:weight] score2[:weight] ... : merge score files of the same cores and write the cores, best first, as input for gclose6
import sys
W=1100; SL=3; tot={}; info={}
for a in sys.argv[2:]:
    f,_,w=a.partition(':'); w=float(w or 1)
    for l in open(f):
        s,b=l.split('|'); s=list(map(int,s.split())); b=b.split(); c=' '.join(b[3:]); info[c]=(int(b[0]),int(b[1])-W,int(b[2])); tot[c]=tot.get(c,0)+w*sum(n*3.0**j for j,n in enumerate(s[2:]))
L=sorted(tot,key=lambda c:-tot[c])
with open(sys.argv[1],'w') as f:
    for c in L: f.write('1 1 %d %d 0 %d %s\n'%(info[c]+(c,)))
print(len(L),'cores; best:'); [print('  %.0f  %s'%(tot[c],c)) for c in L[:12]]
KN={'9s core':'-2,1 3,4 4,4 5,5 4,7'}
for n,c in KN.items():
    if c in tot: print(n,'rank',L.index(c)+1,'score',tot[c])
