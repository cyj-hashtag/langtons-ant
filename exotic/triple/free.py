"""free.py n [A] [W] [out] [B] : problem file for free.cpp: n laps come up the right side on ideal walls (distances A); on top there are n ideal walls (distances B) that they may use on the way out, but nothing is prescribed"""
import sys, re, random, struct, itertools
import numpy as np
from lab import walls, Wall
from patch import wall_arr, snap_arr
def build(n, A, W, most=600, seed=1, start=None, cx=None, cy=None, T=None):
    cx = cx or W * 3 // 4; cy = cy or W * 5 // 8; start = start or cy - 14; R = random.Random(seed); xr, yr = (-cx, W - cx), (-cy, W - cy); X, Y = np.meshgrid(np.arange(*xr), np.arange(*yr)); out = []; seen = set()
    for _ in range(20 * most):
        offs = [0]
        for i in range(1, n): offs.append(offs[-1] - R.randint(*A))
        w = [R.choice(walls('r', o)) for o in offs]; tw = []
        if T:
            to = [R.randint(-3, 3)]
            for i in range(1, n): to.append(to[-1] - R.randint(*T))
            tw = [R.choice(walls('t', o)) for o in to]
        key = tuple((z.off, z.ph) for z in w + tw)
        if key in seen: continue
        seen.add(key); B = np.zeros((W, W), bool)
        for z in w: B |= (Y < 0) & wall_arr('r', z.off, z.ph, xr, yr)
        for z in tw: B |= (X < 0) & wall_arr('t', z.off, z.ph, xr, yr)
        P = []; I = []
        for k in range(n):
            g = np.zeros((W, W), bool)
            for i, z in enumerate(w):
                if i == k: pose, f = snap_arr('r', z.off, z.ph, -start, xr, yr)
                else: f = wall_arr('r', z.off + 2 * (i < k), (z.ph + 2 * (i < k)) % 4, xr, yr)
                g |= f
            P.append((pose[0] + cx, pose[1] + cy, pose[2], z.off)); I.append(g)
        out.append((key, B, P, I))
        if len(out) >= most: break
    return dict(n=n, W=W, cx=cx, cy=cy, rows=cy - start + 11, col=cx + min(k[n - 1][0] for k, *_ in out) - 10, v=out)
def write(p, path):
    with open(path, 'wb') as f:
        W = p['W']; f.write(struct.pack('<8i', 0x46524545, len(p['v']), p['n'], W, p['cx'], p['cy'], p['rows'], p['col']))
        for key, B, P, I in p['v']:
            f.write(np.array(P, np.int32).tobytes()); f.write(B.astype(np.uint8).tobytes())
            for g in I: f.write(g[:p['rows']].astype(np.uint8).tobytes())
if __name__ == '__main__':
    n = int(sys.argv[1]); A = tuple(map(int, (sys.argv[2] if len(sys.argv) > 2 else '5-14').split('-'))); W = int(sys.argv[3]) if len(sys.argv) > 3 else 128; T = tuple(map(int, sys.argv[5].split('-'))) if len(sys.argv) > 5 else None; p = build(n, A, W, T=T); write(p, sys.argv[4] if len(sys.argv) > 4 else f'free{n}.bin'); print(len(p['v']), 'variants, in-port rows', p['rows'], 'first column', p['col'])
