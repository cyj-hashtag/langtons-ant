#!/bin/bash
cd /hy-tmp/ant; for p in $(pgrep -f stage2_gpu.sh); do kill $p; done; pkill -x gfull2; sleep 1
(cd gpu && for p in gfull3 gclose; do g++ -O3 -march=native -std=c++20 -w $p.cpp -o $p -ldl -lpthread 2>&1 | head -3 & done; wait)
rm -f runs/queue.pos queue.stop
cat > queue.txt <<'Q'
./gpu/gclose runs/k6a.out.nuclei 8 1100 600 runs/cl6a.out 0 64 9216 10000000 48 /hy-tmp/ant > runs/cl6a.log 2>&1
Q
chmod +x gqueue.sh; setsid nohup ./gqueue.sh > runs/gqueue.txt 2>&1 < /dev/null &
sleep 1; pgrep -x -a gclose | cut -c1-80
