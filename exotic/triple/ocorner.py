"""ocorner.py : the outer corner O of the double spiral alone on white ground: does it last, with which period, and which trail does it leave?  Writes o.pkl"""
import pickle, numpy as np
from dbl import board_at
from lab import Wall, walls
from patch import *
import hits
def fit(b, kind, lo, hi, offs):
    """wall of this kind that matches the board exactly for lo <= coordinate along the wall < hi"""
    for off in offs:
        for ph in range(4):
            w = Wall(kind, off, ph)
            if all(((u, off - d) if kind == 't' else (off - d, u)) in b == w.black(*((u, off - d) if kind == 't' else (off - d, u))) for u in range(lo, hi) for d in range(-2, 4)): yield w
def fit(b, kind, lo, hi, offs):
    out = []
    for off in offs:
        for ph in range(4):
            w = Wall(kind, off, ph); z = [((u, off - d) if kind == 't' else (off - d, u)) for u in range(lo, hi) for d in range(-2, 4)]
            if all((q in b) == w.black(*q) for q in z): out.append(w)
    return out
if __name__ == '__main__':
    b, pose = board_at(294500); R = fit(b, 'r', -100, -45, range(265, 276)); T = fit(b, 't', 170, 215, range(5, 26)); print('right walls', [(w.off, w.ph, w.cls()) for w in R], 'top walls', [(w.off, w.ph, w.cls()) for w in T])
    r1 = max(R, key=lambda w: w.off); t1 = max(T, key=lambda w: w.off); ox, oy = r1.off, t1.off
    # new origin (ox,oy), parity class must become 0
    if (r1.cls() + ox + oy) % 2: oy -= 1
    r, t = Wall('r', r1.off - ox, r1.ph + oy), Wall('t', t1.off - oy, t1.ph + ox)          # phases move with the origin: right wall uses -y, top wall uses x
    r = [w for w in (Wall('r', r1.off - ox, p) for p in range(4)) if all(w.black(x - ox, y - oy) == r1.black(x, y) for x in range(ox - 3, ox + 3) for y in range(-8, 8))][0]; t = [w for w in (Wall('t', t1.off - oy, p) for p in range(4)) if all(w.black(x - ox, y - oy) == t1.black(x, y) for y in range(oy - 5, oy + 5) for x in range(-8, 8))][0]
    print('origin', (ox, oy), 'walls in the new frame', (r.off, r.ph, r.cls()), (t.off, t.ph, t.cls()))
    p = Problem('o', [Variant([(r, t)])]); W = 300; S = dict(W=W, cx=235, cy=235, start=150, ex=-150, xl=85, xh=296, yl=4, yh=296); Q = p.raster(**S); g = Q['B'][0]; cx, cy = S['cx'], S['cy']
    # local picture: near the corner only, the inner lap is left out
    n = 0
    for y in range(-62, 12):
        for x in range(-52, 12):
            if x - y < -10 or x - y > 44:                                                    # away from the diagonal: only the walls themselves
                if not (x > -14 and y > -14): continue
            if x + y < -62: continue
            v = (x + ox, y + oy) in b
            if g[y + cy, x + cx] != v: g[y + cy, x + cx] = v; n += 1
    print(n, 'squares differ from the bare walls'); res = hits.analyse(p, Q, 0, [], 40, 20000); print({k: (v if k != 'trail' else (len(v.c), v.q, v.span())) for k, v in res.items() if k != 'words'}, [len(w) for w in res.get('words', [])])
    if res.get('trail'):
        T = res['trail']; pickle.dump([dict(res, walls=(r.ph, t.off, t.ph))], open('o.pkl', 'wb'))
        for y in range(T.q - 1, -1, -1): print(''.join('#' if T.at(x, y) else '.' for x in range(-16, 24)))
