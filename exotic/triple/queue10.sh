#!/bin/bash
# queue10.sh : channels with short memory and many open readings; log queue10.log
cd /hy-tmp/ant2/triple; exec > queue10.log 2>&1
export SITM=8 SUCCM=300 SETM=6 SETG=2000 ITAB=24 JOBS=4
python3 -u jrun.py cmp.pkl 0 2 west 5 7 5 4 40 9 26 2 2 | cut -c1-330
python3 -u jx.py 5 7 5 4 60 10 26 2 1 2 3 4 | cut -c1-400
python3 -u jx.py 5 7 5 4 90 10 26 2 5 6 7 8 | cut -c1-400
python3 -u jx.py 5 7 5 4 60 10 26 2 1 2 3 4 corner=O | cut -c1-400
python3 -u jx.py 5 7 5 4 90 10 26 2 5 6 7 8 corner=O | cut -c1-400
python3 -u jx.py 5 8 5 4 120 10 27 2 1 2 3 4 | cut -c1-400
echo QUEUE DONE
