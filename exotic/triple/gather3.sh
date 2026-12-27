#!/bin/bash
# gather3.sh : many second laps with different exits in wide channels, then the test for third laps; log gather3.log
cd /hy-tmp/ant2/triple; exec > gather3.log 2>&1
python3 quick3.py y65.pkl 5 4 8 5
python3 quick3.py y86.pkl 5 4 8 5
python3 quick3.py y86.pkl 6 5 8 10
for p in "0 8 6" "1 8 6" "0 9 5" "1 9 5" "0 10 5" "0 7 6" "1 7 6" "0 9 7"; do set -- $p; for k in west north; do timeout 130 python3 exits3.py cmp.pkl $1 $2 $3 10 100 10 28 6 20000 z$1$2$3$k.pkl $k | head -5 | cut -c1-260; timeout 100 python3 quick3.py z$1$2$3$k.pkl 5 4 8 5 | cut -c1-600; done; done
echo QUEUE DONE
