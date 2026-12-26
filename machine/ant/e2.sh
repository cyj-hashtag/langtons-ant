#!/bin/bash
# streaming score at the 4-square level: must agree with e1 (cores whose best chain with one more square is >=4 and >=5)
cd /hy-tmp/ant/gpu; g++ -O3 -march=native -std=c++20 -w gfull6.cpp -o gfull6n -ldl -lpthread 2>&1 | head -3; cd ..; rm -f runs/k4K.*; export L5=15360
LOOSE=1 KEEP=4 GF0=1000 timeout 70 ./gpu/gfull6n 4 8 1800 0 64 0 64 runs/k4K.out 0 64 9216 10000000 24 /hy-tmp/ant 2>/dev/null | tail -1 | cut -c1-260
echo "stream: >=4 $(wc -l < runs/k4K.out.kept), >=5 $(awk '$1>=5' runs/k4K.out.kept | wc -l) | e1: >=4 $(awk '$1>=4' runs/k4L_h1.score | wc -l), >=5 $(awk '$1>=5' runs/k4L_h1.score | wc -l)"
