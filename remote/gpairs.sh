#!/bin/bash
# gpairs.sh : GPU corner scan for all pairs of walls, parity of the ant conserved
cd /hy-tmp/ant; mkdir -p runs/gp; rm -f runs/gp/*
for a in 2 3 1 4 5; do timeout 60 ./gpu/cornergpu /hy-tmp/ant $a $a 24 40 9 3 > runs/gp/$a$a.txt 2>&1; done
for a in 0 1 2 3 4 5; do for b in 0 1 2 3 4 5; do [ $a = $b ] || timeout 40 ./gpu/cornergpu /hy-tmp/ant $a $b 14 40 9 3 > runs/gp/$a$b.txt 2>&1; done; done; echo done > runs/gp/done
