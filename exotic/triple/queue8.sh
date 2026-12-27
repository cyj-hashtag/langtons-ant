#!/bin/bash
# queue8.sh : lap 3 with 7 open readings at the crossing, k = 4, 5, 6, 1, 3; log queue8.log
cd /hy-tmp/ant2/triple; exec > queue8.log 2>&1
export SITM=60 SUCCM=3000 ITAB=27 JOBS=1
for k in 4 5 6 3 1; do python3 -u jx.py 8 5 5 7 240 30 26 2 $k arr=both | cut -c1-420; done
echo QUEUE DONE
