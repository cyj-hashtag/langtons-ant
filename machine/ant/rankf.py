# rankf.py out.cores TOP [-x done.cores:n]... a.score b.score ... : best cores by the longest FAST chain (then by how many boards reach it)
import sys,math
W=1100; SL=3; out=sys.argv[1]; TOP=int(sys.argv[2]); a=sys.argv[3:]; skip=set(); tot={}; info={}; ml={}
while a and a[0]=='-x':
    f,n=a[1].rsplit(':',1); skip|={' '.join(l.split()[6:]) for l in list(open(f))[:int(n)]}; a=a[2:]
for f in a:
    for l in open(f):
        s,b=l.split('|'); s=list(map(int,s.split())); b=b.split(); c=' '.join(b[3:]); v=max([4.0**(SL+j)*(1+0.25*math.log2(n)) for j,n in enumerate(s[2:]) if n] or [0])
        if v>tot.get(c,0): tot[c]=v; info[c]=(int(b[0]),int(b[1])-W,int(b[2])); ml[c]=s[0]
L=sorted((c for c in tot if c not in skip),key=lambda c:-tot[c]); h={}
for c in L: h[ml[c]]=h.get(ml[c],0)+1
with open(out,'w') as f:
    for c in L[:TOP]: f.write('1 1 %d %d 0 %d %s\n'%(info[c]+(c,)))
print(len(L),'cores, longest fast chain:',sorted(h.items()),'; writing',min(TOP,len(L))); [print('  %d  %.0f  %s'%(ml[c],tot[c],c)) for c in L[:14]]
for n,c in(('9s core','-2,1 3,4 4,4 5,5 4,7'),('10s core','2,0 3,3 -2,1 7,-1 4,7 1,9'),('new','-2,1 3,4 4,2 4,1 4,-2'),('new6','-2,1 3,4 4,2 4,1 4,-2 5,-1')):
    if c in tot: print(n,'rank',sum(v>tot[c] for v in tot.values())+1,'chain',ml[c])
