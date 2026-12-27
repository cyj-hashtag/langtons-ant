#!/bin/bash
# collect.sh problems.txt K seconds parts longest opencap out : like par.sh, but writes all solutions with their complete turns (verb 4) to out
f=$1; K=$2; t=$3; P=$4; L=$5; O=$6; d=$(mktemp -d /tmp/wc.XXXX); awk -v d=$d '/^[PC] /{n++} {print > (d "/" sprintf("%05d",n) ".txt")}' $f
for x in $d/*.txt; do for p in $(seq 0 $((P-1))); do echo "$x $p"; done; done | xargs -P 44 -L1 sh -c 'timeout '$t' ./waves $0 '$K' 4 3 '$L' '$O' $1 '$P' > $0.$1.out 2>&1; [ $? = 124 ] && echo timeout >> $0.$1.out'
for o in $d/*.out; do grep -E 'solutions [1-9]| SOL|    W' $o; done > $7; echo "solutions $(grep -c SOL $7), out of time $(cat $d/*.out | grep -c '^timeout') of $(ls $d/*.out | wc -l)"; rm -rf $d
