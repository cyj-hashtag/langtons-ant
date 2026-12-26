#!/bin/bash
# all 4-square boards with any corner-like turn after the last square ("loose" cores), scored with one extra square, split by how the first corner was recognised
cd /hy-tmp/ant; rm -f runs/k4L.* runs/cl4L*; export L5=15360
LOOSE=1 NOGROW=1 GF0=1000 ./gpu/gfull6 4 8 1800 0 64 0 64 runs/k4L.out 0 64 9216 10000000 24 /hy-tmp/ant 2>/dev/null | tail -1 | cut -c1-160
awk '{print ($2>=1?"known":($1>=1?"regular":"loose"))}' runs/k4L.out.nuclei | sort | uniq -c
GF=500 GA=400 SL=3 SCORE=runs/k4L_h1.score timeout 60 ./gpu/gclose6 runs/k4L.out.nuclei 5 1100 600 runs/cl4L_5.out 0 64 9216 10000000 24 /hy-tmp/ant 2>/dev/null | tail -1 | cut -c1-200
python3 - <<'P'
import collections
R='/hy-tmp/ant/runs/'; cl={}; n=collections.Counter()
for l in open(R+'k4L.out.nuclei'):
    f=l.split(); k='known' if int(f[1])>=1 else 'regular' if int(f[0])>=1 else 'loose'; cl[' '.join(f[6:10])]=k; n[k]+=1
h=collections.defaultdict(collections.Counter)
for l in open(R+'k4L_h1.score'):
    a,b=l.split('|'); a=a.split(); c=' '.join(b.split()[3:]); h[cl.get(c,'?')][int(a[0])]+=1
for k in('known','regular','loose'): print('%8s cores %9d | longest chain with one more square:'%(k,n[k]),' '.join('>=%d: %d (%.2g)'%(L,sum(v for q,v in h[k].items() if q>=L),sum(v for q,v in h[k].items() if q>=L)/max(1,n[k])) for L in(3,4,5,6,7)))
P
