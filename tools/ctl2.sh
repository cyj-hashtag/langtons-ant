#!/bin/bash
# ctl1.sh tag m : like ctlrun.sh for one family, and lists the starts that were not recovered with the times of their squares
tag=$1; m=$2; cd /d/LangtonsAnt; c=runs/ctl/core${tag}_$m.txt; nrm(){ awk '{n=split($0,a," "); asort(a); s=a[1]; for(i=2;i<=n;i++) s=s" "a[i]; print s}' | sort -u; }
for k in $(cut -d' ' -f6 $c | sort -un); do x=runs/ctl/_${tag}_$k; awk -v k=$k '$6==k' $c > $x.in; rm -f $x.o*; MSYS_NO_PATHCONV=1 LIBF=/runs/ctl/lib$tag.txt CHUNK=8 timeout 50 ./gpu/${GC:-gclose}.exe $x.in $((k+m)) ${W:-1100} ${SP:-600} $x.o 0 64 2048 2000000 6 D:/LangtonsAnt > $x.log 2>/dev/null
  cut -d' ' -f7- $x.o | sed -E 's/( F[0-9]+)? L[0-9]+$//' | nrm > $x.got; awk -v n=$((k+m)) 'NF==n' runs/ctl/want${tag}_$m.txt | nrm > $x.want; echo "family $tag, $((k+m)) squares: recovered $(comm -12 $x.want $x.got | wc -l) of $(wc -l < $x.want)"; comm -23 $x.want $x.got > $x.miss; done
