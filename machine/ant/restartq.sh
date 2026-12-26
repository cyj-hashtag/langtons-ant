#!/bin/bash
# stop the running GPU job, load q_new.txt as the rest of the queue, start the queue runner again (call this script by its own name only)
cd /hy-tmp/ant; for p in $(pgrep -f 'bash ./gqueue.sh'); do kill $p; done; for p in $(pgrep -f "bash ./funnel.sh"); do kill $p; done; pkill -x gclose6; pkill -x gfull6; pkill -x gfull6n; pkill -x gclose; pkill -x gfull3; sleep 0.5
bash requeue.sh; n=$(cat runs/queue.pos); echo $((n+1)) > runs/queue.pos   # the interrupted line counts as finished
setsid nohup ./gqueue.sh > runs/gqueue.txt 2>&1 < /dev/null &
sleep 12; tail -3 runs/queue.log | cut -c1-130; pgrep -x -a gclose6 | cut -c1-80
