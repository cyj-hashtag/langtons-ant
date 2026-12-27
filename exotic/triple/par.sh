#!/bin/bash
# par.sh problems.txt K seconds parts longest opencap verb : all problems, each split into parts, on 44 cores; prints solutions and the numbers of open readings (verb 3)
f=$1; K=$2; t=$3; P=$4; L=${5:-500}; O=${6:-99}; V=${7:-1}; d=$(mktemp -d /tmp/wp.XXXX); awk -v d=$d '/^[PC] /{n++} {print > (d "/" sprintf("%05d",n) ".txt")}' $f
for x in $d/*.txt; do for p in $(seq 0 $((P-1))); do echo "$x $p"; done; done | xargs -P 44 -L1 sh -c 'timeout '$t' ./wave $0 '$K' '$V' 0 '$L' '$O' $1 '$P' > $0.$1.out 2>&1; [ $? = 124 ] && echo timeout >> $0.$1.out'
cat $d/*.out | grep -E ' SOL|solutions [1-9]|W[0-9]' | sort | uniq | head -${8:-40}; echo "parts out of time: $(cat $d/*.out | grep -c '^timeout') of $(ls $d/*.out | wc -l)"
[ $V = 3 ] && cat $d/*.out | grep 'open readings when' | tr ' ' '\n' | grep -E '^[0-9]+,[0-9]+:[0-9]+$' | awk -F'[,:]' '{c[$1","$2]+=$3} END{for(k in c) print k,c[k]}' | sort -t, -k1,1n -k2,2n | awk '{split($1,a,","); if(a[2]<=9) printf "%s:%s  ",$1,$2} END{print ""}'; rm -rf $d
