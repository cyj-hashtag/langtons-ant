"""all3b.py : slides lap 3 along the strip by (2,2)j and checks all three laps together; prints the smallest distance that works"""
from all3 import *
def wrong3(paths, reach=260, margin=130):
    n = len(paths); cnt = [Counter((x, y) for x, y, h, c in p) for p in paths]; bad = 0; tot = 0; yhi = max(p[1] for q in paths for p in q)
    for k, p in enumerate(paths):
        seen = set()
        for i, (x, y, h, c) in enumerate(p):
            if (x, y) in seen: continue
            seen.add((x, y))
            if i < margin or i > len(p) - margin: continue
            v = 0
            for q in range(n):
                j = 0 if q < k else 1; X, Y = x + 2 * j, y + 2 * j
                while Y <= yhi: v += cnt[q].get((X, Y), 0); X += 2; Y += 2
            tot += 1; bad += (v % 2) != (c == 'L')
    return bad, tot
if __name__ == '__main__':
    G = pickle.load(open('jx_30_303_5754.pkl', 'rb'))
    for g in G[:2]:
        sA, wA, pA, mA = lapof(g['start'], g['w'], 60, 30); sB, wB = g['B']; PB = path(sB, wB); PA = path(sA, wA); print('lap A: middle', len(mA), 'turns; from', pA)
        for q in g['third']:
            if len(q) < 5: continue
            nm, b2, left, n, st, w, Ts = q; t = shift_of(g['trail'], Ts); sC, wC, pC, mC = lapof(st, w, 30, 14); r = []
            for j in list(range(20, 60, 4)): PC = path((sC[0] - t[0] - 2 * j, sC[1] - t[1] - 2 * j, sC[2]), wC); r.append((j, pC[1] - t[1] - 2 * j, wrong3([PA, PB, PC])[0]))
            print('   lap 3', nm, 'middle', len(mC), '(slide, row where its crossing begins, wrong readings):', r)
