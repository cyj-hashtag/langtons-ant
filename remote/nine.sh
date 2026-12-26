#!/bin/bash
# 9-square completions of the best cores: 5-square cores + 4 (S=400), 6-square cores + 3 (S=600)
cd /hy-tmp/ant; export SFAST=1 SL=4 GF=500 GA=400 GTE=12000 HMAX=9000 L5=15360 MINOUT=30; R="0 64 9216 10000000 24 /hy-tmp/ant"; rm -f runs/n9_*
{ echo "1 1 1390 1911 0 5 -2,1 3,4 4,4 5,5 4,7"; } > runs/n9_a.cores
cp runs/deep6.cores runs/n9_b.cores
CHUNK=1 SCORE=runs/n9_a.score timeout 40 ./gpu/gclose6 runs/n9_a.cores 9 1100 600 runs/n9_a.out $R > runs/n9_a.log 2>&1; echo "known 9s core + 4: $(tail -1 runs/n9_a.log | cut -c1-600)"; grep LONG runs/n9_a.log | cut -c1-130 | sort -t L -k3,3nr | head -8
CHUNK=2 SCORE=runs/n9_b.score timeout 60 ./gpu/gclose6 runs/n9_b.cores 9 2000 1000 runs/n9_b.out $R > runs/n9_b.log 2>&1; echo "17 six-square cores + 3: $(tail -1 runs/n9_b.log | cut -c1-600)"; grep LONG runs/n9_b.log | cut -c1-130 | sort -t L -k3,3nr | head -12
