#!/bin/bash
# queue3.sh : lap A straight through the wall of lap B; log queue3.log
cd /hy-tmp/ant2/triple; exec > queue3.log 2>&1
python3 -u cross_a.py 8 26 7 700 12 3 88 ca1.pkl 16 1
python3 -u cross_a.py 9 27 7 700 20 3 88 ca2.pkl 16 1
python3 -u cross_a.py 8 28 9 700 40 4 176 ca3.pkl 16 1
python3 -u cross_a.py 10 30 7 700 40 3 176 ca4.pkl 16 2
python3 -u cross_a.py 8 26 12 700 60 5 176 ca5.pkl 16 1
echo QUEUE DONE
