"""crosskit.py : the two laps at the crossing of the small double spiral, turned into the frame north -> west; writes ../cross_kit.pkl.  Lap A arrives on the straight upper wall, lap B comes from below, crosses and goes up"""
import sys, pickle; from solve2 import *; from sols import path, consistent, trail; from patch import Trail
seg, H = pickle.load(open('best1.pkl', 'rb')); P, e = places(seg, H); WA = seg[1][2]; WB = seg[5][2]; O481 = seg[6][2]
rotc = lambda x, y, h: (y, -x, (h + 1) % 4)                      # quarter turn clockwise: south -> west, west -> north
pX = rotc(*P[1]); pB = rotc(*P[5]); a0 = path((0, 0, pX[2]), V * 14 + 'R')[-1]; b0 = path((0, 0, pB[2]), V * 6 + 'R')[-1]; sA = (pX[0] - a0[0], pX[1] - a0[1], pX[2]); sB = (pB[0] - b0[0], pB[1] - b0[1], pB[2]); A = path(sA, V * 14 + WA + V * 14); B = path(sB, V * 6 + WB + V * 2 + O481 + V * 14)
print('A leaves its wall at', pX, ' B leaves its wall at', pB, '| part A', len(WA), 'part B', len(WB), '| wrong readings, order A,B', consistent([A, B], (2, 2)), 'order B,A', consistent([B, A], (2, 2)))
F = {q['id']: q for q in pickle.load(open(T3 + 'fam.pkl', 'rb'))}; pickle.dump(dict(sA=sA, sB=sB, WA=WA, WB=WB, X=X, O=O481, c4=C4, V=V, pX=pX, pB=pB, T23=F[4]['trail']), open(T3 + 'cross_kit.pkl', 'wb'))
if __name__ == '__main__':
    # which readings are wrong, and are they only those of B's head that need the trail of the outer corner (left out here)?
    from collections import Counter
    cnt = [Counter((x, y) for x, y, h, c in p) for p in (A, B)]; bad = []
    for k, p in enumerate((A, B)):
        seen = set()
        for i, (x, y, h, c) in enumerate(p):
            if (x, y) in seen: continue
            seen.add((x, y))
            if i < 130 or i > len(p) - 130: continue
            v = sum(cnt[q].get((x + 2 * j, y + 2 * j), 0) for q in range(2) for j in range(0 if q < k else 1, 140))
            if (v % 2) != (c == 'L'): bad.append(('AB'[k], i, x, y, x - y))
    print(len(bad), 'wrong; by lap', Counter(b[0] for b in bad), 'diagonals', sorted({b[4] for b in bad})[:6], '...', sorted({b[4] for b in bad})[-6:])
