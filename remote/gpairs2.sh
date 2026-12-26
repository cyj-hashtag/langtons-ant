#!/bin/bash
# gpairs2.sh : after gpairs.sh: remaining walls (48 deep; walls on the ant's right), then a long scan of the known wall
cd /hy-tmp/ant; while [ ! -f runs/gp/done ]; do sleep 1; done; mkdir -p runs/gq; rm -f runs/gq/*
for p in "7 7" "8 8" "9 9" "7 8" "8 7" "7 9" "9 7" "8 9" "9 8" "6 6" "0 6" "6 0" "1 6" "6 1" "2 6" "6 2" "3 6" "6 3" "4 6" "6 4" "5 6" "6 5"; do set -- $p; timeout 40 ./gpu/cornergpu2 /hy-tmp/ant/k2 $1 $2 12 40 9 2 > runs/gq/$1$2.txt 2>&1; done
timeout 100 ./gpu/cornergpu2 /hy-tmp/ant/k2 0 0 60 40 9 12 > runs/gq/VV.txt 2>&1; echo done > runs/gq/done
