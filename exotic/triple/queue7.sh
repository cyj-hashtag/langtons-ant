#!/bin/bash
# queue7.sh : crossing with lap 3 inside, joint search, wider channels; log queue7.log
cd /hy-tmp/ant2/triple; exec > queue7.log 2>&1
export SITM=30 SUCCM=1500 ITAB=26 JOBS=3
python3 -u jx.py 8 5 6 5 100 15 26 2 1 2 3 | cut -c1-420
python3 -u jx.py 8 5 5 4 60 15 26 2 0 1 2 corner=O | cut -c1-420
python3 -u jx.py 8 5 5 4 60 15 26 2 3 4 5 corner=O | cut -c1-420
python3 -u jx.py 8 6 5 4 100 15 27 2 1 2 3 | cut -c1-420
python3 -u jx.py 8 5 6 5 150 22 27 2 4 5 | cut -c1-420
python3 -u jx.py 8 6 5 4 150 22 27 2 4 5 | cut -c1-420
python3 -u jx.py 10 5 5 4 100 15 27 2 1 2 3 | cut -c1-420
python3 -u jx.py 8 5 6 5 150 15 27 2 1 2 3 corner=O | cut -c1-420
echo QUEUE DONE
