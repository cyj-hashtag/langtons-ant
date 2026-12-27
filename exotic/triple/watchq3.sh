#!/bin/bash
# watchq3.sh LOG : waits until a queue on the rented machine is done or a line reports solutions
L=$1; f=0
while true; do
  o=$(timeout 40 bash /d/LangtonsAnt/tools/r.sh "grep -c . $L; grep -E ' [1-9][0-9]* solutions|FOUND|HIT|QUEUE DONE' $L | head -5; tail -1 $L | cut -c1-200" 2>/dev/null)
  if echo "$o" | grep -qE 'solutions|FOUND|HIT|QUEUE DONE' && echo "$o" | grep -qE ' [1-9][0-9]* solutions|FOUND|HIT|QUEUE DONE'; then echo "$o"; exit 0; fi
  if [ -z "$o" ]; then f=$((f+1)); [ $f -ge 20 ] && { echo "no contact for a long time"; exit 1; }; else f=0; fi
  sleep 200
done
