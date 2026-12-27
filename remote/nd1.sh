#!/bin/bash
# nd1.sh : behind the beginning of the new nine-square starts 9d-9g. Pauses the curtain run on the card meanwhile.
cd /hy-tmp/ant; O=runs/nd1.txt; rm -f $O runs/nd_*; P=$(pgrep -x makergpu2); [ -n "$P" ] && kill -STOP $P; trap '[ -n "$P" ] && kill -CONT $P' EXIT
R="0 64 9216 10000000 40 /hy-tmp/ant"; export L5=15360 GTE=14000 HMAX=9000 SL=4 GF=1000 GA=500 GR=1200
c(){ # tag KT S last "squares" k : every way to add squares, each at most S steps after the one before
 echo "1 1 $(($4+4)) $4 0 $6 $5" > runs/nd_$1.cores; timeout ${7:-240} ./gpu/gclose6 runs/nd_$1.cores $2 $3 $3 runs/nd_$1.out $R > runs/nd_$1.log 2>&1; echo "== $1: from $6 squares to $2, gaps up to $3: $(grep DONE runs/nd_$1.log | cut -c1-520)" >> $O; grep LONG runs/nd_$1.log | sort -u | cut -c1-150 | head -8 >> $O; }
c ctl6 9 2000 673 "-1,1 -2,-2 -1,3 6,0 9,2 5,-8" 6 100
c six 8 6000 673 "-1,1 -2,-2 -1,3 6,0 9,2 5,-8" 6
c five 8 2500 565 "-1,1 -2,-2 -1,3 6,0 9,2" 5
echo "-1,1 -2,-2 -1,3 6,0" > runs/nd_four.pre; REP=20 MC0=4 GF0=1000 GA0=500 GR0=1200 GTE=14000 HMAX=9500 timeout 280 ./gpu/gfull6p 8 8 5100 0 64 0 0 runs/nd_four.out $R runs/nd_four.pre > runs/nd_four.log 2>&1
echo "== four: $(tail -1 runs/nd_four.log | cut -c1-520)" >> $O; grep LONG runs/nd_four.log | sort -u | cut -c1-150 | head >> $O; echo ALLDONE >> $O
