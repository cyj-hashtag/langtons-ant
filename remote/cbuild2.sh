#!/bin/bash
# build the corner programs under new names (a running scan keeps its old ones), run the new wall types
cd /hy-tmp/ant/gpu; for n in cornergpu cornerev; do g++ -O3 -march=native -std=c++20 -w $n.cpp -o $n.new -ldl -lpthread 2>&1 | grep -E "error" | head -5 & done; wait; mv cornergpu.new cornergpu2; mv cornerev.new cornerev2; mkdir -p ../k2/gpu; cp corner.cl ../k2/gpu/; cd ..; for p in "0 0" "6 6" "7 7" "8 8" "9 9"; do set -- $p; timeout 25 ./gpu/cornergpu2 /hy-tmp/ant/k2 $1 $2 8 40 9 2 2>&1 | grep -v "^GPU" | cut -c1-600; done
