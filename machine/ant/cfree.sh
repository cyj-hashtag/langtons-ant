#!/bin/bash
# cfree.sh : long search for corners of the known wall that keep leaving marks (several runs, fresh random numbers)
cd /hy-tmp/ant; rm -f runs/cfree_*.log; for i in $(seq 1 ${1:-10}); do timeout 400 ./gpu/cornerfree3 /hy-tmp/ant/k2 0 0 240 60 16 80 160 runs/cf.txt > runs/cfree_$i.log 2>&1; done; echo done > runs/cfree_done
