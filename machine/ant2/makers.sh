#!/bin/bash
# makers.sh nmax : all short hand-over sequences, several reaches
cd /hy-tmp/ant2; for q in BaBb BbBa Aa Bb AaBa BaAa AbAa AaAb AbBb BbAb; do for d in 5 6 7 8 9 10; do echo "$q $1 6 $d"; done; done | xargs -P 6 -L 1 ./maker2 > makers_$1.txt 2>&1; echo done >> makers_$1.txt
