#!/bin/bash
# only the lists of drifting sweeps (tiny end search), for bigger strips
cd /hy-tmp/ant2; mkdir -p sys; rm -f sys/*
for a in "4 5 2 2" "4 5 2 4" "2 9 2 2" "6 4 1 2" "8 3 1 2" "4 6 1 2" "10 2 2 2" "12 2 1 2" "8 3 2 4"; do n=$(echo $a | tr ' ' _); ( time timeout 400 ./zoo3 $a 2 1 44 ) > sys/$n.txt 2>&1; done; echo finished > sys/done
