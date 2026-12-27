#!/bin/bash
# queue9.sh : two laps going west one after the other behind c4, O and one slanted piece, lap 2 in wide channels; log queue9.log
cd /hy-tmp/ant2/triple; exec > queue9.log 2>&1
export SITM=20 SUCCM=800 SETM=8 SETG=3000 ITAB=25
python3 -u jrun.py cmp.pkl 0 1 west 8 6 5 4 45 16 27 1 2 | cut -c1-330
python3 -u jrun.py t1.pkl 1 2 west 8 6 5 4 45 16 27 1 2 | cut -c1-330
python3 -u jrun.py cmp.pkl 0 1 west 7 5 6 5 45 16 27 1 2 | cut -c1-330
python3 -u jrun.py t1.pkl 1 2 west 7 5 6 5 45 16 27 1 2 | cut -c1-330
python3 -u jrun.py cmp.pkl 0 1 west 6 5 5 7 60 16 26 1 2 | cut -c1-330
echo QUEUE DONE
