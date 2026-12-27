"""ojneeds.py : takes the outer pass O and the inner pass J of the double spiral (upper right corner, settled) and lists which first readings of O are open without J, and which loans J makes. Writes oj.pkl"""
import pickle, numpy as np
from collections import defaultdict
from dblzone import *
b, pose = board_at(294500); r1 = fit(b, 'r', -100, -45, range(267, 276))[0]; t1 = fit(b, 't', 170, 215, range(16, 26))[0]; r2 = fit(b, 'r', -100, -45, range(255, 267))[0]; t2 = fit(b, 't', 40, 100, range(5, 17))[0]; ox, oy = 270, 20; P = [frame(w, ox, oy) for w in (r1, t1, r2, t2)]
p = Problem('dz', [Variant([(P[0], P[1]), (P[2], P[3])])]); W = 520; S = dict(W=W, cx=400, cy=400, start=220, ex=-330, xl=70, xh=516, yl=4, yh=516); Q = p.raster(**S); g = Q['B'][0]; cx, cy = S['cx'], S['cy']
for y in range(-110, 30):
    for x in range(-215, 30): g[y + cy, x + cx] = (x + ox, y + oy) in b
done, pics, words = simulate(p, Q, 0, [], 6, 40000, True); assert done == 12 and words[-2:] == words[-4:-2]
paths = []
for k in range(2):
    x, y, h, _ = Q['P'][k]; x -= cx; y -= cy; pa = []
    for c in words[-2 + k]: pa.append((x, y, h, c)); h = (h + (1 if c == 'R' else 3)) % 4; x += D[h][0]; y += D[h][1]
    paths.append(pa)
pickle.dump(paths, open('oj.pkl', 'wb')); print('lengths', [len(a) for a in paths])
def reads(paths, s=(2, 2)):
    """for every first visit: needed colour, colour from visits already made (own pass so far, all other passes complete), final colour with and without the other pass"""
    n = len(paths); cnt = [defaultdict(list) for _ in paths]
    for k, pa in enumerate(paths):
        for i, (x, y, h, c) in enumerate(pa): cnt[k][x, y].append(i)
    out = []
    for k, pa in enumerate(paths):
        for i, (x, y, h, c) in enumerate(pa):
            if cnt[k][x, y][0] != i: continue
            own_past = own_all = oth = 0
            for q in range(n):
                for j in range(0 if q < k else 1, 130):
                    v = cnt[q].get((x + j * s[0], y + j * s[1]), ())
                    if q == k: own_all += len(v); own_past += sum(1 for t in v if t < i)
                    else: oth += len(v)
            out.append((k, i, x, y, int(c == 'L'), own_past % 2, own_all % 2, oth % 2))
    return out
if __name__ == '__main__':
    R = reads(paths); inn = [r for r in R if r[1] > 200 and r[1] < len(paths[r[0]]) - 200]
    print('first readings', len(inn), 'wrong with both passes:', sum((r[6] + r[7]) % 2 != r[4] for r in inn)); O = [r for r in inn if r[0] == 0]; J = [r for r in inn if r[0] == 1]
    need = [r for r in O if r[7]]; print('O alone: readings that need J:', len(need), [(r[2], r[3]) for r in need])
    first = min(i for i, (x, y, h, c) in enumerate(paths[0]) if y > -50); last = next(i for i, (x, y, h, c) in enumerate(paths[0]) if x < -8)
    print('O: loans (own past differs from what is needed, J counted as finished), by row of the square, only above the straight wall:', [(r[2], r[3]) for r in O if (r[5] + r[7]) % 2 != r[4] and r[3] > -50])
    LJ = [(r[2], r[3]) for r in J if (r[5] + r[7]) % 2 != r[4] and r[3] > -60]; print('J: loans above the straight wall:', len(LJ), LJ[:60])
