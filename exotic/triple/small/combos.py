"""combos.py : tries combinations of short parts, solves for the wall lengths, checks the walk, counts black squares"""
import sys, pickle, itertools, time; from assemble import *; from ring1 import corner_word
hd = {}                                                        # inner corners behind c4: delta = how much further inside the lap comes out
for h in S23['H']:
    dx, dy = h['z'][0] - h['p'][0], h['z'][1] - h['p'][1]; de = 26 - dy
    if de % 2 == 0: hd[h['word']] = de
print('inner corners:', sorted((len(w), d) for w, d in hd.items()))
F = pickle.load(open(T3 + 'fam.pkl', 'rb')); CO = {}
for q in F:
    try: u, d, h, h2 = corner_word(q['path'])
    except IndexError: continue
    if len(u) < 470: CO.setdefault((d[0] % 4, d[1] % 4), []).append((len(u), u, d))
for v in CO.values(): v.sort()
print('outer corners by displacement mod 4:', {k: [(z[0], z[2]) for z in v[:3]] for k, v in CO.items()})
def climbs(need, h):
    """pieces from a straight wall to one copy of the slanted wall, rising `need` rows"""
    out = []
    for e in E:
        w = e['word']
        for c in range(98, len(w)):
            if w[c - 98:c] == Tw:
                for j in range(3):
                    m = disp(w[:c] + Tw * j, h)
                    if m[1] == need: out.append((c + 98 * j, m[0], w[:c] + Tw * j))
    return sorted(set(out))
hN = 1; uH = [w for w in hd]; hW = disp(uH[0], hN)[2]; found = []
def trial(HA, I, C, js, need, t0, limit=1.0):
    best = None
    for Bh0 in [w for w in sorted(hd, key=len)][:6]:
        dz = disp(Bh0, hN); nd = 37 - (24 - 0)                  # rows: filled in below by the equations
        for k in range(0, 3):
            pass
    return best
def lengths(sol, free):
    """solve for all lengths when r2 and r5 are given"""
    s, N, seg, idx, L0, k = sol; A = np.array([[N[0][2], N[1][2]], [N[0][5], N[1][5]]]); b = np.array([free[0] - 40 - s[2], free[1] - 40 - s[5]]); c = np.linalg.solve(A, b); d = s + N.T @ c; L = list(L0)
    for i, z in zip(idx, d): L[i] = 40 + z
    r = [round(z) for z in L]; return r if max(abs(a - b) for a, b in zip(L, r)) < 1e-6 else None
if __name__ == '__main__':
    t0 = time.time(); HAs = sorted([w for w in hd if hd[w] >= 2], key=len); c4 = C4; shorts = {k: v[0] for k, v in CO.items()}; tried = ok = 0; res = []
    for wa in HAs[:4]:
        for w1, w2, w3 in itertools.product(HAs[:4], repeat=3):
            j = [(hd[wa] - 4) // 2]; j += [j[0] + hd[w1] // 2]; j += [j[1] + hd[w2] // 2]; j += [j[2] + hd[w3] // 2]
            if j[0] < -1: continue
            for bh in HAs[:2]:
                dy = disp(bh, hN)[1]; need = None
                # rows: c4 rises 24, the crossing begins 10 rows below the outer wall; head begins at -(9+2j)
                need = 24 - 10 + 9 + 2 * j[3] - dy
                for c, mx, piece in climbs(need, hW)[:3]:
                    for kv in (0, 1):
                        words = dict(CA=c4, HA=wa, I1=w1, I2=w2, I3=w3, Bh=bh + V * kv + piece, CB=c4, C1=c4, C2=c4, C3=c4); tried += 1; sol, msg, r = solve(words, 2, j)
                        if sol is None: continue
                        L = lengths(sol, (0, 0))
                        if L is None: continue
                        ok += 1; res.append((sum(len(z) for z in words.values()), L, words, j, need))
            if time.time() - t0 > 70: break
    print(tried, 'combinations,', ok, 'with whole wall lengths', f'{time.time()-t0:.0f} s'); res.sort(key=lambda z: z[0])
    for z in res[:5]: print(z[0], 'turns in the corners, lengths', z[1], 'j', z[3], 'climb', z[4])
    pickle.dump(res, open('combos.pkl', 'wb'))
