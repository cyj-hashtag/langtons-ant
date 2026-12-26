#!/bin/bash
cd /hy-tmp/ant2; g++ -O3 -march=native -std=c++20 -w ring.cpp -o ring -lpthread; rm -f rings.txt; for t in 0 2 1 3; do for L in 20 30; do nice -n 10 ./ring $t 150 36 $L 12000 >> rings.txt; done; done
