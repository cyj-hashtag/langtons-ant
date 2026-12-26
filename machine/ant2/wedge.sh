#!/bin/bash
cd /hy-tmp/ant2; for q in BaBb AaBa Aa Bb AbAa AbBb; do for d in 5 6 7 8 9 10; do echo "$q $1 7 $d"; done; done | xargs -P 5 -L 1 ./maker3 > wedge_$1.txt 2>&1; echo done >> wedge_$1.txt
