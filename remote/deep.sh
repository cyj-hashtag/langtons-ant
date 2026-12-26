#!/bin/bash
# very wide completion of a few cores: deep.sh K W S chunk
cd /hy-tmp/ant; K=$1; rm -f runs/deep${K}.out*; GF=1000 GA=1200 GR=1300 GTE=12000 HMAX=9500 MINOUT=9 SL=3 SCORE=runs/deep$K.score CHUNK=$4 L5=15360 timeout ${5:-60} ./gpu/gclose6 runs/deep$K.cores 8 $2 $3 runs/deep$K.out 0 64 9216 10000000 24 /hy-tmp/ant > runs/deep$K.log 2>&1; grep LONG runs/deep$K.log | cut -c1-120 | sort -t L -k3,3nr | head -${6:-12}; tail -1 runs/deep$K.log | cut -c1-420
