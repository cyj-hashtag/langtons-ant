#!/bin/bash
# reorder.sh : put the job that is running now back at the end of the inserted block, insert ins.txt after the three deep jobs, and start the next job
cd /hy-tmp/ant; n=$(cat runs/queue.pos); cur=$((n+1)); L=$(sed -n "${cur}p" queue.txt)
{ head -n $((cur+3)) queue.txt; cat ins.txt; echo "$L"; tail -n +$((cur+4)) queue.txt; } | tr -d '\r' > queue.tmp; cp queue.tmp queue.txt
for p in $(pgrep -f 'bash ./funnel.sh'); do kill $p; done; pkill -x gclose6; pkill -x gfull6n; pkill -x gfull6; sleep 1; tail -n +$((cur+1)) queue.txt | cut -c1-100 | head -7
