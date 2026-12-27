import pickle, sys
from collections import defaultdict
from sols import consistent
pa, pb = pickle.load(open('xd.pkl', 'rb')); S = (2, 2); paths = [pa, pb]; n = 2
ev = []
for k, P in enumerate(paths):
    m = 10**9
    for i, (x, y, h, c) in enumerate(P): m = min(m, x - y); ev.append((-m, i, k))
ev.sort(); T = {(k, i): t for t, (_, i, k) in enumerate(ev)}; vis = defaultdict(list)
for k, P in enumerate(paths):
    for i, (x, y, h, c) in enumerate(P): vis[x, y].append((T[k, i], k))
for v in vis.values(): v.sort()
prog = []; m = [10**9] * n
for a, i, k in ev: m[k] = min(m[k], -a); prog.append(max(m))
cur = [0] * (len(ev) + 1); L = defaultdict(int); life = defaultdict(int); seen = set()
for k, P in enumerate(paths):
    for i, (x, y, h, c) in enumerate(P):
        if (k, x, y) in seen: continue
        seen.add((k, x, y)); t0 = T[k, i]; fut = [t for t, q in vis.get((x, y), ()) if q < k and t > t0]
        for j in range(1, 90): fut += [t for t, q in vis.get((x + 2 * j, y + 2 * j), ()) if t > t0]
        fut.sort(); d = x - y
        if len(fut) % 2: L[d // 10] += 1
        last = t0; p = len(fut) % 2
        for t in fut:
            if p: cur[last] += 1; cur[t] -= 1; life[d // 10] = max(life[d // 10], d - prog[t])
            p ^= 1; last = t
o = 0; op = defaultdict(int)
for t in range(len(ev)): o += cur[t]; q = prog[t] // 10; op[q] = max(op[q], o)
pos = defaultdict(lambda: [None, None])
for k, P in enumerate(paths):
    for x, y, h, c in P:
        q = (x - y) // 10; a = pos[q][k]; pos[q][k] = (min(a[0], y), max(a[1], y)) if a else (y, y)
print('diagonals: rows of A, rows of B, loans, most open, longest life')
for q in sorted(op, reverse=True):
    if q < 5: print(f'{q*10:5d}..: A {pos[q][0]}  B {pos[q][1]}  loans {L[q]:3d}  open {op[q]:3d}  life {life[q]:3d}')
