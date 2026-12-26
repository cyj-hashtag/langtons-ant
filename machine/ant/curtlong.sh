#!/bin/bash
cd /hy-tmp/ant; rm -f runs/curt.txt; for i in 1 2 3 4 5 6; do for L in 11 17; do timeout 200 ./gpu/curtgpu /hy-tmp/ant 90 $L 40 12 4 2>&1 | grep -v "^GPU" >> runs/curt.txt; done; done; echo done >> runs/curt.txt
