#!/bin/bash
# queue4.sh : a third lap going west across the strip of the straight crossing
cd /hy-tmp/ant2/triple; exec > queue4.log 2>&1
for p in "5 4 8 20" "6 5 8 30" "7 5 8 40" "6 7 8 40" "8 6 8 50"; do python3 quick.py xtrail.pkl $p; done
echo QUEUE DONE
