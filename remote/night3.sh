#!/bin/bash
# night3.sh : after night2.sh: ends of the curtain that move outwards (the line grows every cycle), wider steps
cd /hy-tmp/ant; while ! tail -1 runs/n3/deep.log | grep -q finished; do sleep 5; done
export GL=11776 KOPT=-DIT=1024; L=runs/n3/deep3.log; rm -f $L
./gpu/makergpu2 /hy-tmp/ant 32 14 22 "6 8 10 12 14" "22" "5 6 7 8" 460 18 runs/maker_hits.txt >> $L 2>&1
./gpu/makergpu2 /hy-tmp/ant 34 14 23 "2 4" "16" "9 10" 460 18 runs/maker_hits.txt >> $L 2>&1
./gpu/makergpu2 /hy-tmp/ant 34 14 23 "6 8" "22" "5 6 7 8" 460 18 runs/maker_hits.txt >> $L 2>&1
echo finished >> $L
