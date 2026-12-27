# rchain.py FILE part parts : for every start, the longest run of regular corners in a row (each corner in cyclic order, each with one A^ and one B^, both one square further)
import sys, chain9 as c
ORDER = {'NE': 0, 'NW': 1, 'SW': 2, 'SE': 3}; ROT = {'NE': 0, 'SE': 1, 'SW': 2, 'NW': 3}
def longest(sq, steps):
    pos, tr = c.walk(sq, steps); E = []
    for name in ORDER:
        ev = c.events(pos, tr, ROT[name], sq)
        for i, (s, k, y) in enumerate(ev): E.append((s, ORDER[name], k, y - ev[i - 1][2] if i else 99))
    E.sort(); best = (0, 0); run = 0; prev = None; i = 0
    while i < len(E):
        a = E[i]; b = E[i + 1] if i + 1 < len(E) else None
        ok = b and a[1] == b[1] and a[2] == 'A^' and b[2] == 'B^' and b[3] == 1
        if not ok: run = 0; prev = None; i += 1; continue
        if prev is not None and (prev + 1) % 4 == a[1] and a[3] == 1: run += 1
        else: run = 1
        prev = a[1]; best = max(best, (run, a[0])); i += 2
    return best
if __name__ == '__main__':
    p, n = int(sys.argv[2]), int(sys.argv[3])
    for l in list(open(sys.argv[1]))[p::n]:
        f = l.split(); sq = [tuple(map(int, u.split(','))) for u in f if ',' in u]
        if len(sq) != 8: continue
        r, s = longest(sq, 9000); print(r, s, f[-2] if f[-2][0] == 'F' else '-', f[-1], ' '.join(u for u in f if ',' in u))
