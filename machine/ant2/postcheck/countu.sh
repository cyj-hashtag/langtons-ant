#!/bin/bash
# countu.sh : exact numbers of starts in the general scan (inside -32..31), after settle.sh; then settle everything behind the first four squares of 9d up to step 5100
cd /hy-tmp/ant2/postcheck; while ! grep -q FINISHED settle.txt; do sleep 1; done; sleep 1; pkill -STOP -x maker3; trap 'pkill -CONT -x maker3' EXIT; rm -f countu.txt
for q in "2200 4" "1500 5" "1000 6"; do set -- $q; COUNT=1 timeout 300 ./all8 $1 48 "" $2 2>/dev/null | head -1 | cut -c1-60 >> countu.txt; done; echo COUNTED >> countu.txt; pkill -CONT -x maker3
while pgrep -x maker3 >/dev/null || ! tail -n 1 ../words2.txt | grep -q finished; do sleep 5; done
./all8 5100 48 "-1,1 -2,-2 -1,3 6,0" 8 > settle5100.txt 2> settle5100.err; echo FINISHED >> settle5100.txt
