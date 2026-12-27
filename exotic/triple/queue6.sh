#!/bin/bash
# queue6.sh : defects alone, then the strips of the crossing with new left ends, tested for a third lap
cd /hy-tmp/ant2/triple; exec > queue6.log 2>&1
for p in $(seq 0 23); do python3 xend.py $p 24 > /dev/null & done; wait
python3 - <<'PY'
import pickle; from laps import canon
out = []; seen = set()
for p in range(24):
    for o in pickle.load(open(f'xend_{p}.pkl', 'rb')):
        k = canon(o['trail'])
        if k not in seen: seen.add(k); out.append(o)
out.sort(key=lambda o: o['trail'][-1][0] - o['trail'][0][0]); pickle.dump(out, open('xend.pkl', 'wb')); print(len(out), 'different strips')
PY
python3 plus.py emt.pkl 5 4 8 6
python3 plus.py xend.pkl 5 4 8 6
echo QUEUE DONE
