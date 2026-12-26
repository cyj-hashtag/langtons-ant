#!/bin/bash
# f4.sh cores tag TOP [-x done:n ...] : rank 4-square cores by tidy chains with 3 extra squares, complete the best TOP to 8 squares
cd /hy-tmp/ant; C=$1; T=$2; TOP=$3; shift 3; export L5=15360 SFAST=1 SL=3; R="0 64 9216 10000000 48 /hy-tmp/ant"
GF=500 GA=400 CHUNK=120 SCORE=runs/${T}_t3.score ./gpu/gclose6 $C 7 1100 600 runs/${T}_t3.out $R > runs/${T}_t3.log 2>&1
python3 rankf.py runs/${T}_top.cores $TOP "$@" runs/${T}_t3.score > runs/${T}_top.txt
GF=600 GA=450 GTE=12000 HMAX=9000 CHUNK=1 SCORE=runs/${T}x.score ./gpu/gclose6 runs/${T}_top.cores 8 1500 500 runs/${T}x.out $R > runs/${T}x.log 2>&1
