#!/bin/bash
# ustep.sh in.out tag KT TOP MINOUT VERMIN [TMAX=7000 PER=40 CHUNK=2000 LIMIT=600] : take the TOP boards with the most regular growth of any kind, add squares up to KT, keep MINOUT, check all with >= VERMIN for 200,000 steps
cd /hy-tmp/ant; t0=$(date +%s); python3 ucore.py $1 $2.cores $4 ${7:-7000} ${8:-40}; rm -f runs/$2.out runs/$2.out.*
UNI=9 MINOUT=$5 GF=1536 GTE=12000 HMAX=9000 SL=9 SCORE=runs/$2.score L5=15360 CHUNK=${9:-2000} timeout ${10:-600} ./gpu/gclose6 runs/$2.cores $3 1100 2000 runs/$2.out 0 64 9216 10000000 48 /hy-tmp/ant > runs/$2.log 2>&1; grep -E "DONE|rror" runs/$2.log | tail -1 | cut -c1-420
sort -k1,1nr runs/$2.out | head -3 | cut -c1-110; if [ $5 = 99 ]; then bash uver.sh runs/$2.out $6 200000 12000; else bash uver.sh runs/$2.out $6 200000; fi; echo "$2: $(( $(date +%s)-t0 )) seconds"
