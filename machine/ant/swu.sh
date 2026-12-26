#!/bin/bash
cd /hy-tmp/ant; touch evolve.stop; for i in $(seq 1 30); do pgrep -f "python3 evolve.py" > /dev/null || break; sleep 2; done; (cd gpu && for p in gfull6 gclose6; do g++ -O3 -march=native -std=c++20 -w $p.cpp -o $p.new -ldl -lpthread && mv $p.new $p & done; wait; cp gfull6 gfull6p.new; mv gfull6p.new gfull6p; cp gfull6 gfull6n.new; mv gfull6n.new gfull6n); echo ready
