#!/bin/bash
# watchq.sh : waits on the laptop until the queue on the machine has a solution or is done
for i in $(seq 1 110); do o=$(timeout 40 bash /d/LangtonsAnt/tools/r.sh "cat /hy-tmp/ant2/triple/queue1.log; echo; ls /hy-tmp/ant/runs/hunt8_found.txt 2>/dev/null" 2>/dev/null); if echo "$o" | grep -qE 'QUEUE DONE|loans: [1-9]|, [1-9][0-9]* pass the check|hunt8_found'; then echo "$o" | cut -c1-900; exit 0; fi; sleep 55; done; echo "time is up"; echo "$o" | cut -c1-900
