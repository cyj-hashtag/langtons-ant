#!/bin/bash
# queue2.sh : third laps behind the compact second laps (T2c.pkl); log queue2.log
cd /hy-tmp/ant2/triple; exec > queue2.log 2>&1; export KA=8
python3 -u west.py run T2c.pkl T3w54.pkl 5 4 80 1300 20
python3 -u laps.py T2c.pkl T3n57.pkl 5 7 90 1300 20
KIND=west python3 -u dwest.py T2c.pkl T3w65.pkl 6 5 80 1300 14 7 22
KIND=north python3 -u dwest.py T2c.pkl T3n58.pkl 5 8 90 1300 14 16 44
KIND=west python3 -u dwest.py T2c.pkl T3w75.pkl 7 5 80 1300 25 8 44
echo QUEUE DONE
