"""xvar.py : the straight crossing with every climb of lap B that ends with the slanted piece (climbs.pkl), 0-3 further copies of it; keeps those where both laps read themselves without error; writes xvar.pkl (strips)"""
import pickle, sys; from sols import path, consistent, trail; from lab import V, D; S = (2, 2); from laps import canon
Q = pickle.load(open('straight_cross.pkl', 'rb')); C = pickle.load(open('climbs.pkl', 'rb')); mA, K = Q['A'], Q['B2']; T = Q['B1'][-98:]; ck = pickle.load(open('cross_kit.pkl', 'rb')); pX, pW = ck['pX'], ck['pW']; SH = 110; pW = (pW[0], pW[1] - SH, pW[2])
end = lambda p, w: path(p, w + 'R')[-1][:3]
def before(p, w):
    """pose at the beginning of w if w ends in pose p"""
    for h in range(4):
        e = end((0, 0, h), w)
        if e[2] == p[2]: return (p[0] - e[0], p[1] - e[1], h)
pK = end(pW, Q['B1']); pA = end(Q['startA'], V * Q['a'])           # both laps at the beginning of their crossing words
def laps(climb, j=0, nB=12, k=30, nA=34, tail=16):
    wB = V * nB + climb + T * j + K + V * k; wA = V * nA + mA + V * tail; return path(before(pA, V * nA), wA), path(before(pK, V * nB + climb + T * j), wB), pK
def strip(PA, PB):
    N = trail([PA, PB], S); return sorted((x - y, y) for x, y in N if -45 < x - y < 5 + 110)
if __name__ == '__main__':
    out = []; n = 0; seen = set()
    for i, c in enumerate(C):
        for j in range(4):
            PA, PB, _ = laps(c, j); b = consistent([PA, PB], S); n += 1; b0 = PB[0]; dB = b0[0] - b0[1]
            t = [z for z in strip(PA, PB) if z[0] < dB - 20]
            if b[0] == 0 and t and canon(t) not in seen: seen.add(canon(t)); out.append(dict(trail=t, name=f'c{i}.{j}', climb=i, j=j, h=len(c)))
            elif b[0]: print('climb', i, 'j', j, 'wrong readings', b[0]) if j == 0 else None
    print(n, 'variants,', len(out), 'different strips without wrong readings; squares', sorted(len(o['trail']) for o in out)[:12], '...; widths', sorted(o['trail'][-1][0] - o['trail'][0][0] for o in out)[:12]); pickle.dump(out, open('xvar.pkl', 'wb'))
