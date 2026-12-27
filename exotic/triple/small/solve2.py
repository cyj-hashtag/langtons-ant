"""solve2.py part parts : all combinations with few long corners; exact wall lengths; writes best_<part>.pkl"""
import sys, pickle, itertools, time; from assemble import *; from partA import H as HJ; hN = 1
Z = pickle.load(open('kit.pkl', 'rb')); OUT, IO, IC = Z['OUT'], Z['IO'], Z['IC']; INN = dict(o=IO, c=IC)
rot = lambda v, q: v if q == 0 else (-v[1], v[0]) if q == 1 else (-v[0], -v[1]) if q == 2 else (v[1], -v[0])
def D2(w, h=hN): x, y, h2 = disp(w, h); return (x, y)
dX = D2(X); hW = disp(S23['H'][0]['word'], hN)[2]
# B: head + climb ending with the slanted wall; table (type, dy) -> list of (turns, dx, word)
BH = dict(o=[(u, D2(u)) for u in HJ], c=[(h['word'], (h['z'][0] - h['p'][0], h['z'][1] - h['p'][1])) for h in S23['H']]); PC = {}
for e in E:
    w = e['word']
    for c in range(98, len(w)):
        if w[c - 98:c] == Tw:
            for j in range(2): m = D2(w[:c] + Tw * j, hW); PC.setdefault(m[1], {}).setdefault(m[0], w[:c] + Tw * j)
BT = {}
for t in 'oc':
    for u, d in BH[t]:
        for my, L in PC.items():
            for mx, p in L.items():
                for kv in (0, 1, 2): BT.setdefault((t, d[1] + my), {}).setdefault((d[0] - 4 * kv + mx) % 4, []).append((len(u) + 32 * kv + len(p), d[0] - 4 * kv + mx, u + V * kv + p))
for v in BT.values():
    for q in v: v[q] = sorted(v[q])[:2]
hB = 3
def lengths(CA, CB, C1, C2, C3, HA, I1, I2, I3, bw, bdx, j, a, b, k=2):
    """arguments: displacements; returns the ten lengths or None"""
    pC3 = (2 - C3[0], 2 - C3[1]); pI3 = (pC3[0] - 9 - 2 * j[2], pC3[1] - 11 - 2 * j[2]); pB = (pI3[0] + I3[0] - 4 * b, pI3[1] + I3[1]); r = rot((-7 - 2 * j[3], -9 - 2 * j[3]), 1); pCA = (pB[0] - r[0], pB[1] - r[1])
    if pCA[1] != 0 or pCA[0] % 4: return None
    r0 = -pCA[0] // 4; v = rot(bdx, 1); pK = (pB[0] + v[0], pB[1] + v[1]); r = rot((-10, -4), 2); pX = (pK[0] - r[0], pK[1] - r[1]); v = rot(CA, 1); z = pCA[1] + v[1] - pX[1]
    if pCA[0] + v[0] != pX[0] or z % 4: return None
    c = z // 4; v = rot(dX, 2); pHA = (pX[0] + v[0], pX[1] + v[1]); r = rot((-5, -7), 1); pCB = (pHA[0] - r[0], pHA[1] - r[1]); v = rot(HA, 1); pI1 = (pHA[0] + v[0], pHA[1] + v[1] - 4 * a); r = rot((-9 - 2 * j[0], -11 - 2 * j[0]), 2); pC1 = (pI1[0] - r[0], pI1[1] - r[1]); v = rot(CB, 1); z = pCB[1] + v[1] - pC1[1]
    if pCB[0] + v[0] != pC1[0] or z % 4: return None
    r7 = z // 4; v = rot(C1, 2); w = rot(C2, 3); pC2 = (pC3[0] - w[0], pC1[1] + v[1]); z = pC2[0] - pC1[0] - v[0]; y = pC3[1] - w[1] - pC2[1]
    if z % 4 or y % 4: return None
    r8, r9 = z // 4, y // 4; r = rot((-9 - 2 * j[1], -11 - 2 * j[1]), 3); pI2 = (pC2[0] + r[0], pC2[1] + r[1]); v = rot(I1, 2); z = pI2[0] - pI1[0] - v[0]
    if pI1[1] + v[1] != pI2[1] or z % 4: return None
    v = rot(I2, 3); y = pI3[1] - pI2[1] - v[1]
    if pI2[0] + v[0] != pI3[0] or y % 4: return None
    return [r0, c, a, z // 4, y // 4, b, k, r7, r8, r9]
def grown(L): return L                                          # all growing walls may start at 0
if __name__ == '__main__':
    part, parts = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time(); best = []; n = 0
    types = [t for t in itertools.product('co', repeat=5) if t.count('o') in (1, 3)]; types.sort(key=lambda t: t.count('o')); dl = dict(c=(-4, 0, 2, 6), o=(-8, -4, -2, 0, 2, 6, 8, 12))
    jobs = [(t, k) for t in types for k in itertools.product(*[list(OUT[z]) for z in t])][part::parts]
    for t, ks in jobs:
        if time.time() - t0 > 75: print('time is up at', t); break
        C = [OUT[z][q] for z, q in zip(t, ks)]; dC = [x[1] for x in C]                       # CA CB C1 C2 C3
        for da in dl[t[1]]:
            j1 = (da - 4) // 2
            if not -1 <= j1 <= 3: continue
            for d1 in dl[t[2]]:
                j2 = j1 + d1 // 2
                if not -1 <= j2 <= 4: continue
                for d2 in dl[t[3]]:
                    j3 = j2 + d2 // 2
                    if not -1 <= j3 <= 4: continue
                    for d3 in dl[t[4]]:
                        j4 = j3 + d3 // 2
                        if not -1 <= j4 <= 5: continue
                        n += 1; ha, i1, i2, i3 = INN[t[1]][da], INN[t[2]][d1], INN[t[3]][d2], INN[t[4]][d3]; tb = BT.get((t[0], dC[0][1] - 1 + 2 * j4))
                        if not tb: continue
                        for cl, L in tb.items():
                            nt, bdx, bw = L[0]; r = lengths(*dC, ha[3], i1[3], i2[3], i3[3], bw, (bdx, dC[0][1] - 1 + 2 * j4), (j1, j2, j3, j4), 0, 0)
                            if r is None: continue
                            # sizes: a and b may be raised until all lengths are >= 0
                            a = b = 0; bad = min(r)
                            if bad < 0:
                                rv = lengths(*dC, ha[3], i1[3], i2[3], i3[3], bw, (bdx, dC[0][1] - 1 + 2 * j4), (j1, j2, j3, j4), 1, 0); a = max([0] + [-(r[i]) for i in range(10) if rv[i] > r[i]]); b = max([0] + [-(r[i]) for i in range(10) if rv[i] == r[i]]); r = lengths(*dC, ha[3], i1[3], i2[3], i3[3], bw, (bdx, dC[0][1] - 1 + 2 * j4), (j1, j2, j3, j4), a, b)
                                if min(r) < 0: continue
                            turns = sum(len(x[0]) for x in C) + ha[0] + i1[0] + i2[0] + i3[0] + nt; cost = 8 * sum(r) + 250 * sum(1 for z in t if z == 'c') + 560 * t.count('o') + turns / 20; best.append((cost, r, t, ks, (da, d1, d2, d3), (j1, j2, j3, j4), bw, turns)); 
        if len(best) > 4000: best = sorted(best, key=lambda z: z[0])[:400]
    best.sort(key=lambda z: z[0]); pickle.dump(best[:400], open(f'best_{part}.pkl', 'wb')); print(part, n, 'combinations,', len(best), 'with whole lengths', f'{time.time()-t0:.0f} s'); 
    for z in best[:3]: print('   ', round(z[0]), z[1], z[2], z[3], z[4], z[5], z[7])
