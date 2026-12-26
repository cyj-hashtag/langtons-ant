#!/bin/bash
# ugrow.sh in.out tag KT S TOP TMAX : add squares to the best boards of a universal scan
cd /hy-tmp/ant; python3 ucore.py $1 $2.cores $5 $6; rm -f runs/$2.out runs/$2.out.*; UNI=9 MINOUT=9 GF=1536 GTE=9000 HMAX=7000 SL=9 SCORE=runs/$2.score L5=15360 CHUNK=${7:-40} timeout ${8:-90} ./gpu/gclose6 runs/$2.cores $3 1100 $4 runs/$2.out 0 64 9216 10000000 48 /hy-tmp/ant > runs/$2.log 2>&1; tail -1 runs/$2.log | cut -c1-420; sort -k1,1nr runs/$2.out | head -5 | cut -c1-100
