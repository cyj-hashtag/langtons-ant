"""crosskit2.py : the crossing as a local problem in the frame north -> west: lap A on a wall going west; lap B on a lower wall going west, climbs, one copy of the slanted wall, crossing, k copies of V going north, corner, wall going west.  Writes ../cross_kit.pkl"""
import sys, pickle; from solve2 import *; from sols import path, consistent
seg, H = pickle.load(open('best1.pkl', 'rb')); P, e = places(seg, H); WA = seg[1][2]; WB = seg[5][2]; O481 = seg[6][2]; rotc = lambda x, y, h: (y, -x, (h + 1) % 4); pX = rotc(*P[1]); pB = rotc(*P[5])
bw = WB[:-len(K)]; u = max((h['word'] for h in S23['H'] if bw.startswith(h['word'])), key=len, default=None) or max((w for w in HJ if bw.startswith(w)), key=len); r = bw[len(u):]; kv = 0
while r.startswith(V): r = r[32:]; kv += 1
pW = path(pB, u + V * kv + 'R')[-1][:3]; print('head', len(u), 'then', kv, 'V, climbing piece', len(r), 'from', pW, '; crossing', len(K))
def back(p, n): a = path((0, 0, p[2]), V * n + 'R')[-1]; return (p[0] - a[0], p[1] - a[1], p[2])
def lapB(k, corner, n=12): return back(pW, n), V * n + r + K + V * k + corner + V * 14
def lapA(n=12): return back(pX, n), V * n
if __name__ == '__main__':
    sA, wA = lapA(); A = path(sA, wA + WA + V * 14)
    for k, c, nm in ((2, O481, 'O'), (2, C4, 'c4'), (10, C4, 'c4')):
        sB, wB = lapB(k, c); B = path(sB, wB); print(nm, 'k', k, 'both laps', consistent([A, B], (2, 2)), 'B alone', consistent([B], (2, 2)))
    pickle.dump(dict(pX=pX, pW=pW, X=X, WA=WA, r=r, K=K, O=O481, c4=C4, V=V), open(T3 + 'cross_kit.pkl', 'wb'))
