# how many loans do the known corners need, and how many readings are open at the same time?
import pickle
from collections import defaultdict
def study(P, a, b, s=(2, 2), M=None):
    t = defaultdict(list)
    for i, (x, y, h, c) in enumerate(P): t[x, y].append(i)
    ev = defaultdict(int); loans = 0; openmax = 0; cur = set(); closed = defaultdict(list); L = []
    for (x, y), v in t.items():
        i = v[0]; fut = sorted(k for j in range(1, 90) for k in t.get((x + j * s[0], y + j * s[1]), ()) if k > i)
        if len(fut) % 2: L.append((i, fut[-1], x - y)); 
        for q in fut: closed[q].append((i))
    # number of open readings at every moment (parity of the visits still to come)
    state = {}; mx = []; first = {v[0]: k for k, v in t.items()}; fu = {}
    for k, v in t.items(): fu[v[0]] = sorted(q for j in range(1, 90) for q in t.get((k[0] + j * s[0], k[1] + j * s[1]), ()) if q > v[0])
    op = defaultdict(int); n = len(P); d = [0] * (n + 1)
    for i, f in fu.items():
        p = len(f) % 2; last = i
        for q in f:
            if p: d[last] += 1; d[q] -= 1
            p ^= 1; last = q
    o = 0; out = []
    for i in range(n): o += d[i]; out.append(o)
    return sum(1 for i, e, dd in L if a <= i < b), max(out[a:b]), max(out[max(0, a - 96):a]), out
O = pickle.load(open('oj.pkl', 'rb')); F = {q['id']: q for q in pickle.load(open('fam.pkl', 'rb'))}
for i in (4, 1): q = F[i]; a, b = q['part']; r = study(q['path'], a, b); print('corner', i, 'turns', b - a, 'loans', r[0], 'most open readings in the corner', r[1], 'on the straight wall before it', r[2])
P = O[1]; a = next(i for i, p in enumerate(P) if p[1] > -58); r = study(P, a, a + 420); print('head of J: loans', r[0], 'most open', r[1], 'on the wall', r[2])
