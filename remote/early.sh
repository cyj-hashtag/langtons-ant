#!/bin/bash
# early.sh K TM GF tag [lo hi parts] : every K-square board whose squares are all met by step TM, watched GF steps for the first wall; any corner shape; survivors kept
cd /hy-tmp/ant; export KOPT=-DEXO=1 ALLA=1 L5=15360 MC0=3 GF0=$3 GA0=450 GR0=1200 GTE=9000 REP=20; rm -f runs/$4.*; ./gpu/gfull6p $1 $1 $2 0 ${7:-64} ${5:-0} ${6:-64} runs/$4.out 0 64 9216 10000000 48 /hy-tmp/ant > runs/$4.log 2>&1; tail -1 runs/$4.log | cut -c1-420
awk '$5>8900{k=$6; s=""; for(i=7;i<7+k;i++) s=s" "$i; print "0 0 0 0 0 "k s}' runs/$4.out | sort -u > runs/$4.alive; ./engine/verify runs/$4.alive 300000 6 2>/dev/null > runs/$4.ver; echo "alive on the GPU $(wc -l < runs/$4.alive); after 300000 steps without a highway: $(grep -c ^ALIVE runs/$4.ver)"; grep ^ALIVE runs/$4.ver | head -5
