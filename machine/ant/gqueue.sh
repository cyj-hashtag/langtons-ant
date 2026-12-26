#!/bin/bash
# gqueue.sh : runs the lines of queue.txt one after another (a line that starts with # is skipped); lines may be appended while it runs
cd /hy-tmp/ant; n=$(cat runs/queue.pos 2>/dev/null || echo 0)
while true; do n=$((n+1)); L=$(sed -n "${n}p" queue.txt); if [ -z "$L" ]; then [ -f queue.stop ] && break; n=$((n-1)); sleep 3; continue; fi
  [ "${L:0:1}" = "#" ] || { echo "$(date +%H:%M:%S) start $n: $L" >> runs/queue.log; bash -c "$L"; echo "$(date +%H:%M:%S) end $n ($?)" >> runs/queue.log; }; echo $n > runs/queue.pos; done
