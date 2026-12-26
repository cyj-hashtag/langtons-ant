#!/bin/bash
cd /hy-tmp/ant
until grep -q "corners at KT  " runs/c6.log; do sleep 5; done
MINL=1001 nice -n 5 ./engine/hunt16 6 1200 8 1100 250 0 0 9000 44 30000 runs/c7 1 19300 0 0 > runs/c7.log 2>&1
