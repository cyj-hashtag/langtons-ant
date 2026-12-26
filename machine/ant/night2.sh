#!/bin/bash
# night2.sh : after night.sh: deep systematic search for the curtain's missing end (exact, no random numbers): not moving sideways first, then 2 and 4 squares per cycle
cd /hy-tmp/ant; while [ "$(cat runs/n3/stage 2>/dev/null)" != "done" ]; do sleep 5; done
export GL=11776 KOPT=-DIT=1024; rm -f runs/n3/deep.log
./gpu/makergpu2 /hy-tmp/ant 34 14 23 "0" "16" "5 6 7 8 9 10" 460 18 runs/maker_hits.txt >> runs/n3/deep.log 2>&1
./gpu/makergpu2 /hy-tmp/ant 34 14 23 "2 4" "16" "5 6 7 8" 460 18 runs/maker_hits.txt >> runs/n3/deep.log 2>&1
./gpu/makergpu2 /hy-tmp/ant 37 14 25 "0" "16" "5 6 7 8 9 10" 460 18 runs/maker_hits.txt >> runs/n3/deep.log 2>&1
echo finished >> runs/n3/deep.log
