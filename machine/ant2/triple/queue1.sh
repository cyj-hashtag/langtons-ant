#!/bin/bash
# queue1.sh : the missing swap of the triple spiral, wider and wider channels; log queue1.log
cd /hy-tmp/ant2/triple; exec > queue1.log 2>&1
while pgrep -x waves > /dev/null; do sleep 5; done; echo "leaving the known crossing with 4 loans: $(grep -c SOL xl4.sol) solutions"
python3 -u swap.py 7 9 110 900 60 28 88 q_79.pkl 13
python3 -u swap2.py 6 8 70 480 40 6 44 q2_68.pkl 4-13
python3 -u swap.py 6 10 110 900 60 28 88 q_610.pkl 13
python3 -u swap.py 8 9 110 900 45 28 88 q_89.pkl 13
python3 -u swap2.py 7 8 70 480 40 6 44 q2_78.pkl 4-13
python3 -u swap.py 7 9 110 900 45 28 88 q_79b.pkl 18
echo QUEUE DONE
