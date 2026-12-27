#!/bin/bash
# queue14.sh : perpendicular crossings with both laps free; log queue14.log
cd /hy-tmp/ant2/triple; exec > queue14.log 2>&1
echo "RD 4, 5+7"; python3 -u perp2.py run 4 5 7 90 40 30 6 | cut -c1-220
echo "RD 5, 5+7"; python3 -u perp2.py run 5 5 7 200 40 31 6 | cut -c1-220
echo "RD 6, 5+7"; python3 -u perp2.py run 6 5 7 200 40 31 6 | cut -c1-220
echo QUEUE DONE
