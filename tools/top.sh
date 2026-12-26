#!/bin/bash
# collect all 8-square boards with long chains from every run, verify the best ones
cd /d/LangtonsAnt
cat runs/p5.k8 runs/r5.k8 runs/r6*.k8 runs/gq*.out 2>/dev/null | awk '$1>=6 && $6==8' | cut -d' ' -f1,7- | sort -u > runs/top8.txt
echo "8-square boards with >=6: $(wc -l < runs/top8.txt)"; cut -d' ' -f1 runs/top8.txt | sort -n | uniq -c | tr '\n' ';'; echo
awk '$1>=8' runs/top8.txt | awk '{c=$1; $1=""; print c" 0 0 0 0 8"$0}' > runs/top8b.txt
timeout 40 ./engine/verify.exe runs/top8b.txt 100000 6 2>/dev/null | sed 's/HIGHWAY from/HW/' | sort -k2,2nr | head -${1:-6} | cut -c1-130
grep -c . runs/top8b.txt
