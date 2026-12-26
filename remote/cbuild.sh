#!/bin/bash
# stop the pair scan, rebuild the corner programs, run the control
cd /hy-tmp/ant; for p in $(pgrep -f 'gpairs.sh'); do [ $p != $$ ] && kill $p; done; pkill -x cornergpu; cd gpu; for n in cornergpu cornerev; do g++ -O3 -march=native -std=c++20 -w $n.cpp -o $n -ldl -lpthread 2>&1 | grep -E "error" | head -5 & done; wait; cd ..
