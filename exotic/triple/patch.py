"""patch.py : builds patch problems for the card (patch.cl / patchgpu.cpp), regenerates the hits and checks them in a large window.
Coordinates are relative to the centre of the patch, moving frame (2,2) per cycle."""
import numpy as np, struct, collections
from lab import Wall, walls, D

import functools
_P = np.array([[c == 'X' for c in r] for r in ("XX..", "XXXX", "XX..")] + [[False] * 4])
@functools.lru_cache(4096)
def wall_arr(kind, off, ph, xr, yr):
    X, Y = np.meshgrid(np.arange(*xr), np.arange(*yr)); d, u = (off - Y, X + ph) if kind == 't' else (off - X, -Y + ph); return _P[np.where((d >= 0) & (d < 3), d, 3), u % 4]
@functools.lru_cache(4096)
def snap_arr(kind, off, ph, start, xr, yr):
    pose, f = Wall(kind, off, ph).snapshot(start); X, Y = np.arange(*xr), np.arange(*yr); g = np.zeros((len(Y), len(X)), bool)
    for j, y in enumerate(Y):
        for i, x in enumerate(X):
            if -4 <= (y if kind == 't' else x) - off <= 8: g[j, i] = f(int(x), int(y))
    return pose, g
class Trail:
    """black squares that repeat with (q,q): set of (x,y) with 0<=y<q"""
    def __init__(s, cells, q): s.q = q; s.c = frozenset(((x - (y - y % q)), y % q) for x, y in cells)
    def at(s, x, y): k = y - y % s.q; return (x - k, y - k) in s.c
    def shift(s, tx, ty): return Trail({(x + tx, y + ty) for x, y in s.c}, s.q)
    def mid(s): d = sorted(x - y for x, y in s.c); return d[len(d) // 2]
    def span(s): d = [x - y for x, y in s.c]; return min(d), max(d)

class Variant:
    """passes: list of (inwall, outwall); each wall is used by one pass only. trails: list of (Trail, front) with front(x,y,k) = is this square still in front (not yet passed) before pass k of the cycle"""
    def __init__(s, passes, trails=()): s.passes, s.trails = passes, list(trails)

class Problem:
    """kinds: for every pass (kind of in wall, kind of out wall); in walls come from the right/below, out walls go to the left/top.  period = cycles after which the trails repeat (1 or 2)."""
    def __init__(s, name, variants, period=1): s.name, s.v, s.period = name, variants, period
    def stages(s): return [(m, k) for m in range(s.period) for k in range(len(s.v[0].passes))]
    def board(s, v, m, k, xr, yr, start=None):
        """ideal picture before pass k of cycle m; with start: pass k already on its way, the ant near `start`"""
        X, Y = np.meshgrid(np.arange(*xr), np.arange(*yr)); g = np.zeros(X.shape, bool); pose = None
        for i, (a, b) in enumerate(v.passes):
            for w, io in ((a, 'in'), (b, 'out')):
                u = X if w.kind == 't' else Y; half = (u >= 0) if (w.kind == 't') == (io == 'in') else (u < 0)      # in: t from the right, r from below; out: t to the left, r to the top
                if i == k and start is not None and io == 'in': pose, f = snap_arr(w.kind, w.off, w.ph, start, tuple(xr), tuple(yr))
                else: f = wall_arr(w.kind, w.off + 2 * (i < k), (w.ph + 2 * (i < k)) % 4, tuple(xr), tuple(yr))
                g |= half & f
        for t, front in v.trails:
            t = t.shift(-2 * m, -2 * m); c = np.zeros(X.shape, bool); q = t.q
            for x, y in t.c: c |= (Y % q == y) & (X - (Y - Y % q) == x)
            g |= c & front(X, Y, k)
        return g, pose
    def raster(s, W, cx, cy, start, ex, xl, xh, yl, yh):
        """everything the simulation needs, window coordinates"""
        xr, yr = (-cx, W - cx), (-cy, W - cy); st = s.stages(); n = len(s.v[0].passes); F = np.zeros((len(st), W, W), bool); C = F.copy(); EX = []; I = []; J = []; P = []
        for q, (m, k) in enumerate(st):
            for i, (a, b) in enumerate(s.v[0].passes):
                for w, io in ((a, 'in'), (b, 'out')):
                    if w.kind == 't':
                        x0, x1 = (start - 10, xr[1]) if io == 'in' else (xr[0], ex + 8); r0, r1 = w.off - 10, yr[1]; F[q, max(0, r0 + cy):, max(0, x0 + cx):x1 + cx] = True
                        if i == k: c0, c1 = (start - 16, xr[1]) if io == 'in' else (ex + 6, ex + 14); C[q, w.off - 1 + cy:w.off + 13 + cy, c0 + cx:c1 + cx] = True
                    else:
                        y0, y1 = (yr[0], -start + 10) if io == 'in' else (-ex - 8, yr[1]); r0 = w.off - 10; F[q, max(0, y0 + cy):y1 + cy, max(0, r0 + cx):] = True
                        if i == k: c0, c1 = (yr[0], -start + 16) if io == 'in' else (-ex - 14, -ex - 6); C[q, c0 + cy:c1 + cy, w.off - 1 + cx:w.off + 13 + cx] = True
            F[q, W - 3:, :] = True; F[q, :, W - 3:] = True; b = s.v[0].passes[k][1]; EX.append((xl, xh, yl, yh, 0 if b.kind == 't' else 3, -8, 14, int(k == n - 1)))     # side 0: left, 3: top; other coordinate relative to the out wall
        for v in s.v:
            for m, k in st:
                g, pose = s.board(v, m, k, xr, yr, start if v.passes[k][0].kind == 't' else -start); I.append(g); P.append((pose[0] + cx, pose[1] + cy, pose[2], v.passes[k][1].off + (cy if v.passes[k][1].kind == 't' else cx))); J.append(s.board(v, m, k + 1, xr, yr)[0])
        B = [s.board(v, 0, 0, xr, yr)[0] for v in s.v]; return dict(W=W, cx=cx, cy=cy, F=F, C=C, EX=EX, I=np.array(I), J=np.array(J), P=P, B=np.array(B), NS=len(st))

def rows(a):
    """bool [..., 64, 64] -> uint64 rows, bit = column"""
    return (a.astype(np.uint64) << np.arange(64, dtype=np.uint64)).sum(-1, dtype=np.uint64)

def write(p, R, path, TL, bx, by, R0, R1):
    with open(path, 'wb') as f:
        f.write(struct.pack('<10i', 0x50415443, len(p.v), R['NS'], TL, bx + R['cx'], by + R['cy'], R0, R1, 0, 0)); f.write(np.array(R['P'], np.int32).tobytes()); f.write(np.array(R['EX'], np.int32).tobytes())
        for k in ('F', 'C', 'I', 'J', 'B'): f.write(rows(R[k]).tobytes())

M32 = 0xFFFFFFFF
def mix(x): x ^= x >> 16; x = x * 0x7feb352d & M32; x ^= x >> 15; x = x * 0x846ca68b & M32; return x ^ x >> 16
def blob(seed, seed2, i, NV, bx, by, R0, R1):
    """same random numbers as patch.cl : variant and list of flipped squares (relative coordinates)"""
    z = mix((seed + i * 0x9E3779B9) & M32); v = z % NV; z = mix(z ^ seed2); R = R0 + (z >> 4) % (R1 - R0 + 1); q = z & 3; ox = ((z >> 12) & 7) - 4; oy = ((z >> 16) & 7) - 4; out = []
    for j in range(-R, R + 1):
        z = mix((z + j + 40) & M32); r2 = mix(z ^ 0x5bd1e995); r3 = mix((z + 0x1234567) & M32); bits = (z & r2 & r3, z & r2, z & (r2 | r3), z)[q]
        out += [(bx + ox - R + t, by + oy + j) for t in range(2 * R + 1) if bits >> t & 1]
    return v, out

def simulate(p, R, vi, flips, cycles, TL, keep=False):
    """plain check in any window. Returns number of good passes and, with keep, the list of pictures after every cycle (window coordinates) and the turns of every pass"""
    W, cx, cy, NS = R['W'], R['cx'], R['cy'], R['NS']; g = R['B'][vi].copy(); n = len(p.v[0].passes); done = 0; pics = []; words = []
    for x, y in flips: g[y + cy, x + cx] ^= True
    for c in range(cycles * n):
        q = c % NS; F = R['F'][q]; g = np.where(F, R['I'][vi * NS + q], g); x, y, h, w0 = R['P'][vi * NS + q]; xl, xh, yl, yh, side, lo, hi, sh = R['EX'][q]; b = g.tolist(); t = 0; tw = []
        while xl <= x <= xh and yl <= y <= yh and t < TL:
            r = b[y]; k = r[x]; r[x] = not k; h = (h + (3 if k else 1)) % 4; x += D[h][0]; y += D[h][1]; t += 1; tw.append('L' if k else 'R')
        o = y - w0 if side == 0 else x - w0
        if t >= TL or not ((x < xl) if side == 0 else (y > yh)) or not lo <= o <= hi: break
        g = np.array(b)
        if ((g ^ R['J'][vi * NS + q]) & R['C'][q]).any(): break
        done += 1
        if keep: words.append(''.join(tw))
        if sh: g = np.pad(g[2:, 2:], ((0, 2), (0, 2)));
        if keep and sh: pics.append(g.copy())
    return (done, pics, words) if keep else done
