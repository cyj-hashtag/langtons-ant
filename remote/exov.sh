#!/bin/bash
# exov.sh names... : long check of all boards of runs/exo_NAME.out that were alive at the end
cd /hy-tmp/ant; for n in "$@"; do awk '$5>9000{k=$6; s=""; for(i=7;i<7+k;i++) s=s" "$i; print "0 0 0 0 0 "k s}' runs/exo_$n.out | sort -u > runs/exo_$n.alive; ./engine/verify runs/exo_$n.alive 300000 6 > runs/exo_$n.ver 2>&1; echo "$n: alive on the GPU $(wc -l < runs/exo_$n.alive), after 300000 steps: $(grep -c ^ALIVE runs/exo_$n.ver) without a highway, $(grep -c ^HIGHWAY runs/exo_$n.ver) highway"; grep ^ALIVE runs/exo_$n.ver | head -5; done
