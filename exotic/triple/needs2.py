"""needs2.py : channel needed by each lap at the known crossing (own open readings only, the other lap given)"""
from xvar import *; import pickle
def needs2(P, O, earlier, S=(2, 2), chk=96):
    """P = path of the free lap, O = path of the other lap; earlier = other lap passes earlier in the cycle"""
    from collections import Counter
    co = Counter((x, y) for x, y, h, c in O); cnt = {}; vis = {}; op = {}; ylo = min(p[1] for p in P); yhi = max(p[1] for p in P + O); front = 10**9; prof = []; L = []
    for t, (x, y, h, c) in enumerate(P):
        front = min(front, x - y)
        if (x, y) not in vis:
            v = co.get((x, y), 0) if earlier else 0; X, Y = x + 2, y + 2
            while Y <= yhi: v += cnt.get((X, Y), 0) + co.get((X, Y), 0); X += 2; Y += 2
            vis[x, y] = t
            if t >= chk and (v % 2) != (c == 'L'): op[x, y] = (t, front)
        cnt[x, y] = cnt.get((x, y), 0) + 1; X, Y = x - 2, y - 2
        while Y >= ylo:
            if (X, Y) in vis and vis[X, Y] >= chk:
                if (X, Y) in op: t0, f0 = op.pop((X, Y)); L.append((X - Y, front, t0, t))
                else: op[X, Y] = (t, front)
            X -= 2; Y -= 2
        prof.append((front, len(op), x - y - front))
    return prof, L, op
if __name__ == '__main__':
    PA, PB, _ = laps(C[1], 0); a0, b0 = 34 * 32, 12 * 32
    for nm, P, O, e, s, words in (('A', PA, PB, False, a0, [('crossing', len(mA))]), ('B', PB, PA, True, b0, [('climb', len(C[1])), ('crossing', len(K)), ('north wall', 200)])):
        prof, L, op = needs2(P, O, e); print('lap', nm)
        for w, n in words: q = prof[s:s + n]; z = [l for l in L if s <= l[2] < s + n]; print('   ', w, n, 'turns: most open', max(p[1] for p in q), '| closed at most', max((l[0] - l[1] for l in z), default=0), 'diagonals behind the front | path at most', max(p[2] for p in q), 'behind | open now and then', [p[1] for p in q[::12]]); s += n
