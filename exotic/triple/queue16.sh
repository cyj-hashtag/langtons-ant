#!/bin/bash
# queue16.sh : all kinds of swaps, short memory and many open readings; log queue16.log
cd /hy-tmp/ant2/triple; exec > queue16.log 2>&1
python3 -u swaps.py 4 5 7 300 40 31 T
python3 -u swaps.py 4 5 7 300 40 31 S
python3 -u swaps.py 4 5 7 300 40 31 V
python3 -u swaps.py 5 5 7 600 40 31 T
echo QUEUE DONE
