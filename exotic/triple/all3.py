"""all3.py : all three laps at once by the plain rule (every first reading = visits of all laps to u+(2,2), u+(4,4), ... + visits of earlier laps to u), on white ground"""
import pickle, sys; from collections import Counter; from bfs import settle; from sols import path, consistent, trail; from patch import Trail; from lab import V, D
S = (2, 2)
def as_trail(c): return Trail({(d + y, y) for d, y in c}, 2)
def cutw(w):
    """(turns before the first whole copy of V, copies, middle, copies, rest)"""
    i = w.find(V * 2); u = w[i:]; a = 0
    while u.startswith(V): u = u[32:]; a += 1
    for e in range(33):
        z = u[:len(u) - e]; b = 0
        while z.endswith(V): z = z[:-32]; b += 1
        if b >= 2: return i, a, z, b
    return None
def lapof(st, w, before=30, after=30):
    """the lap with long walls: start pose, word, pose and word of the middle part"""
    i, a, m, b = cutw(w); p = path(st, w[:i + 32 * a] + 'R')[-1][:3]; f = path((0, 0, p[2]), V * before + 'R')[-1]; return (p[0] - f[0], p[1] - f[1], p[2]), V * before + m + V * after, p, m
def shift_of(rest, Ts):
    T = as_trail(rest); return next((tx, ty) for ty in (0, 1) for tx in range(-80, 81) if T.shift(tx, ty).c == Ts.c)
def move(p, t): return (p[0] - t[0], p[1] - t[1], p[2])
if __name__ == '__main__':
    for f in ('jx_30_303_5754.pkl', 'jx_30_303_8554.pkl'):
        G = pickle.load(open(f, 'rb')); print(f, len(G))
        for g in G:
            sA, wA, pA, mA = lapof(g['start'], g['w'], 40, 14); PB = path(*g['B']); PA = path(sA, wA); print('  lap A: middle', len(mA), 'turns, moves', tuple(path(pA, mA + 'R')[-1][k] - pA[k] for k in range(2)), '| A and B alone, wrong readings', consistent([PA, PB], S))
            for q in g['third']:
                if len(q) < 5: continue
                nm, b2, left, n, st, w, Ts = q; t = shift_of(g['trail'], Ts); sC, wC, pC, mC = lapof(st, w, 14, 8); PC = path(move(sC, t), wC); print('     lap 3', nm, 'middle', len(mC), 'moves', tuple(path(pC, mC + 'R')[-1][k] - pC[k] for k in range(2)), '| all three, order A B 3:', consistent([PA, PB, PC], S), ' order 3 A B:', consistent([PC, PA, PB], S))
