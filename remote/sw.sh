#!/bin/bash
# stop the old GPU program and start the queue runner with the new one
cd /hy-tmp/ant
pkill -x gfull; pkill -x gfull2
(cd gpu && g++ -O3 -march=native -std=c++20 -w gfull2.cpp -o gfull2 -ldl -lpthread 2>&1 | head -5)
echo "resume at $(cat runs/k6a.out.done)"; chmod +x stage2_gpu.sh
setsid nohup ./stage2_gpu.sh > runs/stage2_gpu.txt 2>&1 < /dev/null &
sleep 1; pgrep -x -a gfull2 | cut -c1-70
