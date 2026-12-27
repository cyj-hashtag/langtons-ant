"""prob.py : the patch problems.  python prob.py corner|... writes problem files for the card"""
import sys, pickle, os
from lab import walls, Wall
from patch import *

def corner():
    """one lap round a corner on white ground"""
    return Problem('corner', [Variant([(a, b)]) for a in walls('r', 0) for o in range(-3, 4) for b in walls('t', o)])
def load(src, i=0): return pickle.load(open(src + '.pkl', 'rb'))[int(i)]['trail']
def cross(kind, T, hs=range(-3, 4)):
    """a wall (kind t: going west, kind r: going north) runs over the trail T, which comes down from the upper right"""
    q = T.q; m = T.mid(); V = []
    for ty in range(q):
        for d in range(4):
            tx = ty - m + d - 1
            if (tx + ty) % 2: continue
            for h in hs:
                for b in walls(kind, h):
                    f = (lambda x, y, k, h=h: y > np.where(x >= 0, 0, h) + 2 * k) if kind == 't' else (lambda x, y, k, h=h: x > np.where(y < 0, 0, h) + 2 * k)
                    V.append(Variant([(walls(kind, 0)[0], b)], [(T.shift(tx, ty), f)]))
    return Problem('cross', V, q // 2)
def ptop(src='corner', i=0): return cross('t', load(src, i))
def pright(src='corner', i=0): return cross('r', load(src, i))
def corner2(src='corner', i=0, dlo=-12, dhi=12):
    """second lap: a corner in the trail T of the first one; d = how far the middle of the trail passes beside the corner (positive: right of it)"""
    T = load(src, i); q = T.q; m = T.mid(); V = []; dlo, dhi = int(dlo), int(dhi)
    for ty in range(q):
        for d in range(dlo, dhi + 1):
            tx = ty - m + d
            if (tx + ty) % 2: continue
            for a in walls('r', 0)[:1] if ty >= 0 else (): 
                for h in range(-2, 3):
                    for b in walls('t', h): V.append(Variant([(a, b)], [(T.shift(tx, ty), lambda x, y, k, h=h: (x > 2 * k) | (y > h + 2 * k))]))
    return Problem('corner2', V, q // 2)
def strands(perm='21', order='12', A='5-12', B='5-12', H='-2-2', seed=1, most=3000):
    """several laps at one corner.  Strips are numbered from outside; perm[i] = strip on which the lap from strip i+1 leaves; order = which incoming strip comes first, second, ...; A, B = distances of successive strips on the right and on top"""
    import random, re; n = len(perm); rg = lambda t: range(*(lambda z: (int(z[0]), int(z[1]) + 1))(re.match(r'(-?\d+)-(-?\d+)$', t).groups())); R = random.Random(int(seed)); V = []; perm = [int(c) - 1 for c in perm]; order = [int(c) - 1 for c in order]
    while len(V) < int(most):
        r = [0]; t = [R.choice(rg(H))]
        for i in range(1, n): r.append(r[-1] - R.choice(rg(A))); t.append(t[-1] - R.choice(rg(B)))
        rw = [R.choice(walls('r', o)) for o in r]; tw = [R.choice(walls('t', o)) for o in t]; V.append(Variant([(rw[i], tw[perm[i]]) for i in order]))
    return Problem('strands', V)
def x0(hs=range(-2, 3)):
    """two laps cross on white ground: first pass north along a right wall, second pass west along a top wall"""
    return Problem('x0', [Variant([(a, a2), (b, b2)]) for a in walls('r', 0) for b in walls('t', 0) for h in hs for a2 in walls('r', h) for g in hs for b2 in walls('t', g)])
_t = dict(W=64, cx=31, cy=30, start=21, ex=-24, xl=7, xh=59, yl=4, yh=59); _r = dict(W=64, cx=30, cy=31, start=21, ex=-24, xl=4, xh=59, yl=5, yh=55)
_c = dict(W=64, cx=42, cy=42, start=30, ex=-35, xl=7, xh=59, yl=4, yh=59)
SET = dict(strands=_c, corner=_c, corner2=_c, ptop=_t, pright=_r, x0=dict(W=64, cx=31, cy=31, start=21, ex=-24, xl=7, xh=59, yl=5, yh=55))
BLOB = dict(strands=(-8, -8, 2, 12), corner2=(-3, -3, 1, 7), corner=(-4, -4, 1, 6), ptop=(0, -1, 1, 6), pright=(-1, 0, 1, 6), x0=(0, 0, 1, 6)); TL = dict(strands=3000, corner2=2500, corner=2500, ptop=2500, pright=2500, x0=2500)
_b = dict(W=230, cx=115, cy=115, start=95, ex=-95, xl=20, xh=225, yl=4, yh=225)
_cb = dict(W=230, cx=165, cy=165, start=100, ex=-100, xl=65, xh=225, yl=4, yh=225)
BIG = dict(strands=_cb, corner=_cb, corner2=_cb, ptop=_b, pright=dict(_b, xl=4, yh=210), x0=dict(_b, yh=210))
if __name__ == '__main__':
    n = sys.argv[1]; p = globals()[n](*sys.argv[2:]); R = p.raster(**SET[n]); out = os.environ.get('OUT', n); write(p, R, out + '.bin', TL[n], *BLOB[n]); pickle.dump((n, sys.argv[2:]), open(out + '.args', 'wb')); print(n, len(p.v), 'variants', R['NS'], 'stages')
    import time; t = time.time(); c = collections.Counter()
    for i in range(300): v, f = blob(1, 2, i, len(p.v), *BLOB[n]); c[simulate(p, R, v, f, 40, TL[n])] += 1
    print('300 random patches, good passes:', dict(c), '%.1f s' % (time.time() - t))
