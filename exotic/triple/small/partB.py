"""partB.py : short versions of part B: head + quick way out + climbing piece that ends on the slanted wall + crossing (227 turns).  The 33 copies of V of the other lap get shorter by the same amount."""
import sys, pickle, time; from partA import *
WB = Q['WB']; d = 1347; K = WB[d:]; t0w = WB[d - 98:d]; gB = disp(WB[:d], pJ[2])[:2]; print('B before the crossing moves', gB, '; crossing', len(K), 'turns')
C = set(); ends_T = []
for e in E:
    w = e['word'];
    for c in range(98, len(w)):
        if w[c - 98:c] == t0w: m = disp(w[:c], pJ[2])[:2]; ends_T.append((c, m, w[:c]))
print(len(ends_T), 'climbing pieces that end on the slanted wall; heading of the wall', pJ[2])
for u, z in H.items():
    hu = disp(u, pJ[2])[2]
    for c, m0, w in ends_T:
        for j in range(0, 9):
            w2 = w + t0w * j; m = disp(w2, hu)[:2]
            for k in range(3):
                v = disp(V * k, hu)[:2]; x, y = z[0] + v[0] + m[0], z[1] + v[1] + m[1]
                if y == gB[1] and (x - gB[0]) % 4 == 0: C.add((len(u) + 32 * k + len(w2), (x - gB[0]) // 4, u + V * k + w2))
def copies(w):
    n = 0
    while w.endswith(t0w * (n + 1)): n += 1
    return n
C = sorted(C, key=lambda z: (copies(z[2]), z[0])); print(len(C), 'candidates by copies of the slanted wall at the end:', {n: sum(copies(z[2]) == n for z in C) for n in range(1, 11)}); t1 = time.time(); good = []; tried = {}
base = pickle.load(open('step3.pkl', 'rb')) if len(sys.argv) > 1 else (seg, h0)
for n, ext, w in C:
    s = list(base[0]); s[5] = (s[5][0], 1, w + K); s[1] = (s[1][0] - ext, 0, s[1][2]); s[2] = (s[2][0] + ext, 1, s[2][2]); s[7] = (s[7][0] + ext, 1, s[7][2])
    if s[1][0] < 0: continue
    key = (copies(w), n)
    if tried.get(copies(w), 0) >= 14: continue
    tried[copies(w)] = tried.get(copies(w), 0) + 1; r, e = board(build(s, 7), h0)
    if r: good.append((n, ext, w)); print('ok:', copies(w), 'copies at the end; part B', n + len(K), 'turns instead of', len(WB), '; constant wall', s[1][0], 'copies instead of', base[0][1][0], f'{time.time()-t1:.0f} s', flush=True)
    if len(good) >= 3 or time.time() - t1 > 60: break
if good: n, ext, w = good[0]; s = list(base[0]); s[5] = (s[5][0], 1, w + K); s[1] = (s[1][0] - ext, 0, s[1][2]); s[2] = (s[2][0] + ext, 1, s[2][2]); s[7] = (s[7][0] + ext, 1, s[7][2]); pickle.dump((s, h0), open('step4.pkl', 'wb'))
else: print('none works; tried', tried)
