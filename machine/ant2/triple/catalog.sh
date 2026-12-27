#!/bin/bash
# catalog.sh : parts for the triple spiral; log catalog.log
cd /hy-tmp/ant2/triple; exec > catalog.log 2>&1
export SITM=10 SUCCM=400 SETM=6 SETG=2000 ITAB=24 ROWS=1
python3 -u jrun.py cmp.pkl 0 2 north 5 7 5 4 40 16 26 2 60 | tail -1 | cut -c1-300
python3 -u jrun.py cmp.pkl 0 2 west 5 7 5 4 40 16 26 2 40 | tail -1 | cut -c1-300
export RDB=9 JOBS=1
python3 -u jx.py 5 7 5 4 60 40 26 40 30 only=x | head -3 | cut -c1-300
echo QUEUE DONE
