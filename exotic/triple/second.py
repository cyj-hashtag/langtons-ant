"""second.py : the new inner corners: consistency with O, where their walls lie, and their trails.  Writes lap2.pkl (list of dicts: paths of lap 1 and lap 2, trail behind both)"""
import pickle
from sols import *
from bfs import settle
from lab import Wall, V
O = pickle.load(open('oj.pkl', 'rb'))[0]; TO = pickle.load(open('o1.pkl', 'rb'))[0]['trail']; seen = {}; out = []
def wallrow(P):
    """outermost row and phase of the top wall that the end of the path walks along (before the pass)"""
    x, y, h, c = P[-200]; best = None
    for off in range(y - 6, y + 7):
        for ph in range(4):
            w = Wall('t', off, ph); (a, b, g), blk = w.snapshot(x)
            # the real walk of that wall: compare positions of 32 steps
            Q = {}; X, Y, H = a, b, g; pos = []
            for _ in range(64): k = Q.get((X, Y), blk(X, Y)); Q[(X, Y)] = not k; pos.append((X, Y)); H = (H + (3 if k else 1)) % 4; X += D[H][0]; Y += D[H][1]
            real = {(p[0], p[1]) for p in P[-400:-40]}
            if set(pos[:48]) <= real or all((u + 4 * z, v) in real for u, v in pos[:48] for z in (0,)): best = (off, ph)
    return best
print('O leaves on wall', wallrow(settle(O[:-150])))
for s in read('jv2.sol'):
    P = settle(path(*s['w'][0])); bad, tot = consistent([P], (2, 2), TO); T = trail([P], (2, 2), TO); xe, xs = P[-1][0] - P[-1][1], P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in T if xe + 24 < x - y < xs - 24); k = tuple(c)
    if k in seen or bad: continue
    seen[k] = 1; w = wallrow(P); print(s['name'], 'loans', s['loans'], 'wrong', bad, 'of', tot, '| way out on wall', w, '| trail', len(c), 'squares, diagonals', c[0][0], 'to', c[-1][0])
    for y in (1, 0): print('      ' + ''.join('#' if (d, y) in k else '.' for d in range(-40, 50)))
    out.append(dict(name=s['name'], path=P, trail=c, wall=w, loans=s['loans']))
print('for comparison, behind O alone:')
for y in (1, 0): print('      ' + ''.join('#' if TO.at(d + y, y) else '.' for d in range(-40, 50)))
pickle.dump(out, open('lap2.pkl', 'wb')); print(len(out), 'different inner corners')
