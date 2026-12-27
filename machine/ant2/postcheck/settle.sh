#!/bin/bash
# settle.sh : follow every 8-square start behind the first four squares of 9d (by step 2000) to a certain highway; count those behind the first three (by step 1700). Pauses the CPU curtain search meanwhile.
cd /hy-tmp/ant2/postcheck; pkill -STOP -x maker3; trap 'pkill -CONT -x maker3' EXIT; rm -f settle.txt
COUNT=1 ./all8 1700 48 "-1,1 -2,-2 -1,3" 8 > count3.txt 2>/dev/null
./all8 2000 50 "-1,1 -2,-2 -1,3 6,0" 8 > settle.txt 2> settle.err; echo FINISHED >> settle.txt
