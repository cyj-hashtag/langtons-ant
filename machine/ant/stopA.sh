#!/bin/bash
# stop my w48 run only, and start it again with a stricter output limit
cd /hy-tmp/ant; for p in $(pgrep -f 'chainA.sh'); do kill $p; done; for p in $(pgrep -f 'ustep.sh w46.out'); do kill $p; done; for p in $(pgrep -f 'gclose6 runs/w48.cores'); do kill $p; done; sleep 1; grep -E "s cores" runs/w48.log | tail -1 | cut -c1-500; rm -f runs/w48.out runs/w48.out.done
(setsid nohup bash chainA.sh > /dev/null 2>&1 < /dev/null &) ; sleep 1; ps -eo pid,etime,args | grep -E "chainA|ustep|gclose6|gfull6" | grep -v grep | cut -c1-120
