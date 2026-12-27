from combos import *
HAs = sorted([w for w in hd if hd[w] >= 2], key=len); w6 = HAs[0]; w2 = [w for w in HAs if hd[w] == 2][0]; print('heads', len(w6), len(w2)); R1 = {k: v[0][1] for k, v in CO.items()}; best = []
def attempt(C, H, bh, show=False):
    j = [(hd[H[0]] - 4) // 2]
    for w in H[1:]: j.append(j[-1] + hd[w] // 2)
    need = 24 - 10 + 9 + 2 * j[3] - disp(bh, hN)[1]; rA = disp(C[0], hN)[1]; need += rA - 24; out = []
    for c, mx, piece in climbs(need, hW)[:4]:
        for kv in (0, 1, 2, 3):
            words = dict(CA=C[0], HA=H[0], I1=H[1], I2=H[2], I3=H[3], Bh=bh + V * kv + piece, CB=C[1], C1=C[2], C2=C[3], C3=C[4]); sol, msg, r = solve(words, 2, j)
            if sol is None: out.append((msg, r.tolist())); continue
            s, N, seg, idx, L0, k = sol; A = np.array([[N[0][2], N[1][2]], [N[0][5], N[1][5]]]); d = s + N.T @ np.linalg.solve(A, np.array([-40 - s[2], -40 - s[5]])); out.append((need, c, kv, [round(40 + z, 2) for z in d]))
    return out
for o in attempt([C4] * 5, [w6, w2, w2, w2], w6)[:3]: print(o)
for o in attempt([C4] * 5, [w2, w2, w2, w2], w6)[:3]: print(o)
