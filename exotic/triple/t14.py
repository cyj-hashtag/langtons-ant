"""t14.py : the common corner (repeats every second lap) as two passes with shift (4,4): paths, loans, open readings.  Writes t14.pkl"""
import pickle, numpy as np
from collections import defaultdict
import prob; from patch import *; from lab import D
from sols import consistent, trail
def passes(L, cycles=24):
    p = prob.corner(); W = 330; S = dict(W=W, cx=235, cy=235, start=150, ex=-150, xl=85, xh=325, yl=4, yh=325); R = p.raster(**S); done, pics, words = simulate(p, R, L['variant'], L['flips'], cycles, 20000, True); assert done == cycles
    x, y, h, _ = R['P'][L['variant'] * R['NS']]; out = []
    for m in (0, 1):
        X, Y, H = x - S['cx'] + 2 * m, y - S['cy'] + 2 * m, h; pa = []
        for c in words[-2 + m]: pa.append((X, Y, H, c)); H = (H + (1 if c == 'R' else 3)) % 4; X += D[H][0]; Y += D[H][1]
        out.append(pa)
    return out
def stats(paths, S, M=None, lo=-60, hi=60):
    """loans, most open readings, longest life in diagonals; time = order in which the passes are advanced (by diagonal, then by step)"""
    n = len(paths); ev = []; md = [10**9] * n; idx = [0] * n; order = []
    for k, P in enumerate(paths):
        m = 10**9
        for i, (x, y, h, c) in enumerate(P): m = min(m, x - y); ev.append((-m, i, k))
    ev.sort(); T = {(k, i): t for t, (_, i, k) in enumerate(ev)}; vis = defaultdict(list)
    for k, P in enumerate(paths):
        for i, (x, y, h, c) in enumerate(P): vis[x, y].append((T[k, i], k))
    for v in vis.values(): v.sort()
    cur = [0] * (len(ev) + 1); loans = 0; life = 0; seen = set(); prog = []
    m = [10**9] * n
    for a, i, k in ev: m[k] = min(m[k], -a); prog.append(max(m))
    for k, P in enumerate(paths):
        for i, (x, y, h, c) in enumerate(P):
            if (k, x, y) in seen: continue
            seen.add((k, x, y)); t0 = T[k, i]; fut = [t for t, q in vis.get((x, y), ()) if q < k and t > t0]
            for j in range(1, 70): fut += [t for t, q in vis.get((x + j * S[0], y + j * S[1]), ()) if t > t0]
            fut.sort(); inside = lo < x - y < hi
            if inside and len(fut) % 2: loans += 1
            last = t0; p = len(fut) % 2
            for t in fut:
                if p: cur[last] += 1; cur[t] -= 1; life = max(life, (x - y) - prog[t]) if inside else life
                p ^= 1; last = t
    o = 0; best = 0
    for t in range(len(ev)):
        o += cur[t]
        if lo < prog[t] < hi: best = max(best, o)
    return dict(loans=loans, most_open=best, longest_life=life)
if __name__ == '__main__':
    L = pickle.load(open('corner.pkl', 'rb'))[0]; paths = passes(L); bad, tot = consistent(paths, (4, 4)); print('two passes', [len(p) for p in paths], 'wrong readings', bad, 'of', tot); pickle.dump(paths, open('t14.pkl', 'wb'))
    print('common corner:', stats(paths, (4, 4))); print('straight wall only:', stats(paths, (4, 4), lo=60, hi=110))
