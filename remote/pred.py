# does the score of a core with h-1 squares predict its score with h squares?   pred.py score_low score_high total
import sys,collections
def load(f):
    d={}
    for l in open('/hy-tmp/ant/runs/'+f):
        a,b=l.split('|'); a=list(map(int,a.split())); d[' '.join(b.split()[3:])]=a
    return d
A,B=load(sys.argv[1]),load(sys.argv[2]); N=int(sys.argv[3]); SL=3
def sc(a,w): return sum(n*w**j for j,n in enumerate(a[2:]))
print('cores with an entry: low',len(A),'high',len(B),'of',N); print('longest loose chain, low',sorted(collections.Counter(a[0] for a in A.values()).items()),'\n  high',sorted(collections.Counter(a[0] for a in B.values()).items()))
for T in(6,7,8):
    tot=sum(sum(a[2+T-SL:]) for a in B.values())
    if not tot: continue
    for w in(3,):
        rank=sorted(set(A)|set(B),key=lambda c:-(sc(A[c],w) if c in A else 0)); run=0; out=[]; marks=[int(N*q) for q in(0.001,0.003,0.01,0.03,0.1,0.3)]
        for i,c in enumerate(rank,1):
            if c in B: run+=sum(B[c][2+T-SL:])
            if i in marks: out.append('%.1f%%:%.0f%%'%(100*i/N,100*run/tot))
        print('boards with chain >=%d: %d; share held by the top cores of the low score:'%(T,tot),' '.join(out),'(cores with a low score: %.1f%%)'%(100*len(A)/N))
