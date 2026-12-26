#!/bin/bash
# one-screen status of all runs, and automatic verification of any board with >=12 corners
cd /d/LangtonsAnt
for f in mb mc; do echo "[$f] $(tail -1 runs/$f.log 2>/dev/null | cut -c1-230)"; cat runs/$f.k8 runs/$f.good runs/$f.surv 2>/dev/null | awk '$6==8{print $1}' | sort -n | uniq -c | tr '\n' ';'; echo; done
for f in gq6; do echo "[$f] $(tail -1 runs/$f.log | cut -c1-260)"; done
cat runs/*.k8 runs/*.surv runs/*.good runs/*.out 2>/dev/null | awk '(($6==8 && NF==14)||($6==7 && NF==13)) && $1>=12' | awk '{$2=0;$3=0;$4=0;$5=0;print}' | sort -u > runs/cand.txt
echo "boards with <=8 squares and >=12 corners: $(wc -l < runs/cand.txt)"; timeout 25 ./engine/verify.exe runs/cand.txt 60000 6 2>/dev/null | sed 's/HIGHWAY from/HW/' | sort -k2,2nr | head -6 | cut -c1-140
