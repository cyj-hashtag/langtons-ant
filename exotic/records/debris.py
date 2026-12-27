# Is a near miss a true spiral that runs into its own early debris?  Stop at the last regular corner, delete every black square outside the last lap, go on, and try to prove the result.
import sys; sys.path.insert(0, 'D:/LangtonsAnt/tools'); import certify as c, collections
import chain9 as ch, rchain as rc
D = ((0, 1), (1, 0), (0, -1), (-1, 0))
def state(sq, n):
    b = set(sq); x = y = h = 0; pos = []
    for _ in range(n):
        pos.append((x, y))
        if (x, y) in b: b.discard((x, y)); h = (h - 1) % 4
        else: b.add((x, y)); h = (h + 1) % 4
        x += D[h][0]; y += D[h][1]
    return b, (x, y), h, pos
def norm(b, p, h):
    """move the picture so that the ant is on (0,0) facing north"""
    b = [(x - p[0], y - p[1]) for x, y in b]
    for _ in range(h): b = [(-y, x) for x, y in b]     # h quarter turns counterclockwise bring heading h to north
    return b
def outside(b, path):
    """black squares that can be reached from far away without stepping on the path"""
    P = set(path); xs = [z[0] for z in b | P]; ys = [z[1] for z in b | P]; x0, x1, y0, y1 = min(xs) - 2, max(xs) + 2, min(ys) - 2, max(ys) + 2; seen = {(x0, y0)}; q = [(x0, y0)]
    while q:
        x, y = q.pop()
        for u in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if x0 <= u[0] <= x1 and y0 <= u[1] <= y1 and u not in seen and u not in P: seen.add(u); q.append(u)
    return {z for z in b if z in seen}
def test(sq, corner_step, lap):
    b, p, h, pos = state(sq, corner_step + 12); out = outside(b, pos[-lap:]); clean = norm(b - out, p, h)
    try: r = c.certify(clean); return out, 'PROVED for ever, growth %d per %d steps' % (r['growth'], r['lap'])
    except c.Fail as e: return out, 'no: ' + str(e)
if __name__ == '__main__':
    for s in sys.argv[1:]:
        sq = [tuple(map(int, u.split(','))) for u in s.split()]
        # corners of the longest regular chain
        n, _ = rc.longest(sq, 9000); pos, tr = ch.walk(sq, 9000); E = []
        for name, k in (('NE', 0), ('SE', 1), ('SW', 2), ('NW', 3)): E += [(t, name) for t, kd, y in ch.events(pos, tr, k, sq) if kd == 'A^']
        E.sort(); last = _; i = [t for t, a in E].index(last); lap = last - E[i - 4][0] + 60 if i >= 4 else 600
        out, r = test(sq, last, lap); print(f'{len(sq)} squares {s} | {n} regular corners, the last at step {last}, lap {lap} | {len(out)} black squares outside: {sorted(out)[:12]} | without them: {r}')
