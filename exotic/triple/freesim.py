"""freesim.py problem.bin variant seed cycles : repeats one patch of free.cpp in Python (same random numbers) and shows the turns of every pass"""
import sys, struct, hashlib
import numpy as np
from lab import D
M64 = (1 << 64) - 1
class Rng:
    def __init__(s, x): s.s = x & M64
    def next(s): x = s.s; x ^= x << 13 & M64; x ^= x >> 7; x ^= x << 17 & M64; s.s = x; return x * 0x2545F4914F6CDD1D & M64
def load(path, v):
    f = open(path, 'rb'); H = struct.unpack('<8i', f.read(32)); _, NV, n, W, cx, cy, rows, col = H; size = 16 * n + W * W + n * rows * W; f.seek(32 + v * size); P = np.frombuffer(f.read(16 * n), np.int32).reshape(n, 4); B = np.frombuffer(f.read(W * W), np.uint8).reshape(W, W).copy(); I = np.frombuffer(f.read(n * rows * W), np.uint8).reshape(n, rows, W); return dict(n=n, W=W, cx=cx, cy=cy, rows=rows, col=col), P, B, I
def junk(H, seed, R0=3, R1=16, bx=-4, by=-2, NV=None):
    q = Rng(seed | 1); q.next(); v = (q.next() >> 20) % NV; R = R0 + (q.next() >> 20) % (R1 - R0 + 1); dens = 20 + (q.next() >> 20) % 200; ox = bx + (q.next() >> 20) % 9 - 4; oy = by + (q.next() >> 20) % 9 - 4; out = []
    for j in range(-R, R + 1):
        for i in range(-R, R + 1):
            if (q.next() >> 24 & 511) < dens: out.append((ox + i, oy + j))
    return v, out
def run(H, P, B, I, flips, cycles, TL=12000, M=4):
    W, cx, cy, rows, col, n = (H[k] for k in ('W', 'cx', 'cy', 'rows', 'col', 'n')); g = B.copy()
    for x, y in flips:
        X, Y = cx + x, cy + y
        if M <= X < W - M and rows <= Y < W - M: g[Y, X] ^= 1
    words = []; pics = []; paths = []
    for c in range(cycles):
        for k in range(n):
            g[:rows, col:] = I[k][:, col:]; x, y, h, _ = map(int, P[k]); b = g.tolist(); w = []; path = []
            while len(w) < TL:
                path.append((x - cx, y - cy)); r = b[y][x]; b[y][x] = r ^ 1; h = (h + (3 if r else 1)) % 4; x += D[h][0]; y += D[h][1]; w.append('L' if r else 'R')
                if len(w) % 4 == 0 and not (M <= x < W - M and M <= y < W - M): break
            g = np.array(b, np.uint8); words.append(''.join(w)); paths.append(path)
        g = np.pad(g[2:, 2:], ((0, 2), (0, 2))); pics.append(g.copy())
    return words, pics, paths
if __name__ == '__main__':
    path, v, seed, cyc = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); H, P, B, I = load(path, v); NV = struct.unpack('<8i', open(path, 'rb').read(32))[1]; v2, fl = junk(H, seed, NV=NV); assert v2 == v, (v, v2); words, pics, paths = run(H, P, B, I, fl, cyc)
    for i, w in enumerate(words): print(i // H['n'], i % H['n'], len(w), hashlib.md5(w.encode()).hexdigest()[:6], 'way out', paths[i][-1])
    np.save('last.npy', pics[-1])
