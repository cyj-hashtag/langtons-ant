from all3b import *
def where(paths, margin=130):
    n = len(paths); cnt = [Counter((x, y) for x, y, h, c in p) for p in paths]; yhi = max(p[1] for q in paths for p in q); out = []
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
            if (v % 2) != (c == 'L'): out.append((k, i, len(p), x - y, (x, y)))
    return out
G = pickle.load(open('jx_30_303_5754.pkl', 'rb')); g = G[0]; q = [q for q in g['third'] if len(q) > 5][0]
for nA, nC, aC in ((60, 30, 14), (60, 30, 6), (60, 22, 6)):
    sA, wA, pA, mA = lapof(g['start'], g['w'], nA, 40); PB = path(*g['B']); PA = path(sA, wA); nm, b2, left, n, st, w, Ts = q; t = shift_of(g['trail'], Ts); sC, wC, pC, mC = lapof(st, w, nC, aC); j = 56; PC = path((sC[0] - t[0] - 2 * j, sC[1] - t[1] - 2 * j, sC[2]), wC); W = where([PA, PB, PC]); print('walls', nA, nC, aC, '| ends (diagonals): A', PA[0][0] - PA[0][1], PA[-1][0] - PA[-1][1], 'B', PB[0][0] - PB[0][1], PB[-1][0] - PB[-1][1], '3', PC[0][0] - PC[0][1], PC[-1][0] - PC[-1][1], '| wrong', len(W), Counter('AB3'[z[0]] for z in W), 'on diagonals', sorted({z[3] for z in W}))
