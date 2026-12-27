#!/bin/bash
# gather4.sh : compact second laps (north wall -> top wall) behind c4 and O with many different exits, then the test for third laps; log gather4.log
cd /hy-tmp/ant2/triple; exec > gather4.log 2>&1
for p in "0 5 7 20" "1 5 7 20" "0 6 7 45" "1 6 7 45" "0 5 8 45" "1 5 8 45" "0 7 7 60" "1 7 7 60" "0 6 8 60" "1 6 8 60" "0 5 9 60" "1 5 9 60"; do set -- $p
timeout 150 python3 exits3.py cmp.pkl $1 $2 $3 10 $4 20 28 8 20000 n$1$2$3.pkl north 2>&1 | head -4 | cut -c1-260
timeout 100 python3 quick3.py n$1$2$3.pkl 5 4 8 5 west | cut -c1-600
timeout 100 python3 quick3.py n$1$2$3.pkl 5 7 8 8 north | cut -c1-600; done
echo QUEUE DONE
