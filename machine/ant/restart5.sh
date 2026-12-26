#!/bin/bash
cd /hy-tmp/ant; pkill -x gclose6; sleep 1; d=$(cat runs/cl5_8.out.done); mv runs/cl5_8.log runs/cl5_8a.log; tail -1 runs/cl5_8a.log | cut -c1-330; echo "done so far: $d cores"
python3 rank2.py runs/k5_rank2.cores -x runs/k5_rank.cores:$d runs/k5_h1.score runs/k5_h2.score
cat > q_ins.txt <<'Q'
GF=500 GA=400 SL=3 SCORE=runs/k5_h3.score L5=15360 ./gpu/gclose6 runs/k5_rank2.cores 8 1100 600 runs/cl5_8b.out 0 64 9216 10000000 48 /hy-tmp/ant > runs/cl5_8b.log 2>&1
Q
p=$(cat runs/queue.pos); cur=$((p+1)); { head -n $cur queue.txt; cat q_ins.txt; tail -n +$((cur+1)) queue.txt; } > queue.tmp && cp queue.tmp queue.txt; sed -i 's/^SL=3 SCORE=runs\/k6s/GF=500 GA=400 SL=3 SCORE=runs\/k6s/; s/^L5=15360 .\/gpu\/gclose6 runs\/c6/GF=500 GA=400 L5=15360 .\/gpu\/gclose6 runs\/c6/; s/runs\/c6.cores; L5=/runs\/c6.cores; GF=500 GA=400 L5=/; s/CHUNK=1 SL=3/GF=500 GA=400 CHUNK=1 SL=3/; s/rank.py runs\/k4_rank.cores runs\/k4_h2.score:50 runs\/k4_h3.score:1/rank2.py runs\/k4_rank.cores runs\/k4_h2.score runs\/k4_h3.score/' queue.txt
sleep 1; tail -n +$cur queue.txt | cut -c1-150 | head -7; tail -2 runs/queue.log | cut -c1-100
