# How does a walk go on at its four corners? Record events of x+y, seen from the four diagonal directions: a V corner makes one A^ and one B^ per lap, always one square further.
import sys
D = ((0, 1), (1, 0), (0, -1), (-1, 0)); WORD = {'LRRRRLL': 'A', 'LRRRRLRRRRL': 'B'}
def walk(sq, steps):
    black = set(sq); x = y = h = 0; pos = [(0, 0)]; tr = []
    for n in range(steps):
        if (x, y) in black: black.discard((x, y)); h = (h - 1) % 4; tr.append('L')
        else: black.add((x, y)); h = (h + 1) % 4; tr.append('R')
        x += D[h][0]; y += D[h][1]; pos.append((x, y))
    return pos, tr
def highway(pos, P=104):
    """first step from which every period is the translate of the one before (plain highway), or None"""
    n = len(pos) - 1; v = (pos[n][0] - pos[n - P][0], pos[n][1] - pos[n - P][1])
    if abs(v[0]) != 2 or abs(v[1]) != 2: return None
    while n >= P and (pos[n][0] - pos[n - P][0], pos[n][1] - pos[n - P][1]) == v: n -= 1
    return n - P + 1
def events(pos, tr, k, sq):
    f = [lambda p: p, lambda p: (-p[1], p[0]), lambda p: (-p[0], -p[1]), lambda p: (p[1], -p[0])][k]
    q = [f(p) for p in pos]; top0 = max(a + b for a, b in map(f, sq)); top = 0; out = []; cur = None
    for n in range(1, len(q)):
        l = q[n][0] + q[n][1]
        if l > top:
            if cur is None and top > top0 + 1: cur = (n - 1, top)
            top = l
        if cur and l < cur[1]:
            i = cur[0]; w = WORD.get(''.join(tr[i:n]), '?'); out.append((i, w + ('^' if q[i - 2][1] < q[i - 1][1] else 'v'), q[i][1])); cur = None
    return out
if __name__ == '__main__':
    sq = [tuple(map(int, u.split(','))) for u in sys.argv[1].split()]; steps = int(sys.argv[2])
    pos, tr = walk(sq, steps); hw = highway(pos); print('squares', sq, '| highway from step', hw)
    E = []
    for k, name in enumerate(('NE', 'NW', 'SW', 'SE')):       # turning the picture by k quarter turns counterclockwise brings this corner to the upper right
        kk = {'NE': 0, 'SE': 1, 'SW': 2, 'NW': 3}[name]
        ev = events(pos, tr, kk, sq)
        E += [(s, name, kd, y - (ev[i - 1][2] if i else y)) for i, (s, kd, y) in enumerate(ev)]
    E.sort(); lim = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    print(' '.join(f'{s}:{n}{k}{j:+d}' for s, n, k, j in E if s < lim))
