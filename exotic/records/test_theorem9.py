# Independent test of Theorem 9 (record events of x+y on untouched white ground), written from the statement only.
# Rule: white -> right, black -> left, flip, step. Ant starts on (0,0) facing north.
import random, collections, sys, time

A = 'LRRRRLL'
B = 'LRRRRLRRRRL'
D = ((0, 1), (1, 0), (0, -1), (-1, 0))


def rot(sq, k):
    """Quarter turns of the square list, so that all four diagonal directions are tested (heading turns, too)."""
    for _ in range(k):
        sq = [(-y, x) for x, y in sq]
    return sq


def run(start, steps, turn=0):
    """Yield events (p, word, kind, rise) of the walk for the direction x+y after `turn` quarter turns of the plane."""
    black = set(rot(start, turn))
    h = (-turn) % 4            # north turned counterclockwise by `turn` quarter turns
    x = y = 0
    top0 = max([a + b for a, b in black], default=0)   # highest level of a start square
    top = 0                    # highest level visited
    path = [(0, 0)]
    turns = []
    seen = {(0, 0)}
    ev = []
    cur = None                 # running event: [index of p in path, level before]
    for n in range(steps):
        p = (x, y)
        if p in black:
            black.discard(p); h = (h - 1) % 4; turns.append('L')
        else:
            black.add(p); h = (h + 1) % 4; turns.append('R')
        x += D[h][0]; y += D[h][1]
        path.append((x, y))
        if x + y > top:
            if cur is None and top > top0 + 1:     # everything above `top` is white and was never visited
                cur = [n, top]
            top = x + y
        if cur is not None and x + y < cur[1]:     # first time below the old record level again: the event is over
            i, old = cur
            q = path[i]
            word = ''.join(turns[i:n + 1])
            z = path[i - 1]
            before = path[i - 2]
            kind = 'up' if before[1] < z[1] else 'down' if before[1] > z[1] else 'side'
            ev.append((q, word, kind, top - old, (x, y) == z, z == (q[0] - 1, q[1])))
            cur = None
        seen.add((x, y))
    return ev


def check(starts, steps, label):
    t = time.time()
    kinds = collections.Counter(); bad = []; pairs = collections.Counter(); nev = 0
    for s in starts:
        for k in range(4):
            ev = run(s, steps, k)
            # "after the first record event": the first one found only sets the scene
            for i, (q, w, kd, rise, back, left) in enumerate(ev):
                if i == 0:
                    continue
                nev += 1
                name = {A: 'A', B: 'B'}.get(w, '?') + ('^' if kd == 'up' else 'v' if kd == 'down' else '-')
                kinds[name] += 1
                if name not in ('A^', 'Av', 'B^') or rise != 2 or not back or not left:
                    bad.append((s, k, i, w, kd, rise))
                if i >= 2:
                    q0, w0, kd0 = ev[i - 1][:3]
                    n0 = {A: 'A', B: 'B'}.get(w0, '?') + ('^' if kd0 == 'up' else 'v' if kd0 == 'down' else '-')
                    j = q[1] - q0[1]
                    assert q[0] + q[1] == q0[0] + q0[1] + 2
                    pairs[(n0, name, j if -3 <= j <= 4 else 'far')] += 1
                    if n0 == 'A^' and not (name == 'B^' and j == 1):
                        bad.append((s, k, i, 'after A^', name, j))
                    if n0 == name and j in (0, 1):
                        bad.append((s, k, i, 'same kind', name, j))
                    if name == 'Av' and j in (0, 1):
                        bad.append((s, k, i, 'Av', n0, j))
    print(f'{label}: {nev} events, kinds {dict(kinds)}, exceptions {len(bad)}, {time.time()-t:.0f} s')
    if bad:
        print('   first exceptions:', bad[:3])
    return pairs


if __name__ == '__main__':
    rnd = random.Random(2027)
    boxes = [[(x, y) for x in range(-r, r + 1) for y in range(-r, r + 1) if rnd.random() < 0.4] for r in [6] * 60]
    P = check(boxes, 9000, '60 random boards, 4 directions, 9,000 steps')
    print('   small changes j between successive events (first kind, second kind, j): count')
    for a in ('A^', 'Av', 'B^'):
        for b in ('A^', 'Av', 'B^'):
            row = {j: P[(a, b, j)] for j in list(range(-3, 5)) + ['far'] if P[(a, b, j)]}
            print('     ', a, '->', b, row if row else '(never)')
    P = check([[]], 14000, 'empty board (chaos, then highway)')
    print('     ', {k: v for k, v in P.items() if v > 20})
    nine = {'9a..': [(-2, 1), (3, 4), (4, 4), (5, 5), (4, 7)]}
