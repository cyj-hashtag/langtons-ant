#!/bin/bash
# pairs.sh seconds : corner5 for all pairs of wall types, two at a time
cd /hy-tmp/ant2; p=$(cat rings.pid 2>/dev/null); for q in $(pgrep -f 'bash rings.sh'); do kill $q; done; pkill -x ring; mkdir -p pairs; rm -f pairs/*.txt
for a in 0 1 2 3 4 5; do for b in 0 1 2 3 4 5; do echo "$a $b"; done; done | xargs -P 3 -L 1 bash -c './corner5 $0 $1 '$1' 16 40 2 > pairs/$0_$1.txt 2>&1'
echo done > pairs/done
