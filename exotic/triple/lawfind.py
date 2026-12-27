# linear relations mod 2 between the open readings and the wall on which the ant leaves
import sys, itertools, collections
rows = []
for l in open('open.txt'):
    if not l.startswith('OPEN'): continue
    a, b = l.split(':'); f = a.split(); x, y, h = map(int, f[3:6]); O = [tuple(map(int, u.split(','))) for u in b.split()]; rows.append((x, y, h, O))
print(len(rows), 'cases; headings', collections.Counter(r[2] for r in rows), 'wall positions mod 4', collections.Counter((r[0] % 4, r[1] % 4) for r in rows)); print('fewest open:', sorted((len(r[3]), r[3]) for r in rows)[:4])
def solve(vec):
    """basis of all linear functionals that vanish on every vector (each vector: int bit mask)"""
    piv = {}
    for v in vec:
        for p, w in piv.items():
            if v >> p & 1: v ^= w
        if v:
            p = v.bit_length() - 1
            for q in piv:
                if piv[q] >> p & 1: piv[q] ^= v
            piv[p] = v
    return piv
for m in (2, 4, 8):
    # variables: class of the open square (x mod m, y mod m), wall (x mod m, y mod m) one-hot
    idx = {}; key = lambda *k: idx.setdefault(k, len(idx)); vec = set()
    for x, y, h, O in rows:
        v = 0
        for a, b in O: v ^= 1 << key('sq', a % m, b % m)
        v ^= 1 << key('wall', x % m, y % m); vec.add(v)
    piv = solve(vec); n = len(idx); free = [i for i in range(n) if i not in piv]; print('mod', m, ': variables', n, 'rank', len(piv), 'relations', len(free)); names = {i: k for k, i in idx.items()}
    if len(free) <= 24:
        for f in free:
            rel = [f] + [p for p, w in piv.items() if w >> f & 1]; sq = sorted(names[i][1:] for i in rel if names[i][0] == 'sq'); wa = sorted(names[i][1:] for i in rel if names[i][0] == 'wall'); print('   sum over open squares in classes', sq, '= 1 exactly for walls', wa)
