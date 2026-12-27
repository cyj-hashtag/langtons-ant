#!/bin/bash
# hunt_next2.sh : third pool of hunt8.py (fifth square read between step 1100 and 1400; two of the ten known beginnings lie there), after the second one
cd /hy-tmp/ant; while pgrep -f "hunt8.py 1200" >/dev/null || pgrep -f "hunt_next.sh" >/dev/null; do sleep 5; done; [ -f hunt8.stop ] || FMIN=1100 python3 hunt8.py 2600 40 1400 >> runs/hunt8.err 2>&1
