#!/bin/bash
# list of all strips that take part in a drifting sweep one ant can do (periods 1 to 8)
cd /hy-tmp/ant2; cat sys/*.txt z452.txt | grep "^#" | sed -E "s/ \| weight.*//; s/^#[0-9]+ drift [+-][0-9]+ : //; s/[EW][0-9]+\(-?[0-9]+\) //g" | tr ' ' '\n' | grep '#' | python3 -c "
import sys
L=set()
for l in sys.stdin:
    r=l.strip().split('/'); w=len(r[0])
    for p in (1,2,4,8):
        if w%p==0 and all(x==x[:p]*(w//p) for x in r): r=[x[:p] for x in r]; break
    if len(r)<=12 and len(r[0]) in (1,2,4,8): L.add('/'.join(r))
print('\n'.join(sorted(L,key=lambda s:(len(s),s))))" > /hy-tmp/ant/strips.lib; wc -l /hy-tmp/ant/strips.lib; head -12 /hy-tmp/ant/strips.lib | tr '\n' ' '
