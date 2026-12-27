#!/bin/bash
# watchq2.sh : waits until queue2.sh is done
for i in $(seq 1 110); do o=$(timeout 40 bash /d/LangtonsAnt/tools/r.sh "cat /hy-tmp/ant2/triple/queue2.log; echo; ls /hy-tmp/ant/runs/hunt8_found.txt 2>/dev/null" 2>/dev/null); if echo "$o" | grep -qE 'QUEUE DONE|Traceback|hunt8_found'; then echo "$o" | cut -c1-900; exit 0; fi; sleep 55; done; echo "time is up"; echo "$o" | cut -c1-900
