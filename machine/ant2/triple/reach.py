"""reach.py in.pkl RD OC KA t [west|north] [limit] : how close to the left end of every strip does the next lap come?  (0 = last diagonal of the strip)"""
import sys, pickle, time; from one import *
from collections import Counter
I = pickle.load(open(sys.argv[1], 'rb')); RD, OC, KA, t = map(int, sys.argv[2:6]); kind = sys.argv[6] if len(sys.argv) > 6 else 'west'; I = I[:int(sys.argv[7])] if len(sys.argv) > 7 else I; t0 = time.time(); J = [(i, k, b, lo) for i, it in enumerate(I) for k, (nm, b, lo) in enumerate(probs(it, kind)[0])]
def f(j): i, k, b, lo = j; sol, end, P = lap(b, lo, RD, OC, KA, t, 1, 20, pop=1, tag=f'r{i}_{k}'); return i, min(P) if P else 99, len(sol), sum(v for d, v in P.items() if d < 6)
with ThreadPoolExecutor(44) as ex: R = list(ex.map(f, J))
best = {}
for i, m, s, n in R: a = best.setdefault(i, [99, 0, 0]); a[0] = min(a[0], m); a[1] += s; a[2] += n
print(f'{sys.argv[1]} {kind} channel {RD},{OC}: {len(I)} strips, {time.time()-t0:.0f} s; passable {sum(a[1] > 0 for a in best.values())}; closest diagonal: ', sorted(Counter(a[0] for a in best.values()).items())[:30])
for i, a in sorted(best.items(), key=lambda z: (z[1][0], -z[1][2]))[:8]: c = I[i]['trail']; print('   ', I[i]['name'], a, 'width', c[-1][0] - c[0][0] + 1, 'squares', len(c), ' / '.join(''.join('#' if (d + c[0][0], (y + c[0][1]) % 2) in set(map(tuple, c)) else '.' for d in range(40)) for y in (0, 1)))
