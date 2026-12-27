"""assemble.py : double spirals from parts, wall lengths from linear equations.  Order of one pair of laps:
r0 top outer, CA, c (constant), X + head A, r2 left inner, I1, r3 bottom inner, I2, r4 right inner, I3, r5 top inner, B, k, CB, r7 left outer, C1, r8 bottom outer, C2, r9 right outer, C3."""
import sys, pickle, lzma, itertools, time, numpy as np; from ring2 import *; sys.path.insert(0, T3); from ring1 import disp
seg0, H0 = pickle.load(open('orig.pkl', 'rb')); Q = pickle.load(open('parts.pkl', 'rb')); S23 = pickle.load(open('heads23.pkl', 'rb')); C4 = S23['C'][0]; X = Q['WA'][:Q['s']]; K = Q['WB'][1347:]; Tw = Q['WB'][1249:1347]; E = pickle.loads(lzma.open(T3 + 'data/wd54.pkl.xz').read())
def places(seg, h0, cycles=1):
    """pose at the end of every run of V (= beginning of the corner word), and at the end of the pair"""
    x = y = 0; h = h0; out = []
    for m in range(cycles):
        for a, k, W in seg:
            for part in (V * (a + k * m), None, W):
                if part is None: out.append((x, y, h)); continue
                for c in part: h = (h + (3 if c == 'L' else 1)) & 3; x += D[h][0]; y += D[h][1]
    return out, (x, y, h)
# relations read off the original spiral: vector from the beginning of the outer corner to the beginning of the inner one, in the frame of the zone (turned so that the lap arrives going north)
P0, end0 = places(seg0, H0); base = {}
def turn(v, q):
    for _ in range(q % 4): v = (-v[1], v[0])
    return v
def rel(P, i, j, q): return turn((P[i][0] - P[j][0], P[i][1] - P[j][1]), q)
# heading of V walls: gap 0 begins going west etc.  quarter turns that bring the arriving direction to north
QT = {0: 3, 5: 3, 1: 2, 2: 2, 7: 2, 3: 1, 8: 1, 4: 0, 9: 0, 6: 3}
R = dict(LL=rel(P0, 2, 7, QT[2]), LR=rel(P0, 3, 8, QT[3]), UR=rel(P0, 4, 9, QT[4]), B=rel(P0, 5, 0, QT[5])); mX = disp(X, P0[1][2]); aH = (P0[1][0] + mX[0], P0[1][1] + mX[1]); R['A'] = turn((aH[0] - P0[6][0], aH[1] - P0[6][1]), QT[6]); mB = disp(Q['WB'][:1347], P0[5][2]); bK = (P0[5][0] + mB[0], P0[5][1] + mB[1]); R['K'] = turn((bK[0] - P0[1][0], bK[1] - P0[1][1]), QT[1])
if __name__ == '__main__': print('relations in the original:', R, 'shift per pair', end0[0] - 0, end0[1])
def solve(words, k=2, js=(0, 0, 0, 0), size=None):
    """words = dict(CA, HA, I1, I2, I3, Bh (head and climb, up to the crossing), CB, C1, C2, C3); js = how many steps (2,2) further inside the inner lap is at LL, LR, UR and B"""
    W = [words['CA'], X + words['HA'], words['I1'], words['I2'], words['I3'], words['Bh'] + K, words['CB'], words['C1'], words['C2'], words['C3']]; grow = [1, 0, 1, 1, 1, 1, 0, 1, 1, 1]
    def seg(L): return [(L[i], grow[i], W[i]) for i in range(10)]
    def eqs(L):
        P, e = places(seg(L), H0); r = []; t = lambda n, j: (R[n][0] - 2 * j, R[n][1] - 2 * j)
        for n, i, o, j in (('LL', 2, 7, js[0]), ('LR', 3, 8, js[1]), ('UR', 4, 9, js[2]), ('B', 5, 0, js[3])): v = rel(P, i, o, QT[i]); g = t(n, j); r += [v[0] - g[0], v[1] - g[1]]
        m = disp(X, P[1][2]); a = (P[1][0] + m[0], P[1][1] + m[1]); v = turn((a[0] - P[6][0], a[1] - P[6][1]), QT[6]); r += [v[0] - R['A'][0], v[1] - R['A'][1]]
        m = disp(words['Bh'], P[5][2]); b = (P[5][0] + m[0], P[5][1] + m[1]); v = turn((b[0] - P[1][0], b[1] - P[1][1]), QT[1]); r += [v[0] - R['K'][0], v[1] - R['K'][1]]
        r += [e[0] - end0[0], e[1] - end0[1]]; return np.array(r, float)
    idx = [0, 1, 2, 3, 4, 5, 7, 8, 9]; L0 = [40] * 10; L0[6] = k; f0 = eqs(L0); M = np.zeros((len(f0), len(idx)))
    for c, i in enumerate(idx): L = list(L0); L[i] += 1; M[:, c] = eqs(L) - f0
    s, res, rank, sv = np.linalg.lstsq(M, -f0, rcond=None)
    if np.abs(M @ s + f0).max() > 1e-6: return None, 'equations contradict each other', np.round(M @ s + f0, 2)
    # integer solution: use the null space (two sizes)
    u, sg, vt = np.linalg.svd(M); N = vt[rank:]; return (s, N, seg, idx, L0, k), 'ok', None
