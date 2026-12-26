#!/bin/bash
# census of regular chains >=3 wherever they start: every board watched for WATCH steps after its last square.  census.sh K TM WATCH partlo parthi parts
cd /hy-tmp/ant/gpu; g++ -O3 -march=native -std=c++20 -w gfull6.cpp -o gfull6c -ldl -lpthread 2>&1 | head -3; cd ..; rm -f runs/cen$1.*; export L5=15360
REG=1 NOGROW=1 MC0=3 GF0=$3 timeout 75 ./gpu/gfull6c $1 8 $2 0 $6 $4 $5 runs/cen$1.out 0 64 9216 10000000 24 /hy-tmp/ant 2>/dev/null | tail -1 | cut -c1-140
python3 - $1 <<'P'
import sys,collections
R=[]
for l in open('/hy-tmp/ant/runs/cen%s.out.nuclei'%sys.argv[1]):
    f=l.split(); R.append((int(f[0]),int(f[2]),int(f[3]),int(f[-2][1:]),int(f[-1][1:])))
print('boards with 3+ regular corners in a row',len(R),'| tidy chain',sorted(collections.Counter(r[4] for r in R).items()))
for T in(3,4):
    X=[r for r in R if r[4]>=T]; h=collections.Counter(min((r[1]-r[3])//250*250,2500) for r in X); print('tidy >=%d: %d ; first regular corner after the last square at'%(T,len(X)),' '.join('%d-:%d'%(k,h[k]) for k in sorted(h)))
    h=collections.Counter(r[1]//250*250 for r in X); print('   absolute step of the first corner',' '.join('%d-:%d'%(k,h[k]) for k in sorted(h)))
P
