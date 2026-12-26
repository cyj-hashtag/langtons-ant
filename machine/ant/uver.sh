#!/bin/bash
# uver.sh file.out min steps : long check (CPU) of all boards with at least min wall blocks
cd /hy-tmp/ant; b=$(basename $1 .out); awk -v m=$2 -v e=${4:-0} '$1>=m && $5>=e{k=$6; s=""; for(i=7;i<7+k;i++) s=s" "$i; print "0 0 0 0 0 "k s}' $1 | sort -u > /tmp/$b.c; rm -f /tmp/$b.v_*; split -n l/40 /tmp/$b.c /tmp/$b.v_; for f in /tmp/$b.v_*; do ./engine/verify $f $3 6 > $f.res 2>/dev/null & done; wait; cat /tmp/$b.v_*.res > /tmp/$b.ver; rm -f /tmp/$b.v_*
echo "$b: $(wc -l < /tmp/$b.c) boards with >= $2 wall blocks; no highway after $3 steps: $(grep -c ^ALIVE /tmp/$b.ver); latest highway: $(grep ^HIGHWAY /tmp/$b.ver | sort -k3,3nr | head -1 | cut -c1-90)"; grep ^ALIVE /tmp/$b.ver | head -5
