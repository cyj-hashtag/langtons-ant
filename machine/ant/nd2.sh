#!/bin/bash
# nd2.sh : after nd1.sh: behind the first four squares of 9d without a time limit (if it was cut off), then behind the first three. Curtain run on the card paused meanwhile.
cd /hy-tmp/ant; O=runs/nd2.txt; rm -f $O; while ! grep -q ALLDONE runs/nd1.txt; do sleep 2; done; sleep 2
P=$(pgrep -x makergpu2); [ -n "$P" ] && kill -STOP $P; trap '[ -n "$P" ] && kill -CONT $P' EXIT; R="0 64 9216 10000000 40 /hy-tmp/ant"; export L5=15360 REP=20 MC0=4 GF0=1000 GA0=500 GR0=1200 GTE=14000 HMAX=9500
g(){ # tag TM "squares" seconds
 echo "$3" > runs/nd_$1.pre; rm -f runs/nd_$1.out*; timeout $4 ./gpu/gfull6p 8 8 $2 0 64 0 0 runs/nd_$1.out $R runs/nd_$1.pre > runs/nd_$1.log 2>&1; echo "== $1 TM $2: $(tail -n 1 runs/nd_$1.log | cut -c1-520)" >> $O; grep LONG runs/nd_$1.log | sort -u | cut -c1-150 | head >> $O; }
grep -q "^DONE" runs/nd_four.log || g four 5100 "-1,1 -2,-2 -1,3 6,0" 3000
g three 1700 "-1,1 -2,-2 -1,3" 2400
echo ALLDONE >> $O
