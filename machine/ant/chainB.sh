#!/bin/bash
# after the 6-square scan: extend the best boards of every size to 8 squares, general score; then back to the self-steering search for the known wall
cd /hy-tmp/ant; bash ustep.sh u6.out w68 8 90000 99 6 7000 100 4000 1200 > runs/w68.txt 2>&1
bash ustep.sh u5.out w57 7 40000 17 20 7000 60 2000 900 > runs/w57.txt 2>&1
bash ustep.sh w57.out w578 8 150000 99 6 7000 60 100000 600 > runs/w578.txt 2>&1
bash ustep.sh u5.out w58 8 3000 99 6 7000 10 20 2400 > runs/w58.txt 2>&1
rm -f evolve.stop; python3 evolve.py 8 >> runs/evolve.log 2>&1
