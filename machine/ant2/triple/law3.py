"""law3.py : squares before and after a crossing, with walls cut at whole copies of V.  Law to test: (left) - (before) = (turns R - L) = 0 modulo 4"""
import pickle, lzma, sys; from collections import Counter, defaultdict; from west import *; from sols import path, trail
def cut(w):
    i = w.find(V * 2); u = w[i:]; a = 0
    while u.startswith(V): u = u[32:]; a += 1
    for e in range(33):
        z = u[:len(u) - e]; b = 0
        while z.endswith(V): z = z[:-32]; b += 1
        if b >= 2: return i, a, z, b
    return None
def balance(w, st, M):
    i, a, m, b = cut(w); s0 = path(st, w[:i + 32 * a] + 'R')[-1][:3]; f = path((0, 0, s0[2]), V * 40 + 'R')[-1]; P = path((s0[0] - f[0], s0[1] - f[1], s0[2]), V * 40 + m + V * 40); n = Counter((x - 2 * (y // 2), y % 2) for x, y, h, c in P); d0, d1 = P[0][0] - P[0][1], P[-1][0] - P[-1][1]; odd = {u for u in set(n) | set(M.c) if (n[u] + M.at(*u)) % 2}; rest = sorted((x - y, y) for x, y in odd if d1 + 24 < x - y < d0 - 24); e1 = path(s0, m + 'R')[-1]; return len(M.c), len(rest), m.count('R') - m.count('L'), len(m), (e1[0] - s0[0], e1[1] - s0[1], e1[2] - s0[2]), rest, m
if __name__ == '__main__':
    Z = pickle.loads(lzma.open('data/three.pkl.xz').read()); c = Counter()
    for o in Z:
        for k in ('lap2', 'lap3'):
            q = balance(o[k]['w'], o[k]['start'], o[k]['medium']); c[k, (q[1] - q[0]) == q[2], q[2] % 4, q[4][2], (q[4][0]) % 4, q[4][1] % 2] += 1
    for k, v in sorted(c.items()): print(k, v)
