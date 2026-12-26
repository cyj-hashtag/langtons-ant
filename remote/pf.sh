#!/bin/bash
# pf.sh prefixes K TM tag [GF0] : every K-square board behind the given beginnings. K=8: watched directly; K<8: clean cores, scored and closed to 8 squares
cd /hy-tmp/ant; P=$1; K=$2; TM=$3; T=$4; export L5=15360; R="0 64 9216 10000000 48 /hy-tmp/ant"; rm -f runs/$T.out*
if [ $K = 8 ]; then MC0=4 GF0=${5:-600} GA0=450 GR0=1200 ./gpu/gfull6p 8 8 $TM 0 64 0 0 runs/$T.out $R $P > runs/$T.log 2>&1
else NOGROW=1 GF0=${5:-800} ./gpu/gfull6p $K 8 $TM 0 64 0 0 runs/$T.out $R $P > runs/$T.log 2>&1
 if [ $K = 7 ]; then SFAST=1 SL=4 SCORE=runs/${T}v.score GF=600 GA=450 GTE=12000 HMAX=9000 ./gpu/gclose6 runs/$T.out.nuclei 8 2500 2000 runs/${T}v.out $R > runs/${T}v.log 2>&1; else bash f6.sh runs/$T.out.nuclei $T; fi; fi
