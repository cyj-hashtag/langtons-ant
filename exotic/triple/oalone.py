"""oalone.py : O alone. Builds the board that O leaves by itself (parity of all visits to u+s, u+2s, ...), lets the real ant run on it in a large window, and extracts the trail. Writes o1.pkl"""
import pickle, numpy as np
from collections import Counter
from lab import Wall, D
from patch import *
import hits
paths = pickle.load(open('oj.pkl', 'rb')); pa = paths[0]
def settled(paths, s, xr, yr, M=None):
    """board before the first pass of a cycle, for passes that repeat with shift s"""
    N = Counter((x, y) for p in paths for x, y, h, c in p); g = np.zeros((yr[1] - yr[0], xr[1] - xr[0]), bool)
    for (x, y), n in N.items():
        if n % 2:
            j = 1
            while x - j * s[0] >= xr[0] and y - j * s[1] >= yr[0]:
                X, Y = x - j * s[0], y - j * s[1]
                if X < xr[1] and Y < yr[1]: g[Y - yr[0], X - xr[0]] ^= True
                j += 1
    return g
if __name__ == '__main__':
    r, t = Wall('r', 0, 1), Wall('t', 0, 2); p = Problem('o', [Variant([(r, t)])]); W = 420; S = dict(W=W, cx=320, cy=320, start=170, ex=-250, xl=70, xh=416, yl=4, yh=416); Q = p.raster(**S); cx, cy = S['cx'], S['cy']; g = settled([pa], (2, 2), (-cx, W - cx), (-cy, W - cy)); Q['B'][0] = g
    done, pics, words = simulate(p, Q, 0, [], 60, 40000, True); print('O alone on its own board: good laps', done, 'of 60; different laps:', len(set(words)), '; turns in the corner', len(hits.strip_v(words[-1])))
    a = pics[-1]; z = {(x - cx, y - cy) for y, x in zip(*np.nonzero(a))}; T = Trail({(x, y) for x, y in z if -120 <= y < -118 and x < -40}, 2); ok = all(((x, y) in z) == T.at(x, y) for y in range(-124, -112) for x in range(-190, -40)); print('trail: squares per lap', len(T.c), 'diagonals', T.span(), 'periodic:', ok)
    for y in (1, 0): print('   ' + ''.join('#' if T.at(x, y) else '.' for x in range(-6, 40)))
    pickle.dump([dict(trail=T, period=1, words=[words[-1]])], open('o1.pkl', 'wb'))
