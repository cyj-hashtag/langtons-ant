#!/bin/bash
# rebuild the version 6 programs and replace every queue line after the one now running with the lines of q_new.txt
cd /hy-tmp/ant; (cd gpu && for p in gfull6 gclose6; do g++ -O3 -march=native -std=c++20 -w $p.cpp -o $p.new -ldl -lpthread 2>&1 | head -3 && mv $p.new $p & done; wait; cp gfull6 gfull6n.new; mv gfull6n.new gfull6n)
p=$(cat runs/queue.pos 2>/dev/null || echo 0); cur=$((p+1)); head -n $cur queue.txt > queue.tmp; sed -i "s/\r$//" q_new.txt; cat q_new.txt >> queue.tmp; cp queue.tmp queue.txt
echo "finished lines: $p, now running or waiting: $(sed -n ${cur}p queue.txt | cut -c1-90)"; echo "lines after it: $(tail -n +$((cur+1)) queue.txt | wc -l)"; tail -2 runs/queue.log | cut -c1-120
