#!/bin/bash
# queue5.sh : third lap across the strips of all variants of the straight crossing
cd /hy-tmp/ant2/triple; exec > queue5.log 2>&1
python3 quick.py xvar.pkl 5 4 8 4
python3 quick.py xvar.pkl 5 5 8 8
python3 quick.py xvar.pkl 6 5 8 25
echo QUEUE DONE
