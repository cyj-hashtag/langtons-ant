#!/bin/bash
# finishes stage 1 (6 squares met by step 1000, prefixes 0..16499) and then runs the GPU part of stage 2 (last square met at 1001..1200)
cd /hy-tmp/ant
count(){ grep -o "prefixes [0-9]*/" $1 2>/dev/null | tail -1 | grep -o "[0-9]*"; }
stage(){ # TM MINL name limit
  ./gpu/gfull2 6 8 $1 $2 64 0 64 runs/$3.out 0 64 32768 10000000 $5 /hy-tmp/ant >> runs/$3.log 2>&1 & local pid=$!
  while kill -0 $pid 2>/dev/null; do n=$(count runs/$3.log); if [ "${n:-0}" -ge $4 ]; then kill $pid; echo "$3 complete at $n"; break; fi; sleep 5; done; wait $pid 2>/dev/null; }
stage 1000 0 k6a 16500 48; echo done > runs/stage1.done
stage 1200 1001 k6b 19300 48; echo done > runs/stage2.done
