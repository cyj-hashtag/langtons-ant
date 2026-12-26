#!/bin/bash
# words.sh NA NB out : self-rebuilding right ends for every hand-over word of 1 to 3 visits, five reaches
cd /hy-tmp/ant2; python3 - "$1" "$2" <<'PY' > words.list
import itertools,sys
S={'A':-3,'B':1,'a':-1,'b':3}
for k in (1,2,3):
    for w in itertools.product(('Aa','Ab','Ba','Bb'),repeat=k):
        s=''.join(w)
        if sum(S[c] for c in s)==0: continue
        if k>1 and all(w[i]==w[0] for i in range(k)): continue
        for d in (5,6,7,8,10): print(s,sys.argv[1],sys.argv[2],6,d,300)
PY
wc -l < words.list; xargs -P 7 -L 1 timeout 60 ./maker4 < words.list > $3 2>&1; echo finished >> $3
