#!/bin/bash
# queue11.sh : crossing with lap 3 inside; lap A short memory, 7 open readings; lap B's readings closed within 9 diagonals; log queue11.log
cd /hy-tmp/ant2/triple; exec > queue11.log 2>&1
export SITM=10 SUCCM=400 SETM=6 SETG=2000 ITAB=24 JOBS=4 RDB=9
python3 -u jx.py 5 7 5 4 50 10 27 2 1 2 3 4 | cut -c1-400
python3 -u jx.py 5 7 5 4 100 10 27 2 5 6 7 8 | cut -c1-400
python3 -u jx.py 5 7 5 4 60 10 27 2 1 2 3 4 corner=O | cut -c1-400
python3 -u jx.py 5 7 5 4 100 10 27 2 5 6 7 8 corner=O | cut -c1-400
echo QUEUE DONE
