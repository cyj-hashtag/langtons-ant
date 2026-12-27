#!/bin/bash
# words2.sh : CPU, 64 threads: every outward step 0..14 at once (one cycle), then ends that repeat after two or three cycles
cd /hy-tmp/ant2; O=words2.txt; rm -f $O
./maker3 BaBb 12 64 6 >> words2_control.txt 2>&1
for d in 5 6 7 8 9 10; do nice ./maker3 AaBa 34 64 $d >> $O 2>&1; done
for d in 9 10 12 14; do nice ./maker3 AaBaAaBa 35 64 $d >> $O 2>&1; done
for d in 13 14 16; do nice ./maker3 AaBaAaBaAaBa 35 64 $d >> $O 2>&1; done
echo finished >> $O
