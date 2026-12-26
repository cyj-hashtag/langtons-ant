#!/bin/bash
# every 8-square board behind one beginning: p8one.sh "x,y x,y x,y x,y" TM tag
cd /hy-tmp/ant; echo "$1" > runs/$3.pre; rm -f runs/$3.out*; REP=20 MC0=4 GF0=600 GA0=450 GR0=1200 GTE=11000 HMAX=9500 L5=15360 timeout ${4:-85} ./gpu/gfull6p 8 8 $2 0 64 0 0 runs/$3.out 0 64 9216 10000000 40 /hy-tmp/ant runs/$3.pre > runs/$3.log 2>&1; tail -1 runs/$3.log | cut -c1-420; grep LONG runs/$3.log | cut -c1-130 | head; sort -t F -k2,2nr runs/$3.out | awk '{split($0,a,"F"); split(a[2],b," "); if(b[1]>=7) print}' | cut -c1-110 | head -12
