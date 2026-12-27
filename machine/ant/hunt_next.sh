#!/bin/bash
# hunt_next.sh : second pool of hunt8.py after the first one
cd /hy-tmp/ant; while pgrep -f "hunt8.py 400" >/dev/null; do sleep 5; done; [ -f hunt8.stop ] || FMIN=800 python3 hunt8.py 1200 40 1100 >> runs/hunt8.err 2>&1
