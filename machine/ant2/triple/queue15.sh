#!/bin/bash
# queue15.sh : lap 3 alone through the strip of the known crossing (right parity), very wide channels; log queue15.log
cd /hy-tmp/ant2/triple; exec > queue15.log 2>&1
for p in "8 8 100" "9 8 150" "7 9 150" "8 9 200" "7 10 200" "9 9 300"; do set -- $p; python3 -u wide1.py xtrail1.pkl 0 $1 $2 $3 40 31; done
echo QUEUE DONE
