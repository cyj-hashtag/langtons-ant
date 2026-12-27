# how many diagonals does an open reading survive in the known parts?  (V north, V west, the corner c4, O, J)
import pickle
from collections import defaultdict
def spread(P, s=(2, 2)):
    t = defaultdict(list)
    for i, (x, y, h, c) in enumerate(P): t[x, y].append(i)
    md = []; m = 10**9
    for x, y, h, c in P: m = min(m, x - y); md.append(m)
    worst = 0; mx = 0; opened = []
    for (x, y), v in t.items():
        i = v[0]; ev = sorted(k for j in range(1, 80) for k in t.get((x + j * s[0], y + j * s[1]), ()) if k > i)
        if len(ev) % 2: ev = ev                       # a loan: closed by the last of an odd number of later visits
        if ev: d = (x - y) - md[ev[-1]]; opened.append(d)
    return max(opened), sorted(opened)[-10:]
P = pickle.load(open('oj.pkl', 'rb')); print('O: open readings survive at most', spread(P[0]), 'diagonals'); print('J:', spread(P[1]))
