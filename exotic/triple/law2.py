import pickle, lzma; from collections import Counter, defaultdict; from west import *; from sols import path, trail
Z = pickle.loads(lzma.open('data/three.pkl.xz').read())
def cut(w):
    """a copies of V, middle, b copies of V (the word may end inside a copy)"""
    a = 0
    while w.startswith(V): w = w[32:]; a += 1
    for e in range(33):
        u = w[:len(w) - e]; b = 0
        while u.endswith(V): u = u[:-32]; b += 1
        if b >= 2: return a, u, b
    return None
o = Z[0]['lap2']; a, m, b = cut(o['w']); print('copies', a, b, 'middle', len(m), 'R-L', m.count('R') - m.count('L')); st = o['start']; e0 = path((0, 0, st[2]), V * a + 'R')[-1]; s0 = (st[0] + e0[0], st[1] + e0[1], e0[2]); f = path((0, 0, s0[2]), V * 30 + 'R')[-1]; P = path((s0[0] - f[0], s0[1] - f[1], s0[2]), V * 30 + m + V * 30); M = o['medium']
cl = defaultdict(list)
for t, (x, y, h, c) in enumerate(P): j, r = divmod(y, 2); cl[x - 2 * j, r].append((-j, t, c))
bad = 0; tot = 0; n = Counter()
for u, q in cl.items():
    q.sort(); seq = ''.join(z[2] for z in q); m0 = M.at(u[0], u[1]); want = ''.join('RL'[(i + m0) % 2] for i in range(len(q))); d = u[0] - u[1]; bad += seq != want; tot += 1
    if seq != want: n[d] += 1
print('classes', tot, 'not alternating', bad, sorted(n.items())[:6], sorted(n.items())[-6:]); d0, d1 = P[0][0] - P[0][1], P[-1][0] - P[-1][1]; print('path from diagonal', d0, 'to', d1)
rest = [u for u, q in cl.items() if (len(q) + M.at(*u)) % 2]; rest += [c for c in M.c if tuple(c) not in cl]; print('left', len(rest), sorted(u[0] - u[1] for u in rest)); ms = sorted(x - y for x, y in M.c); print('strip', len(ms), ms[0], ms[-1])
