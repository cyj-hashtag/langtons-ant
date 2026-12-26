#!/bin/bash
# many slopes; six at a time
cd /hy-tmp/ant2; mkdir -p slants; rm -f slants/*
printf '%s\n' "1 1 13 4 6" "2 2 8 2 4" "3 3 5 2 4" "4 4 4 2 4" "3 1 5 2 4" "5 1 4 2 2" "4 2 4 2 2" "3 2 5 2 4" "5 2 3 2 2" "4 1 4 2 4" "4 3 4 2 2" "5 3 3 2 2" "6 2 3 2 2" "7 1 2 2 2" "6 1 3 2 2" "5 4 3 2 2" "5 5 3 2 2" "6 4 3 2 2" "8 4 2 2 2" "1 2 6 3 4" "1 3 6 3 4" "2 3 5 2 4" "2 4 5 2 2" | xargs -P 6 -L 1 bash -c 'timeout 150 ./slant $0 $1 $2 $3 $4 7 > slants/$0_$1_$2.txt 2>&1'
echo done > slants/done
