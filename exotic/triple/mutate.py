"""mutate.py : the complete known crossing as start, for random disturbances in collide.cpp"""
from collide import *; import xvar as XV
def full(name, wA, sA, wB, sB, zone, ms, M=11, O=(300, 250), pA=(-45, -50)):
    PA, PB = path(sA, wA), path(sB, wB); L = []
    for m in range(M): L += [sh(PA, m), sh(PB, m)]
    bl = need(L); ox, oy = O[0] - pA[0], O[1] - pA[1]; sq = [(x + ox, y + oy) for x, y in bl]; return f"{name} {O[0]} {O[1]} {zone[0]+ox} {zone[1]+oy} {zone[2]} {zone[3]} {ms} {sA[0]+ox} {sA[1]+oy} {sA[2]} {sB[0]+ox} {sB[1]+oy} {sB[2]} {len(sq)} " + ' '.join(f'{x} {y}' for x, y in sq) + '\n', len(bl)
if __name__ == '__main__':
    C = []; wA = V * 14 + XV.mA + V * 24; sA = back(XV.pA, V * 14)
    for j, cl in ((0, XV.C[1]), (1, XV.C[1] + XV.T)):
        wB = V * 6 + cl + XV.K + V * 24; sB = back(XV.pK, V * 6 + cl)
        for ms, z in ((3, (-66, -72, 44, 44)), (5, (-66, -72, 44, 44)), (8, (-60, -66, 34, 34)), (12, (-58, -64, 30, 30))): t, n = full(f'M{j}_{ms}', wA, sA, wB, sB, z, ms); C.append(t)
    open('mut.txt', 'w').write(f'{len(C)}\n' + ''.join(C)); print(len(C), 'configurations,', n, 'black squares')
