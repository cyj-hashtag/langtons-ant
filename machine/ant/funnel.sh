#!/bin/bash
# funnel.sh K TM MINL GF0 tag TOP [exclude.cores:n ...] : all loose K-square cores -> score with 1 square -> score with 2 -> complete the best TOP cores to 8 squares
cd /hy-tmp/ant; K=$1; TM=$2; ML=$3; G0=$4; T=$5; TOP=$6; shift 6; export L5=15360; R="0 64 9216 10000000 48 /hy-tmp/ant"
LOOSE=1 KEEP=4 GF0=$G0 ./gpu/gfull6n $K 8 $TM $ML ${PART:-64 0 64} runs/$T.out $R > runs/$T.log 2>&1
GF=500 GA=400 SL=3 SCORE=runs/${T}_h2.score ./gpu/gclose6 runs/$T.out.kept $((K+2)) 1100 600 runs/${T}_h2.out $R > runs/${T}_h2.log 2>&1
if [ $K -le 5 ]; then python3 rank3.py runs/$T.out.kept runs/${T}_h2.score runs/${T}_rank.cores "$@" > runs/${T}_rank.txt 2>&1; head -$TOP runs/${T}_rank.cores > runs/${T}_top.cores
GF=500 GA=400 SL=3 SCORE=runs/${T}_h3.score ./gpu/gclose6 runs/${T}_top.cores 8 1100 600 runs/${T}_h3.out $R > runs/${T}_h3.log 2>&1; fi
