"""lefts3.py in.pkl RD OC t widths... : the different left ends alone, with the fast program; prints the pictures and signs"""
import sys, pickle, time; from quick3 import test3; from lefts import left; from collections import Counter
f, RD, OC, t = sys.argv[1], *map(int, sys.argv[2:5]); I = pickle.load(open(f, 'rb')); pic = lambda e, w: ' / '.join(''.join('#' if (d, y) in e else '.' for d in range(w)) for y in (0, 1))
for w in map(int, sys.argv[5:]):
    C = Counter(left(i['trail'], w) for i in I).most_common(60); r = test3([dict(trail=list(e), name=f'l{k}') for k, (e, n) in enumerate(C)], RD, OC, 8, t, jobs=20); print(f'{f} width {w}, channel {RD},{OC}: {sum("+" in s for s in r)} of {len(C)} types good'); [print('   ', s, pic(e, w), n) for (e, n), s in zip(C, r)] if w <= 18 else None
