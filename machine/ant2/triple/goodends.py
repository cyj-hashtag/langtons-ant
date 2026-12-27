"""goodends.py RD OC t w1 w2 : all patterns on the diagonals w1..w2-1 behind the signature that every exit leaves; which of these left ends can a lap going west cross?  writes goodends.pkl"""
import sys, pickle, time, itertools; from quick2 import test
RD, OC, t, w1, w2 = map(int, sys.argv[1:6]); SIG = [(0, 1), (1, 0), (3, 1), (4, 0), (5, 1), (6, 1)]; cells = [(d, y) for d in range(w1, w2) for y in (0, 1)]; J = []
for m in range(1 << len(cells)): J.append(dict(trail=sorted(SIG + [c for i, c in enumerate(cells) if m >> i & 1]), name=str(m)))
t0 = time.time(); r = test(J, RD, OC, 8, t); G = [(j['trail'], s) for j, s in zip(J, r) if '+' in s]; pickle.dump(G, open(f'goodends_{RD}{OC}_{w2}.pkl', 'wb')); print(f'channel {RD},{OC}: {len(G)} of {len(J)} left ends good, open {sum("?" in s for s in r)}; {time.time()-t0:.0f} s')
from collections import Counter
print('all four alignments:', sum(s == '++++' for c, s in G)); 
for i, c in enumerate(cells): a = sum(c in set(z) for z, s in G); print(c, f'{a}/{len(G)}', end='  ')
print()
