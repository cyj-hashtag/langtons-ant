#!/bin/bash
# night.sh : all random scans again with the repaired random numbers (27 December)
cd /hy-tmp/ant; mkdir -p runs/n3; R=/hy-tmp/ant; K=/hy-tmp/ant/k2
timeout 400 ./gpu/cornerfree3 $K 0 0 240 60 16 400 160 runs/n3/cf_hits.txt > runs/n3/free_1.log 2>&1
for L in 11 17; do timeout 500 ./gpu/curtgpu3 $R 300 $L 40 11 6 > runs/n3/curt_$L.log 2>&1; done
timeout 700 ./gpu/strip3gpu $R 300 12000 8 runs/n3/strip_hits.txt 300000 strips.lib > runs/n3/strip.log 2>&1
for p in "0 0" "1 1" "2 2" "3 3" "4 4" "5 5" "7 7" "8 8" "9 9"; do set -- $p; timeout 60 ./gpu/cornergpu3 $K $1 $2 20 40 9 3 > runs/n3/pair_$1$2.log 2>&1; done
for a in 0 1 2 3 4 5; do for b in 0 1 2 3 4 5; do [ $a = $b ] || timeout 60 ./gpu/cornergpu3 $K $a $b 12 40 9 2 > runs/n3/pair_$a$b.log 2>&1; done; done
for p in "7 8" "8 7" "7 9" "9 7" "8 9" "9 8"; do set -- $p; timeout 60 ./gpu/cornergpu3 $K $1 $2 12 40 9 2 > runs/n3/pair_$1$2.log 2>&1; done
echo pairs > runs/n3/stage
for i in 2 3 4 5; do timeout 700 ./gpu/cornerfree3 $K 0 0 480 60 16 400 160 runs/n3/cf_hits.txt > runs/n3/free_$i.log 2>&1; for L in 13 20; do timeout 700 ./gpu/curtgpu3 $R 480 $L 40 11 6 > runs/n3/curt_${L}_$i.log 2>&1; done; done; echo done > runs/n3/stage
