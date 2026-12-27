"""dblzone.py : the ordinary corner of the double spiral (outer lap O, inner lap J) as a two-lap patch in a wide window: does my laboratory see it as lasting?  What trail is left behind both laps?"""
import pickle, numpy as np
from dbl import board_at
from ocorner import fit
from lab import Wall
from patch import *
import hits
def frame(w, ox, oy):
    """the same wall seen from the origin (ox,oy)"""
    return Wall(w.kind, w.off - (oy if w.kind == 't' else ox), w.ph + (ox if w.kind == 't' else -oy))
if __name__ == '__main__':
    b, pose = board_at(294500); r1 = fit(b, 'r', -100, -45, range(267, 276))[0]; t1 = fit(b, 't', 170, 215, range(16, 26))[0]
    r2 = fit(b, 'r', -100, -45, range(255, 267)); t2 = fit(b, 't', 40, 100, range(5, 17)); print('inner', [(w.off, w.ph, w.cls()) for w in r2], [(w.off, w.ph, w.cls()) for w in t2]); r2, t2 = r2[0], t2[0]
    ox, oy = r1.off, t1.off; oy -= (r1.cls() + ox + oy) % 2; P = [frame(w, ox, oy) for w in (r1, t1, r2, t2)]; print('origin', (ox, oy), 'walls (off, phase, class):', [(w.kind, w.off, w.ph, w.cls()) for w in P])
    for w, z in zip((r1, t1, r2, t2), P): assert all(z.black(x - ox, y - oy) == w.black(x, y) for x in range(ox - 12, ox + 5) for y in range(oy - 12, oy + 5))
    p = Problem('dz', [Variant([(P[0], P[1]), (P[2], P[3])])]); W = 420; S = dict(W=W, cx=330, cy=330, start=150, ex=-250, xl=80, xh=416, yl=4, yh=416); Q = p.raster(**S); g = Q['B'][0]; cx, cy = S['cx'], S['cy']; n = 0
    for y in range(-110, 30):
        for x in range(-215, 30):
            v = (x + ox, y + oy) in b
            if g[y + cy, x + cx] != v: g[y + cy, x + cx] = v; n += 1
    print(n, 'squares differ from bare walls'); done, pics, words = simulate(p, Q, 0, [], 24, 30000, True); print('good passes', done, 'turns', [len(hits.strip_v(w)) for w in words[:8]], [len(w) for w in words[:8]])
    if done >= 40:
        a, c = pics[-1], pics[-2]; same = lambda u, v: (u[cy - 100:cy + 30, cx - 200:cx + 30] == v[cy - 100:cy + 30, cx - 200:cx + 30]).all(); print('period in cycles:', next((q for q in range(1, 9) if same(pics[-1], pics[-1 - q])), None)); np.save('dz.npy', pics[-1]); pickle.dump((S, [(w.kind, w.off, w.ph) for w in P]), open('dz.pkl', 'wb'))
