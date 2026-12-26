#!/bin/bash
# wide.sh seq NA NB out "dx list" "R list" "D list"
cd /hy-tmp/ant2; for x in $5; do for r in $6; do for d in $7; do [ $r -ge $((x-5)) ] && echo "$1 $2 $3 6 $d 300 $x $r"; done; done; done | xargs -P 7 -L 1 timeout 100 ./maker5 > $4 2>&1; echo finished >> $4
