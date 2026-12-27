#!/bin/bash
# queue13.sh : crossing with lap 3 inside, right parity, lap 3 in wide channels; log queue13.log
cd /hy-tmp/ant2/triple; exec > queue13.log 2>&1
export RDB=9 JOBS=1 LD=13 SITM=30 SUCCM=1500 ITAB=26
python3 -u jx.py 5 7 5 7 60 40 25 4 30 only=x | cut -c1-420
python3 -u jx.py 5 7 6 7 120 40 25 4 30 only=x | cut -c1-420
export SITM=120 SUCCM=6000 ITAB=28
python3 -u jx.py 5 7 7 7 300 40 25 4 30 only=x | cut -c1-420
python3 -u jx.py 5 7 5 9 300 40 25 4 30 only=x | cut -c1-420
echo QUEUE DONE
