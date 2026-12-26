#!/bin/bash
# ctlrun.sh m : closure control. Recover known starts from their first n-m squares, with the library of the OTHER families only.
m=$1; cd /d/LangtonsAnt; tot=0; ok=0
for tag in 0 1 2 3 4 5 6 7; do c=runs/ctl/core${tag}_$m.txt; [ -s $c ] || continue
  for k in $(cut -d' ' -f6 $c | sort -un); do awk -v k=$k '$6==k' $c > runs/ctl/_c.txt; rm -f runs/ctl/_o*; LIBF=/runs/ctl/lib$tag.txt CHUNK=${CHUNK:-8} timeout 50 ./gpu/gclose.exe runs/ctl/_c.txt $((k+m)) ${W:-1100} ${SP:-600} runs/ctl/_o 0 64 2048 2000000 6 D:/LangtonsAnt > runs/ctl/_log 2>/dev/null; tail -1 runs/ctl/_log | cut -c1-260
    cut -d' ' -f7- runs/ctl/_o | sed 's/ L[0-9]*$//' | awk '{n=split($0,a," "); asort(a); s=a[1]; for(i=2;i<=n;i++) s=s" "a[i]; print s}' | sort -u > runs/ctl/_got; awk -v n=$((k+m)) 'NF==n' runs/ctl/want${tag}_$m.txt | awk '{n=split($0,a," "); asort(a); s=a[1]; for(i=2;i<=n;i++) s=s" "a[i]; print s}' | sort -u > runs/ctl/_want
    w=$(wc -l < runs/ctl/_want); g=$(comm -12 runs/ctl/_want runs/ctl/_got | wc -l); echo "family $tag, $((k+m)) squares: recovered $g of $w"; done; done
