"""collide.py : prepares collisions of lap B (on any arriving word) with lap A's straight wall, for collide.cpp"""
import sys, pickle; from collections import Counter; from sols import path, consistent; from lab import V, D; S = (2, 2)
end = lambda p, w: path(p, w + 'R')[-1][:3]
def back(p, w):
    for h in range(4):
        e = end((0, 0, h), w)
        if e[2] == p[2]: return (p[0] - e[0], p[1] - e[1], h)
def need(paths):
    """black squares that must be there at the beginning if these passes run one after the other (first visits decide)"""
    col = {}; B = set()
    for P in paths:
        for x, y, h, c in P:
            L = c == 'L'
            if (x, y) not in col:
                if L: B.add((x, y))
            col[x, y] = not L
    return B
sh = lambda P, m: [(x + 2 * m, y + 2 * m, h, c) for x, y, h, c in P]
def config(name, wAin, pA, wBin, pB, pAout, pBout, kB, zone, ms, M=10, O=(300, 250)):
    """pA, pB: poses where the prepared arriving words end; pAout: pose where A's old wall to the left begins; pBout: pose where B's leaving wall begins (kB = 1 north, 0 west)"""
    sA, sB = back(pA, wAin), back(pB, wBin); PA, PB = path(sA, wAin), path(sB, wBin); bl = need([sh(PA, m) for m in range(M)]) | need([sh(PB, m) for m in range(M)]) | need([path(pAout, V * 14)]) | need([path(pBout, V * 12)]); ox, oy = O[0] - pA[0], O[1] - pA[1]; sq = [(x + ox, y + oy) for x, y in bl]
    return f"{name} {O[0]} {O[1]} {zone[0]+ox} {zone[1]+oy} {zone[2]} {zone[3]} {ms} {sA[0]+ox} {sA[1]+oy} {sA[2]} {sB[0]+ox} {sB[1]+oy} {sB[2]} {len(sq)} " + ' '.join(f'{x} {y}' for x, y in sq) + '\n'
if __name__ == '__main__':
    import xvar as XV; T = XV.T; pA, pK = XV.pA, XV.pK; eA, eB = end(pA, XV.mA), end(pK, XV.K); print('A begins its crossing at', pA, 'and leaves at', eA, '| B begins at', pK, 'and leaves at', eB); C = []; wA = V * 14; wB = V * 6 + XV.C[1]
    # calibration: exact exits of the known crossing, patches of growing size in the zone of the knot
    for ms in (3, 6, 10, 14): C.append(config(f'K{ms}', wA, pA, wB, pK, eA, eB, 1, (min(eB[0], eA[0]) - 4, pK[1] - 6, 34, 34), ms))
    open('calib.txt', 'w').write(f'{len(C)}\n' + ''.join(C)); print(len(C), 'configurations')
