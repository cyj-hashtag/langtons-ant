#!/bin/bash
# hist.sh problems.txt K seconds [longest] : adds up the numbers of open readings over all problems
f=$1; K=$2; t=$3; L=${4:-500}; d=$(mktemp -d /tmp/wh.XXXX); awk -v d=$d '/^[PC] /{n++} {print > (d "/" sprintf("%05d",n) ".txt")}' $f; ls $d/*.txt | xargs -P 40 -I{} sh -c "timeout $t ./wave {} $K 3 0 $L | grep 'open readings when' > {}.out"
cat $d/*.out | tr ' ' '\n' | grep -E '^[0-9]+,[0-9]+:[0-9]+$' | awk -F'[,:]' '{c[$1","$2]+=$3} END{for(k in c) print k,c[k]}' | sort -t, -k1,1n -k2,2n | awk '{split($1,a,","); if(a[2]<=9) printf "%s:%s  ",$1,$2} END{print ""}'; rm -rf $d
