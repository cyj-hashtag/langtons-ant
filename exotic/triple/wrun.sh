#!/bin/bash
# wrun.sh problems.txt K mode seconds [jobs] [lines] [longest disturbed part] : every block of the problem file in its own process; prints solutions and a summary
f=$1; K=$2; m=$3; t=$4; j=${5:-30}; L=${7:-500}; d=$(mktemp -d /tmp/wv.XXXX); awk -v d=$d '/^[PC] /{n++} {print > (d "/" sprintf("%05d",n) ".txt")}' $f; ls $d/*.txt | xargs -P $j -I{} sh -c "timeout $t ./wave {} $K 1 $m $L > {}.out 2>&1; [ \$? = 124 ] && echo timeout >> {}.out"
cat $d/*.out | grep -E 'SOL|solutions [1-9]' | head -${6:-60}; echo "problems $(ls $d/*.txt | wc -l), solved $(cat $d/*.out | grep -c 'solutions [1-9]'), out of time $(cat $d/*.out | grep -c timeout)"; rm -rf $d
