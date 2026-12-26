#!/bin/bash
# f6.sh cores tag : 6-square cores -> tidy score with 1 square and full closure with 2 squares near by; then wide closure of the best
cd /hy-tmp/ant; C=$1; T=$2; export L5=15360 SFAST=1; R="0 64 9216 10000000 48 /hy-tmp/ant"
GF=500 GA=400 SL=3 SCORE=runs/${T}_t1.score ./gpu/gclose6 $C 7 1500 600 runs/${T}_t1.out $R > runs/${T}_t1.log 2>&1
python3 rankf.py runs/${T}_top.cores 100000 runs/${T}_t1.score > runs/${T}_top.txt
GF=600 GA=450 GTE=12000 HMAX=9000 CHUNK=400 SL=3 SCORE=runs/${T}v.score ./gpu/gclose6 runs/${T}_top.cores 8 2500 2000 runs/${T}v.out $R > runs/${T}v.log 2>&1
GF=500 GA=400 SL=4 SCORE=runs/${T}_t2.score ./gpu/gclose6 $C 8 1100 400 runs/${T}_c.out $R > runs/${T}_c.log 2>&1
